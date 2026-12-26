"""`mta-od-data operating-cost`: divides the subway's yearly operating cost,
as reported to the National Transit Database (`ntd.json5`), between the routes,
and compares each route's with how far its riders ride."""

from collections import defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated

from typer import Context, Option, Typer

from mta_od_data.analyze.markdown import (
    collapsible_chart,
    published,
    table_row,
    table_rule,
)
from mta_od_data.downloads import gtfs_feeds
from mta_od_data.invocation import produced_by
from mta_od_data.ridership import DEFAULT_LINES, save_charts
from mta_od_data.ridership.charts import Chart
from mta_od_data.ridership.compute import load_train_lengths
from mta_od_data.ridership.intensity_compute import Passed, passed
from mta_od_data.ridership.ntd import Costs, load_ntd

app = Typer()

KM_PER_MILE = 1.609344

ALL_PER_MILE = "Per Passenger-Mile ($)"
TRAINS_PER_MILE = "Trains Only, per Passenger-Mile ($)"
TOTAL = "Total ($M)"
HEADS = [
    ALL_PER_MILE,
    TRAINS_PER_MILE,
    "Per Passenger-km ($)",
    "Per Unlinked Trip ($)",
    "Per Train-Mile ($)",
    TOTAL,
    "Running Trains ($M)",
    "Maintaining Trains ($M)",
    "Track and Stations ($M)",
    "Administration ($M)",
]


@dataclass(frozen=True, slots=True)
class Use:
    """What a route's share of each cost depends on, over a routing run."""

    trips: float
    passenger_miles: float
    train_miles: float
    train_minutes: float
    # Train-miles times each train's length in feet.
    foot_miles: float
    # Its share of the miles of track, sharing each by the trains on it.
    track_miles: float


@dataclass(frozen=True, slots=True)
class Cost:
    """A route's share of each of the NTD's kinds of operating cost, in dollars."""

    running: float
    maintaining: float
    facilities: float
    administration: float

    @property
    def trains(self) -> float:
        return self.running + self.maintaining

    @property
    def total(self) -> float:
        return self.trains + self.facilities + self.administration


def total(costs: Costs) -> int:
    return (
        costs["vehicle_operations"]
        + costs["vehicle_maintenance"]
        + costs["facility_maintenance"]
        + costs["general_administration"]
    )


def uses(run: Passed, train_lengths: Mapping[str, float]) -> dict[str, Use]:
    track_miles: defaultdict[str, float] = defaultdict(float)
    for segments in run.track_trains.values():
        for segment, trains in segments.items():
            for route, n in trains.items():
                track_miles[route] += run.lengths[segment] * n / sum(trains.values())
    out = {}
    for route, passing in run.routes.items():
        train_miles = sum(p.trains * run.lengths[s] for s, p in passing.items())
        out[route] = Use(
            sum(run.trips[route].values()),
            sum(p.riders * run.lengths[s] for s, p in passing.items()),
            train_miles,
            run.train_minutes[route],
            train_miles * train_lengths[route],
            track_miles[route],
        )
    return out


def divided(costs: Costs, used: Mapping[str, Use]) -> dict[str, Cost]:
    """Each route's share of `costs`."""
    minutes = sum(u.train_minutes for u in used.values())
    foot_miles = sum(u.foot_miles for u in used.values())
    track_miles = sum(u.track_miles for u in used.values())
    direct = total(costs) - costs["general_administration"]
    out = {}
    for route, u in used.items():
        running = costs["vehicle_operations"] * u.train_minutes / minutes
        maintaining = costs["vehicle_maintenance"] * u.foot_miles / foot_miles
        facilities = costs["facility_maintenance"] * u.track_miles / track_miles
        out[route] = Cost(
            running,
            maintaining,
            facilities,
            costs["general_administration"]
            * (running + maintaining + facilities)
            / direct,
        )
    return out


def summed(costs: Sequence[Cost]) -> Cost:
    return Cost(
        sum(c.running for c in costs),
        sum(c.maintaining for c in costs),
        sum(c.facilities for c in costs),
        sum(c.administration for c in costs),
    )


def cells(name: str, cost: Cost, uses: Sequence[Use], per_year: float) -> str:
    """`per_year` scales the days routed to a year."""
    miles = sum(u.passenger_miles for u in uses) * per_year
    trips = sum(u.trips for u in uses) * per_year
    train_miles = sum(u.train_miles for u in uses) * per_year
    return table_row(
        name,
        f"{cost.total / miles:.2f}",
        f"{cost.trains / miles:.2f}",
        f"{cost.total / miles / KM_PER_MILE:.2f}",
        f"{cost.total / trips:.2f}",
        f"{cost.total / train_miles:.0f}",
        *(
            f"{x / 1e6:,.0f}"
            for x in (
                cost.total,
                cost.running,
                cost.maintaining,
                cost.facilities,
                cost.administration,
            )
        ),
    )


def tables(
    costs: Mapping[str, Cost], used: Mapping[str, Use], per_year: float
) -> tuple[list[str], list[str]]:
    """The table of every route, cheapest per passenger-mile first,
    and the one of them all together."""
    rule = table_rule("l" + "r" * len(HEADS))
    ranked = sorted(costs, key=lambda r: (costs[r].total / used[r].passenger_miles, r))
    return (
        [
            table_row("Route", *HEADS),
            rule,
            *(cells(r, costs[r], [used[r]], per_year) for r in ranked),
        ],
        [
            table_row("Routes", *HEADS),
            rule,
            cells("All", summed([*costs.values()]), [*used.values()], per_year),
        ],
    )


# They cost so much per passenger-mile
# that the other routes' bars would be too short to compare.
OFF_CHART = ["FS", "H"]

CHARTS = [
    Chart(
        "per-passenger-mile",
        "Operating Cost per Passenger-Mile",
        [ALL_PER_MILE, TRAINS_PER_MILE],
        ["All costs", "Running and maintaining trains only"],
        "Dollars per Passenger-Mile",
        "without the Franklin Av and Rockaway Park shuttles",
    ),
    Chart(
        "total",
        "Operating Cost by Route",
        [TOTAL],
        ["Operating cost"],
        "Millions of Dollars per Year",
        "without the Franklin Av and Rockaway Park shuttles",
    ),
]

HOW_TO_READ = """\
These are estimates. The MTA only reports the cost of the whole subway,
so each kind of cost is divided between the routes by what drives it most:

- **Running Trains** (crews, power, and dispatching):
  by the time its trains spend running.
  The NTD's figure also has the cost of collecting fares and staffing stations.
- **Maintaining Trains**: by how far its cars run, counting longer cars as more.
- **Track and Stations** (signals too): by the miles of track it uses.
  Where routes share a track, each pays for the share of the trains that are its own.
  Every mile of track counts the same, though tunnels and big stations cost more.
- **Administration**: in proportion to the other three.

**Trains Only** is just running and maintaining the trains,
which is closest to what running more or fewer trains would change.

Riders include fare evaders.
Costs of construction and new trains aren't operating costs, so they aren't included.
The Staten Island Railway is left out."""


def report(
    run: Passed,
    costs: Costs,
    train_lengths: Mapping[str, float],
    year: str,
    command: str,
    span: str,
    out: Path | None,
) -> str:
    used = uses(run, train_lengths)
    shares = divided(costs, used)
    table, everything = tables(shares, used, 365 / run.days)
    subtitle = f"{year}'s costs, divided by service and riders from {span}"
    lines = [
        "# Operating Cost by Route",
        "",
        "What each route costs to operate in a year, "
        "compared with how far its riders ride. "
        f"This divides the subway's ${total(costs) / 1e9:.2f} billion of "
        f"operating costs in {year} using the service and riders from {span}. "
        "[How to read this](#how-to-read-this).",
        "",
        "## All Routes Together",
        "",
        *everything,
        "",
        "## By Route",
        "",
    ]
    charted = [
        row
        for row in table
        if not any(row.startswith(table_row(r)[:-1]) for r in OFF_CHART)
    ]
    for title, file in save_charts(out, charted, 1, subtitle, CHARTS):
        lines += [*collapsible_chart(title, file, title), ""]
    lines += [
        *table,
        "",
        "## How to Read This",
        "",
        *HOW_TO_READ.splitlines(),
        "",
        "The costs, and where they're from, are in `ntd.json5`.",
        "",
        f"Produced by `{command}`",
        "",
    ]
    return "\n".join(lines)


@app.command("operating-cost")
def report_operating_cost(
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
    """Estimate what each route costs to operate in a year, per passenger-mile."""
    # Imported here, not at the top, because `builds` imports `platforms`,
    # which imports this package.
    from mta_od_data.builds import report_dates, routed

    start, end = report_dates(month)
    run = passed(
        routed(start=start, end=end, weekends=True), gtfs_feeds(), DEFAULT_LINES
    )
    costs = load_ntd()["costs"]
    # The last year with costs, if `start`'s aren't out yet.
    year = max(y for y in costs if int(y) <= start.year)
    text = report(
        run,
        costs[year],
        load_train_lengths(),
        year,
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
