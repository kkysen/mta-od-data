import csv
import sys
from dataclasses import asdict, dataclass, fields
from pathlib import Path
from typing import Annotated

from typer import Context, Option, Typer

from mta_od_data.analyze.common import (
    DAY_TYPE_PRESETS,
    Complex,
    DayCoverage,
    DayFilterError,
    DayType,
    cached_rows,
    complexes_of,
)
from mta_od_data.analyze.markdown import published, table_row, table_rule, title_case
from mta_od_data.analyze.regions import (
    Region,
    RegionPreset,
    bbox_region,
    borough_region,
    parse_bbox,
    region_from_preset,
)
from mta_od_data.downloads import complexes_csv, od_parquet
from mta_od_data.invocation import produced_by

app = Typer()


@dataclass(slots=True, frozen=True)
class FlowRow:
    origin_id: int
    origin_name: str
    dest_id: int
    dest_name: str
    riders: float
    origin_in: bool
    dest_in: bool

    @property
    def flow(self) -> str:
        return f"{'in' if self.origin_in else 'out'}→{'in' if self.dest_in else 'out'}"


@dataclass(slots=True, frozen=True)
class RegionalFlowResult:
    region_name: str
    total_riders: float
    in_in: float
    in_out: float
    out_in: float
    out_out: float
    rows: list[FlowRow]

    @property
    def inter(self) -> float:
        return self.in_out + self.out_in

    @property
    def intra(self) -> float:
        return self.in_in + self.out_out

    def pct(self, riders: float) -> float:
        return 100 * riders / self.total_riders if self.total_riders else float("nan")

    def print_headline(self, *, day_type: DayType) -> None:
        print(f"\n=== Regional flow: {self.region_name} ===")
        print(f"Average {day_type} ridership: {self.total_riders:,.0f}")
        print(
            f"Outside→Inside  (entering the region):    "
            f"{self.out_in:>12,.0f} ({self.pct(self.out_in):5.1f}%)"
        )
        print(
            f"Inside→Outside  (leaving the region):     "
            f"{self.in_out:>12,.0f} ({self.pct(self.in_out):5.1f}%)"
        )
        print(
            f"Inside→Inside   (internal to the region): "
            f"{self.in_in:>12,.0f} ({self.pct(self.in_in):5.1f}%)"
        )
        print(
            f"Outside→Outside (never touches the region): "
            f"{self.out_out:>12,.0f} ({self.pct(self.out_out):5.1f}%)"
        )
        print(
            f"  Inter (crosses the boundary, either direction): "
            f"{self.inter:>12,.0f} ({self.pct(self.inter):5.1f}%)"
        )
        print(
            f"  Intra (starts and ends on the same side):       "
            f"{self.intra:>12,.0f} ({self.pct(self.intra):5.1f}%)"
        )

    def render_markdown(
        self, *, day_type: DayType, top_n: int, csv_out: Path | None
    ) -> str:
        lines: list[str] = []
        lines.append("## Headline Numbers")
        lines.append("")
        lines.append(f"Total: {self.total_riders:,.0f} riders/{day_type}")
        lines.append("")
        lines.append(table_row("Flow", "Riders", "% Total"))
        lines.append(table_rule("lll"))
        for label, riders in (
            ("Outside→Inside", self.out_in),
            ("Inside→Outside", self.in_out),
            ("Inside→Inside", self.in_in),
            ("Outside→Outside", self.out_out),
            ("**Inter**", self.inter),
            ("**Intra**", self.intra),
        ):
            lines.append(table_row(label, f"{riders:,.0f}", f"{self.pct(riders):.1f}%"))
        lines.append("")

        lines.append(f"## Top {top_n} Origin/Destination Pairs")
        lines.append("")
        lines.append(table_row("#", "Riders", "% Total", "Flow", "Origin→Destination"))
        lines.append(table_rule("lllll"))

        def pair_riders(r: FlowRow) -> float:
            return r.riders

        top_pairs = sorted(self.rows, key=pair_riders, reverse=True)[:top_n]
        for i, r in enumerate(top_pairs, start=1):
            lines.append(
                table_row(
                    str(i),
                    f"{r.riders:,.0f}",
                    f"{self.pct(r.riders):.2f}%",
                    r.flow,
                    f"{r.origin_name}→{r.dest_name}",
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


def resolve_region(
    *,
    preset: RegionPreset,
    region_borough: str | None,
    region_bbox: str | None,
    region_label: str | None,
    valid_boroughs: frozenset[str],
) -> Region:
    if region_borough is not None and region_bbox is not None:
        print(
            "error: --region-borough and --region-bbox can't be combined",
            file=sys.stderr,
        )
        raise SystemExit(1)
    if region_borough is not None:
        boroughs = frozenset(b.strip() for b in region_borough.split(",") if b.strip())
        unknown = boroughs - valid_boroughs
        if unknown:
            print(
                f"error: --region-borough has unknown code(s) "
                f"{sorted(unknown)}; valid codes are {sorted(valid_boroughs)}",
                file=sys.stderr,
            )
            raise SystemExit(1)
        label = (
            region_label or f"custom region (boroughs: {','.join(sorted(boroughs))})"
        )
        return borough_region(label, boroughs)
    if region_bbox is not None:
        try:
            bbox = parse_bbox(region_bbox)
        except ValueError as e:
            print(f"error: --region-bbox {e}", file=sys.stderr)
            raise SystemExit(1) from e
        label = region_label or f"custom region (bbox {region_bbox})"
        return bbox_region(label, bbox)
    return region_from_preset(preset)


def write_csv(path: Path, rows: list[FlowRow]) -> None:
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[fld.name for fld in fields(FlowRow)])
        writer.writeheader()
        writer.writerows(asdict(r) for r in rows)
    print(f"\nWrote {len(rows):,} rows to {path}")


@app.command(name="regional-flow")
def regional_flow(
    ctx: Context,
    day_type: Annotated[DayType, Option()] = DayType.WEEKDAY,
    days: Annotated[
        str | None,
        Option(help="Comma-separated exact 'Day of Week' values; overrides --day-type"),
    ] = None,
    region: Annotated[
        RegionPreset, Option(help="Named region preset")
    ] = RegionPreset.CBD,
    region_borough: Annotated[
        str | None,
        Option(
            help=(
                "Custom region: comma-separated borough codes (M, Bk, Bx, Q, SI), "
                "e.g. 'M,Bk'. Overrides --region."
            )
        ),
    ] = None,
    region_bbox: Annotated[
        str | None,
        Option(
            help=(
                "Custom region: MIN_LAT,MIN_LON,MAX_LAT,MAX_LON bounding box. "
                "Overrides --region."
            )
        ),
    ] = None,
    region_label: Annotated[
        str | None,
        Option(
            help=(
                "Display name for a custom region (--region-borough/"
                "--region-bbox); ignored for a --region preset"
            )
        ),
    ] = None,
    csv_out: Annotated[
        Path | None,
        Option(help="Optional: write every classified OD pair to this CSV file"),
    ] = None,
    markdown_out: Annotated[
        Path | None,
        Option(help="Optional: write a markdown report here"),
    ] = None,
    top_n: Annotated[int, Option(help="Rows in the markdown top pairs table")] = 25,
) -> None:
    """Analyze how ridership flows across a region's boundary: what share of
    riders travel into the region, travel out of it, stay inside it,
    or stay outside it.

    Unlike `one-seat-rides`, this covers the whole system,
    with no route filter and no junction.
    Every origin/destination pair in the data
    is classified by whether each end is inside the region.

    \b
    Examples:
        # Default: Lower Manhattan (below 60th St / Congestion Relief Zone)
        mta-od-data analyze regional-flow

    \b
        # A whole borough instead
        mta-od-data analyze regional-flow --region brooklyn

    \b
        # A custom region: two boroughs at once
        mta-od-data analyze regional-flow --region-borough M,Bk \\
            --region-label "Manhattan + Brooklyn"

    \b
        # A custom lat/lon bounding box (e.g. roughly Midtown Manhattan)
        mta-od-data analyze regional-flow \\
            --region-bbox 40.744,-74.005,40.771,-73.968 \\
            --region-label "Midtown Manhattan"
    """
    days_list = (
        [d.strip() for d in days.split(",")] if days else DAY_TYPE_PRESETS[day_type]
    )
    complexes_path = complexes_csv()
    complexes_by_id = Complex.load_all(complexes_path)
    complexes = complexes_of(complexes_by_id)
    valid_boroughs = frozenset(c.borough for c in complexes)
    region_def = resolve_region(
        preset=region,
        region_borough=region_borough,
        region_bbox=region_bbox,
        region_label=region_label,
        valid_boroughs=valid_boroughs,
    )

    n_inside = sum(1 for c in complexes if region_def.contains(c))
    if n_inside == 0:
        print(
            f"error: region {region_def.name!r} matches 0 of "
            f"{len(complexes)} complexes; check "
            "--region/--region-borough/--region-bbox",
            file=sys.stderr,
        )
        raise SystemExit(1)
    print(f"Region: {region_def.name} ({n_inside} of {len(complexes)} complexes)")
    print(f"Day filter: {days_list if days_list else 'all days'}")

    day_params: list[str] = list(days_list) if days_list else []
    day_filter_sql = (
        "TRUE"
        if not days_list
        else '"Day of Week" IN (' + ", ".join("?" for _ in days_list) + ")"
    )

    parquet = od_parquet()
    try:
        coverage = DayCoverage.query(parquet, day_filter_sql, day_params)
    except DayFilterError as e:
        print(f"error: {e}", file=sys.stderr)
        raise SystemExit(1) from e
    n_distinct_days = coverage.n_days

    # Unlike `one-seat-rides`, there's no origin filter,
    # since every trip is classified relative to the region.
    pairs_query = f"""
        SELECT "Origin Station Complex ID" AS origin_id,
               "Destination Station Complex ID" AS dest_id,
               SUM("Estimated Average Ridership") / {n_distinct_days} AS riders
        FROM read_parquet(?)
        WHERE {day_filter_sql}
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

    rows: list[FlowRow] = []
    total_riders = 0.0
    in_in = in_out = out_in = out_out = 0.0
    n_ids = len(complexes_by_id)
    for origin_id, dest_id, riders in pairs:
        # Indexing can't handle an ID past the end, so check for that here.
        # An ID missing from the middle of the file
        # gives a `MissingComplex` instead,
        # which raises `MissingComplexError` when read below.
        if origin_id >= n_ids or dest_id >= n_ids:
            missing_id = origin_id if origin_id >= n_ids else dest_id
            print(
                f"error: station complex {missing_id} not found in "
                f"{complexes_path}; refetch station reference data with "
                "`mta-od-data fetch od --force-stations`",
                file=sys.stderr,
            )
            raise SystemExit(1)
        origin = complexes_by_id[origin_id]
        dest = complexes_by_id[dest_id]

        origin_in = region_def.contains(origin)
        dest_in = region_def.contains(dest)
        total_riders += riders
        if origin_in and dest_in:
            in_in += riders
        elif origin_in and not dest_in:
            in_out += riders
        elif not origin_in and dest_in:
            out_in += riders
        else:
            out_out += riders

        # This uses plain names instead of `display()`.
        # There's no set of analyzed routes to filter by,
        # so a merged complex's full route list would only add clutter.
        rows.append(
            FlowRow(
                origin_id=origin_id,
                origin_name=origin.name,
                dest_id=dest_id,
                dest_name=dest.name,
                riders=riders,
                origin_in=origin_in,
                dest_in=dest_in,
            )
        )

    result = RegionalFlowResult(
        region_name=region_def.name,
        total_riders=total_riders,
        in_in=in_in,
        in_out=in_out,
        out_in=out_in,
        out_out=out_out,
        rows=rows,
    )
    result.print_headline(day_type=day_type)

    if csv_out:
        write_csv(csv_out, result.rows)

    if markdown_out:
        invocation = produced_by(ctx)
        preamble_lines = [
            f"# Regional Flow: {title_case(result.region_name)}",
            "",
            f"Trips into, out of, within, and outside {result.region_name}, on "
            f"an average {day_type} ({coverage.first_month} to "
            f"{coverage.last_month}). [How to read this](#how-to-read-this).",
            "",
        ]
        how_to_read = [
            "## How to Read This",
            "",
            "- **Inside**, **outside**: whether a trip's origin, then its "
            f"destination, is in {result.region_name}.",
            "- **Inter**: trips that cross the region's boundary, in either direction.",
            "- **Intra**: trips that start and end on the same side of it.",
            "",
            f"Ridership is the average {day_type} over {n_distinct_days} days of "
            "OD (origin-destination) data. Every OD pair is counted.",
            "",
            f"Produced by `{invocation}`.",
            "",
        ]
        sections = [
            "\n".join(preamble_lines),
            result.render_markdown(day_type=day_type, top_n=top_n, csv_out=csv_out),
            "\n".join(how_to_read),
        ]
        report = "\n---\n\n".join(sections)
        markdown_out.write_text(published(report, opened=True))
        print(f"\nWrote markdown report to {markdown_out}")
