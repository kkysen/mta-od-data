"""`mta-od-data peak-loads`: reports each route's and track's peak load point,
each interstation's peak load,
and the loads into and out of Manhattan, its core, and Midtown.
Loads are riders per hour in one direction,
compared with the trains' capacity (`peak_loads_compute.py`)."""

import re
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Annotated

from typer import BadParameter, Context, Option, Typer

from mta_od_data.analyze.common import Names, load_names
from mta_od_data.analyze.markdown import (
    collapsible_chart,
    collapsible_section,
    details,
    table_row,
    table_rule,
    title_case,
)
from mta_od_data.analyze.path_riders import read_manifest
from mta_od_data.invocation import produced_by
from mta_od_data.ridership import (
    DEFAULT_COMPLEXES,
    DEFAULT_LINES,
    DEFAULT_STATIONS,
    clock_time,
    save_charts,
    write,
)
from mta_od_data.ridership.average_loads import (
    Average,
    Sums,
    highest_averages,
)
from mta_od_data.ridership.charts import Chart, one_line, stacked
from mta_od_data.ridership.charts import cells as chart_cells
from mta_od_data.ridership.day_types import (
    DAY_TYPES,
    HIGHEST_OF,
    DayType,
    day_links,
    day_out,
    day_under,
    described,
    listed,
)
from mta_od_data.ridership.peak_hours import HOUR
from mta_od_data.ridership.peak_loads_compute import (
    Config,
    Load,
    Measure,
    Peak,
    PeakLoads,
    Track,
    highest_loads,
    load_config,
    with_few,
)
from mta_od_data.ridership.peak_loads_found import Found, cached_found

app = Typer()

HEADS = [
    "From",
    "To",
    "Peak Hour",
    "Routes",
    "Trains",
    "Riders per Hour",
    "% of Guideline",
    "Guideline",
    "% of AW2",
    "AW2",
    "% of AW3",
    "AW3",
]
# The row for all of an area's tracks together.
ALL = "**All, in its busiest hour**"
# The row for every route or line together in an average table.
ALL_AVERAGE = "**All, each in its peak hour**"


def with_day(heads: Sequence[str], day_column: bool) -> list[str]:
    """`heads`, with `Day` inserted before `Peak Hour` if `day_column`."""
    hour = heads.index("Peak Hour")
    return [*heads[:hour], *(["Day"] if day_column else []), *heads[hour:]]


def rule(heads: Sequence[str]) -> str:
    """The rule under `heads`: text columns align left, and number columns right."""
    text = {"Route", "Track", "Line", "From", "To", "Day", "Routes"}
    return table_rule("".join("l" if h in text else "r" for h in heads))


def hourly(trains: float) -> str:
    """A route's trains per hour, such as `15` or `9.3`,
    since an average over days needn't be whole."""
    if trains < 0.05:
        return "<0.1"
    return f"{trains:.1f}".removesuffix(".0")


def hour_from(start: int) -> str:
    """The hour from minute `start`, counted from midnight."""
    return f"{clock_time(start * 60)} to {clock_time((start + HOUR) * 60)}"


def short_hour(hour: str) -> str:
    """For a chart, shortens `8:00 AM to 9:00 AM` to `8:00 to 9:00 AM`,
    and splits an hour that crosses noon, such as `11:30 AM to 12:30 PM`,
    over two lines."""
    short = re.sub(r" ([AP]M) to (.*\1)$", r" to \2", hour)
    return short if short != hour else hour.replace(" to ", " to \n")


def short_line(track: str) -> str:
    """A track's line name for a chart, with `express` or `local` on its own line,
    and without a branch's ends
    (`Flushing: 61 St-Woodside to 34 St-Hudson Yards` becomes `Flushing`)."""
    return re.sub(r" (express|local)$", r" \n\1", track.partition(": ")[0])


def day_cells(day: DayType | None) -> list[str]:
    """A row's `Day` cell, which goes before its hour,
    if the row is the highest over several kinds of day."""
    return [day.title] if day else []


def day_hour(row: Mapping[str, str]) -> str:
    """A row's peak hour and day, for a chart."""
    return day_under(short_hour(row["Peak Hour"]), row)


def cells(p: Peak) -> list[str]:
    capacities = [p.capacity.guideline, p.capacity.aw2, p.capacity.aw3]
    return [
        *day_cells(p.day),
        hour_from(p.start),
        " ".join(f"{hourly(n)} [{r}]" for r, n in p.routes),
        f"{p.trains:.1f}",
        f"{p.riders:,.0f}",
        *(x for c in capacities for x in (f"{p.riders / c:.0%}", f"{c:,.0f}")),
    ]


def matched(trains: Sequence[tuple[str, str, str]]) -> tuple[str, str, str]:
    """A chart label's `From`, `TPH`, and `To`, built from each route's.
    Each route's trains per hour get their own line,
    next to its own station if routes go from or to different stations."""
    # Group routes between the same two stations, keeping their order.
    groups: dict[tuple[str, str], list[str]] = {}
    for a, tph, b in trains:
        groups.setdefault((a, b), []).append(tph)
    ends = [[stacked(x).split("\n") for x in hop] for hop in groups]
    # A long station name can need more lines than its routes do.
    heights = [
        max(len(tphs), *map(len, hop)) if len(groups) > 1 else len(tphs)
        for tphs, hop in zip(groups.values(), ends, strict=True)
    ]

    def column(parts: Sequence[Sequence[str]]) -> str:
        return "\n".join(
            line
            for part, height in zip(parts, heights, strict=True)
            for line in [*part, *[""] * (height - len(part))]
        )

    def station(end: int) -> str:
        names = {hop[end] for hop in groups}
        # If every route shares the station, one name is shown in the middle.
        return (
            stacked(names.pop()) if len(names) == 1 else column([h[end] for h in ends])
        )

    return station(0), column(list(groups.values())), station(1)


class Layout:
    """Lays out loads as tables, naming their stops and tracks."""

    def __init__(self, names: Names, day_column: bool = False) -> None:
        self.names = names
        # Includes the kind of day of each row, if `day_column`.
        self.heads = with_day(HEADS, day_column)
        # Each `table` row's chart `From`, `TPH`, and `To`, keyed by its first cells.
        self.labels: dict[tuple[str, ...], tuple[str, str, str]] = {}

    def stop(self, stops: Sequence[str]) -> str:
        return " / ".join(dict.fromkeys(self.names.stop.get(s, s) for s in stops))

    def of(self, x: str | Track) -> str:
        if isinstance(x, str):
            return x
        if x.ends is None:
            return x.line
        a, b = x.ends
        return f"{x.line}: {self.stop([a])} to {self.stop([b])}"

    def table(self, head: str, rows: Sequence[Load]) -> list[str]:
        heads = [head, *self.heads]
        out = [table_row(*heads), rule(heads)]
        for r in rows:
            row = [self.of(r.of), self.stop(r.a), self.stop(r.b), *cells(r.peak)]
            out.append(table_row(*row))
            self.labels[tuple(row[: heads.index("Trains")])] = matched(
                [
                    (
                        self.stop([hop[0]] if hop else r.a),
                        f"{hourly(n)} [{route}]",
                        self.stop([hop[1]] if hop else r.b),
                    )
                    for (route, n), hop in zip(r.peak.routes, r.hops, strict=True)
                ]
            )
        return out

    def peak_label(self, row: Mapping[str, str]) -> dict[str, str]:
        """A chart label for a `table` row: where and when its load peaks,
        and each route's trains per hour between the two stations,
        laid out like the trains in `by_trip.md`'s charts.
        A track's row starts with its line."""
        line = {"Line": short_line(row["Track"])} if "Track" in row else {}
        of = row["Track"] if "Track" in row else row["Route"]
        day = [row["Day"]] if "Day" in row else []
        a, tph, b = self.labels[
            of, row["From"], row["To"], *day, row["Peak Hour"], row["Routes"]
        ]
        return {
            **line,
            "From": a,
            "TPH": tph,
            "To": b,
            "Peak Hour": day_hour(row),
        }


def pairs(
    rows: Sequence[Load], of: Callable[[str | Track], str], measure: Measure
) -> list[Load]:
    """Keeps each route's or track's two directions together,
    sorting the routes or tracks with the most first."""
    top: dict[str, tuple[bool, float]] = {}
    for r in rows:
        name = of(r.of)
        top[name] = max(top.get(name, (False, 0.0)), measure.rank(r.peak))
    names = sorted(top)
    names.sort(key=top.__getitem__, reverse=True)
    place = {name: i for i, name in enumerate(names)}
    most_first = sorted(rows, key=lambda r: measure.rank(r.peak), reverse=True)
    return sorted(most_first, key=lambda r: place[of(r.of)])


def highlights(found: Mapping[Measure, PeakLoads], layout: Layout) -> list[str]:
    """A bullet each for the track with the most riders in an hour,
    and the one with the fullest trains."""

    def where(x: Load) -> str:
        routes = " ".join(f"[{r}]" for r, _ in x.peak.routes)
        line = x.of.line if isinstance(x.of, Track) else x.of
        return f"{routes} from {layout.stop(x.a)} to {layout.stop(x.b)} ({line})"

    def when(p: Peak) -> str:
        hour = one_line(short_hour(hour_from(p.start)))
        return f"{hour} on {p.day.several}" if p.day else hour

    def first(measure: Measure) -> list[Load]:
        return pairs(found[measure].tracks, layout.of, measure)[:1]

    return [
        *(
            f"- **Most riders in an hour:** {where(x)}, "
            f"with {x.peak.riders:,.0f} riders from {when(x.peak)}."
            for x in first(Measure.RIDERS)
        ),
        # Not from the hours with fewer than 3 trains, which are a poor headline.
        *(
            f"- **Fullest trains:** {where(x)}, "
            f"at {x.peak.share:.0%} of capacity from {when(x.peak)}, "
            f"with {hourly(x.peak.trains)} trains."
            for x in first(Measure.SHARE)
        ),
    ]


# A section's tables, by the measure each one's rows are ranked on.
type Tables = dict[Measure, list[str]]


def section_tables(
    found: Mapping[Measure, PeakLoads], layout: Layout
) -> dict[str, Tables]:
    """Each section's tables."""
    out: dict[str, Tables] = {}
    by = {
        Measure.RIDERS: found[Measure.RIDERS],
        Measure.SHARE: with_few(found[Measure.SHARE], found[Measure.FEW]),
    }
    for measure, got in by.items():
        for section, table in tables_by(measure, got, layout).items():
            out.setdefault(section, {})[measure] = table
    return out


def tables_by(measure: Measure, got: PeakLoads, layout: Layout) -> dict[str, list[str]]:
    def ranked(rows: Sequence[Load]) -> list[Load]:
        return sorted(rows, key=lambda r: measure.rank(r.peak), reverse=True)

    out = {
        "By Route": layout.table("Route", pairs(got.routes, layout.of, measure)),
        "By Track": layout.table("Track", pairs(got.tracks, layout.of, measure)),
        BY_INTERSTATION: layout.table("Track", ranked(got.interstations)),
    }
    for area in got.areas:
        way = "Into" if area.entering else "Out of"
        name = area.name[0].lower() + area.name[1:]
        name = area.name if not area.name.startswith("The ") else name
        out[title_case(f"{way} {name}")] = [
            *layout.table("Track", ranked(area.tracks)),
            # The total is every route's, so it doesn't list them.
            table_row(
                ALL,
                "",
                "",
                *cells(replace(area.total, routes=())),
            ),
        ]
    return out


# Each table's summary, for a section with a table for each measure.
TABLE_SUMMARIES = {
    Measure.RIDERS: "Table by Ridership",
    Measure.SHARE: "Table by % of Capacity",
}


@dataclass(frozen=True, slots=True)
class Period:
    """The dates of a committed report, which the others link to."""

    title: str
    # Its `--month`, which names its folder.
    # The main report has neither, and its folder has the other reports' folders.
    month: str | None
    # Whether it has a report for each kind of day.
    each_day: bool


PERIODS = [
    Period("Aug-Dec 2025", None, each_day=True),
    Period("Sep 2025", "2025-09", each_day=False),
    Period("Oct 2026", "2026-10", each_day=True),
]


def period_links(month: str | None, day: DayType | None, name: str) -> str | None:
    """The links to the other periods' reports, as shown in `month`'s report for `day`:
    to the same kind of day if they have it, and otherwise to their main report.
    There are none if `month` has no committed report."""
    if month not in [p.month for p in PERIODS]:
        return None
    up = "../" * ((month is not None) + (day is not None))

    def link(p: Period) -> str:
        if p.month == month:
            return f"**{p.title}**"
        folders = [p.month, day.slug if day and p.each_day else None]
        return f"[{p.title}]({up}{''.join(f'{x}/' for x in folders if x)}{name})"

    return " | ".join(map(link, PERIODS))


# Less important than the other charts, so it starts out collapsed.
BY_CAPACITY = "Chart by Capacity"


@dataclass(frozen=True, slots=True)
class Shown:
    """A chart shown above its table."""

    summary: str
    title: str
    file: str


BY_INTERSTATION = "By Interstation"


def interstation_charts_link(name: str) -> str:
    """What a kind of day's report has in place of its interstation charts.
    They have a row for every interstation,
    so they're much larger than the other charts,
    and only the main report, `name` in the folder above, has them."""
    return (
        f"The charts are only in the [main report](../{name}#by-interstation), "
        f"for the highest of the {listed([d.name for d in HIGHEST_OF])} averages."
    )


def section_body(
    tables: Tables,
    charts: Mapping[Measure, Sequence[Shown]],
    note: str = "",
    *,
    opened: bool,
) -> str:
    """The `note`, if any, then each table, with its charts above it."""
    lines = [note]
    for measure, table in tables.items():
        for c in charts.get(measure, ()):
            opened_chart = c.summary != BY_CAPACITY
            lines += [
                "",
                *collapsible_chart(c.title, c.file, c.summary, opened=opened_chart),
            ]
        if len(tables) > 1:
            lines += [
                *("", details(opened=opened)),
                *(f"<summary>{TABLE_SUMMARIES[measure]}</summary>", ""),
                *(*table, "", "</details>"),
            ]
        else:
            lines += ["", *table]
    return "\n".join(lines).lstrip("\n")


HOW_TO_READ = """\
- **Load**: how many riders are on the trains leaving one stop for the next,
  in one direction, in the **peak hour**.
  That's the 60 minutes with the most riders, which can start at any minute.
- **Peak load point**: where a route or track has its highest load.
- **Interstation**: the stretch between two neighboring stations on a track.
  On an express track, it passes the local stations in between.
- **Routes**: `15 [1]` is 15 trains of the 1.
- **Table by % of Capacity**: where and when trains are fullest compared with AW2.
  It uses hours with at least 3 trains, if there are any.
  A fuller hour with fewer trains gets its own row,
  unless it averages less than 1 train.
- **Average Load**: how full a whole route or line is, not just its fullest point,
  in the hour and direction in which riders spend the most time on its trains.
  Each train counts for the minutes it takes to reach its next stop.
  **Average Train** counts every train equally,
  and **Average Rider** counts every rider equally.
  **Both Ways** counts both directions in that same hour.
- **Other tracks**: where a line doesn't have both express and local tracks.
  A line's routes are those with at least 5% of its trains' minutes.

The ridership data only gives an average day for each month and day of the week,
so these numbers don't show busier days,
or the crowding from trains that are late or bunched.

Capacity:

- **Guideline**: NYCT's loading guideline
  ([fleet plan](https://bqrail.substack.com/p/nyc-transit-rail-fleet-asset-management),
  [July 2025 tables](https://www.mta.info/document/179601)).
  At peak (weekdays 7:00 to 9:30 AM and 4:00 to 6:30 PM),
  it's as many riders as AW2 if a route's trains come every 4 minutes or less,
  and fewer the less often they come.
  At other times, including hours that are mostly outside the peak,
  it's 50 riders per A Division car, 55 per 60-foot car, and 90 per 75-foot car.
- **AW2**: every seat taken, plus standing riders with 3 square feet each.
  **AW3**, a crush load, gives them 2 square feet each,
  and is calculated from AW2 and the number of seats.
  Every car here uses the newest specifications' definitions, such as the
  [R211's](https://web.archive.org/web/20230604084254/https://transitinnovation.org/wp-content/uploads/2019/12/R211%20Tech%20Spec.pdf),
  not those of the older [R142](https://web.archive.org/web/20200405195752/https://transitinnovation.org/wp-content/uploads/2019/12/R142%20Contract%20Specification.pdf)
  and [R142A](https://web.archive.org/web/20200208062944/https://transitinnovation.org/wp-content/uploads/2019/12/R142A-Contract-Specifications.pdf)
  specifications, whose AW2 is lower and AW3 higher.

Each route's cars are mostly from NYCT's November 2025 assignments,
updated for the R211s on the A, B, and C
and for later changes made by the dates of this report (`peak_loads.json5`).
From October 2026, about a third of the D's trains count as R211s,
which is an estimate."""


# The kinds of capacity in an average table, in column order.
KINDS = ["% of AW2", "% of Guideline", "% of AW3"]
AVERAGE_HEADS = [
    *(f"Average {who}, {kind}" for kind in KINDS for who in ("Rider", "Train")),
    *(f"Both Ways: Average {who}, {KINDS[0]}" for who in ("Rider", "Train")),
]


def shares(sums: Sums) -> list[tuple[float, float]]:
    """The average rider's and average train's share of each of `KINDS`."""
    return [
        (sums.average_rider(kind), sums.average_train(kind))
        for kind in (sums.aw2, sums.guideline, sums.aw3)
    ]


def average_table(head: str, rows: Sequence[Average]) -> list[str]:
    """Rows with the fullest average rider's train first,
    then a row for all of them together."""
    peak, both = Sums(), Sums()
    for r in rows:
        peak.update(r.peak_direction)
        both.update(r.both)

    def percents(peak: Sums, both: Sums) -> list[str]:
        return [f"{x:.0%}" for pair in [*shares(peak), shares(both)[0]] for x in pair]

    ranked = sorted(rows, key=lambda r: (-shares(r.peak_direction)[0][0], r.of))
    day_column = any(r.day for r in rows)
    heads = with_day([head, "Peak Hour", "Routes", *AVERAGE_HEADS], day_column)
    return [
        table_row(*heads),
        rule(heads),
        *(
            table_row(
                r.of,
                *day_cells(r.day),
                hour_from(r.start),
                ",".join(r.routes),
                *percents(r.peak_direction, r.both),
            )
            for r in ranked
        ),
        table_row(ALL_AVERAGE, *([""] * day_column), "", "", *percents(peak, both)),
    ]


def average_label(row: Mapping[str, str]) -> dict[str, str]:
    """A chart label for an `average_table` row:
    its route, or its line and routes, and its peak hour."""
    of = ("Line", "Routes") if "Line" in row else ("Route",)
    return {h: row[h] for h in of} | {"Peak Hour": day_hour(row)}


def average_charts(
    markdown_out: Path | None, section: str, table: list[str], subtitle: str
) -> list[Shown]:
    """The charts for an average section: the peak direction, and both directions."""
    rows = [row for row in table if not row.startswith(f"| {ALL_AVERAGE} |")]
    total = dict(zip(chart_cells(table[0]), chart_cells(table[-1]), strict=True))
    slug = slugged(section)
    ways = [
        ("Chart in the Peak Direction", "Peak Direction", "", ""),
        ("Chart in Both Directions", "Both Directions", "Both Ways: ", "-both"),
    ]
    charts = []
    for _, which, prefix, suffix in ways:
        columns = [f"{prefix}Average {who}, {KINDS[0]}" for who in ("Rider", "Train")]
        rider, train = (total[c] for c in columns)
        charts.append(
            Chart(
                f"{slug}{suffix}",
                f"{section} in Its Peak Hour, {which}",
                columns,
                ["Average rider's train", "Average train"],
                "% of AW2",
                f"all, {rider} and {train}",
                label=average_label,
                align="rlr" if "Line" in total else "rr",
            )
        )
    saved = save_charts(markdown_out, rows, 1, subtitle, charts)
    # No charts are saved unless the report is written to a file.
    return [
        Shown(summary, title, file)
        for (summary, *_), (title, file) in zip(ways, saved, strict=False)
    ]


def section_charts(
    markdown_out: Path | None,
    section: str,
    tables: Tables,
    subtitle: str,
    label: Callable[[Mapping[str, str]], Mapping[str, str]],
) -> dict[Measure, list[Shown]]:
    """A section's charts, saved beside the report by `save_charts`,
    with each chart's summary, title, and file.
    The charts by ridership and by capacity show each place in its busiest hour.
    The chart by % of capacity shows each place in its fullest hour."""
    slug, title = {
        "By Route": ("routes", "Each Route's Peak Load Point, Each Way"),
        "By Track": ("tracks", "Each Track's Peak Load Point, Each Way"),
        BY_INTERSTATION: (
            "interstations",
            "Each Interstation's Peak Load, Each Way",
        ),
    }.get(section, (slugged(section), f"{section}, by Track"))
    # An area's total is many times larger than any one track's,
    # so it goes in the chart's note instead of being a bar.
    rows: Tables = {}
    notes: dict[Measure, str] = {}
    for measure, table in tables.items():
        rows[measure] = [row for row in table if not row.startswith(f"| {ALL} |")]
        notes[measure] = ""
        for row in table[len(rows[measure]) :]:
            total = dict(zip(chart_cells(table[0]), chart_cells(row), strict=True))
            notes[measure] += (
                f"all, {one_line(day_hour(total))}: {total['Riders per Hour']} "
                f"({total['% of AW2']} of AW2, {total['% of Guideline']} of guideline)"
            )
    align = "rrlr" if section == "By Route" else "lrrlr"
    chart = Chart(
        slug,
        title,
        ["Riders per Hour", "AW2", "Guideline"],
        ["Riders per hour", "AW2 capacity (% full)", "Guideline capacity (% full)"],
        "Riders per Hour",
        notes[Measure.RIDERS],
        label=label,
        align=align,
        shares={"AW2": "% of AW2", "Guideline": "% of Guideline"},
        # Each capacity has the same color as in the other chart.
        colors=(0, 2, 1),
    )
    capacity = Chart(
        f"{slug}-capacity",
        f"{title}, by Capacity",
        ["AW2", "Guideline", "AW3"],
        [
            "AW2 capacity (% full)",
            "Guideline capacity (% full)",
            "AW3 capacity, a crush load (% full)",
        ],
        "Riders per Hour",
        notes[Measure.RIDERS],
        label=label,
        align=align,
        shares={"AW2": "% of AW2", "Guideline": "% of Guideline", "AW3": "% of AW3"},
        colors=(2, 1, 3),
    )
    full = Chart(
        f"{slug}-full",
        f"{title}, by % of Capacity",
        ["% of AW2", "% of Guideline", "% of AW3"],
        ["% of AW2", "% of guideline", "% of AW3 (crush load)"],
        "% of Capacity",
        notes[Measure.SHARE],
        label=label,
        align=align,
        colors=(2, 1, 3),
    )
    charts = {
        Measure.RIDERS: {"Chart by Ridership": chart, BY_CAPACITY: capacity},
        Measure.SHARE: {"Chart by % of Capacity": full},
    }
    return {
        measure: shown(markdown_out, rows[measure], subtitle, of)
        for measure, of in charts.items()
    }


def shown(
    markdown_out: Path | None,
    table: list[str],
    subtitle: str,
    charts: Mapping[str, Chart],
) -> list[Shown]:
    """Saves `charts` of `table` beside the report,
    keyed by their summaries."""
    saved = save_charts(markdown_out, table, 1, subtitle, list(charts.values()))
    # No charts are saved unless the report is written to a file.
    return [
        Shown(summary, title, file)
        for summary, (title, file) in zip(charts, saved, strict=False)
    ]


def slugged(section: str) -> str:
    """`Into Midtown (34 St to 59 St)` as `into-midtown`, for a file name."""
    return section.partition(" (")[0].lower().replace("'", "").replace(" ", "-")


def highest(by_day: Mapping[DayType, Found]) -> Found:
    return Found(
        {
            measure: highest_loads(
                {day: found.peaks[measure] for day, found in by_day.items()}, measure
            )
            for measure in Measure
        },
        highest_averages({day: found.routes for day, found in by_day.items()}),
        highest_averages({day: found.lines for day, found in by_day.items()}),
    )


# The section of the main report that compares the kinds of day.
BY_DAY = "By Day"
BY_DAY_HEADS = ["Peak Hour", "Riders per Hour", "% of AW2"]


def by_day_table(by_day: Mapping[DayType, Found], measure: Measure) -> list[str]:
    """Each route's peak load on each kind of day, the largest first."""
    peaks: dict[str, dict[DayType, Peak]] = {}
    for day, found in by_day.items():
        for x in found.peaks[measure].routes:
            assert isinstance(x.of, str)
            days = peaks.setdefault(x.of, {})
            if day not in days or measure(x.peak) > measure(days[day]):
                days[day] = x.peak

    def on(p: Peak | None) -> list[str]:
        if p is None:
            return [""] * len(BY_DAY_HEADS)
        return [
            hour_from(p.start),
            f"{p.riders:,.0f}",
            f"{p.share:.0%}",
        ]

    heads = ["Route", *(f"{day.title}: {h}" for day in by_day for h in BY_DAY_HEADS)]
    ranked = sorted(
        sorted(peaks.items()),
        key=lambda x: max(map(measure.rank, x[1].values())),
        reverse=True,
    )
    return [
        table_row(*heads),
        rule(heads),
        *(
            table_row(route, *(c for day in by_day for c in on(days.get(day))))
            for route, days in ranked
        ),
    ]


def by_day_charts(
    markdown_out: Path | None, tables: Tables, subtitle: str, days: Sequence[DayType]
) -> dict[Measure, list[Shown]]:
    names = [day.title for day in days]
    kinds = {
        Measure.RIDERS: ("Chart by Ridership", "by-day", "", "Riders per Hour"),
        Measure.SHARE: (
            "Chart by % of Capacity",
            "by-day-full",
            ", by % of Capacity",
            "% of AW2",
        ),
    }
    return {
        measure: shown(
            markdown_out,
            tables[measure],
            subtitle,
            {
                summary: Chart(
                    slug,
                    f"Each Route's Peak Load by Day{of}",
                    [f"{name}: {column}" for name in names],
                    names,
                    column,
                    colors=(0, 1, 2),
                )
            },
        )
        for measure, (summary, slug, of, column) in kinds.items()
    }


def section(
    title: str,
    tables: Tables,
    charts: Mapping[Measure, Sequence[Shown]],
    out: Path | None,
    note: str = "",
) -> list[str]:
    """A section of the report.
    In a file, only `By Route` starts open, and every table starts closed.
    Printed, everything is open, since there are no charts to show."""
    body = section_body(tables, charts, note, opened=not out)
    lines = collapsible_section(title, body, opened=not out)
    if title == "By Route":
        lines[0] = details(opened=True)
    return lines


@dataclass(frozen=True, slots=True)
class Pages:
    """What the reports for every kind of day share."""

    names: Names
    config: Config
    # The dates routed.
    manifest: Sequence[Mapping[str, str]]
    fare_evasion: bool
    produced_by: str
    # The `--month` it's for, if any.
    month: str | None
    # Whether there are reports for each kind of day to link to.
    each_day: bool

    def write(
        self,
        found: Found,
        day: DayType | None,
        by_day: Mapping[DayType, Found],
        markdown_out: Path | None,
    ) -> None:
        """Writes `day`'s report, or if `day` is `None`,
        the report of the highest over `by_day`."""
        out = markdown_out and day_out(markdown_out, day)
        if out:
            out.parent.mkdir(exist_ok=True)
        of = [day] if day else list(by_day)
        evaders = " with fare evaders" if self.fare_evasion else ""
        subtitle, riders = described(of, self.manifest, evaders, "each load")
        # The span of dates, for the by-day comparison's subtitle.
        span = subtitle.rpartition(", ")[2]

        layout = Layout(self.names, day_column=day is None)
        averaged = {
            "Average Load by Route": {
                Measure.SHARE: average_table("Route", found.routes)
            },
            "Average Load by Line": {Measure.SHARE: average_table("Line", found.lines)},
        }
        peaks = section_tables(found.peaks, layout)
        charts = {
            section: {
                measure: average_charts(out, section, table, subtitle)
                for measure, table in tables.items()
            }
            for section, tables in averaged.items()
        } | {
            section: section_charts(out, section, table, subtitle, layout.peak_label)
            for section, table in peaks.items()
            if not (day and section == BY_INTERSTATION)
        }
        notes: dict[str, str] = {}
        if day and out:
            notes[BY_INTERSTATION] = interstation_charts_link(out.name)
        # The averages go between the system-wide peaks and the area sections.
        system = ("By Route", "By Track", BY_INTERSTATION)
        sections = {s: peaks[s] for s in system} | averaged
        if day is None:
            sections[BY_DAY] = {m: by_day_table(by_day, m) for m in TABLE_SUMMARIES}
            charts[BY_DAY] = by_day_charts(
                out,
                sections[BY_DAY],
                f"Average {listed([d.name for d in of])}{evaders}, {span}",
                of,
            )
        sections |= peaks
        # These counts are the same for either measure.
        got = found.peaks[Measure.RIDERS]
        which = (
            f"Numbers are for an average {day.name}"
            if day
            else f"Each number is the highest of the {listed([d.name for d in of])} "
            "averages"
        )
        counted = ", including fare evaders" if self.fare_evasion else ""
        report = [
            f"# Peak Loads{f' on {title_case(day.several)}' if day else ''}",
            "",
            *(line for links in self.links(day, markdown_out) for line in (links, "")),
            "Riders per hour, in one direction, on the busiest stretch "
            "of each route and track, compared with the trains' capacity. "
            f"{which} for {span}{counted}. "
            "[How to read this](#how-to-read-this).",
            "",
            "## Highlights",
            "",
            *highlights(found.peaks, layout),
            *(
                line
                for title, tables in sections.items()
                for line in (
                    "",
                    *section(
                        title, tables, charts.get(title, {}), out, notes.get(title, "")
                    ),
                )
            ),
            "",
            "## How to Read This",
            "",
            riders,
            "",
            *HOW_TO_READ.splitlines(),
            "",
            *self.per_car(),
            "",
            f"({got.off_lines / got.trips:.1%}) {got.off_lines:,.0f} of the "
            f"{got.trips:,.0f} daily train runs between two stops "
            "are on no track in `lines.json5`, for example because of reroutes. "
            "The track, interstation, and line numbers leave them out.",
            "",
            f"Produced by `{self.produced_by}`.",
        ]
        write("\n".join(report) + "\n", out)

    def links(self, day: DayType | None, markdown_out: Path | None) -> list[str]:
        """The links to the reports for other dates, then for other kinds of day."""
        if markdown_out is None:
            return []
        name = markdown_out.name
        periods = period_links(self.month, day, name)
        return [
            *([periods] if periods else []),
            *([day_links(day, name)] if self.each_day else []),
        ]

    def per_car(self) -> list[str]:
        lines = [
            details(opened=False),
            "<summary>What Each Car Holds</summary>",
            "",
            table_row("Car", "Seats", "AW2", "AW3"),
            table_rule("lrrr"),
        ]
        for kind, car in self.config.cars.items():
            c = car.capacity(None)
            lines.append(
                table_row(kind, f"{car.seats}", f"{c.aw2:.0f}", f"{c.aw3:.0f}")
            )
        return [*lines, "", "</details>"]


@app.command()
def peak_loads(
    ctx: Context,
    fare_evasion: Annotated[
        bool,
        Option(
            help="Also count fare evaders, dividing riders by 1 minus the evasion rate"
        ),
    ] = True,
    lines: Annotated[
        Path, Option(help="The file of each line's tracks")
    ] = DEFAULT_LINES,
    month: Annotated[
        str | None,
        Option(
            help="Route only the dates in this month (YYYY-MM), "
            "instead of all the dates the reports use"
        ),
    ] = None,
    each_day: Annotated[
        bool,
        Option(
            help="Also write reports for weekdays, weekends, "
            "and each day of the week, in folders beside --markdown-out"
        ),
    ] = False,
    markdown_out: Annotated[
        Path | None, Option(help="Write the report here, not to stdout")
    ] = None,
) -> None:
    """Report each route's and track's peak load point,
    each interstation's peak load,
    and the loads into and out of Manhattan, its core, and Midtown,
    compared with guideline, AW2, and AW3 capacity.
    Each load is the highest of the weekday, Saturday, and Sunday averages."""
    # Imported here, not at the top, because `builds` imports `platforms`,
    # which imports this package.
    from mta_od_data.builds import report_dates, routed

    if each_day and markdown_out is None:
        raise BadParameter("needs --markdown-out", param_hint="--each-day")
    start, end = report_dates(month)
    manifest = routed(start=start, end=end, weekends=True)
    days = DAY_TYPES if each_day else HIGHEST_OF
    found = cached_found(manifest, days, lines, end, fare_evasion)
    config = load_config(on=end)
    dates = read_manifest(manifest)
    pages = Pages(
        load_names(DEFAULT_STATIONS, DEFAULT_COMPLEXES),
        config,
        dates,
        fare_evasion,
        str(produced_by(ctx)),
        month,
        each_day,
    )
    compared = {day: found[day] for day in HIGHEST_OF}
    pages.write(highest(compared), None, compared, markdown_out)
    if each_day:
        for day, each in found.items():
            pages.write(each, day, compared, markdown_out)
