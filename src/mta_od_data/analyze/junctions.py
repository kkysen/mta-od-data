"""How many riders go through the junctions involved in deinterlining,
and ride the routes through them,
as routed by `mta-od-data raptor assign-range`.

A rider goes through a junction if a train they're on runs over one of its tracks,
from the last stop before the junction to the first stop after it,
whether or not the train stops at either.
Each rider counts once per junction and once per group of routes,
however many of its trains they ride.
So these are all the riders on the trains there,
not only those getting on or off nearby.

This routes `YEAR`, the latest year with a timetable for all its OD data,
through the last month released.
Each date is weighted by its `days` in the manifest, to give an average weekday.
The OD data leaves out fare evaders,
so riders are also counted with them included,
as `ridership --fare-evasion` counts them.
`junctions_compute.py` does the calculations.
"""

import sys
from pathlib import Path
from typing import Annotated

from typer import Context, Option, Typer

from mta_od_data.analyze.common import DAY_TYPE_PRESETS, DayCoverage, DayType
from mta_od_data.analyze.junctions_compute import (
    JUNCTIONS,
    ROUTES,
    Counted,
    count,
    group_name,
)
from mta_od_data.analyze.markdown import published, table_row, table_rule
from mta_od_data.analyze.path_riders import load_fare_evasion
from mta_od_data.downloads import od_parquet
from mta_od_data.invocation import produced_by
from mta_od_data.prepare import od_parquet as year_parquet

app = Typer()

YEAR = 2026
ROUTES_THROUGH = "DeKalb Junction"


def total(by_month: dict[str, Counted]) -> Counted:
    out = Counted()
    for counted in by_month.values():
        out.days += counted.days
        for name, riders in counted.groups.items():
            out.groups[name].paid += riders.paid
            out.groups[name].all += riders.all
    return out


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
            "## Through Each Junction",
            "",
            *_tables(by_month, "Junction", [j.name for j in JUNCTIONS]),
            f"## On the Routes Through {ROUTES_THROUGH}",
            "",
            "These count riders anywhere on these routes, not only those going "
            "through the junction. A rider who uses more than one of the routes "
            "counts once in the first row.",
            "",
            *_tables(by_month, "On", [group_name(routes) for routes in ROUTES]),
        ]
    )


@app.command()
def junctions(
    ctx: Context,
    month: Annotated[
        str | None,
        Option(help=f"Route only this month (YYYY-MM), not all of {YEAR}"),
    ] = None,
    markdown_out: Annotated[Path | None, Option(help="The report")] = None,
) -> None:
    """Riders through the junctions involved in deinterlining,
    and on the routes through DeKalb Junction, on an average weekday."""
    # Imported here to avoid a cycle: `builds` imports `scale_od`,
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
    by_month = count(routed(start=start, end=end, hourly=False))
    report = render_markdown(by_month)
    print(report)
    if markdown_out:
        latest_year, latest_quarter = max(load_fare_evasion(None).rates)
        unpublished = (end.year, (end.month - 1) // 3 + 1) > (
            latest_year,
            latest_quarter,
        )
        preamble = [
            "# Riders Through Junctions",
            "",
            "Riders on trains through the deinterlining junctions, and on the "
            "routes through DeKalb Junction, on an average weekday "
            f"({min(by_month)} to {max(by_month)}). Everyone on a train counts, "
            "wherever they get on or off. [How to read this](#how-to-read-this).",
            "",
        ]
        how_to_read = [
            "## How to Read This",
            "",
            "- **Through a junction**: on a train that runs over one of its "
            "tracks. Each rider counts once per junction.",
            "- **`Riders`**: paid riders only, as the OD (origin-destination) "
            "data counts them.",
            "- **`With evaders`**: `Riders` divided by 1 minus the MTA's fare "
            "evasion rate for each date's quarter"
            + (
                f". Dates after {latest_year} Q{latest_quarter}, the latest "
                "quarter published, use its rate."
                if unpublished
                else "."
            ),
            "",
            f"Routed by `assign-range` over {total(by_month).days} weekdays.",
            "",
            f"Produced by `{produced_by(ctx)}`.",
            "",
        ]
        report = "\n".join([*preamble, report, *how_to_read])
        markdown_out.write_text(published(report, opened=True))
        print(f"wrote {markdown_out}", file=sys.stderr)
