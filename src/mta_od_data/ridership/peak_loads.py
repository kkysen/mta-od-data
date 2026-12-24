"""`mta-od-data peak-loads`: each route's and track's peak load point,
each interstation's peak load,
and the loads into and out of Manhattan, its core, and Midtown,
in riders an hour in one direction, against the trains' capacity
(`peak_loads_compute.py`)."""

import re
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import timedelta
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
from mta_od_data.analyze.path_riders import filled, load_fare_evasion, read_manifest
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
    averages,
    highest_averages,
    hop_rows,
)
from mta_od_data.ridership.charts import Chart, one_line, stacked
from mta_od_data.ridership.charts import cells as chart_cells
from mta_od_data.ridership.day_types import (
    DAY_TYPES,
    HIGHEST_OF,
    WEEKDAY,
    DayType,
    listed,
)
from mta_od_data.ridership.peak_loads_compute import (
    Config,
    Dates,
    Load,
    Peak,
    PeakLoads,
    Track,
    Tracks,
    highest_loads,
    load_config,
    load_hops,
    loads,
    train_rows,
)
from mta_od_data.ridership.trips import load_trip_stops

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
# The row of an area's every track together.
ALL = "**All, in its busiest hour**"
# And of an average's every route or line together.
ALL_AVERAGE = "**All, each in its peak hour**"


def with_day(heads: Sequence[str], day_column: bool) -> list[str]:
    """`heads`, with a `Day` before the `Peak Hour`, if it has one."""
    hour = heads.index("Peak Hour")
    return [*heads[:hour], *(["Day"] if day_column else []), *heads[hour:]]


def rule(heads: Sequence[str]) -> str:
    """A table's under `heads`, whose text is on the left, and the rest numbers."""
    text = {"Route", "Track", "Line", "From", "To", "Day", "Routes"}
    return table_rule("".join("l" if h in text else "r" for h in heads))


def hourly(trains: float) -> str:
    """A route's trains an hour, `15` or `9.3`, as they're a weekday's average."""
    if trains < 0.05:
        return "<0.1"
    return f"{trains:.1f}".removesuffix(".0")


def hour_from(quarter: int) -> str:
    return f"{clock_time(quarter * 900)} to {clock_time((quarter + 4) * 900)}"


def short_hour(hour: str) -> str:
    """`8:00 AM to 9:00 AM` as `8:00 to 9:00 AM`, for a chart,
    and one past noon, as `11:30 AM to 12:30 PM`, on two lines."""
    short = re.sub(r" ([AP]M) to (.*\1)$", r" to \2", hour)
    return short if short != hour else hour.replace(" to ", " to \n")


def short_line(track: str) -> str:
    """A track's line for a chart, with `express` or `local` on its own line,
    and without a branch's ends, `Flushing: 61 St-Woodside to 34 St-Hudson Yards`."""
    return re.sub(r" (express|local)$", r" \n\1", track.partition(": ")[0])


def day_cells(day: DayType | None) -> list[str]:
    """A row's kind of day, before its hour, if it's the highest of several's."""
    return [day.title] if day else []


def day_hour(row: Mapping[str, str]) -> str:
    """A row's peak hour, for a chart, with its day below if it's not a weekday,
    as nearly all are."""
    hour = short_hour(row["Peak Hour"])
    day = row.get("Day", WEEKDAY.title)
    return hour if day == WEEKDAY.title else f"{hour} \n{day}"


def cells(p: Peak) -> list[str]:
    capacities = [p.capacity.guideline, p.capacity.aw2, p.capacity.aw3]
    return [
        *day_cells(p.day),
        hour_from(p.quarter),
        " ".join(f"{hourly(n)} [{r}]" for r, n in p.routes),
        f"{p.trains:.1f}",
        f"{p.riders:,.0f}",
        *(x for c in capacities for x in (f"{p.riders / c:.0%}", f"{c:,.0f}")),
    ]


def matched(trains: Sequence[tuple[str, str, str]]) -> tuple[str, str, str]:
    """A chart's label's `From`, `TPH`, and `To`, from each route's:
    its trains an hour on a line of their own,
    beside its own station where they go from or to different ones."""
    # Those between the same two together, in the order they're in.
    groups: dict[tuple[str, str], list[str]] = {}
    for a, tph, b in trains:
        groups.setdefault((a, b), []).append(tph)
    ends = [[stacked(x).split("\n") for x in hop] for hop in groups]
    # A long station's name can need more lines than its routes.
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
        # In the middle, if it's every route's.
        return (
            stacked(names.pop()) if len(names) == 1 else column([h[end] for h in ends])
        )

    return station(0), column(list(groups.values())), station(1)


def by_riders(load: Load) -> float:
    return -load.peak.riders


class Layout:
    """Lays loads out as tables, naming their stops and tracks."""

    def __init__(self, names: Names, day_column: bool = False) -> None:
        self.names = names
        # With the kind of day each row is on.
        self.heads = with_day(HEADS, day_column)
        # A `table` row's `From`, `TPH`, and `To` in a chart, by its first cells.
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
        """Where and when a `table` row's load peaks, its routes
        and their trains an hour between the two stations,
        as `by_trip.md`'s charts have each route's train,
        after its line if it's a track's."""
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


def pairs_by_riders(
    rows: Sequence[Load], of: Callable[[str | Track], str]
) -> list[Load]:
    """Each route's or track's directions together, those with the most riders first."""
    top: dict[str, float] = {}
    for r in rows:
        name = of(r.of)
        top[name] = max(top.get(name, 0.0), r.peak.riders)
    return sorted(rows, key=lambda r: (-top[of(r.of)], of(r.of), by_riders(r)))


def tables(got: PeakLoads, layout: Layout) -> dict[str, list[str]]:
    """Each section's table."""
    out = {
        "By Route": layout.table("Route", pairs_by_riders(got.routes, layout.of)),
        "By Track": layout.table("Track", pairs_by_riders(got.tracks, layout.of)),
        "By Interstation": layout.table(
            "Track", sorted(got.interstations, key=by_riders)
        ),
    }
    for area in got.areas:
        way = "Into" if area.entering else "Out of"
        name = area.name[0].lower() + area.name[1:]
        name = area.name if not area.name.startswith("The ") else name
        out[title_case(f"{way} {name}")] = [
            *layout.table("Track", sorted(area.tracks, key=by_riders)),
            # Every route's, so not naming them.
            table_row(
                ALL,
                "",
                "",
                *cells(replace(area.total, routes=())),
            ),
        ]
    return out


INTRO = """\
Riders per hour are in one direction, on every train leaving one stop for the next,
over the 60 minutes with the most, starting on any quarter hour,
and the capacities are what those trains hold.
A route's or track's row in each direction is its peak load point:
where it has the most riders in an hour.
An interstation is between two stations next to each other on a track,
so an express one passes the local stations between them,
and each has a row in each direction, in its own busiest hour.
A track's trains are every route's that go over it.
Each of its routes has how many of its trains there are in that hour beside it,
an average over the days, so not always whole.

The average loads are over the whole of each route or line,
of every train leaving a stop in its **peak hour**, by the minutes to its next.
That's the 60 minutes, starting on any quarter hour,
that riders spend the most time on its trains in, in one direction:

- The **average train**'s is how full trains are, each counted alike.
- The **average rider**'s is how full riders' trains are, each rider counted alike,
  so a packed train counts for more than an empty one.
- They're in the **peak direction**, the one with that hour,
  and **both ways** together in the same hour.
- A line's express and local tracks are apart, with every route's trains on them,
  and its **other tracks** are where it doesn't have both.
  Its routes are those with at least 5%% of its trains' minutes in the hour,
  the most first.
- Riders here are an average day's of each month and day of the week,
  so days busier than others, and trains late or bunched, aren't in either average.

The capacities:

- **Guideline** is NYCT's loading guideline,
  as in its [Rail Fleet Asset Management Plan](https://bqrail.substack.com/p/nyc-transit-rail-fleet-asset-management)
  and [July 2025's tables](https://www.mta.info/document/179601):
  at the peak, as many riders as AW2 if a route's trains come every 4 minutes or less,
  and fewer the less often they come;
  otherwise about 125%% of the seats.
  The peak is 7:00 to 9:30 AM and 4:00 to 6:30 PM on weekdays,
  so an hour mostly outside them, as from 3:15 PM, is against the off-peak guideline,
  and so is every hour on a weekend.
- **AW2** is every seat taken and 3 square feet a standing rider,
  and **AW3**, a crush load, 2 square feet,
  as NYCT's newest cars' specifications have them, like the [R211's](https://web.archive.org/web/20230604084254/https://transitinnovation.org/wp-content/uploads/2019/12/R211%%20Tech%%20Spec.pdf).
  AW2 is the most the guideline ever is, as that's its room for a standing rider too,
  and what the fleet plan's own volume/capacity ratios are of.
  AW3 is worked out from AW2 and the seats.
  The older [R142](https://web.archive.org/web/20200405195752/https://transitinnovation.org/wp-content/uploads/2019/12/R142%%20Contract%%20Specification.pdf)
  and [R142A](https://web.archive.org/web/20200208062944/https://transitinnovation.org/wp-content/uploads/2019/12/R142A-Contract-Specifications.pdf)
  specifications mean something else by both:
  AW2 is as many standing as sitting, 68 or 80 riders a car, and AW3 is 182,
  about 1.5 square feet a standing rider.
  Every car here is on the newer basis, so they compare,
  but by the R142's, the A Division's %% of AW3 would be a fifth less.
- Each route's trains are as in NYCT's November 2025 car assignments,
  with what's changed by these dates (`peak_loads.json5`). A car holds:

%s
"""


# An average's share of each kind of capacity, in its table's order of columns.
KINDS = ["% of AW2", "% of Guideline", "% of AW3"]
AVERAGE_HEADS = [
    *(f"Average {who}, {kind}" for kind in KINDS for who in ("Rider", "Train")),
    *(f"Both Ways: Average {who}, {KINDS[0]}" for who in ("Rider", "Train")),
]


def shares(sums: Sums) -> list[tuple[float, float]]:
    """The average rider's and train's of each of `KINDS`."""
    return [
        (sums.average_rider(kind), sums.average_train(kind))
        for kind in (sums.aw2, sums.guideline, sums.aw3)
    ]


def average_table(head: str, rows: Sequence[Average]) -> list[str]:
    """Those whose average rider's train is fullest first, then all together."""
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
                hour_from(r.quarter),
                ",".join(r.routes),
                *percents(r.peak_direction, r.both),
            )
            for r in ranked
        ),
        table_row(ALL_AVERAGE, *([""] * day_column), "", "", *percents(peak, both)),
    ]


def average_label(row: Mapping[str, str]) -> dict[str, str]:
    """An `average_table` row's route, or line and its routes, and its peak hour."""
    of = ("Line", "Routes") if "Line" in row else ("Route",)
    return {h: row[h] for h in of} | {"Peak Hour": day_hour(row)}


def average_charts(
    markdown_out: Path | None, section: str, table: list[str], subtitle: str
) -> list[tuple[str, str, str]]:
    """An average section's charts: in the peak direction, and both ways."""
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
    # There are none if the report isn't to a file.
    return [
        (summary, title, file)
        for (summary, *_), (title, file) in zip(ways, saved, strict=False)
    ]


# What each of `section_charts`' is under, to tell them apart when closed.
CHART_SUMMARIES = (
    "Chart by Ridership",
    "Chart by Capacity",
    "Chart by % of Capacity",
)


def section_charts(
    markdown_out: Path | None,
    section: str,
    table: list[str],
    subtitle: str,
    label: Callable[[Mapping[str, str]], Mapping[str, str]],
) -> list[tuple[str, str, str]]:
    """A section's charts, each one's summary, title, and file,
    saved beside the report by `save_charts`:
    by riders, by capacity, and by how full of its capacity each is."""
    slug, title = {
        "By Route": ("routes", "Each Route's Peak Load Point, Each Way"),
        "By Track": ("tracks", "Each Track's Peak Load Point, Each Way"),
        "By Interstation": (
            "interstations",
            "Each Interstation's Peak Load, Each Way",
        ),
    }.get(section, (slugged(section), f"{section}, by Track"))
    # An area's total is many times any of its tracks, so it's not a bar with them.
    rows = [row for row in table if not row.startswith(f"| {ALL} |")]
    note = ""
    for row in table[len(rows) :]:
        total = dict(zip(chart_cells(table[0]), chart_cells(row), strict=True))
        note += (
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
        note,
        label=label,
        align=align,
        shares={"AW2": "% of AW2", "Guideline": "% of Guideline"},
        # Each capacity's is as in the other chart.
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
        note,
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
        note,
        label=label,
        align=align,
        colors=(2, 1, 3),
    )
    saved = save_charts(markdown_out, rows, 1, subtitle, [chart, capacity, full])
    # There are none if the report isn't to a file.
    return [
        (summary, title, file)
        for summary, (title, file) in zip(CHART_SUMMARIES, saved, strict=False)
    ]


def slugged(section: str) -> str:
    """`Into Midtown (34 St to 59 St)` as `into-midtown`, for a file name."""
    return section.partition(" (")[0].lower().replace("'", "").replace(" ", "-")


@dataclass(frozen=True, slots=True)
class Found:
    """What a page is of: one kind of day's, or the highest of several's."""

    peaks: PeakLoads
    routes: list[Average]
    lines: list[Average]


def found_on(day: DayType, over: Dates, tracks: Tracks, config: Config) -> Found:
    # Every hour of a weekend is against the off-peak guideline.
    config = replace(config, peak_periods=[]) if day.weekend else config
    return Found(
        loads(train_rows(over), tracks, config, over.days),
        *averages(hop_rows(over), tracks, config),
    )


def highest(by_day: Mapping[DayType, Found]) -> Found:
    return Found(
        highest_loads({day: found.peaks for day, found in by_day.items()}),
        highest_averages({day: found.routes for day, found in by_day.items()}),
        highest_averages({day: found.lines for day, found in by_day.items()}),
    )


# The highest's section comparing the kinds of day it's of.
BY_DAY = "By Day"
BY_DAY_HEADS = ["Peak Hour", "Riders per Hour", "% of AW2"]


def by_day_table(by_day: Mapping[DayType, Found]) -> list[str]:
    """Each route's peak load on each kind of day, the most riders first."""
    peaks: dict[str, dict[DayType, Peak]] = {}
    for day, found in by_day.items():
        for x in found.peaks.routes:
            assert isinstance(x.of, str)
            days = peaks.setdefault(x.of, {})
            if day not in days or x.peak.riders > days[day].riders:
                days[day] = x.peak

    def on(p: Peak | None) -> list[str]:
        if p is None:
            return [""] * len(BY_DAY_HEADS)
        return [
            hour_from(p.quarter),
            f"{p.riders:,.0f}",
            f"{p.riders / p.capacity.aw2:.0%}",
        ]

    heads = ["Route", *(f"{day.title}: {h}" for day in by_day for h in BY_DAY_HEADS)]
    ranked = sorted(
        peaks.items(), key=lambda x: (-max(p.riders for p in x[1].values()), x[0])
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
    markdown_out: Path | None, table: list[str], subtitle: str, days: Sequence[DayType]
) -> list[tuple[str, str, str]]:
    names = [day.title for day in days]
    kinds = [
        ("Chart by Ridership", "by-day", "", "Riders per Hour"),
        ("Chart by % of Capacity", "by-day-full", ", by % of Capacity", "% of AW2"),
    ]
    charts = [
        Chart(
            slug,
            f"Each Route's Peak Load by Day{of}",
            [f"{name}: {column}" for name in names],
            names,
            column,
            colors=(0, 1, 2),
        )
        for _, slug, of, column in kinds
    ]
    saved = save_charts(markdown_out, table, 1, subtitle, charts)
    # There are none if the report isn't to a file.
    return [
        (summary, title, file)
        for (summary, *_), (title, file) in zip(kinds, saved, strict=False)
    ]


def day_out(markdown_out: Path, day: DayType | None) -> Path:
    """Where a kind of day's report goes: in its folder beside the highest's."""
    if day is None:
        return markdown_out
    return markdown_out.parent / day.slug / markdown_out.name


def day_links(day: DayType | None, name: str) -> str:
    """Links between the reports of each kind of day, from `day`'s."""
    up = "" if day is None else "../"
    pages = [("Highest", None, f"{up}{name}")]
    pages += [(d.title, d, f"{up}{d.slug}/{name}") for d in DAY_TYPES]
    return " | ".join(
        f"**{title}**" if d == day else f"[{title}]({link})" for title, d, link in pages
    )


@dataclass(frozen=True, slots=True)
class Pages:
    """What every kind of day's report shares."""

    names: Names
    config: Config
    # The dates routed, each one's day of the week, and how many days it stands for.
    dates: Sequence[tuple[str, str, int]]
    fare_evasion: bool
    produced_by: str
    # Whether there's a report for each kind of day, to link to.
    each_day: bool

    def write(
        self,
        found: Found,
        day: DayType | None,
        by_day: Mapping[DayType, Found],
        markdown_out: Path | None,
    ) -> None:
        """`day`'s report, or without one, that of the highest of `by_day`'s."""
        out = markdown_out and day_out(markdown_out, day)
        if out:
            out.parent.mkdir(exist_ok=True)
        of = [day] if day else list(by_day)
        dates = sorted(
            date for date, name, _ in self.dates if any(name in d.days for d in of)
        )
        evaders = " with fare evaders" if self.fare_evasion else ""
        one = len(dates) == 1
        span = dates[0] if one else f"{dates[0]} to {dates[-1]}"
        days = listed(
            [d.count(sum(n for _, name, n in self.dates if name in d.days)) for d in of]
        )
        if day:
            subtitle = f"Average {day.name}{evaders}, {span}"
            riders = f"Average {day.name} riders{evaders}"
        else:
            average = "the highest of an average " + listed([f"{d.name}'s" for d in of])
            subtitle = f"{average[0].upper()}{average[1:]}{evaders}, {span}"
            riders = f"Riders{evaders}, each load {average}"

        layout = Layout(self.names, day_column=day is None)
        averaged = {
            "Average Load by Route": average_table("Route", found.routes),
            "Average Load by Line": average_table("Line", found.lines),
        }
        peaks = tables(found.peaks, layout)
        charts = {
            section: average_charts(out, section, table, subtitle)
            for section, table in averaged.items()
        } | {
            section: section_charts(out, section, table, subtitle, layout.peak_label)
            for section, table in peaks.items()
        }
        # The averages are between the whole system's peaks and the areas'.
        system = ("By Route", "By Track", "By Interstation")
        sections = {s: peaks[s] for s in system} | averaged
        if day is None:
            sections[BY_DAY] = by_day_table(by_day)
            charts[BY_DAY] = by_day_charts(
                out,
                sections[BY_DAY],
                f"Average {listed([d.name for d in of])}{evaders}, {span}",
                of,
            )
        sections |= peaks
        got = found.peaks
        report = [
            f"# Peak Loads{f' on {title_case(day.several)}' if day else ''}",
            "",
            *(
                [day_links(day, markdown_out.name), ""]
                if self.each_day and markdown_out
                else []
            ),
            f"{riders}, over {days} {'as on' if one else 'from'} {span} "
            "(as `raptor assign-range` routes them).",
            *(INTRO % "\n".join(self.per_car())).splitlines(),
            "",
            f"({got.off_lines / got.trips:.1%}) {got.off_lines:,.0f} of the trains' "
            f"{got.trips:,.0f} runs between two stops a day "
            "are on no track in `lines.json5`, as on some reroutes, so on none here.",
            "",
            f"Produced by `{self.produced_by}`.",
            *(
                line
                for title, table in sections.items()
                for line in (
                    "",
                    *collapsible_section(
                        title,
                        "\n".join(
                            [
                                *table,
                                *(
                                    x
                                    for summary, chart, file in charts[title]
                                    for x in (
                                        "",
                                        *collapsible_chart(chart, file, summary),
                                    )
                                ),
                            ]
                        ),
                        # Closed, as there are many, to find one by its heading.
                        opened=not out,
                    ),
                )
            ),
        ]
        write("\n".join(report) + "\n", out)

    def per_car(self) -> list[str]:
        # Open, unlike the others, as it's short and has no chart.
        lines = [
            details(opened=True),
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
        Option(help="Count fare evaders too: riders over 1 less the evasion rate"),
    ] = True,
    lines: Annotated[Path, Option(help="The lines' tracks")] = DEFAULT_LINES,
    month: Annotated[
        str | None,
        Option(help="Route only this month's dates, YYYY-MM, not all the reports'"),
    ] = None,
    each_day: Annotated[
        bool,
        Option(
            help="Write each kind of day's too, weekdays', weekends', "
            "and each day of the week's, in folders beside --markdown-out"
        ),
    ] = False,
    markdown_out: Annotated[
        Path | None, Option(help="Write the report here, not to stdout")
    ] = None,
) -> None:
    """Each route's and track's peak load point, each interstation's peak load,
    and loads into and out of Manhattan, its core, and Midtown,
    against guideline, AW2, and AW3 capacity,
    on whichever of an average weekday, Saturday, or Sunday each is highest."""
    # Here, not at the top: `builds` imports `platforms`,
    # which imports this package.
    from mta_od_data.builds import report_dates, routed

    if each_day and markdown_out is None:
        raise BadParameter("needs --markdown-out", param_hint="--each-day")
    start, end = report_dates(month)
    manifest = routed(start=start, end=end, weekends=True)
    evasion = None
    if fare_evasion:
        # Trains past midnight on the last date are on the next.
        evasion = filled(load_fare_evasion(None), end + timedelta(days=1))
    load_trip_stops(manifest, evasion)
    load_hops()
    config = load_config(on=end)
    tracks = Tracks(lines, config)
    dates = [
        (row["date"], row["day_of_week"], int(row["days"]))
        for row in read_manifest(manifest)
    ]
    found: dict[DayType, Found] = {}
    for day in DAY_TYPES if each_day else HIGHEST_OF:
        on = [(i, n) for i, (_, name, n) in enumerate(dates) if name in day.days]
        over = Dates(tuple(i for i, _ in on), sum(n for _, n in on))
        found[day] = found_on(day, over, tracks, config)
    pages = Pages(
        load_names(DEFAULT_STATIONS, DEFAULT_COMPLEXES),
        config,
        dates,
        fare_evasion,
        str(produced_by(ctx)),
        each_day,
    )
    compared = {day: found[day] for day in HIGHEST_OF}
    pages.write(highest(compared), None, compared, markdown_out)
    if each_day:
        for day, each in found.items():
            pages.write(each, day, compared, markdown_out)
