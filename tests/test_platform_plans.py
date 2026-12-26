"""Test where the MTA's platform screen door study puts stairs and trains."""

import csv
from pathlib import Path

import numpy as np
import pytest
from shapely.geometry import Polygon

from mta_od_data.lidar import PlatformAxis
from mta_od_data.platform_plans import (
    RAPTOR,
    drawn,
    plans,
    rows,
    share,
    stairs,
    todays_trains,
)

EASTWARD = PlatformAxis(np.array([0.0, 0.0]), np.array([1.0, 0.0]), 200.0)


@pytest.mark.parametrize(
    ("start", "expected"), [("W", 0.25), ("SW", 0.25), ("E", 0.75)]
)
def test_measured_from_the_end_the_plan_starts_at(start: str, expected: float) -> None:
    plan = {"length_m": "200", "start": start}
    assert share(50, plan, EASTWARD) == expected


@pytest.mark.parametrize("turn", range(4))
def test_platforms_are_measured_from_their_west_end(turn: int) -> None:
    # Wherever its outline starts, and whichever way around it's drawn.
    corners = [(0.0, 0.0), (-90.0, 180.0), (-86.0, 182.0), (4.0, 2.0)]
    corners = corners[turn:] + corners[:turn]
    for ring in (corners, corners[::-1]):
        axis = PlatformAxis.of(Polygon(ring))
        assert axis.unit[0] > 0
        assert axis.along(np.array([-90.0, 180.0])) == pytest.approx(0, abs=0.1)


def test_past_the_end_of_the_platform_is_its_end() -> None:
    plan = {"length_m": "200", "start": "W"}
    assert share(-5, plan, EASTWARD) == 0
    assert share(210, plan, EASTWARD) == 1


def test_every_row_is_of_a_drawn_platform() -> None:
    platforms = {drawn(r) for r in rows("platforms.csv")}
    for name in ["ways_off.csv", "trains.csv"]:
        assert {drawn(r) for r in rows(name)} <= platforms


def test_stairs_are_ways_off_known_platforms() -> None:
    ways_off = {(*drawn(r), int(r["way_off"])) for r in rows("ways_off.csv")}
    known = plans()
    for s in stairs():
        assert (s["page"], s["drawn"]) in known
        assert s["ways_off"]
        assert {(s["page"], s["drawn"], i) for i in s["ways_off"]} <= ways_off


def test_trains_are_as_long_as_the_cars_they_are_drawn_with() -> None:
    # A Division trains are 510 to 561 ft, and B Division ones 480 or 600 ft.
    for row in rows("trains.csv"):
        feet = (float(row["end_m"]) - float(row["start_m"])) / 0.3048
        # Trains are measured straight along the platform, so they're shorter on curves.
        assert 470 < feet < 610, row


def platforms_in(path: Path) -> set[str]:
    with path.open(newline="") as f:
        return {r["platform"] for r in csv.DictReader(f)}


def test_only_todays_trains_are_used() -> None:
    trains = platforms_in(RAPTOR / "platform_trains.csv")
    # The study draws the G with 8 cars, but it runs 5.
    short = {way for way, feet in todays_trains().items() if min(feet) < 400}
    assert short
    assert not trains & short
