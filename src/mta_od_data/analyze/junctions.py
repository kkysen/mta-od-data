"""How many riders go through the junctions that deinterlining is about,
and ride the routes through them, by `mta-od-data raptor assign-range`'s routing.

A rider goes through a junction if a train they're on runs over one of its tracks:
from the last stop before it to the first after it, whether or not it stops at either.
Each rider counts once per junction and once per group of routes,
however many of its trains they ride.
So these are riders on the trains there, not only ones getting on or off nearby.

Routes the latest year with a timetable for all its OD data (`YEAR`),
through the last month released.
Each date counts by its manifest's `days`, as an average weekday.
The OD data leaves out fare evaders, so riders are also counted with them,
as `ridership --fare-evasion` counts them.
"""

import sys
from calendar import monthrange
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Annotated

from typer import Context, Option, Typer

from mta_od_data.analyze.common import (
    DAY_TYPE_PRESETS,
    DayCoverage,
    DayType,
    connection,
)
from mta_od_data.analyze.markdown import table_row, table_rule
from mta_od_data.analyze.path_riders import (
    Counting,
    filled,
    load_fare_evasion,
    load_path_riders,
    read_manifest,
)
from mta_od_data.downloads import od_parquet
from mta_od_data.invocation import produced_by
from mta_od_data.prepare import od_parquet as year_parquet

app = Typer()

YEAR = 2026


@dataclass(frozen=True, slots=True)
class Junction:
    name: str
    # Its tracks, each as the stops on either side of it, by GTFS stop ID.
    tracks: tuple[tuple[str, str], ...]


JUNCTIONS = [
    Junction(
        "36 St, Queens (E,F,M,R)",
        # Queens Plaza and 21 St-Queensbridge, to 36 St and Roosevelt Av.
        (("G21", "G20"), ("G21", "G14"), ("B04", "G20"), ("B04", "G14")),
    ),
    Junction(
        "DeKalb Av (B,D,N,Q)",
        # Canal St and Grand St, over the bridge, to DeKalb Av and Atlantic Av.
        (("Q01", "R30"), ("Q01", "R31"), ("D22", "R30"), ("D22", "R31")),
    ),
    Junction(
        "Nostrand Av (2,3,4,5)",
        # Franklin Av to President St, on the Nostrand Av Line, and to Nostrand Av
        # and, express, Crown Hts-Utica Av, on Eastern Pkwy.
        (("239", "241"), ("239", "248"), ("239", "250")),
    ),
]
# Riders on any of each, and on each alone.
ROUTES = [("B", "D", "N", "Q"), ("B",), ("D",), ("N",), ("Q",)]
ROUTES_THROUGH = "DeKalb Av"


def group_name(routes: Sequence[str]) -> str:
    return ", ".join([*routes[:-1], f"or {routes[-1]}"] if routes[1:] else routes)


@dataclass(slots=True)
class Riders:
    """Rider-days, paid and with evaders, of the dates added."""

    paid: float = 0.0
    all: float = 0.0


@dataclass(slots=True)
class Counted:
    """`groups`' riders over `days` weekdays."""

    days: int = 0
    groups: defaultdict[str, Riders] = field(
        default_factory=lambda: defaultdict(Riders)
    )

    def average(self, group: str) -> Riders:
        riders = self.groups[group]
        return Riders(riders.paid / self.days, riders.all / self.days)


# Each junction's and group of routes' legs, by number, of `load_legs`' `leg_stops`.
LEG_GROUPS = """
    WITH rides AS (
        SELECT leg, route::VARCHAR AS route, stops::VARCHAR[] AS stops
        FROM leg_stops WHERE route::VARCHAR != 'walk'
    ),
    steps AS (
        SELECT leg, unnest(stops[:-2]) AS a, unnest(stops[2:]) AS b FROM rides
    )
    SELECT leg, name FROM steps JOIN tracks USING (a, b)
    UNION
    SELECT leg, name FROM rides JOIN routes USING (route)
"""


def group_tables() -> None:
    """Each junction's tracks, both ways, and each group's routes, as temp tables."""
    db = connection()
    db.execute(
        "CREATE OR REPLACE TEMP TABLE tracks (name VARCHAR, a VARCHAR, b VARCHAR)"
    )
    db.executemany(
        "INSERT INTO tracks VALUES (?, ?, ?)",
        [
            (j.name, *ends)
            for j in JUNCTIONS
            for a, b in j.tracks
            for ends in ((a, b), (b, a))
        ],
    )
    db.execute("CREATE OR REPLACE TEMP TABLE routes (name VARCHAR, route VARCHAR)")
    db.executemany(
        "INSERT INTO routes VALUES (?, ?)",
        [(group_name(routes), route) for routes in ROUTES for route in routes],
    )


def count(manifest: Path) -> dict[str, Counted]:
    """`manifest`'s riders by month, `YYYY-MM`."""
    # Here, not at the top: `ridership` imports `analyze.common`, and so this package.
    from mta_od_data.ridership.compute import by_label, load_legs

    by_month: defaultdict[str, list[dict[str, str]]] = defaultdict(list)
    for row in read_manifest(manifest):
        by_month[row["date"][:7]].append(row)
    last = date.fromisoformat(f"{max(by_month)}-01")
    evasion = filled(load_fare_evasion(None), _month_end(last))
    group_tables()
    counted: dict[str, Counted] = {}
    for month, rows in by_month.items():
        riders = load_path_riders(
            manifest, [Counting(), Counting(evasion=evasion)], rows
        )
        load_legs(riders)
        # Each path once per group, however many of its legs are in it.
        groups = {
            name: Riders(paid * riders.days, every * riders.days)
            for name, paid, every in by_label(riders, LEG_GROUPS)
        }
        counted[month] = Counted(riders.days, defaultdict(Riders, groups))
    return counted


def total(by_month: dict[str, Counted]) -> Counted:
    out = Counted()
    for counted in by_month.values():
        out.days += counted.days
        for name, riders in counted.groups.items():
            out.groups[name].paid += riders.paid
            out.groups[name].all += riders.all
    return out


def _month_end(day: date) -> date:
    return day.replace(day=monthrange(day.year, day.month)[1])


def _tables(by_month: dict[str, Counted], first: str, names: list[str]) -> list[str]:
    every = total(by_month)
    lines = [
        f"| {first} | Riders | With evaders |",
        table_rule("lrr"),
        *(
            table_row(name, f"{riders.paid:,.0f}", f"{riders.all:,.0f}")
            for name in names
            for riders in [every.average(name)]
        ),
        "",
    ]
    if len(by_month) > 1:
        lines += [
            "By month, without evaders:",
            "",
            table_row("Month", "Weekdays", *names),
            table_rule("lr" + "r" * len(names)),
            *(
                table_row(
                    month,
                    str(counted.days),
                    *(f"{counted.average(name).paid:,.0f}" for name in names),
                )
                for month, counted in sorted(by_month.items())
            ),
            "",
        ]
    return lines


def render_markdown(by_month: dict[str, Counted]) -> str:
    return "\n".join(
        [
            "## Through each junction",
            "",
            *_tables(by_month, "Junction", [j.name for j in JUNCTIONS]),
            f"## On the routes through {ROUTES_THROUGH}",
            "",
            "Anywhere on them, not only through the junction. "
            "Riders on more than one of them count once in the first row.",
            "",
            *_tables(by_month, "On", [group_name(routes) for routes in ROUTES]),
        ]
    )


@app.command()
def junctions(
    ctx: Context,
    month: Annotated[
        str | None,
        Option(help=f"Route only this month, YYYY-MM, not all of {YEAR}'s"),
    ] = None,
    markdown_out: Annotated[Path | None, Option(help="The report")] = None,
) -> None:
    """Riders through the junctions deinterlining is about,
    and on the routes through DeKalb Av, on an average weekday."""
    # Here, not at the top: `builds` imports `scale_od`,
    # which imports `analyze.common`, and so this package.
    from mta_od_data.builds import report_dates, routed

    if month is None:
        weekdays = DAY_TYPE_PRESETS[DayType.WEEKDAY] or []
        coverage = DayCoverage.query(
            od_parquet(year_parquet(YEAR)),
            f'"Day of Week" IN ({", ".join("?" for _ in weekdays)})',
            list(weekdays),
        )
        start, _ = report_dates(coverage.first_month)
        _, end = report_dates(coverage.last_month)
    else:
        start, end = report_dates(month)
    by_month = count(routed(start=start, end=end))
    report = render_markdown(by_month)
    print(report)
    if markdown_out:
        latest_year, latest_quarter = max(load_fare_evasion(None).rates)
        unpublished = (end.year, (end.month - 1) // 3 + 1) > (
            latest_year,
            latest_quarter,
        )
        preamble = [
            "# Riders through junctions",
            "",
            "Riders on trains through the junctions deinterlining is about, "
            "and on the routes through DeKalb Av, on an average weekday "
            f"({total(by_month).days} weekdays, {min(by_month)} to {max(by_month)}, "
            "as `assign-range` routes them). "
            "Everyone on a train over the junction's tracks counts, once each, "
            "whether or not they get on or off nearby.",
            "",
            "The OD data is of paid riders. "
            "`With evaders` divides them by 1 less the MTA's fare evasion rate "
            "in each date's quarter"
            + (
                f", or {latest_year} Q{latest_quarter}'s, the latest published, "
                "in those after it."
                if unpublished
                else "."
            ),
            "",
            f"Produced by `{produced_by(ctx)}`.",
            "",
        ]
        markdown_out.write_text("\n".join([*preamble, ""]) + report)
        print(f"wrote {markdown_out}", file=sys.stderr)
