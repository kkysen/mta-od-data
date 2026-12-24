import csv
import sys
from collections.abc import Callable
from dataclasses import asdict, dataclass, fields
from functools import cache
from pathlib import Path
from typing import Annotated, Literal

from typer import Context, Option, Typer

from mta_od_data.analyze.common import (
    DAY_TYPE_PRESETS,
    Complex,
    ComplexesById,
    ComplexStations,
    DayCoverage,
    DayFilterError,
    DayType,
    Station,
    cached_rows,
    complexes_of,
)
from mta_od_data.analyze.markdown import published, table_row, table_rule, title_case
from mta_od_data.downloads import complexes_csv, od_parquet, stations_csv
from mta_od_data.invocation import produced_by

app = Typer()


def prefer_primary(
    routes: frozenset[str], primary_routes: frozenset[str]
) -> frozenset[str]:
    """A rider who can choose takes the express,
    so a local that also serves the trip isn't listed alongside it."""
    return (routes & primary_routes) or routes


@dataclass(slots=True, frozen=True)
class PairRow:
    origin_id: int
    origin_name: str
    origin_routes: str
    dest_id: int
    dest_name: str
    dest_routes: str
    riders: float
    one_seat: bool
    close: bool
    dist_m: float
    # None for `1-seat` rows, whose distance is always 0m.
    near_station: str | None


@dataclass(slots=True)
class DestStats:
    name: str
    total: float = 0.0
    one_seat: float = 0.0
    # Only `xfer` rows have a meaningful close flag and distance,
    # since `1-seat` rows are always 0m.
    many_seat_classified: float = 0.0
    many_seat_close: float = 0.0
    many_seat_dist_weighted: float = 0.0

    @property
    def one_seat_pct(self) -> float:
        return 100 * self.one_seat / self.total

    @property
    def many_seat_close_pct(self) -> float | None:
        return (
            100 * self.many_seat_close / self.many_seat_classified
            if self.many_seat_classified
            else None
        )

    @property
    def many_seat_avg_dist_m(self) -> float | None:
        return (
            self.many_seat_dist_weighted / self.many_seat_classified
            if self.many_seat_classified
            else None
        )


@dataclass(slots=True, frozen=True)
class ScenarioResult:
    label: str
    corridor_scenario_active: bool
    corridor_scenario_note: str | None
    total_riders: float
    one_seat_riders: float
    classified_many_seat_riders: float
    close_one_seat_riders: float
    effective_one_seat_riders: float
    rows: list[PairRow]
    dest_stats: dict[int, DestStats]
    per_origin: dict[int, list[float]]

    @property
    def direct_one_seat_pct(self) -> float:
        return (
            100 * self.one_seat_riders / self.total_riders
            if self.total_riders
            else float("nan")
        )

    @property
    def close_one_seat_pct(self) -> float:
        """The percentage of riders without a direct one-seat ride,
        not of total ridership."""
        return (
            100 * self.close_one_seat_riders / self.classified_many_seat_riders
            if self.classified_many_seat_riders
            else float("nan")
        )

    @property
    def effective_one_seat_pct(self) -> float:
        return (
            100 * self.effective_one_seat_riders / self.total_riders
            if self.total_riders
            else float("nan")
        )

    def print_headline(
        self,
        *,
        show_label: bool,
        day_type_label: str,
        origin_side: str,
        dest_side: str,
        close_threshold_m: float,
    ) -> None:
        if show_label:
            print(f"\n=== Scenario: {self.label} ===")
        else:
            print(
                f"\n=== Scope: origin {origin_side} of boundary, destination "
                f"{dest_side} of boundary, day-type={day_type_label} ==="
            )
        print(f"Average {day_type_label} ridership: {self.total_riders:,.0f}")
        if self.total_riders:
            print(
                f"One-seat (no transfer): {self.one_seat_riders:,.0f} "
                f"({100 * self.one_seat_riders / self.total_riders:.1f}%)"
            )
            print(
                f"Transfer required:      "
                f"{self.total_riders - self.one_seat_riders:,.0f} "
                f"({100 * (1 - self.one_seat_riders / self.total_riders):.1f}%)"
            )

        if self.classified_many_seat_riders:
            pct = 100 * self.close_one_seat_riders / self.classified_many_seat_riders
            print(
                f"Close one-seat (within {close_threshold_m:.0f}m instead): "
                f"{self.close_one_seat_riders:,.0f} of "
                f"{self.classified_many_seat_riders:,.0f} riders without a "
                f"direct one-seat ride ({pct:.1f}%)"
            )
        if self.total_riders:
            print(
                f"Effective one-seat (direct + close): "
                f"{self.effective_one_seat_riders:,.0f} "
                f"({100 * self.effective_one_seat_riders / self.total_riders:.1f}%)"
            )

    def print_details(
        self,
        complexes_by_id: ComplexesById,
        origin_ids: list[int],
    ) -> None:
        print("\n=== Per-origin-station breakdown (average riders) ===")
        for cid in origin_ids:
            name = complexes_by_id[cid].display()
            total, one_seat = self.per_origin[cid]
            pct = 100 * one_seat / total if total else float("nan")
            print(f"  {name:<45} total={total:>9,.0f}  one-seat={pct:5.1f}%")

        print(
            "\n=== Per-destination-station breakdown "
            "(average riders, sorted by total) ==="
        )

        def dest_total(d: DestStats) -> float:
            return d.total

        for d in sorted(self.dest_stats.values(), key=dest_total, reverse=True):
            pct = 100 * d.one_seat / d.total if d.total else float("nan")
            print(f"  {d.name:<55} total={d.total:>9,.0f}  one-seat={pct:5.1f}%")

    def render_markdown(
        self,
        *,
        show_label: bool,
        day_type_label: str,
        close_threshold_m: float,
        top_n: int,
        csv_out: Path | None,
    ) -> str:
        h2 = "###" if show_label else "##"
        lines: list[str] = []
        if show_label:
            lines.append(f"## {title_case(self.label)}")
            lines.append("")
        if self.corridor_scenario_note:
            lines.append(self.corridor_scenario_note)
            lines.append("")

        # The comparison table already has these figures as columns,
        # so when that table is present,
        # they aren't repeated under every section.
        headline: list[str] = []
        if not show_label:
            headline.append(
                f"- **Total: {self.total_riders:,.0f} riders/{day_type_label}**"
            )
            if self.total_riders:
                one_seat_pct = 100 * self.one_seat_riders / self.total_riders
                headline.append(
                    f"- **One-seat rides (no transfer): {one_seat_pct:.1f}%** "
                    f"({self.one_seat_riders:,.0f}/{day_type_label})"
                )
        if not show_label and self.classified_many_seat_riders:
            close_pct = (
                100 * self.close_one_seat_riders / self.classified_many_seat_riders
            )
            if self.corridor_scenario_active:
                scope_note = "under this scenario "
                own_routes_desc = "the trunk assigned to their corridor"
            else:
                scope_note = ""
                own_routes_desc = "a route serving their origin"
            headline.append(
                f"- **Close one-seat rides: {close_pct:.1f}%** of the riders "
                f"without a direct one-seat ride {scope_note}"
                f"({self.close_one_seat_riders:,.0f} of "
                f"{self.classified_many_seat_riders:,.0f}) have a destination "
                f"within {close_threshold_m:.0f}m of a station on "
                f"{own_routes_desc}. They don't need to change trains, "
                f"only walk a short way at the end."
            )
        if not show_label and self.total_riders:
            effective_pct = 100 * self.effective_one_seat_riders / self.total_riders
            scenario_note = (
                " under this scenario" if self.corridor_scenario_active else ""
            )
            headline.append(
                f"- **Effective one-seat rides (direct + close): "
                f"{effective_pct:.1f}%** ({self.effective_one_seat_riders:,.0f}/"
                f"{day_type_label}). These are the direct one-seat riders plus "
                f"the close one-seat riders above, meaning the riders whose "
                f"trips wouldn't get worse{scenario_note}."
            )
        if headline:
            lines.append(f"{h2} Headline Numbers")
            lines.append("")
            lines.extend(headline)
            lines.append("")

        lines.append(f"{h2} Top {top_n} Origin/Destination Pairs")
        lines.append("")
        lines.append(
            table_row(
                "#",
                "Riders",
                "% Total",
                "% 1-Seat",
                "Type",
                "Close?",
                "Dist",
                "Origin→Destination",
                "1-Seat Destination",
            )
        )
        lines.append(table_rule("l" * 9))

        def pair_riders(r: PairRow) -> float:
            return r.riders

        top_pairs = sorted(self.rows, key=pair_riders, reverse=True)[:top_n]
        for i, r in enumerate(top_pairs, start=1):
            pct_total = (
                100 * r.riders / self.total_riders
                if self.total_riders
                else float("nan")
            )
            pct_one_seat_str = ""
            if r.one_seat and self.one_seat_riders:
                pct_one_seat_str = f"{100 * r.riders / self.one_seat_riders:.2f}%"
            type_str = "1-seat" if r.one_seat else "xfer"
            close_str = "close" if r.close else "far"
            dist_str = f"{r.dist_m:.0f}m"
            near_station_str = r.near_station if r.near_station else ""
            lines.append(
                table_row(
                    str(i),
                    f"{r.riders:,.0f}",
                    f"{pct_total:.2f}%",
                    pct_one_seat_str,
                    type_str,
                    close_str,
                    dist_str,
                    f"{r.origin_name}→{r.dest_name}",
                    near_station_str,
                )
            )
        lines.append("")

        lines.append(
            f"{h2} Top {top_n} Destination Stations, Summed across All Origins"
        )
        lines.append("")
        lines.append(
            "Sorted by the number of one-seat riders going to each destination, "
            f"out of {self.one_seat_riders:,.0f}/{day_type_label} "
            "one-seat riders in total."
        )
        lines.append("")
        lines.append(
            table_row(
                "Riders", "1-Seat %", "% All 1-Seat", "Close?", "Dist", "Destination"
            )
        )
        lines.append(table_rule("l" * 6))

        def dest_one_seat(d: DestStats) -> float:
            return d.one_seat

        top_dests = sorted(self.dest_stats.values(), key=dest_one_seat, reverse=True)[
            :top_n
        ]
        for d in top_dests:
            pct_all_one_seat = (
                100 * d.one_seat / self.one_seat_riders
                if self.one_seat_riders
                else float("nan")
            )
            close_pct = d.many_seat_close_pct
            close_str = "" if close_pct is None else f"{close_pct:.0f}%"
            avg_dist = d.many_seat_avg_dist_m
            dist_str = "" if avg_dist is None else f"{avg_dist:.0f}m"
            lines.append(
                table_row(
                    f"{d.total:,.0f}",
                    f"{d.one_seat_pct:.1f}%",
                    f"{pct_all_one_seat:.2f}%",
                    close_str,
                    dist_str,
                    d.name,
                )
            )
        lines.append("")

        if csv_out:
            lines.append(
                f"_Full row-level detail (every origin/destination pair, not just "
                f"the top {top_n}): `{csv_out}`._"
            )
            lines.append("")
        return "\n".join(lines)


@dataclass(slots=True, frozen=True)
class ScenarioDef:
    label: str
    corridor_a_assigned_set: frozenset[str]
    corridor_b_assigned_set: frozenset[str]
    active: bool
    suffix: str | None


def parse_route_set(s: str) -> frozenset[str]:
    return frozenset(r.strip() for r in s.split(",") if r.strip())


def classify_one_seat(
    origin_routes: frozenset[str],
    dest_routes: frozenset[str],
    routes: frozenset[str],
    primary_routes: frozenset[str],
    origin_reachable_primary_routes: frozenset[str],
) -> tuple[bool, frozenset[str]]:
    """A trip is one-seat if the origin and destination share a route
    that crosses the boundary junction (a primary route).
    It's also one-seat if they share a non-primary route,
    and no primary route that the origin's riders can reach without a transfer
    (the express routes on the same physical line, such as D/N for an R rider)
    serves the destination either.
    In that case, riders take the non-primary route (such as R) the whole way,
    because switching to an express and back wouldn't have been faster.

    A primary route that serves the destination
    only through some *other* transfer doesn't count.
    DeKalb Av (B,Q,R) has no D/N,
    so riders from an R-only origin have no real express alternative there,
    and this trip is one-seat via R."""
    shared = origin_routes & dest_routes & routes
    is_one_seat = bool(shared) and (
        bool(shared & primary_routes)
        or not (dest_routes & origin_reachable_primary_routes)
    )
    return is_one_seat, shared


def corridor_swap_label(
    corridor_a_routes: frozenset[str],
    corridor_b_routes: frozenset[str],
    origin_corridor_a_label: str,
    origin_corridor_b_label: str,
) -> str:
    return (
        f"{','.join(sorted(corridor_a_routes))} on {origin_corridor_a_label}, "
        f"{','.join(sorted(corridor_b_routes))} on {origin_corridor_b_label}"
    )


def suffixed_path(path: Path, suffix: str) -> Path:
    return path.with_name(f"{path.stem}_{suffix}{path.suffix}")


def write_csv(path: Path, rows: list[PairRow]) -> None:
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[fld.name for fld in fields(PairRow)])
        writer.writeheader()
        writer.writerows(asdict(r) for r in rows)
    print(f"\nWrote {len(rows):,} rows to {path}")


def run_scenario(
    *,
    label: str,
    scoped: list[tuple[int, int, float]],
    total_riders: float,
    complexes_by_id: ComplexesById,
    origin_ids: list[int],
    routes_set: frozenset[str],
    primary_routes_set: frozenset[str],
    make_min_dist_to_corridor: Callable[
        [dict[int, frozenset[str]]],
        Callable[[Complex, frozenset[str]], tuple[float, Station]],
    ],
    origin_express_partners: dict[int, frozenset[str]],
    close_threshold_m: float,
    origin_corridor_a_routes_set: frozenset[str],
    origin_corridor_b_routes_set: frozenset[str],
    origin_corridor_a_label: str,
    origin_corridor_b_label: str,
    corridor_a_assigned_set: frozenset[str],
    corridor_b_assigned_set: frozenset[str],
    corridor_scenario_active: bool,
    verbose: bool,
) -> ScenarioResult:
    # A scenario reassigns only the primary routes,
    # which are the ones that actually interline at the junction.
    # Deinterlining can't move a route that never used the junction
    # (such as R, which never crosses DeKalb),
    # and a station on both corridors keeps access to both
    # assignments.
    effective_origin_routes: dict[int, frozenset[str]] = {}
    if verbose:
        print(f"\nCorridor assignment (scenario active: {corridor_scenario_active}):")
    for cid in origin_ids:
        s = complexes_by_id[cid]
        in_a = bool(s.routes & origin_corridor_a_routes_set)
        in_b = bool(s.routes & origin_corridor_b_routes_set)
        corridor_tag = "a+b" if in_a and in_b else "a" if in_a else "b" if in_b else "?"
        non_reassignable_routes = s.routes - primary_routes_set
        if not corridor_scenario_active:
            effective_origin_routes[cid] = s.routes
        elif in_a and in_b:
            effective_origin_routes[cid] = non_reassignable_routes | (
                (corridor_a_assigned_set | corridor_b_assigned_set) & primary_routes_set
            )
        elif in_a:
            effective_origin_routes[cid] = non_reassignable_routes | (
                corridor_a_assigned_set & primary_routes_set
            )
        elif in_b:
            effective_origin_routes[cid] = non_reassignable_routes | (
                corridor_b_assigned_set & primary_routes_set
            )
        else:
            effective_origin_routes[cid] = s.routes
            if corridor_scenario_active:
                print(
                    f"  warning: {s.display()} matches neither "
                    f"--origin-corridor-a-routes nor --origin-corridor-b-routes; "
                    f"leaving its real routes unscoped"
                )
        if verbose:
            print(
                f"  {cid:>4}  {s.display():<40}  corridor={corridor_tag:<3}  "
                f"effective_routes={sorted(effective_origin_routes[cid])}"
            )

    # This is built only now, because this scenario's reassignment
    # decides which stations serve which corridor.
    min_dist_to_corridor = make_min_dist_to_corridor(effective_origin_routes)

    one_seat_riders = 0.0
    classified_many_seat_riders = 0.0
    close_one_seat_riders = 0.0

    rows: list[PairRow] = []
    # Each destination's routes, narrowed as `dest_name` is for each row,
    # and combined across origins for the per-destination table.
    dest_route_union: dict[int, set[str]] = {}
    for origin_id, dest_id, riders in scoped:
        origin = complexes_by_id[origin_id]
        dest = complexes_by_id[dest_id]
        dest_routes = dest.routes
        is_one_seat, shared = classify_one_seat(
            effective_origin_routes[origin_id],
            dest_routes,
            routes_set,
            primary_routes_set,
            origin_express_partners[origin_id],
        )
        if is_one_seat:
            one_seat_riders += riders

        near_station: Station | None = None
        xfer_applicable_routes: frozenset[str] | None = None
        if not is_one_seat:
            # How far a rider without a one-seat ride would have to walk
            # from a station on their own corridor's routes to the destination.
            # If it's close enough, that's a "close one-seat ride":
            # they get off a short walk away instead of changing trains.
            dist_m, near_station = min_dist_to_corridor(
                dest,
                # Without this filter, a station's other service
                # (such as F/G alongside its R) could count a trip as "close"
                # through a line unrelated to the junction being analyzed.
                effective_origin_routes[origin_id] & routes_set,
            )
            close = dist_m <= close_threshold_m
            if dist_m == 0.0:
                # The origin's own corridor stops at the destination,
                # so the rider exits here without walking to another station.
                # A rider with an express option on their own line
                # (such as D and N on the R's 4th Av line)
                # is assumed to have taken the express, since it's faster.
                xfer_applicable_routes = (
                    origin_express_partners.get(origin_id, frozenset()) & dest_routes
                )
            classified_many_seat_riders += riders
            if close:
                close_one_seat_riders += riders
        else:
            # The one-seat route already stops somewhere in this complex,
            # so there's no walk to model.
            # The source data is per complex,
            # so we couldn't tell which station of a merged complex
            # the rider used anyway.
            close, dist_m = True, 0.0

        if is_one_seat:
            # The routes ridden show which station of a merged complex
            # the rider uses at both ends.
            # The data doesn't say which route an `xfer` rider arrives on,
            # so `xfer` rows without an express option add nothing here.
            ridden_routes = prefer_primary(shared, primary_routes_set)
            dest_route_union.setdefault(dest_id, set()).update(ridden_routes)
            dest_name = dest.display(ridden_routes)
            origin_name = origin.display(ridden_routes)
        elif xfer_applicable_routes:
            dest_route_union.setdefault(dest_id, set()).update(xfer_applicable_routes)
            dest_name = dest.display(xfer_applicable_routes)
            origin_name = origin.display(
                effective_origin_routes[origin_id] & routes_set
            )
        else:
            # A real transfer to one of the destination's routes
            # among those analyzed.
            # The origin's corridor can't have any of these routes,
            # or this would be a `1-seat` row,
            # so they're the other corridor's routes without having to check.
            dest_name = dest.display(
                prefer_primary(dest.routes & routes_set, primary_routes_set)
            )
            origin_name = origin.display(
                effective_origin_routes[origin_id] & routes_set
            )

        near_station_name = (
            near_station.display(near_station.routes & routes_set)
            if near_station
            else None
        )
        rows.append(
            PairRow(
                origin_id=origin_id,
                origin_name=origin_name,
                origin_routes=",".join(sorted(effective_origin_routes[origin_id])),
                dest_id=dest_id,
                dest_name=dest_name,
                dest_routes=",".join(sorted(dest_routes)),
                riders=riders,
                one_seat=is_one_seat,
                close=close,
                dist_m=dist_m,
                near_station=near_station_name,
            )
        )

    # Only meaningful under a corridor scenario:
    effective_one_seat_riders = one_seat_riders + close_one_seat_riders

    per_origin: dict[int, list[float]] = {cid: [0.0, 0.0] for cid in origin_ids}
    dest_stats: dict[int, DestStats] = {}
    for r in rows:
        per_origin[r.origin_id][0] += r.riders
        if r.one_seat:
            per_origin[r.origin_id][1] += r.riders
        dest_station = complexes_by_id[r.dest_id]
        arrival_routes = dest_route_union.get(r.dest_id)
        dest_display_name = (
            dest_station.display(frozenset(arrival_routes))
            if arrival_routes
            else r.dest_name
        )
        d = dest_stats.setdefault(r.dest_id, DestStats(name=dest_display_name))
        d.total += r.riders
        if r.one_seat:
            d.one_seat += r.riders
        else:
            d.many_seat_classified += r.riders
            d.many_seat_dist_weighted += r.riders * r.dist_m
            if r.close:
                d.many_seat_close += r.riders

    corridor_scenario_note = None
    if corridor_scenario_active:
        corridor_a_assigned_primary = corridor_a_assigned_set & primary_routes_set
        corridor_b_assigned_primary = corridor_b_assigned_set & primary_routes_set
        corridor_scenario_note = (
            f"Deinterlining scenario: {origin_corridor_a_label} served by "
            f"{','.join(sorted(corridor_a_assigned_primary))}; "
            f"{origin_corridor_b_label} served by "
            f"{','.join(sorted(corridor_b_assigned_primary))}. To decide which "
            f"trips are one-seat rides, each origin's current primary routes "
            f"(the ones that cross the junction) are replaced by these assigned "
            f"routes. Any non-primary routes it has, which never cross the "
            f"junction, are unaffected, and a station on both corridors keeps "
            f"access to both."
        )

    return ScenarioResult(
        label=label,
        corridor_scenario_active=corridor_scenario_active,
        corridor_scenario_note=corridor_scenario_note,
        total_riders=total_riders,
        one_seat_riders=one_seat_riders,
        classified_many_seat_riders=classified_many_seat_riders,
        close_one_seat_riders=close_one_seat_riders,
        effective_one_seat_riders=effective_one_seat_riders,
        rows=rows,
        dest_stats=dest_stats,
        per_origin=per_origin,
    )


def print_scenario_comparison(
    results: list[ScenarioResult], day_type_label: str
) -> None:
    print(f"\n=== Scenario comparison (avg {day_type_label} riders) ===")
    for r in results:
        print(
            f"  {r.label:<55} total={r.total_riders:>9,.0f}  "
            f"direct={r.one_seat_riders:>8,.0f} ({r.direct_one_seat_pct:5.1f}%)  "
            f"close={r.close_one_seat_riders:>7,.0f}  "
            f"effective={r.effective_one_seat_riders:>8,.0f} "
            f"({r.effective_one_seat_pct:5.1f}%)"
        )


def render_scenario_comparison(
    results: list[ScenarioResult], day_type_label: str
) -> str:
    lines: list[str] = []
    lines.append("## Scenario Comparison")
    lines.append("")
    lines.append(
        f"Every scenario below has the same average {day_type_label} ridership, "
        f"{results[0].total_riders:,.0f}/{day_type_label}. "
        "Only the number of those riders who get a one-seat ride changes. "
        "A close one-seat ride needs no train change, only a short walk at the "
        'end. The "Close 1-Seat" percentage is of the riders without a direct '
        "one-seat ride. The other percentages are of all riders."
    )
    lines.append("")
    lines.append(
        table_row(
            "Scenario",
            "Total Riders",
            "Direct 1-Seat",
            "Close 1-Seat",
            "Effective 1-Seat",
        )
    )
    lines.append(table_rule("l" * 5))
    for r in results:
        lines.append(
            table_row(
                r.label,
                f"{r.total_riders:,.0f}",
                f"{r.one_seat_riders:,.0f} ({r.direct_one_seat_pct:.1f}%)",
                f"{r.close_one_seat_riders:,.0f} ({r.close_one_seat_pct:.1f}%)",
                f"{r.effective_one_seat_riders:,.0f} ({r.effective_one_seat_pct:.1f}%)",
            )
        )
    lines.append("")
    return "\n".join(lines)


def render_notes(*, close_threshold_m: float) -> str:
    return "\n".join(
        [
            "## Notes on Reading These Tables",
            "",
            '- For `xfer` rows (riders without a direct one-seat ride), "Dist" '
            "is the distance from the destination to the nearest station on the "
            "origin's own effective corridor. The effective corridor uses the "
            "real routes in the baseline and the scenario's assigned routes "
            'otherwise. "Close?" says whether that distance is within '
            f"{close_threshold_m:.0f}m. A close `xfer` row is a *close one-seat "
            "ride*: no train change, only a short walk to the actual "
            "destination. `1-seat` rows are always `close` and `0m`. The source "
            "data records each destination as a station complex (a Complex ID), "
            "not a specific platform, so there's no way to tell which platform "
            "a rider used. The effective route already stops somewhere in that "
            "complex, which is where the rider really went.",
            '- In the per-pair table (and CSV), "1-Seat Destination" names '
            "the station that `dist_m` was measured to for an `xfer` row. "
            "This is the nearest station on the origin's own effective "
            "corridor, where the rider would have to be going for the trip to "
            "be a `1-seat` ride. It's empty for `1-seat` rows, since their "
            "actual destination already qualifies. The per-destination table "
            "leaves it out, because each of its rows averages many pairs.",
            '- In the per-destination table, "Close?" is the percentage of the '
            'destination\'s `xfer` riders who are close, and "Dist" is their '
            "average distance, weighted by ridership.",
            "",
        ]
    )


@app.command()
def one_seat_rides(
    ctx: Context,
    day_type: Annotated[DayType, Option()] = DayType.WEEKDAY,
    days: Annotated[
        str | None,
        Option(help="Comma-separated exact 'Day of Week' values; overrides --day-type"),
    ] = None,
    boundary_complex_id: Annotated[
        int, Option(help="Junction station (default: Atlantic Av-Barclays Ctr)")
    ] = 617,
    origin_side: Annotated[
        Literal["south", "north"],
        Option(help="Which side of the boundary's latitude origins are on"),
    ] = "south",
    dest_side: Annotated[
        Literal["south", "north", "either"],
        Option(
            help=(
                "Which side of the boundary's latitude destinations are on "
                "(limits the analysis to trips that cross the junction)"
            )
        ),
    ] = "north",
    exclude_boundary_dest: Annotated[
        bool,
        Option(
            help=(
                "Don't count the boundary complex itself as a destination "
                "(by default it counts, since a trip ending at the junction "
                "still crossed it)"
            )
        ),
    ] = False,
    routes: Annotated[
        str,
        Option(help="Routes analyzed: they select origins and can give one-seat rides"),
    ] = "B,D,N,Q",
    primary_routes: Annotated[
        str | None,
        Option(
            help=(
                "Routes that actually cross the boundary junction (default: same as "
                "--routes). A trip on a route that's in --routes but not here (e.g. "
                "R, which reaches Manhattan through the Montague St Tunnel and never "
                "passes DeKalb/Atlantic) counts as one-seat only if no primary route "
                "reachable from the origin without a transfer serves the "
                "destination. Otherwise the trip is treated as needing a transfer "
                "at the junction, which matches how riders behave, even though the "
                "OD data has no transfer field."
            ),
        ),
    ] = None,
    trunk_a: Annotated[str, Option(help="Routes on trunk A")] = "B,D",
    trunk_a_label: Annotated[str, Option()] = "6 Av express",
    trunk_b: Annotated[str, Option(help="Routes on trunk B")] = "N,Q",
    trunk_b_label: Annotated[str, Option()] = "Broadway express",
    origin_corridor_a_routes: Annotated[
        str,
        Option(
            help=(
                "Real-world routes that place an origin station on physical "
                "corridor A. These only sort origins into corridors, whatever "
                "--corridor-a-assigned says."
            )
        ),
    ] = "D,N",
    origin_corridor_a_label: Annotated[str, Option()] = "4 Av express",
    origin_corridor_b_routes: Annotated[
        str, Option(help="Real-world routes that place an origin station on corridor B")
    ] = "B,Q",
    origin_corridor_b_label: Annotated[str, Option()] = "Brighton",
    corridor_a_assigned: Annotated[
        str | None,
        Option(
            help=(
                "Deinterlining scenario: routes that would serve corridor A stations "
                "(e.g. N,Q). They replace each such origin's current primary routes "
                "when classifying one-seat rides. Give this together with "
                "--corridor-b-assigned. Omit both to use today's actual service "
                "(the default). Can't be combined with --all-corridor-scenarios."
            )
        ),
    ] = None,
    corridor_b_assigned: Annotated[
        str | None,
        Option(
            help=(
                "Deinterlining scenario routes for corridor B. See "
                "--corridor-a-assigned."
            )
        ),
    ] = None,
    all_corridor_scenarios: Annotated[
        bool,
        Option(
            help=(
                "Run today's actual routing and both full corridor-swap "
                "scenarios at once: --trunk-a assigned to corridor A "
                "and --trunk-b to corridor B, then vice versa. Can't be combined "
                "with --corridor-a-assigned/--corridor-b-assigned. With "
                "--markdown-out, all three reports are written to one file; "
                "with --csv-out, each scenario gets its own suffixed file."
            )
        ),
    ] = False,
    close_threshold_m: Annotated[float, Option()] = 300.0,
    csv_out: Annotated[
        Path | None,
        Option(help="Optional: write every classified OD pair to this CSV file"),
    ] = None,
    markdown_out: Annotated[
        Path | None,
        Option(help="Optional: write a markdown report here"),
    ] = None,
    top_n: Annotated[
        int, Option(help="Rows in the markdown top pairs and destinations tables")
    ] = 25,
) -> None:
    """Analyze how many trips across a subway junction are one-seat rides,
    today and under deinterlining scenarios.
    A one-seat ride is a trip without a transfer.

    Flags let the same command run for other day types,
    other station criteria, other data extracts,
    and other deinterlining scenarios
    (a different junction or pair of trunk lines).

    The default scenario, which this was built for, is
    weekday trips on B/D/N/Q
    originating south of Atlantic Av-Barclays Ctr in Brooklyn,
    heading toward Manhattan through the DeKalb Av interlining junction.

    \b
    Examples:
        # Default DeKalb scenario
        mta-od-data analyze one-seat-rides

    \b
        # Same scenario, Saturdays instead of weekdays
        mta-od-data analyze one-seat-rides --day-type saturday

    \b
        # Write the snapshot report (like RESULTS.md) instead of
        # copying the output by hand
        mta-od-data analyze one-seat-rides --routes B,D,N,Q,R \\
            --primary-routes B,D,N,Q --trunk-b N,Q,R \\
            --csv-out data/dekalb_weekday_pairs.csv \\
            --markdown-out src/mta_od_data/analyze/dekalb_one_seat_rides.md

    \b
        # A different junction/trunk pair: Nostrand/Rogers Jct, where MTA's
        # planned deinterlining reroutes 2,3 to the Nostrand Av Line and 4,5
        # to Eastern Pkwy/New Lots (today's actual routing is 2,5/3,4)
        mta-od-data analyze one-seat-rides --boundary-complex-id 626 \\
            --routes 2,3,4,5 --primary-routes 2,3,4,5 \\
            --trunk-a 2,3 --trunk-a-label "7 Av/West Side" \\
            --trunk-b 4,5 --trunk-b-label "Lexington Av/East Side" \\
            --origin-corridor-a-routes 2,5 \\
            --origin-corridor-a-label "Nostrand Av Line" \\
            --origin-corridor-b-routes 3,4 \\
            --origin-corridor-b-label "Eastern Pkwy/New Lots Line" \\
            --all-corridor-scenarios \\
            --csv-out data/nostrand_weekday_pairs.csv \\
            --markdown-out src/mta_od_data/analyze/nostrand_one_seat_rides.md

    \b
        # Full DeKalb deinterlining: N,Q serve the 4 Av express corridor
        # and B,D serve Brighton (one-seat rides are judged using these
        # assigned routes instead of each origin's current ones)
        mta-od-data analyze one-seat-rides \\
            --corridor-a-assigned N,Q --corridor-b-assigned B,D

    \b
        # Today's actual routing and both full B,D/N,Q corridor swaps, at once
        mta-od-data analyze one-seat-rides \\
            --all-corridor-scenarios \\
            --markdown-out src/mta_od_data/analyze/dekalb_one_seat_rides.md
    """
    days_list = (
        [d.strip() for d in days.split(",")] if days else DAY_TYPE_PRESETS[day_type]
    )
    day_type_label = (
        "/".join(d.strip() for d in days.split(",")) if days else str(day_type)
    )
    routes_set = parse_route_set(routes)
    primary_routes_set = (
        parse_route_set(primary_routes) if primary_routes else routes_set
    )
    trunk_a_set = parse_route_set(trunk_a)
    trunk_b_set = parse_route_set(trunk_b)
    origin_corridor_a_routes_set = parse_route_set(origin_corridor_a_routes)
    origin_corridor_b_routes_set = parse_route_set(origin_corridor_b_routes)
    if (corridor_a_assigned is None) != (corridor_b_assigned is None):
        print(
            "error: --corridor-a-assigned and --corridor-b-assigned must be given "
            "together (or both omitted)",
            file=sys.stderr,
        )
        raise SystemExit(1)
    if all_corridor_scenarios and (
        corridor_a_assigned is not None or corridor_b_assigned is not None
    ):
        print(
            "error: --all-corridor-scenarios can't be combined with "
            "--corridor-a-assigned/--corridor-b-assigned",
            file=sys.stderr,
        )
        raise SystemExit(1)
    corridor_scenario_active = corridor_a_assigned is not None
    corridor_a_assigned_set = (
        parse_route_set(corridor_a_assigned) if corridor_a_assigned else frozenset()
    )
    corridor_b_assigned_set = (
        parse_route_set(corridor_b_assigned) if corridor_b_assigned else frozenset()
    )

    # Today's routing can't be named by one corridor-to-trunk assignment,
    # because interlining lets each corridor reach *both* trunks
    # (4 Av express has the D to 6 Av and the N to Broadway),
    # which is why it beats either pure swap.
    # So label it by its real routes.
    actual_routing_label = corridor_swap_label(
        origin_corridor_a_routes_set,
        origin_corridor_b_routes_set,
        origin_corridor_a_label,
        origin_corridor_b_label,
    )
    if all_corridor_scenarios:
        # Only primary routes interline, so only they can be swapped.
        # A non-primary route never moves, so it isn't in the swap label.
        trunk_a_primary_set = trunk_a_set & primary_routes_set
        trunk_b_primary_set = trunk_b_set & primary_routes_set
        scenario_defs = [
            ScenarioDef(
                actual_routing_label, frozenset(), frozenset(), False, "actual"
            ),
            ScenarioDef(
                corridor_swap_label(
                    trunk_a_primary_set,
                    trunk_b_primary_set,
                    origin_corridor_a_label,
                    origin_corridor_b_label,
                ),
                trunk_a_primary_set,
                trunk_b_primary_set,
                True,
                "a",
            ),
            ScenarioDef(
                corridor_swap_label(
                    trunk_b_primary_set,
                    trunk_a_primary_set,
                    origin_corridor_a_label,
                    origin_corridor_b_label,
                ),
                trunk_b_primary_set,
                trunk_a_primary_set,
                True,
                "b",
            ),
        ]
    else:
        label = (
            corridor_swap_label(
                corridor_a_assigned_set,
                corridor_b_assigned_set,
                origin_corridor_a_label,
                origin_corridor_b_label,
            )
            if corridor_scenario_active
            else actual_routing_label
        )
        scenario_defs = [
            ScenarioDef(
                label,
                corridor_a_assigned_set,
                corridor_b_assigned_set,
                corridor_scenario_active,
                None,
            )
        ]
    show_label = len(scenario_defs) > 1

    # If a corridor is assigned no primary route among those analyzed,
    # an origin with only primary routes (such as a B/D/N/Q-only station)
    # has no station to measure a walk to.
    # Only bad command-line options can cause this,
    # so check it once here instead of deep inside the per-row loop.
    for sdef in scenario_defs:
        if not sdef.active:
            continue
        for corridor_letter, assigned_set in (
            ("A", sdef.corridor_a_assigned_set),
            ("B", sdef.corridor_b_assigned_set),
        ):
            if assigned_set & primary_routes_set & routes_set:
                continue
            print(
                f"error: scenario {sdef.label!r} assigns corridor "
                f"{corridor_letter} {sorted(assigned_set)}, none of which is "
                f"in both --routes {sorted(routes_set)} and --primary-routes "
                f"{sorted(primary_routes_set)}: an origin with only "
                "primary routes of its own would have no station on this "
                "corridor to measure a walk to",
                file=sys.stderr,
            )
            raise SystemExit(1)

    complexes_path = complexes_csv()
    complexes_by_id = Complex.load_all(complexes_path)
    complexes = complexes_of(complexes_by_id)
    boundary_lat = complexes_by_id[boundary_complex_id].loc.lat
    boundary_complex = complexes_by_id[boundary_complex_id]
    boundary_name = boundary_complex.display(boundary_complex.routes & routes_set)
    print(
        f"Boundary: {boundary_name} (id {boundary_complex_id}), lat {boundary_lat:.6f}"
    )
    print(f"Day filter: {days_list if days_list else 'all days'}")
    print(f"Route universe: {sorted(routes_set)}")

    def side_ok(lat: float, side: str) -> bool:
        if side == "either":
            return True
        return lat < boundary_lat if side == "south" else lat > boundary_lat

    origin_ids = [
        c.complex_id
        for c in complexes
        if (c.routes & routes_set) and side_ok(c.loc.lat, origin_side)
    ]
    origin_ids.sort()
    print(f"\nOrigin stations ({len(origin_ids)}):")
    for cid in origin_ids:
        s = complexes_by_id[cid]
        print(f"  {cid:>4}  {s.name}  routes={sorted(s.routes)}")

    day_params: list[str] = list(days_list) if days_list else []
    day_filter_sql = (
        "TRUE"
        if not days_list
        else '"Day of Week" IN (' + ", ".join("?" for _ in days_list) + ")"
    )
    origin_filter_sql = (
        '"Origin Station Complex ID" IN (' + ", ".join(str(i) for i in origin_ids) + ")"
    )

    parquet = od_parquet()
    try:
        coverage = DayCoverage.query(parquet, day_filter_sql, day_params)
    except DayFilterError as e:
        print(f"error: {e}", file=sys.stderr)
        raise SystemExit(1) from e
    n_distinct_days = coverage.n_days

    pairs_query = f"""
        SELECT "Origin Station Complex ID" AS origin_id,
               "Destination Station Complex ID" AS dest_id,
               SUM("Estimated Average Ridership") / {n_distinct_days} AS riders
        FROM read_parquet(?)
        WHERE {day_filter_sql} AND {origin_filter_sql}
        GROUP BY 1, 2
    """
    pairs: list[tuple[int, int, float]] = cached_rows(
        pairs_query, [str(parquet), *day_params], [parquet]
    )
    print(
        f"\n{len(pairs):,} distinct origin/destination pairs, averaged over "
        f"{n_distinct_days} distinct days matching the day filter "
        f"({coverage.first_month} to {coverage.last_month})"
    )

    # This depends only on geography, not on the scenario,
    # so it's computed once and reused.
    scoped = []
    for origin_id, dest_id, riders in pairs:
        dest = complexes_by_id[dest_id] if dest_id < len(complexes_by_id) else None
        if dest is None:
            # `data/stations.csv` is almost certainly older than the OD extract.
            # Dropping the trip would silently undercount.
            print(
                f"error: destination complex {dest_id} not found in "
                f"{complexes_path}; refetch station reference data with "
                "`mta-od-data fetch od --force-stations`",
                file=sys.stderr,
            )
            raise SystemExit(1)
        at_boundary = dest_id == boundary_complex_id and not exclude_boundary_dest
        if not at_boundary and not side_ok(dest.loc.lat, dest_side):
            continue
        scoped.append((origin_id, dest_id, riders))

    total_riders = sum(r for _, _, r in scoped)

    stations = Station.load_all(stations_csv(), complexes_by_id)
    stations_by_complex: dict[int, list[Station]] = {}
    for s in stations:
        stations_by_complex.setdefault(s.complex_id, []).append(s)
    # This numbers the stations, so distances can be cached by a
    # pair of IDs instead of a pair of `Coord`s.
    complex_stations = ComplexStations.build(stations, complexes)

    # The key includes the borough,
    # because one `line` label can cover physically separate segments.
    # "6th Av - Culver" covers both the Manhattan 6th Av trunk (B,D,F,M)
    # and the Brooklyn Culver local (F,G),
    # so keying by `line` alone would give a Culver station B,D
    # as express routes it can't reach.
    # This split is coarse, since one borough can still hold two branches
    # of a composite line, but it fixes the case that actually occurs.
    routes_by_line: dict[tuple[str, str], set[str]] = {}
    for s in stations:
        routes_by_line.setdefault((s.line, s.borough), set()).update(s.routes)

    # The primary routes on each origin's own physical line.
    # A rider on a slower route there
    # (such as R, on the 4th Av line that also carries D and N)
    # is assumed to have ridden one of these instead.
    # Used for close `xfer` rows below.
    origin_express_partners: dict[int, frozenset[str]] = {
        cid: frozenset(
            route
            for s in stations_by_complex.get(cid, [])
            for route in routes_by_line.get((s.line, s.borough), set())
            & primary_routes_set
        )
        for cid in origin_ids
    }

    # This is built separately for each scenario.
    # A scenario reassigns which routes serve an origin,
    # so the stations where a rider could board a corridor
    # depend on the scenario, not on today's route data.
    # Sharing one lookup across scenarios would silently measure every walk
    # against today's routing.
    # See `make_close_lookup` in `deinterlining.py` for the same fix,
    # and the commit that made it for how much the bug mattered there.
    #
    # Here the bug couldn't yet change any results:
    # this command reassigns origins only, all south of the boundary,
    # and only ever measures a walk to a *destination*, all north of it,
    # so the nearest corridor station is never a reassigned one.
    # It's fixed anyway, because nothing in the types or the call enforces that,
    # and `--origin-side north` alone would break it.
    #
    # These functions are local, not cached at module level.
    # They use `stations`, which each invocation loads again,
    # so a longer-lived cache could return another invocation's data.
    # (`ComplexStations` avoids this too, by holding its own cache.)
    def make_min_dist_to_corridor(
        effective_origin_routes: dict[int, frozenset[str]],
    ) -> Callable[[Complex, frozenset[str]], tuple[float, Station]]:
        # Cached by route set instead of by corridor,
        # since "close" means walking to whichever trunk a corridor
        # was assigned, and assignments repeat across scenarios.
        @cache
        def assigned_points(
            assigned_routes: frozenset[str],
        ) -> list[Station]:
            # Whether a station is included is decided by its complex,
            # because reassignments are made per complex.
            # The result is still individual stations,
            # since a complex can contain physically separate stations,
            # and distances are measured between stations.
            return [
                station
                for station in stations
                if effective_origin_routes.get(station.complex_id, station.routes)
                & assigned_routes
            ]

        # The same (dest, route set) repeats across many rows,
        # and caching it skips a whole search over the stations.
        # `ComplexStations.distance` also caches each pair of points,
        # which covers the overlap between different searches.
        # On the default DeKalb scenario, the two caches together
        # reduce 2.19M haversine calls to about 39K distinct point pairs.
        @cache
        def min_dist_to_corridor(
            dest: Complex, assigned_routes: frozenset[str]
        ) -> tuple[float, Station]:
            candidates = assigned_points(assigned_routes)
            # The checks above rule out an empty route set,
            # but `stations.csv` itself could be missing stations.
            assert candidates, "no individual station serves this route set"
            best: tuple[float, Station] | None = None
            for here in complex_stations.by_complex[dest]:
                for c in candidates:
                    dist_m = complex_stations.distance(here, c)
                    if best is None or dist_m < best[0]:
                        best = (dist_m, c)
            assert best is not None
            return best

        return min_dist_to_corridor

    results: list[ScenarioResult] = []
    for sdef in scenario_defs:
        result = run_scenario(
            label=sdef.label,
            scoped=scoped,
            total_riders=total_riders,
            complexes_by_id=complexes_by_id,
            origin_ids=origin_ids,
            routes_set=routes_set,
            primary_routes_set=primary_routes_set,
            make_min_dist_to_corridor=make_min_dist_to_corridor,
            origin_express_partners=origin_express_partners,
            close_threshold_m=close_threshold_m,
            origin_corridor_a_routes_set=origin_corridor_a_routes_set,
            origin_corridor_b_routes_set=origin_corridor_b_routes_set,
            origin_corridor_a_label=origin_corridor_a_label,
            origin_corridor_b_label=origin_corridor_b_label,
            corridor_a_assigned_set=sdef.corridor_a_assigned_set,
            corridor_b_assigned_set=sdef.corridor_b_assigned_set,
            corridor_scenario_active=sdef.active,
            verbose=not show_label,
        )
        result.print_headline(
            show_label=show_label,
            day_type_label=day_type_label,
            origin_side=origin_side,
            dest_side=dest_side,
            close_threshold_m=close_threshold_m,
        )
        if not show_label:
            result.print_details(complexes_by_id, origin_ids)
        results.append(result)

    if show_label:
        print_scenario_comparison(results, day_type_label)

    csv_paths: list[Path | None] = [
        None
        if csv_out is None
        else (csv_out if sdef.suffix is None else suffixed_path(csv_out, sdef.suffix))
        for sdef in scenario_defs
    ]

    if csv_out:
        for path, result in zip(csv_paths, results, strict=True):
            assert path is not None
            write_csv(path, result.rows)

    if markdown_out:
        # `argv[0]` is an absolute path into the venv,
        # which differs between checkouts.
        invocation = produced_by(ctx)
        preamble_lines = [
            "# One-Seat Ride Analysis for Deinterlining "
            f"{title_case(f'{trunk_a_label}/{trunk_b_label}')} at {boundary_name}",
            "",
            f"Scenario: average {day_type_label} ridership ({n_distinct_days} "
            f"distinct days in the data, {coverage.first_month} to "
            f"{coverage.last_month}) on trains "
            f"originating at stations served by {','.join(sorted(routes_set))}, "
            f"{origin_side} of {boundary_name}, with destinations {dest_side} "
            f"of it (that is, trips that cross the junction). A one-seat ride "
            f"is a trip without a transfer.",
            "",
            f"Produced by `{invocation}`.",
            "",
        ]
        sections = [
            "\n".join(preamble_lines),
            *(
                [render_scenario_comparison(results, day_type_label)]
                if show_label
                else []
            ),
            *(
                result.render_markdown(
                    show_label=show_label,
                    day_type_label=day_type_label,
                    close_threshold_m=close_threshold_m,
                    top_n=top_n,
                    csv_out=path,
                )
                for result, path in zip(results, csv_paths, strict=True)
            ),
            render_notes(close_threshold_m=close_threshold_m),
        ]
        report = "\n---\n\n".join(sections)
        markdown_out.write_text(published(report, opened=True))
        print(f"\nWrote markdown report to {markdown_out}")
