from pathlib import Path

import pytest

from mta_od_data.analyze.common import Names
from mta_od_data.ridership.intensity import between, track_rows
from mta_od_data.ridership.intensity_compute import (
    Passed,
    Passing,
    Stations,
    connected,
    core,
    regular,
    stretch,
)
from mta_od_data.ridership.peak_loads_compute import Config, Tracks
from mta_od_data.ridership.service import Segment

AB, BC, CD, XY = map(frozenset, ("AB", "BC", "CD", "XY"))
LENGTHS: dict[Segment, float] = {AB: 1.0, BC: 3.0, CD: 1.0, XY: 2.0}
NAMES = Names({}, {}, {}, stop={s: f"{s} St" for s in "ABCDXY"})


def passing(**riders: float) -> dict[Segment, Passing]:
    return {frozenset(ends): Passing(r, 10) for ends, r in riders.items()}


def test_an_average_point_is_weighted_by_length() -> None:
    # 1 mile with 100 riders and 3 miles with 20.
    got = stretch([AB, BC], passing(AB=100, BC=20), LENGTHS)
    assert got.passenger_miles == 160
    assert got.intensity == 40


def test_core_has_at_least_half_the_most_riders() -> None:
    riders = passing(AB=100, BC=50, CD=49)
    assert set(core([AB, BC, CD], riders)) == {AB, BC}


def test_a_few_stray_trains_are_not_regular() -> None:
    riders = {AB: Passing(5, 100), BC: Passing(5, 10), CD: Passing(5, 9)}
    assert set(regular(riders)) == {AB, BC}


def test_connected_parts_and_their_ends() -> None:
    assert {frozenset(p) for p in connected([AB, XY, BC])} == {
        frozenset({AB, BC}),
        frozenset({XY}),
    }
    assert between([AB, XY, BC], NAMES) == "A St to C St; X St to Y St"
    # Branches at B.
    assert between([AB, BC, frozenset("BD")], NAMES) == "A St, C St, and D St"


def test_unconnected_parts_of_a_track_get_their_own_rows() -> None:
    run = Passed(
        1,
        {},
        {
            "One": passing(AB=1, XY=1),
            "Two": passing(AB=1),
            "Two express": passing(BC=1),
        },
        {},
        {},
        {},
        {},
        LENGTHS,
    )
    rows = track_rows(run, frozenset("AB"), NAMES)
    assert {r.name for r in rows} == {
        "One: A St to B St",
        "One: X St to Y St",
        "Two: A St to B St",
        "Two express",
    }
    inside = {r.name for r in rows if r.below_60}
    assert inside == {"One: A St to B St", "Two: A St to B St"}


def test_express_and_local_tracks_are_separate(tmp_path: Path) -> None:
    lines = tmp_path / "lines.json5"
    lines.write_text('{Line: {local: [["A", "B", "C"]], express: [["A", "C"]]}}')
    config = Config({}, {}, [], {}, [], [], {}, {})
    stations = Stations(lines, Tracks(lines, config))
    assert stations.over("1", "A", "B") == [("Line local", AB)]
    # The express passes B.
    assert sorted(stations.over("2", "A", "C"), key=lambda s: sorted(s[1])) == [
        ("Line express", AB),
        ("Line express", BC),
    ]


@pytest.mark.parametrize("hop", [("A", "B"), ("B", "A")])
def test_both_directions_are_the_same_stretch(
    tmp_path: Path, hop: tuple[str, str]
) -> None:
    lines = tmp_path / "lines.json5"
    lines.write_text('{Line: {tracks: [["A", "B"]]}}')
    stations = Stations(lines, Tracks(lines, Config({}, {}, [], {}, [], [], {}, {})))
    assert stations.over("1", *hop) == [("Line", AB)]
