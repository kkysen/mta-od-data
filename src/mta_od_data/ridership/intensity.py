"""`mta-od-data intensity`: reports how many riders pass an average point
of each route and track in a year, their passenger-miles,
and each route's unlinked trips per day (`intensity_compute.py`)."""

from collections import Counter
from collections.abc import Collection, Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Annotated

from typer import Context, Option, Typer

from mta_od_data.analyze.common import Names, load_names
from mta_od_data.analyze.markdown import (
    collapsible_chart,
    published,
    table_row,
    table_rule,
)
from mta_od_data.analyze.path_riders import read_manifest
from mta_od_data.downloads import gtfs_feeds
from mta_od_data.invocation import produced_by
from mta_od_data.ridership import (
    DEFAULT_COMPLEXES,
    DEFAULT_LINES,
    DEFAULT_STATIONS,
    save_charts,
)
from mta_od_data.ridership.charts import Chart
from mta_od_data.ridership.intensity_compute import (
    Passed,
    Passing,
    Stretch,
    connected,
    core,
    passed,
    regular,
    stretch,
)
from mta_od_data.ridership.intensity_map import intensity_map, terminals
from mta_od_data.ridership.ntd import KINDS, kind_of
from mta_od_data.ridership.peak_loads_compute import load_config
from mta_od_data.ridership.segment_shapes import segment_shapes
from mta_od_data.ridership.service import Segment, load_feed

app = Typer()

MAP_TITLE = "Riders on Each Track in a Year"

KM_PER_MILE = 1.609344
BELOW_60 = "The core (Manhattan below 60 St)"

WHOLE = "Whole Length"
CORE = "Core"
CBD = "Below 60 St"
PASSENGER_MILES = "Passenger-Miles"
HEADS = [
    WHOLE,
    CORE,
    CBD,
    PASSENGER_MILES,
    "Passenger-km",
    "Miles",
    "Core Miles",
    "Core Between",
]

TRIPS = "Unlinked Trips per Day"
ALL_DAYS = "All Days"


@dataclass(frozen=True, slots=True)
class Row:
    name: str
    whole: Stretch
    core: Stretch
    # `None` if none of it is there.
    below_60: Stretch | None


def ends(segments: Collection[Segment]) -> list[str]:
    """The stops where connected `segments` end."""
    touching = Counter(stop for s in segments for stop in s)
    return sorted(stop for stop, n in touching.items() if n == 1)


def between(segments: Collection[Segment], names: Names) -> str:
    """The stations where `segments` end, like `A to B`,
    or `A, B, and C` if they branch, for each part of them that's connected."""

    def part(stops: Sequence[str]) -> str:
        shown = [names.stop[s] for s in stops]
        if len(shown) <= 2:
            return " to ".join(shown)
        return f"{', '.join(shown[:-1])}, and {shown[-1]}"

    return "; ".join(sorted(part(ends(p)) for p in connected(segments)))


def row(
    name: str,
    segments: Collection[Segment],
    passing: Mapping[Segment, Passing],
    lengths: Mapping[Segment, float],
    area: frozenset[str],
) -> Row:
    inside = [s for s in segments if s <= area]
    return Row(
        name,
        stretch(segments, passing, lengths),
        stretch(core(segments, passing), passing, lengths),
        stretch(inside, passing, lengths) if inside else None,
    )


def route_rows(run: Passed, area: frozenset[str]) -> list[Row]:
    return [
        row(route, regular(p), p, run.lengths, area) for route, p in run.routes.items()
    ]


def track_rows(run: Passed, area: frozenset[str], names: Names) -> list[Row]:
    """A row for each track, or for each part of it, if they aren't connected."""
    rows = []
    for track, passing in run.tracks.items():
        parts = connected(regular(passing))
        # `Lexington Av` alone would sound like it includes `Lexington Av express`.
        partial = len(parts) > 1 or f"{track} express" in run.tracks
        for part in parts:
            name = f"{track}: {between(part, names)}" if partial else track
            rows.append(row(name, part, passing, run.lengths, area))
    return rows


def table(head: str, rows: Sequence[Row], per_year: float, names: Names) -> list[str]:
    """`per_year` scales the days routed to a year, in millions."""

    def cells(r: Row) -> list[str]:
        return [
            r.name,
            f"{r.whole.intensity * per_year:.1f}",
            f"{r.core.intensity * per_year:.1f}",
            f"{r.below_60.intensity * per_year:.1f}" if r.below_60 else "",
            f"{r.whole.passenger_miles * per_year:,.0f}",
            f"{r.whole.passenger_miles * per_year * KM_PER_MILE:,.0f}",
            f"{r.whole.miles:.1f}",
            f"{r.core.miles:.1f}",
            between(r.core.segments, names),
        ]

    ranked = sorted(rows, key=lambda r: (-r.core.intensity, r.name))
    return [
        table_row(head, *HEADS),
        table_rule("lrrrrrrrl"),
        *(table_row(*cells(r)) for r in ranked),
    ]


def trips_table(run: Passed) -> list[str]:
    """Each route's unlinked trips on an average day, and on each kind of day,
    then all the routes' together."""

    def cells(name: str, routes: Collection[str]) -> list[str]:
        def average(dates: Collection[date]) -> str:
            trips = sum(run.trips[r].get(day, 0) for r in routes for day in dates)
            return f"{trips / sum(run.dates[day] for day in dates):,.0f}"

        kinds = [[day for day in run.dates if kind_of(day) == kind] for kind in KINDS]
        return [name, *(average(dates) for dates in [run.dates, *kinds])]

    ranked = sorted(run.trips, key=lambda r: (-sum(run.trips[r].values()), r))
    return [
        table_row("Route", ALL_DAYS, *(kind.capitalize() for kind in KINDS)),
        table_rule("lrrrr"),
        *(table_row(*cells(route, [route])) for route in ranked),
        table_row(*cells("All", ranked)),
    ]


TRIPS_CHART = Chart(
    "trips-by-route",
    f"{TRIPS}, by Route",
    [ALL_DAYS],
    ["Unlinked trips"],
    TRIPS,
)


def charts(head: str, slug: str) -> list[Chart]:
    def label(cells: Mapping[str, str]) -> dict[str, str]:
        return {head: cells[head].replace(": ", ": \n").replace(" to ", " to \n")}

    return [
        Chart(
            f"{slug}-core",
            f"Riders Passing an Average Point, by {head}, Ranked by Core",
            [CORE, WHOLE],
            ["Core", "Whole length"],
            "Millions of Riders per Year",
            label=label,
        ),
        Chart(
            f"{slug}-whole",
            f"Riders Passing an Average Point, by {head}, Ranked by Whole Length",
            [WHOLE, CORE],
            ["Whole length", "Core"],
            "Millions of Riders per Year",
            label=label,
            # The same colors as in the other chart.
            colors=(1, 0),
        ),
        Chart(
            f"{slug}-passenger-miles",
            f"Passenger-Miles by {head}",
            [PASSENGER_MILES],
            ["Passenger-miles"],
            "Millions of Passenger-Miles per Year",
            label=label,
        ),
    ]


HOW_TO_READ = """\
- **Map**: each line is as wide as the riders on it in a year,
  in both directions together.
  Express and local tracks, and routes of different colors, are beside each other.
- **Riders passing an average point**: passenger-miles divided by length.
  If you stood somewhere random along the route or track for a year,
  it's how many riders would pass you, on average, in both directions together.
- **Whole Length**: everywhere it regularly runs,
  which leaves out places with less than a tenth of the trains
  that its busiest place has.
- **Core**: only where at least half as many riders pass as at its busiest point.
  Long, quiet branches lower the average for the whole length, but not for the core.
- **Below 60 St**: only the part in Manhattan below 60 St.
- **By Route** counts only that route's own trains.
- **By Track** counts every train on the track, whatever its route.
  Express and local tracks are separate.
  Where a line has only one kind of track, each connected stretch gets its own row,
  named by the stations at its ends.
- **Passenger-Miles**: how far all the riders ride in total.
- **Unlinked Trips per Day**: how many rides on a train each route carries
  on an average day.
  A journey with a transfer counts as two trips,
  and a route's trips include riders who transfer to it from other routes.
  So the routes add up to all the rides on trains,
  which is more than the number of journeys.
  Unlike the rest of the report, these are plain daily averages,
  not scaled to a year or given in millions,
  and the weekday average includes holidays that fall on weekdays.

Riders include fare evaders.
The Staten Island Railway is left out."""


def report(
    run: Passed,
    feeds: Sequence[Path],
    area: frozenset[str],
    names: Names,
    command: str,
    span: str,
    out: Path | None,
) -> str:
    per_year = 365 / run.days / 1e6
    subtitle = f"Both directions, {span}, scaled to a year"
    tables = {
        "Route": table("Route", route_rows(run, area), per_year, names),
        "Track": table("Track", track_rows(run, area, names), per_year, names),
    }
    lines = [
        "# Intensity",
        "",
        "How many millions of riders pass an average point of each route and track "
        f"in a year, scaled up from {span}. "
        "Passenger-miles and passenger-km are in millions a year too. "
        "It also shows each route's unlinked trips on an average day. "
        "[How to read this](#how-to-read-this).",
        "",
    ]
    if out:
        shapes = segment_shapes(feeds)
        ends = terminals(load_feed(feeds[-1]).patterns)
        file = out.with_name(f"{out.stem}-map.svg")
        file.write_text(intensity_map(run, shapes, ends, per_year, names, subtitle))
        lines += ["## Map", "", *collapsible_chart(MAP_TITLE, file.name, "Map"), ""]
    for head, rows in tables.items():
        lines += [f"## By {head}", ""]
        for title, file in save_charts(
            out, rows, 1, subtitle, charts(head, f"by-{head.lower()}")
        ):
            lines += [*collapsible_chart(title, file, title), ""]
        lines += [*rows, ""]
    trips = trips_table(run)
    lines += [f"## {TRIPS}", ""]
    # Without the last row, which is all the routes together.
    for title, file in save_charts(
        out, trips[:-1], 1, f"{span}, average day", [TRIPS_CHART]
    ):
        lines += [*collapsible_chart(title, file, title), ""]
    lines += [*trips, ""]
    lines += [
        "## How to Read This",
        "",
        *HOW_TO_READ.splitlines(),
        "",
        f"Produced by `{command}`",
        "",
    ]
    return "\n".join(lines)


@app.command("intensity")
def report_intensity(
    ctx: Context,
    month: Annotated[
        str | None,
        Option(help="Route only the dates in this month (YYYY-MM)"),
    ] = None,
    markdown_out: Annotated[
        Path | None,
        Option(help="Write the report here, with its charts, not to stdout"),
    ] = None,
) -> None:
    """Report how many riders pass an average point of each route and track in a year,
    their passenger-miles, and each route's unlinked trips per day."""
    # Imported here, not at the top, because `builds` imports `platforms`,
    # which imports this package.
    from mta_od_data.builds import report_dates, routed

    start, end = report_dates(month)
    feeds = gtfs_feeds()
    manifest = routed(start=start, end=end, weekends=True)
    run = passed(manifest, feeds, DEFAULT_LINES)
    text = report(
        run,
        sorted({feeds / Path(row["feed"]).name for row in read_manifest(manifest)}),
        load_config(on=end).areas[BELOW_60],
        load_names(DEFAULT_STATIONS, DEFAULT_COMPLEXES),
        str(produced_by(ctx)),
        f"{start} to {end}",
        markdown_out,
    )
    if markdown_out is None:
        print(text, end="")
    else:
        # Its charts are easier to read than its tables, so the tables start closed.
        markdown_out.write_text(published(text, opened=False))
        print(f"Wrote {markdown_out}")
