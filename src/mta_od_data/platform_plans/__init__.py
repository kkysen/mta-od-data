"""Where stairs and stopped trains are along subway platforms,
from the plans in the MTA's platform screen door study
(STV, "System-Wide Platform Screen Door Feasibility Study", February 2020,
https://www.mta.info/document/73241).

The study assesses every station,
but draws whole platforms at only 144 of them, on 163 pages.
Its drawings date from 2017 to 2019, and were read once, into these tables:

- `platforms.csv`: each platform drawn, by the study's page and its order on the page,
  and the OSM platform it was matched to.
  `start` is the compass direction of the end that distances are measured from,
  and `direction_from` is what settles it:
  the plan's north arrow or labels, how the track curves,
  where the station's stairs, street entrances, or bumper blocks are,
  Candy Chan's drawing of the station,
  the other plans of the same line, which are all drawn the same way around,
  or the study's text, which says which end or side its equipment room is at.
  The text alone settles only stations where nothing contradicts it,
  since it's wrong at Atlantic Av-Barclays Ctr, DeKalb Av, and WTC Cortlandt.
- `ways_off.csv`: its stairs, escalators, elevators, and openings to other areas,
  whether or not riders changing trains can use them.
  `foot_m` is where they meet the platform.
  It's the middle of the stairs if the plan doesn't show which end that is
  (`foot_known`).
  Stairs with a way on at each end have two.
- `trains.csv`: the trains drawn stopped at it.
  The plans mark a square at each train door.
  A train's place and the plan's scale come from fitting the spacing of real cars' doors
  to those squares, usually within 1 ft.
- `stairs.json5`: the stairs that riders changing trains take,
  where nothing else gives the walk.

Positions are in metres along the drawn platform.
Stairs are within about 4 m of where Candy Chan's drawings (`drawn_walks`) have them,
and 2 to 7 m of where LiDAR maps do.

Elevators added since the drawings aren't in the tables:
`changes` lists them, from their installation dates in `data/lifts.csv`.
New stairs aren't in any list the MTA publishes, so they'd be missed.

These are written for `raptor` as shares of each platform's length from its west end,
as `lidar.PlatformAxis` measures OSM's outline:

- `raptor/platform_trains.csv`: where trains stop.
  The plans draw the longest trains the study designed for,
  so a train is left out if today's trains there are a different length.
- `raptor/platform_stairs.csv`: the stairs in `stairs.json5`.
"""

import csv
from collections import defaultdict
from datetime import date
from math import cos, radians, sin
from pathlib import Path
from typing import Annotated, TypedDict

import json5
import numpy as np
from typer import Option, Typer

from mta_od_data.lidar import PlatformAxis
from mta_od_data.osm_walks import Platforms
from mta_od_data.platforms import subway_map

app = Typer()

TABLES = Path(__file__).parent
REPO = Path(__file__).parents[3]
RAPTOR = REPO / "raptor"
STOPS = TABLES.parent / "ridership" / "platforms.csv"
TRAIN_LENGTHS = TABLES.parent / "ridership" / "train_lengths.json5"
M_PER_FT = 0.3048
# The newest drawings are from 2019.
DRAWN_BY = date(2020, 1, 1)
# Today's train is the one drawn if their lengths are this close.
SAME_TRAIN_FT = 15.0
COMPASS = ["E", "NE", "N", "NW", "W", "SW", "S", "SE"]


class Stairs(TypedDict):
    """The stairs that riders changing trains take off one platform."""

    page: int
    drawn: int
    ways_off: list[int]


type Drawn = tuple[int, int]
"""A platform in the study: its page, and its order on that page."""


def rows(name: str) -> list[dict[str, str]]:
    with (TABLES / name).open(newline="") as f:
        return list(csv.DictReader(f))


def drawn(row: dict[str, str]) -> Drawn:
    return int(row["page"]), int(row["drawn"])


def plans() -> dict[Drawn, dict[str, str]]:
    """The platforms whose OSM platform and direction are known.
    A platform drawn on several pages is only in here once, from the first."""
    out: dict[str, dict[str, str]] = {}
    for row in rows("platforms.csv"):
        if row["platform"] and row["start"]:
            out.setdefault(row["platform"], row)
    return {drawn(row): row for row in out.values()}


def stairs() -> list[Stairs]:
    with (TABLES / "stairs.json5").open() as f:
        return json5.load(f)


def share(metres: float, plan: dict[str, str], axis: PlatformAxis) -> float:
    """How far along `axis` a spot on `plan` is, as a share of the platform's length."""
    along = metres / float(plan["length_m"])
    angle = radians(45 * COMPASS.index(plan["start"]))
    # The direction from the platform's middle to the end that the plan measures from.
    start = np.array([cos(angle), sin(angle)])
    forward = float(axis.unit @ start) < 0
    return round(min(max(along if forward else 1 - along, 0.0), 1.0), 4)


def todays_trains() -> dict[str, set[float]]:
    """The lengths in feet of the trains that stop at each platform,
    each route's longest if it runs more than one,
    since the study draws full-length trains."""
    with TRAIN_LENGTHS.open() as f:
        lengths = {
            route: max(t["feet"] for t in feet) if isinstance(feet, list) else feet
            for route, feet in json5.load(f).items()
        }
    out: defaultdict[str, set[float]] = defaultdict(set)
    with STOPS.open(newline="") as f:
        for row in csv.DictReader(f):
            if row["platform"] and row["route"] in lengths:
                out[row["platform"]].add(lengths[row["route"]])
    return out


def train_shares(axes: dict[str, PlatformAxis]) -> list[tuple[str, float, float]]:
    """Where each drawn train as long as today's stops: `(platform, from, to)`."""
    known, today = plans(), todays_trains()
    out: list[tuple[str, float, float]] = []
    for row in rows("trains.csv"):
        plan = known.get(drawn(row))
        if plan is None:
            continue
        ends = float(row["start_m"]), float(row["end_m"])
        feet = (ends[1] - ends[0]) / M_PER_FT
        way = plan["platform"]
        if today[way] and all(abs(feet - ft) <= SAME_TRAIN_FT for ft in today[way]):
            a, b = sorted(share(m, plan, axes[way]) for m in ends)
            out.append((way, a, b))
    return sorted(out)


def stair_shares(axes: dict[str, PlatformAxis]) -> list[tuple[str, float]]:
    """Where riders changing trains leave each platform in `stairs.json5`."""
    known = plans()
    feet = {
        (*drawn(r), int(r["way_off"])): [float(m) for m in r["foot_m"].split()]
        for r in rows("ways_off.csv")
    }
    return sorted(
        (plan["platform"], share(m, plan, axes[plan["platform"]]))
        for s in stairs()
        for plan in [known[s["page"], s["drawn"]]]
        for way_off in s["ways_off"]
        for m in feet[s["page"], s["drawn"], way_off]
    )


def changes() -> list[tuple[str, str, str]]:
    """Elevators to a drawn station's platforms that were first installed
    after the drawings: `(station, elevator, date)`."""
    names = {r["stop"]: r["station"] for r in rows("platforms.csv")}
    with (REPO / "data" / "stations.csv").open(newline="") as f:
        stops = {
            r["station_id"]: r["gtfs_stop_id"]
            for r in csv.DictReader(f)
            if r["gtfs_stop_id"] in names
        }
    with (REPO / "data" / "lifts.csv").open(newline="") as f:
        return sorted(
            (names[stops[r["station_mrn"]]], r["equipment_code"], when[:10])
            for r in csv.DictReader(f)
            if r["station_mrn"] in stops
            and r["elevator_platform_access"] == "+"
            and (when := r["original_installation_date"])
            and date.fromisoformat(when[:10]) >= DRAWN_BY
        )


@app.command("platform-plans")
def write_platform_plans(
    out: Annotated[
        Path, Option(help="The directory to write the tables in, for `raptor`")
    ] = RAPTOR,
) -> None:
    """Place stairs and stopped trains along platforms,
    using the MTA's platform screen door study."""
    ways = {plan["platform"] for plan in plans().values()}
    platforms = Platforms({int(way[1:]) for way in ways})
    platforms.apply_file(str(subway_map()), locations=True)
    axes = {way: PlatformAxis.of(platforms.outlines[way]) for way in ways}
    with (out / "platform_trains.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["platform", "train_from", "train_to"])
        w.writerows(train_shares(axes))
    with (out / "platform_stairs.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["platform", "along"])
        w.writerows(stair_shares(axes))
    for station, elevator, when in changes():
        print(f"{station}: {elevator} was added on {when}, after the plan was drawn")
