"""`mta-od-data ntd`: compares our trips, passenger-miles, and train-miles
with what the MTA reports to the National Transit Database (`ntd.json5`)."""

from calendar import month_name, monthrange
from collections.abc import Sequence
from datetime import date
from pathlib import Path
from typing import Annotated, Literal, TypedDict

import json5
from typer import BadParameter, Context, Option, Typer

from mta_od_data.analyze.markdown import published, table_row, table_rule
from mta_od_data.downloads import archived_feeds, gtfs_feeds
from mta_od_data.invocation import produced_by
from mta_od_data.ridership.usage import Use, date_uses

app = Typer()

NTD = Path(__file__).with_name("ntd.json5")

type Kind = Literal["weekday", "saturday", "sunday"]
type Measure = Literal["trips", "passenger_miles", "train_miles"]

MEASURES: dict[Measure, str] = {
    "trips": "Unlinked Trips",
    "passenger_miles": "Passenger-Miles",
    "train_miles": "Train-Miles",
}
KINDS: list[Kind] = ["weekday", "saturday", "sunday"]


class Amounts(TypedDict):
    trips: int
    passenger_miles: int
    train_miles: int


class Annual(TypedDict):
    total: Amounts
    weekday: Amounts
    saturday: Amounts
    sunday: Amounts


class Costs(TypedDict):
    """A year's operating expenses, in dollars, by the NTD's functions."""

    vehicle_operations: int
    vehicle_maintenance: int
    facility_maintenance: int
    general_administration: int


class Ntd(TypedDict):
    # Keyed by month, `YYYY-MM`.
    monthly_trips: dict[str, int]
    # Keyed by year.
    annual: dict[str, Annual]
    costs: dict[str, Costs]


def load_ntd(path: Path = NTD) -> Ntd:
    return json5.loads(path.read_text(), allow_duplicate_keys=False)


def kind_of(day: date) -> Kind:
    match day.weekday():
        case 5:
            return "saturday"
        case 6:
            return "sunday"
        case _:
            return "weekday"


def amount(uses: Sequence[Use], measure: Measure) -> float:
    match measure:
        case "trips":
            return sum(u.trips for u in uses)
        case "passenger_miles":
            return sum(u.passenger_miles for u in uses)
        case "train_miles":
            return sum(u.train_miles for u in uses)


def compared(ours: float, theirs: float) -> list[str]:
    """The cells for our number, the NTD's, and how far ours is from it."""
    off = f"{ours / theirs - 1:+.1%}".replace("-", "−")
    return [f"{ours:,.0f}", f"{theirs:,.0f}", off]


def table(head: str, rows: Sequence[tuple[str, float, float]]) -> list[str]:
    return [
        table_row(head, "Ours", "NTD", "Difference"),
        table_rule("lrrr"),
        *(table_row(name, *compared(ours, ntd)) for name, ours, ntd in rows),
        "",
    ]


def month_rows(uses: Sequence[Use], ntd: Ntd) -> list[tuple[str, float, float]]:
    """Each whole month's trips, ours and the NTD's."""
    rows: list[tuple[str, float, float]] = []
    for year, month in sorted({(u.day.year, u.day.month) for u in uses}):
        of = [u for u in uses if (u.day.year, u.day.month) == (year, month)]
        if sum(u.days for u in of) == monthrange(year, month)[1]:
            theirs = ntd["monthly_trips"][f"{year}-{month:02}"]
            rows.append((f"{month_name[month]} {year}", amount(of, "trips"), theirs))
    return rows


def per_day(uses: Sequence[Use], measure: Measure) -> float:
    return amount(uses, measure) / sum(u.days for u in uses)


def day_kinds(uses: Sequence[Use]) -> dict[Kind, list[Use]]:
    return {kind: [u for u in uses if kind_of(u.day) == kind] for kind in KINDS}


def average_days(uses: Sequence[Use]) -> list[str]:
    """Our average days alone, as the NTD only has them for whole years."""
    rows = {"All Days": uses} | {
        kind.capitalize(): of for kind, of in day_kinds(uses).items()
    }
    return [
        table_row("Day", *MEASURES.values()),
        table_rule("lrrr"),
        *(
            table_row(name, *(f"{per_day(of, m):,.0f}" for m in MEASURES))
            for name, of in rows.items()
        ),
        "",
    ]


def report(uses: Sequence[Use], ntd: Ntd, command: str, span: str) -> str:
    months = month_rows(uses, ntd)
    ours = sum(row[1] for row in months)
    theirs = sum(row[2] for row in months)
    off = f"{abs(ours / theirs - 1):.1%} {'more' if ours > theirs else 'fewer'}"
    year = str(uses[0].day.year)
    annual = ntd["annual"].get(year)
    whole_year = len(months) == 12
    lines = [
        "# Ridership Compared With the National Transit Database",
        "",
        "How our routed riders compare with what the MTA reports "
        "to the National Transit Database (NTD), "
        f"from {span}. "
        f"We count {off} unlinked trips than it does. "
        "[How to read this](#how-to-read-this).",
        "",
    ]
    if annual and whole_year:
        lines += [
            f"## All of {year}",
            "",
            *table(
                "Measure",
                [
                    (name, amount(uses, m), annual["total"][m])
                    for m, name in MEASURES.items()
                ],
            ),
        ]
    lines += ["## Unlinked Trips by Month", "", *table("Month", months)]
    lines += ["## Average Day", ""]
    if annual and whole_year:
        days = sum(u.days for u in uses)
        for m, name in MEASURES.items():
            rows = [("All Days", per_day(uses, m), annual["total"][m] / days)]
            for kind, of in day_kinds(uses).items():
                rows.append((kind.capitalize(), per_day(of, m), annual[kind][m]))
            lines += [f"### {name}", "", *table("Day", rows)]
    else:
        lines += average_days(uses)
    lines += [
        "## How to Read This",
        "",
        "- **Unlinked trips** are rides on one train each, "
        "so a journey with a transfer has two.",
        "- **Passenger-miles** are how far all the riders ride, "
        "and **train-miles** how far all the trains run.",
        "- Train-miles come only from the timetable, not from any riders, "
        "so they check our GTFS and track lengths, not our routing.",
        "- Ours include fare evaders, and leave out the Staten Island Railway, "
        "which the NTD counts separately.",
        "- Our trains run the regular timetable, "
        "without planned work or canceled trains.",
        *(
            ["- The NTD's average weekday leaves out holidays. Ours doesn't."]
            if annual and whole_year
            else [
                "- The NTD only publishes averages by kind of day for whole years, "
                'so the "Average Day" table has nothing to compare with '
                "and shows only our numbers. "
                "Our weekday average includes holidays."
            ]
        ),
        "- The two aren't fully independent. "
        "The NTD's numbers, the OD data, and the fare evasion rates "
        "all come from the MTA, so they can share its mistakes.",
        "",
        "The NTD's numbers, and where they're from, are in `ntd.json5`.",
        "",
        f"Produced by `{command}`",
        "",
    ]
    return "\n".join(lines)


@app.command("ntd")
def compare_ntd(
    ctx: Context,
    month: Annotated[
        str | None,
        Option(help="Route only the dates in this month (YYYY-MM)"),
    ] = None,
    full_year: Annotated[
        bool,
        Option(
            help="Cover all of 2025, also routing January 1 to August 10 "
            "on feeds from the Internet Archive"
        ),
    ] = False,
    markdown_out: Annotated[
        Path | None, Option(help="Write the report here, not to stdout")
    ] = None,
) -> None:
    """Compare our unlinked trips, passenger-miles, and train-miles
    with the National Transit Database's."""
    # Imported here, not at the top, because `builds` imports `platforms`,
    # which imports this package.
    from mta_od_data.builds import REPORT_FROM, report_dates, routed

    if month and full_year:
        raise BadParameter("can't be used with --month", param_hint="--full-year")
    start, end = report_dates(month)
    uses = date_uses(routed(start=start, end=end, weekends=True), gtfs_feeds())
    if full_year:
        start = date(REPORT_FROM.year, 1, 1)
        feeds = archived_feeds()
        early = routed(
            start=start,
            end=date.fromordinal(REPORT_FROM.toordinal() - 1),
            hourly=False,
            weekends=True,
            feeds=feeds,
        )
        uses = [*date_uses(early, feeds), *uses]
    text = report(uses, load_ntd(), str(produced_by(ctx)), f"{start} to {end}")
    if markdown_out is None:
        print(text, end="")
    else:
        # It has no charts, so its tables start open.
        markdown_out.write_text(published(text, opened=True))
        print(f"Wrote {markdown_out}")
