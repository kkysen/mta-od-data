"""Average weekday ridership by station complex, station, station direction, route,
or line,
from `mta-od-data raptor assign-range`'s paths.

Each measure is a sum of paths' riders, so it's taken over
each path's average over the manifest's dates (`load_path_riders`),
once per way of counting riders (a column each):
as in the OD data, and scaled to 2019's counted entries (`scale-od`'s factors),
all with fare evaders unless `--no-fare-evasion`.

- A place (complex, station, station direction)
  counts each ride's boarding and alighting there,
  which of those are transfers (not the journey's first boarding or last alighting),
  riders transferring there, each change from one ride to the next once
  at each place it gets off or on at (once if both),
  and riders staying on a train stopping there.
  With `--route` but not `--by route`, consecutive rides on `--route`'s routes
  changing at the same stop are one ride: an N to R change at 59 St is neither.
- A route counts each journey riding it once, however many of its rides are on it.
  Routes with express variants (5X 6X 7X FX) count as the route, `5`,
  and again as their local, `5L`, or express, `5X`, alone.
- A line counts each journey with a ride on its track once:
  between two stops one after the other on it (`lines.json5`),
  as `raptor` paths list every stop a ride stops at.
"""

from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Mapping, Sequence
from csv import DictReader
from pathlib import Path
from typing import Annotated, Any

import json5
from typer import BadParameter, Context, Option, Typer

from mta_od_data import DATA
from mta_od_data.analyze.common import COMBINED_COMPLEXES, Names, load_names
from mta_od_data.analyze.markdown import (
    collapsible_chart,
    details,
    table_row,
    table_rule,
    title_case,
)
from mta_od_data.analyze.path_riders import read_manifest
from mta_od_data.bullets import with_bullets
from mta_od_data.invocation import produced_by
from mta_od_data.ridership.cache import cached_compute
from mta_od_data.ridership.charts import Chart, table_charts
from mta_od_data.ridership.compute import (
    CAR_FT,
    PLACES,
    By,
    Column,
    RouteService,
    base_route,
    load_train_lengths,
    period,
)
from mta_od_data.ridership.day_types import (
    DAY_TYPES,
    HIGHEST_OF,
    DayType,
    day_links,
    day_out,
    day_under,
    described,
)
from mta_od_data.ridership.trips import Train, highest_trains

app = Typer()

HERE = Path(__file__).parent
# By default, scaled to 2019's counted entries (`scale-od --to-counts`),
# before the pandemic.
# Not also to the OD data's own year's: its trips are within ~1% of 2025's counts
# systemwide, and 2% at 80% of stations, so that column barely differed.
DEFAULT_SCALED_TO = 2019
DEFAULT_LINES = HERE / "lines.json5"
DIRECTION_LABELS = HERE / "direction_labels.json5"
# Each platform's area, from OpenStreetMap (`mta-od-data build platforms`).
PLATFORM_AREAS = HERE / "platform_areas.csv"
DEFAULT_STATIONS = DATA / "stations.csv"
DEFAULT_COMPLEXES = DATA / "complexes.csv"
# A car is a length of train, so routes with different train lengths compare.
CAR_CHART_NOTE = f"*a car is {CAR_FT} ft of train"
CAR_NOTE = (
    f"\\* A car is {CAR_FT} ft of train, about one B Division car's length, "
    "so routes with different train lengths compare (`train_lengths.json5`)."
)


def busiest(
    rows: Iterable[tuple[Any, ...]],
) -> dict[tuple[Any, ...], tuple[int, float]]:
    """Each key's busiest hour and its riders, from `(*key, hour, riders)` rows:
    the earliest of any tied."""
    by_key: defaultdict[tuple[Any, ...], dict[int, float]] = defaultdict(dict)
    for *key, hour, riders in sorted(rows, key=as_text):
        hours = by_key[tuple(key)]
        hours[hour] = hours.get(hour, 0.0) + riders

    def most(hour_riders: tuple[int, float]) -> tuple[int, int]:
        hour, riders = hour_riders
        return (round(riders), -hour)

    return {k: max(hours.items(), key=most) for k, hours in by_key.items()}


def peak_heads(cols: Sequence[Column]) -> list[str]:
    return ["Peak Hour", f"Riders in Peak Hour, {cols[0].label}"]


def peak_cells(
    peaks: dict[tuple[Any, ...], tuple[int, float]], key: tuple[Any, ...]
) -> list[str]:
    if key not in peaks:
        return ["", ""]
    hour, riders = peaks[key]
    return [clock(hour), fmt(riders)]


def clock(hour: int) -> str:
    """A service day's hour, from 4 to 27, as the hour of the day it starts."""
    return clock_time(hour * 3600)


def as_text(row: tuple[Any, ...]) -> tuple[str, ...]:
    return tuple(map(str, row))


def by_riders(row: tuple[Any, ...]) -> tuple[int, str]:
    """A `(name, riders, ...)` row's order: busiest first, as shown."""
    return (-round(row[1]), row[0])


def by_line_then_riders(row: tuple[Any, ...]) -> tuple[str, int, str]:
    """A `(route, line, riders, ...)` row's order."""
    return (row[1], -round(row[2]), row[0])


def fmt(x: float | None, digits: int = 0) -> str:
    return f"{x or 0:,.{digits}f}"


# Station directions' labels, as short as `Uptown` or `Manhattan`.
COMPASS = {
    "Northbound": "NB",
    "Southbound": "SB",
    "Eastbound": "EB",
    "Westbound": "WB",
}


# A route the MTA doesn't list at a station by day, but with this share
# of a platform's trains, is still one of the platform's:
# like the M at 53 St, listed there only until December 2025.
# Strays, and trains local only early and late, are at most 10%,
# and real service is at least 21%.
UNLISTED = 0.15
SHUTTLES = frozenset({"GS", "FS", "H"})


def platform_labels(names: Names, rows: list[tuple[Any, ...]]) -> dict[str, str]:
    """Each platform's station, from `platform_routes`' `rows`,
    then the platform's own routes, not the station's:
    `1 Av (L)` if it's the station's only one,
    or else with the directions they go,
    e.g. `34 St-Penn Station, Uptown & Downtown [A]`,
    or `Queensboro Plaza, Outbound [7] & Astoria N,W`.
    Only a route's own bracketed, for it to be a bullet,
    and with its express variant, e.g. `7X`, if that's what tells platforms apart."""
    overrides = json5.loads(DIRECTION_LABELS.read_text(), allow_duplicate_keys=False)

    station: dict[str, str] = {}
    # Each way a platform serves, by its label: its routes that way.
    ways: defaultdict[str, defaultdict[str, set[str]]] = defaultdict(
        lambda: defaultdict(set)
    )
    for platform, stop, d, routes, shares in rows:
        station.setdefault(platform, stop)
        override = overrides.get(stop, {})
        where = override.get(d, names.direction.get((stop, d), d))
        listed = names.routes.get(stop, frozenset())
        # A few rerouted trains' aren't what a platform is for.
        usual = [
            r
            for r, share in zip(routes, shares, strict=True)
            if share >= UNLISTED
            or base_route(r) in listed
            or (r in SHUTTLES and "S" in listed)
        ]
        for r in usual or routes:
            ways[platform][override[r][d] if r in override else where].add(r)

    def listing(routes: Iterable[str]) -> str:
        found = sorted(set(routes))
        return f"[{found[0]}]" if len(found) == 1 else ",".join(found)

    def alone(p: str, of: Callable[[str], str]) -> str:
        routes = sorted({of(r) for rs in ways[p].values() for r in rs})
        return f"{names.stop.get(station[p], station[p])} ({','.join(routes)})"

    def with_ways(p: str, of: Callable[[str], str]) -> str:
        # The directions of the same routes together.
        wheres: defaultdict[str, list[str]] = defaultdict(list)
        # A train's last stop doesn't tell its platform: it's where it's going.
        going = {w: rs for w, rs in ways[p].items() if w != "Last Stop"}
        if not going:
            return alone(p, of)
        for where, rs in going.items():
            wheres[listing(map(of, rs))].append(COMPASS.get(where, where))
        each = (f"{' & '.join(ws)} {rs}" for rs, ws in wheres.items())
        return f"{names.stop.get(station[p], station[p])}, {' & '.join(each)}"

    platforms: defaultdict[str, list[str]] = defaultdict(list)
    for p, stop in station.items():
        platforms[names.station.get(stop, stop)].append(p)
    labels: dict[str, str] = {}
    for ps in platforms.values():
        label = alone if len(ps) == 1 else with_ways
        tried = {p: label(p, base_route) for p in ps}
        if len(set(tried.values())) < len(ps):
            tried = {p: label(p, str) for p in ps}
        labels |= tried
    # Still the same as another's, so with its station's routes too.
    count = Counter(labels.values())
    return {
        p: f"{label}, of {names.station.get(station[p], station[p])}"
        if count[label] > 1
        else label
        for p, label in labels.items()
    }


def place_table(
    by: By,
    with_route: bool,
    rows: list[tuple[Any, ...]],
    hours: list[tuple[Any, ...]],
    platforms: list[tuple[Any, ...]],
    loads: list[tuple[Any, ...]],
    changes: list[tuple[Any, ...]],
    cols: list[Column],
    names_: Names,
) -> list[str]:
    """`place_rows`' rows as a table, with each place's busiest hour
    from `hours`, `(stop, dir, platform, [route,] hour, riders on + off)` rows,
    its riders changing trains there from `change_rows`' `changes`,
    and for a platform, its area and its riders on and off per m² of it,
    and its most riders on it at once,
    from `loads`, `(stop, dir, platform, minute, riders)` rows."""
    platform_names = platform_labels(names_, platforms) if by is By.PLATFORM else {}
    areas: dict[str, float] = load_platform_areas() if by is By.PLATFORM else {}
    fixed = fix_platform_areas(areas, platforms)

    def label(stop: str, d: str, platform: str) -> tuple[str, ...]:
        match by:
            case By.COMPLEX:
                c = names_.complex_of.get(stop, "")
                return (names_.complex.get(c, c),)
            case By.STATION:
                return (names_.station.get(stop, stop),)
            case By.STATION_DIRECTION:
                where = names_.direction.get((stop, d), d)
                return names_.station.get(stop, stop), where
            case By.PLATFORM:
                if platform:
                    return (platform_names.get(platform, platform),)
                # A stop OSM's routes don't say the platform of: its direction.
                where = names_.direction.get((stop, d), d)
                name = names_.station.get(stop, stop)
                return (f"{name}, {where}, platform unknown",)
        raise AssertionError(by)

    # Complexes sum their stations' rows.
    k = len(cols)
    merged: defaultdict[tuple[str, ...], list[float]] = defaultdict(
        lambda: [0.0] * (k + 5)
    )
    # Where in `merged` riders changing trains go: after transfers on and off.
    changing = k + 3

    def identity(stop: str, d: str, platform: str) -> tuple[str, ...]:
        """The place a row is at, which its name must be unique to."""
        match by:
            case By.COMPLEX:
                return (names_.complex_of.get(stop, ""),)
            case By.STATION:
                return (stop,)
            case By.STATION_DIRECTION:
                return (stop, d)
            case By.PLATFORM:
                return (platform,) if platform else (stop, d)
        raise AssertionError(by)

    def places(stop: str, d: str, platform: str) -> list[tuple[tuple[str, ...], ...]]:
        """Each `(label, identity)` a row counts toward:
        its own place, and for a complex, any virtual complex it's part of."""
        own = (label(stop, d, platform), identity(stop, d, platform))
        if by is not By.COMPLEX:
            return [own]
        also = names_.combined_of.get(names_.complex_of.get(stop, ""), [])
        return [own, *(((names_.complex[c],), (c,)) for c in also)]

    named: dict[tuple[str, ...], tuple[str, ...]] = {}
    # In a set order, so a complex's floating-point sum of its stations is too.
    for row in sorted(rows, key=as_text):
        stop, d, platform, *rest = row
        grp = (rest.pop(0),) if with_route else ()
        for name, place in places(stop, d, platform):
            key = (*name, *grp)
            if named.setdefault(key, place) != place:
                raise ValueError(f"{named[key]} and {place} are both named {key}")
            for j, v in enumerate(rest):
                merged[key][j + (j >= changing)] += v or 0.0
    # Each change once at each place it gets off or on at, by the place's identity:
    # once where it's off and on at the same place, or at a virtual complex
    # that both its places are part of.
    for *ends, riders in sorted(changes, key=as_text):
        touched: dict[tuple[str, ...], tuple[str, ...]] = {}
        for stop, d, platform, groups in (ends[:4], ends[4:]):
            if stop is None:
                continue
            for grp in [(g,) for g in groups] if with_route else [()]:
                for name, place in places(stop, d, platform):
                    touched[(*place, *grp)] = (*name, *grp)
        for key in touched.values():
            merged[key][changing] += riders
    peaks = busiest(
        (*name, *rest) for stop, d, p, *rest in hours for name, _ in places(stop, d, p)
    )
    most = {label(stop, d, p): (m, r) for stop, d, p, m, r in loads}
    head = [
        *(
            ["Station", "Direction"]
            if by is By.STATION_DIRECTION
            else [by.value.title()]
        ),
        *(["Route"] if with_route else []),
    ]
    lines = [
        table_row(
            *head,
            *(f"On + Off, {c.label}" for c in cols),
            f"On, {cols[0].label}",
            f"Off, {cols[0].label}",
            f"Transfers On + Off, {cols[0].label}",
            f"Riders Transferring, {cols[0].label}",
            f"Staying On, {cols[0].label}",
            "Peak Hour",
            f"On + Off in Peak Hour, {cols[0].label}",
            *(
                [
                    "Area (m²)",
                    f"On + Off per m², {cols[0].label}",
                    f"On + Off in Peak Hour per m², {cols[0].label}",
                ]
                if areas
                else []
            ),
            *(
                [
                    "Most On Platform At",
                    f"Most On Platform, {cols[0].label}",
                    f"Most On Platform per m², {cols[0].label}",
                ]
                if most
                else []
            ),
        ),
        table_rule(
            "l" * len(head)
            + "r" * (k + 5)
            + "lr"
            + "rrr" * bool(areas)
            + "lrr" * bool(most)
        ),
    ]

    # By the riders as shown, so rows that show the same come out in a set order.
    def by_riders_shown(
        item: tuple[tuple[str, ...], list[float]],
    ) -> tuple[int, tuple[str, ...]]:
        key, vs = item
        return (-round(vs[0]), key)

    for key, vs in sorted(merged.items(), key=by_riders_shown):
        hour, riders = peaks.get(key, (None, 0.0))
        peak = (clock(hour), fmt(riders)) if hour is not None else ("", "")
        crowding: list[str] = []
        if areas:
            area = areas.get(named[key][0])
            mark = "†" if named[key][0] in fixed else ""
            crowding = (
                [fmt(area) + mark, fmt(vs[0] / area, 1), fmt(riders / area, 2)]
                if area
                else ["", "", ""]
            )
        on_platform: list[str] = []
        if most:
            at, n = most.get(key, (None, 0.0))
            area = areas.get(named[key][0])
            on_platform = (
                [clock_time(at * 60), fmt(n), fmt(n / area, 2) if area else ""]
                if at is not None
                else ["", "", ""]
            )
        lines.append(
            table_row(*key, *(fmt(v) for v in vs), *peak, *crowding, *on_platform)
        )
    if fixed:
        outlines = ", ".join(
            f"`{p}`, {fmt(own)} m², has `{big}`'s"
            for p, (own, big) in sorted(fixed.items())
        )
        lines += [
            "",
            f"† Its OpenStreetMap outline is under {PART_MAPPED:.0%} "
            "of another platform's at its station, so likely mapped only in part, "
            f"and it has that platform's area instead: {outlines}.",
        ]
    if by is By.COMPLEX:
        combined = "; ".join(
            f"{names_.complex['+'.join(ids)]}, of "
            + " and ".join(names_.complex[i] for i in ids)
            for ids in COMBINED_COMPLEXES
        )
        lines += [
            "",
            "Also as one complex, as riders walk between them without a fare: "
            f"{combined}. "
            "Riders staying on a train stopping at more than one of them "
            "count at each.",
        ]
    return lines


# A platform under this share of its station's biggest is taken to be mapped in part.
PART_MAPPED = 0.25


def fix_platform_areas(
    areas: dict[str, float], platforms: list[tuple[Any, ...]]
) -> dict[str, tuple[float, str]]:
    """Gives each platform of `areas` under `PART_MAPPED` of its stop's biggest
    the biggest's area, as its OpenStreetMap outline is likely only part of it,
    like Newkirk Plaza's southbound, 20 m of a 150 m platform.
    `platforms` are `platform_routes`' `(platform, stop, dir, routes, shares)` rows.
    Each fixed platform's own area and the platform it now has the area of."""
    at: defaultdict[str, set[str]] = defaultdict(set)
    for platform, stop, *_ in platforms:
        if platform in areas:
            at[stop].add(platform)
    fixed: dict[str, tuple[float, str]] = {}
    for ps in at.values():
        big = max(sorted(ps), key=areas.__getitem__)
        for p in sorted(ps):
            if areas[p] < PART_MAPPED * areas[big] and p not in fixed:
                fixed[p] = (areas[p], big)
    for p, (_, big) in fixed.items():
        areas[p] = areas[big]
    return fixed


def load_platform_areas() -> dict[str, float]:
    """Each platform's area in m², by its OSM element, e.g. `w426103243`."""
    with PLATFORM_AREAS.open() as f:
        return {r["platform"]: float(r["area_m2"]) for r in DictReader(f)}


def route_order(riders: dict[str, float]) -> list[str]:
    """Busiest first, each route's variants right after it."""

    def order(g: str) -> tuple[int, str, bool, str]:
        base = base_route(g)
        return (-round(riders.get(base, 0.0)), base, g != base, g)

    return sorted(riders, key=order)


@app.command()
def ridership(
    ctx: Context,
    by: Annotated[
        list[By],
        Option(
            help=(
                "What to total riders by; repeat to cross one of "
                "complex, station, station-direction, or line with route"
            )
        ),
    ],
    route: Annotated[
        list[str] | None,
        Option(
            help=(
                "Only rides on these `--by route` rows (repeatable), "
                "e.g. --route 1, or --route N --route R --route W as one group"
            )
        ),
    ] = None,
    unscaled: Annotated[
        bool, Option(help="Count riders as in the OD data, unscaled, first")
    ] = True,
    fare_evasion: Annotated[
        bool,
        Option(
            help=(
                "Count fare evaders too: riders over 1 less the evasion rate "
                "in each date's quarter, or in the year scaled to"
            )
        ),
    ] = True,
    lines: Annotated[Path, Option(help="Named lines for --by line")] = DEFAULT_LINES,
    top: Annotated[
        int, Option(help="--by trip: each route's this many most crowded trains")
    ] = 1,
    month: Annotated[
        str | None,
        Option(help="Route only this month's dates, YYYY-MM, not all the reports'"),
    ] = None,
    each_day: Annotated[
        bool,
        Option(
            help="--by trip: write each kind of day's too, weekdays', weekends', "
            "and each day of the week's, in folders beside --markdown-out"
        ),
    ] = False,
    markdown_out: Annotated[
        Path | None, Option(help="Write the report here, not to stdout")
    ] = None,
) -> None:
    """Average weekday ridership by station complex, station, station direction,
    route, or line,
    over `mta-od-data raptor assign-range`'s dates.
    """
    # Here, not at the top: `builds` imports `platforms`, which imports this package.
    from mta_od_data.builds import od_factors as fit_od_factors
    from mta_od_data.builds import report_dates, routed

    start, end = report_dates(month)
    route = route or []
    dims = set(by)
    if By.TRIP in dims and len(dims) > 1:
        raise BadParameter("trip goes alone", param_hint="--by")
    places = dims & PLACES
    if By.TRIP not in dims and (
        len(dims) != len(by)
        or len(places) > 1
        or (places and By.LINE in dims)
        or (len(dims) > 1 and By.ROUTE not in dims)
    ):
        raise BadParameter(
            "one of complex, station, station-direction, route, or line, "
            "optionally crossed with route",
            param_hint="--by",
        )
    if each_day and (By.TRIP not in dims or markdown_out is None):
        raise BadParameter(
            "needs --by trip and --markdown-out", param_hint="--each-day"
        )
    # Only once the arguments are good, as these can route for minutes.
    od_factors = [fit_od_factors(DEFAULT_SCALED_TO, to_counts=True)]
    routing = "as `raptor assign-range` routes them"
    manifest = routed(start=start, end=end, weekends=By.TRIP in dims)
    got = cached_compute(
        by,
        route,
        manifest,
        od_factors,
        unscaled,
        fare_evasion,
        lines,
        top,
        (DAY_TYPES if each_day else HIGHEST_OF) if By.TRIP in dims else (),
    )
    days, cols = got.days, got.cols
    if By.TRIP in dims:
        compared = {day: got.trains[day] for day in HIGHEST_OF}
        pages: dict[DayType | None, list[Train]] = {None: highest_trains(compared, top)}
        if each_day:
            pages = {**pages, **got.trains}
        for day, trains in pages.items():
            trip_page(
                ctx, route, manifest, fare_evasion, trains, day, each_day, markdown_out
            )
        return
    with_route = By.ROUTE in dims and len(dims) > 1

    if places:
        (place,) = places
        table = place_table(
            place,
            with_route,
            got.rows,
            got.hours,
            got.platforms,
            got.loads,
            got.changes,
            cols,
            load_names(DEFAULT_STATIONS, DEFAULT_COMPLEXES),
        )
        keys = (2 if place is By.STATION_DIRECTION else 1) + with_route
        what = place.value.replace("-", " ")
        first = cols[0].label
        specs = [
            Chart(
                "riders",
                f"Riders On and Off by {title_case(what)}",
                [f"On + Off, {c.label}" for c in cols],
                [c.label for c in cols],
                "Riders On and Off per Weekday",
            )
        ]
        if place is By.PLATFORM and not with_route:
            specs += [
                Chart(
                    "per-m2",
                    "Riders On and Off per m² of Platform",
                    [f"On + Off per m², {first}"],
                    [first],
                    "Riders On and Off per m² per Weekday",
                ),
                Chart(
                    "peak-per-m2",
                    "Riders On and Off in the Peak Hour per m² of Platform",
                    [f"On + Off in Peak Hour per m², {first}"],
                    [first],
                    "Riders On and Off per m² in the Peak Hour",
                    label=peak_hour_label,
                    align="rr",
                ),
                Chart(
                    "most-on-platform",
                    "Most Riders on the Platform at Once",
                    [f"Most On Platform, {first}"],
                    [first],
                    "Riders on the Platform",
                    label=most_on_label,
                    align="rr",
                ),
                Chart(
                    "most-on-platform-per-m2",
                    "Most Riders on the Platform at Once per m²",
                    [f"Most On Platform per m², {first}"],
                    [first],
                    "Riders on the Platform per m²",
                    label=most_on_label,
                    align="rr",
                ),
            ]
    elif By.LINE in dims:
        if with_route:
            peaks = busiest(got.hours)
            table = [
                table_row("Line", "Route", *(c.label for c in cols), *peak_heads(cols)),
                table_rule("ll" + "r" * len(cols) + "lr"),
            ]
            for g, name, *vs in sorted(got.rows, key=by_line_then_riders):
                if not route or g in route:
                    table.append(
                        table_row(
                            name,
                            g,
                            *(fmt(v) for v in vs),
                            *peak_cells(peaks, (name, g)),
                        )
                    )
            keys = 2
            specs = [riders_chart("Riders by Line and Route", cols)]
        else:
            peaks = busiest(got.hours)
            table = [
                table_row("Line", *(c.label for c in cols), *peak_heads(cols)),
                table_rule("l" + "r" * len(cols) + "lr"),
            ]
            for name, *vs in sorted(got.rows, key=by_riders):
                table.append(
                    table_row(name, *(fmt(v) for v in vs), *peak_cells(peaks, (name,)))
                )
            keys = 1
            specs = [riders_chart("Riders by Line", cols)]
    else:
        riders = {grp: vs for grp, *vs in got.rows}
        if route:
            riders = {g: vs for g, vs in riders.items() if g in route}
        peaks = busiest(got.hours)
        first = cols[0].label
        table = [
            table_row(
                "Route",
                *(c.label for c in cols),
                "Route-km",
                f"Per Route-km, {first}",
                "Trips",
                "Train-km",
                f"Per Train-km, {first}",
                f"Per Car\\*-km, {first}",
                *peak_heads(cols),
            ),
            table_rule("l" + "r" * (len(cols) + 6) + "lr"),
        ]
        for grp in route_order({g: vs[0] for g, vs in riders.items()}):
            s = got.service.get(grp, RouteService())
            vs = riders[grp]
            table.append(
                table_row(
                    grp,
                    *(fmt(v) for v in vs),
                    fmt(s.route_km, 1),
                    fmt(vs[0] / s.route_km if s.route_km else None),
                    fmt(s.trips),
                    fmt(s.train_km),
                    fmt(vs[0] / s.train_km if s.train_km else None, 1),
                    fmt(vs[0] / s.car_km if s.car_km else None, 2),
                    *peak_cells(peaks, (grp,)),
                )
            )

        table += ["", CAR_NOTE]
        keys = 1
        specs = [
            riders_chart("Riders by Route", cols),
            Chart(
                "per-route-km",
                "Riders per Route-km",
                [f"Per Route-km, {first}"],
                [first],
                "Riders per Route-km",
            ),
            Chart(
                "per-train-km",
                "Riders per Train-km",
                [f"Per Train-km, {first}"],
                [first],
                "Riders per Train-km",
            ),
            Chart(
                "per-car-km",
                "Riders per Car*-km",
                [f"Per Car\\*-km, {first}"],
                [first],
                "Riders per Car*-km",
                CAR_CHART_NOTE,
            ),
        ]

    charts = save_charts(
        markdown_out, table, keys, chart_subtitle(manifest, fare_evasion), specs
    )
    report = render(
        ctx, by, route, manifest, routing, days, cols, fare_evasion, table, charts
    )
    write(report, markdown_out)


def trip_page(
    ctx: Context,
    route: Sequence[str],
    manifest: Path,
    fare_evasion: bool,
    trains: Sequence[Train],
    day: DayType | None,
    each_day: bool,
    markdown_out: Path | None,
) -> None:
    """The `--by trip` report of a kind of day, or without one,
    that of the highest of `HIGHEST_OF`'s."""
    out = markdown_out and day_out(markdown_out, day)
    if out:
        out.parent.mkdir(exist_ok=True)
    label = period(manifest)
    table = trip_table(trains, load_names(DEFAULT_STATIONS, DEFAULT_COMPLEXES), label)
    table += ["", CAR_NOTE]
    evaders = " with fare evaders" if fare_evasion else ""
    subtitle, riders = described(
        [day] if day else HIGHEST_OF,
        read_manifest(manifest),
        evaders,
        "each route's most crowded train",
    )
    charts = save_charts(
        out,
        table,
        2,
        subtitle,
        [
            Chart(
                "peak-load",
                "Each Route's Most Crowded Train",
                [f"Peak Load, {label}"],
                ["Peak load"],
                "Riders on the Train",
                label=peak_label,
                align="rmlr",
            ),
            Chart(
                "peak-per-car",
                "Each Route's Most Crowded Train, per Car*",
                ["Peak per Car\\*"],
                ["Peak per car"],
                "Riders per Car*",
                CAR_CHART_NOTE,
                peak_label,
                "rmlr",
            ),
        ],
    )
    scope = f" on {', '.join(route)}" if route else ""
    on = f" on {title_case(day.several)}" if day else ""
    lines = [
        f"# Ridership by Trip{scope}{on}",
        "",
        *([day_links(day, out.name), ""] if each_day and out else []),
        riders,
        "A train's load is its riders on board between two stops, "
        "averaged over the days it runs: "
        "a train is the same on any date with the same route, direction, "
        "first stop, and departure from it.",
        "",
        f"Produced by `{produced_by(ctx)}`.",
        "",
        *table_and_charts(table, charts),
    ]
    write("\n".join(lines) + "\n", out)


def peak_label(row: Mapping[str, str]) -> dict[str, str]:
    """Where and when a `trip_table` row's train is fullest,
    its route between the two stations: `Court Sq-23 St`, `F`, ...."""
    a, b = row["Peak Between"].split(" to ")
    return {
        "From": a,
        "Route": row["Route"],
        "To": b,
        "Leaving At": day_under(row["Leaving At"], row),
    }


def peak_hour_label(row: Mapping[str, str]) -> dict[str, str]:
    """A `place_table` row's place, and its peak hour."""
    return {h: row[h] for h in ("Platform", "Peak Hour")}


def most_on_label(row: Mapping[str, str]) -> dict[str, str]:
    """A `place_table` row's platform, and when it's fullest."""
    return {"Platform": row["Platform"], "Most At": row["Most On Platform At"]}


def riders_chart(title: str, cols: Sequence[Column]) -> Chart:
    names = [c.label for c in cols]
    return Chart("riders", title, names, names, "Riders per Weekday")


def chart_subtitle(manifest: Path, fare_evasion: bool) -> str:
    dates = sorted(row["date"] for row in read_manifest(manifest))
    evaders = " with fare evaders" if fare_evasion else ""
    return f"Average weekday{evaders}, {dates[0]} to {dates[-1]}"


def save_charts(
    markdown_out: Path | None,
    table: list[str],
    keys: int,
    subtitle: str,
    specs: Sequence[Chart],
) -> list[tuple[str, str]]:
    """`specs`' charts of `table`, beside `markdown_out` as `<its name>-<slug>.svg`:
    each one's title and file name, for the report to show them."""
    if markdown_out is None:
        return []
    shown = []
    for spec, svg in zip(
        specs, table_charts(table, keys, subtitle, specs).values(), strict=True
    ):
        file = markdown_out.with_name(f"{markdown_out.stem}-{spec.slug}.svg")
        file.write_text(svg)
        shown.append((spec.title, file.name))
    return shown


def write(report: str, markdown_out: Path | None) -> None:
    if markdown_out is None:
        print(report, end="")
    else:
        markdown_out.write_text(with_bullets(report))
        print(f"Wrote {markdown_out}")


def clock_time(secs: int) -> str:
    """Seconds on the service day's clock as a time of day, `H:MM AM`."""
    hour = secs // 3600 % 24
    return f"{(hour - 1) % 12 + 1}:{secs % 3600 // 60:02} {'AM' if hour < 12 else 'PM'}"


def trip_table(trains: Sequence[Train], names: Names, label: str) -> list[str]:
    def stop(s: str) -> str:
        return names.stop.get(s, s)

    lengths = load_train_lengths()
    day_column = any(t.day for t in trains)

    lines = [
        table_row(
            "Route",
            "Train",
            f"Peak Load, {label}",
            "Train Length (ft)",
            "Peak per Car\\*",
            "Peak Between",
            *(["Day"] if day_column else []),
            "Leaving At",
            "Days Run",
        ),
        table_rule("llrrrl" + "l" * day_column + "lr"),
    ]
    for t in trains:
        lines.append(
            table_row(
                t.route,
                f"{clock_time(t.first_departure)} {stop(t.first_stop)}"
                f" to {stop(t.last_stop)}",
                fmt(t.peak),
                fmt(lengths.get(t.route)),
                fmt(t.peak / lengths[t.route] * CAR_FT if t.route in lengths else None),
                f"{stop(t.peak_stop)} to {stop(t.peak_next)}",
                *([t.day.title] if t.day else []),
                clock_time(t.peak_departure),
                str(t.days),
            )
        )
    return lines


def render(
    ctx: Context,
    by: Iterable[By],
    route: Sequence[str],
    manifest: Path,
    routing: str,
    days: int,
    cols: Sequence[Column],
    fare_evasion: bool,
    table: list[str],
    charts: Sequence[tuple[str, str]] = (),
) -> str:
    dates = sorted(row["date"] for row in read_manifest(manifest))
    bys = " and ".join(b.value.replace("-", " ") for b in by)
    scope = f" on {', '.join(route)}" if route else ""
    evaders = " with fare evaders" if fare_evasion else ""
    lines = [
        f"# Ridership by {title_case(bys)}{scope}",
        "",
        f"Average weekday riders{evaders}, "
        f"over {days} weekdays from {dates[0]} to {dates[-1]} "
        f"({routing}).",
        *(
            f"The {c.label} column scales the OD data on these dates "
            f"to {c.scaled_to}'s counted station entries."
            for c in cols
            if c.scaled_to is not None
        ),
        *(
            [
                "The peak hour is the hour, by when it starts, "
                f"with the most riders in the {cols[0].label} column "
                "on its trains there "
                "(getting on or off at a place, boarding a route, or joining a line), "
                "and those riders."
            ]
        ),
        *(
            [
                "Platforms are from OpenStreetMap's subway routes "
                "(© OpenStreetMap contributors, ODbL), "
                "by `mta-od-data build platforms`.",
                "A platform's area is its OpenStreetMap outline's, "
                "and its On + Off per m² is its riders getting on or off "
                "over the day, or the peak hour, per m² of it: "
                "how busy it is for its size, not how many stand on it at once.",
            ]
            if By.PLATFORM in by
            else []
        ),
        "",
        f"Produced by `{produced_by(ctx)}`.",
        "",
        *table_and_charts(table, charts),
    ]
    return "\n".join(lines) + "\n"


def table_and_charts(
    table: Sequence[str], charts: Sequence[tuple[str, str]]
) -> list[str]:
    return [
        # Each under its own heading, to link to, and collapsible, as they're long:
        # GitHub keeps `<details>`, but not the styles a scrolling box would take.
        "## Table",
        "",
        # Closed if there are charts, which are easier to read.
        details(opened=not charts),
        "<summary>Table</summary>",
        "",
        *table,
        "",
        "</details>",
        *(["", "## Charts"] if charts else []),
        *(
            line
            for title, file in charts
            for line in (
                "",
                f"### {escaped(title)}",
                "",
                *collapsible_chart(escaped(title), file),
            )
        ),
    ]


def escaped(title: str) -> str:
    """A chart's title as Markdown text: its `*`s, the car note's, kept literal."""
    return title.replace("*", r"\*")
