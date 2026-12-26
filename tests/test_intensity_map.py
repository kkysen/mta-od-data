from math import isclose

from mta_od_data.ridership.intensity_map import GAP, Label, paths, placed, terminals
from mta_od_data.ridership.service import Pattern

AB, BC, AC = map(frozenset, ("AB", "BC", "AC"))
A, B, C = (0.0, 0.0), (10.0, 0.0), (20.0, 0.0)


def test_lines_on_the_same_path_are_beside_each_other() -> None:
    lines = paths({(0, "local"): {AB: 4.0}, (0, "express"): {AB: 2.0}}, {AB: [A, B]})
    y = {track: line[0][1] for (_, track), _, line in lines}
    # Half of each one's width, and the gap.
    assert isclose(abs(y["local"] - y["express"]), 2 + 1 + GAP)


def test_they_stay_on_the_same_sides_when_drawn_in_opposite_directions() -> None:
    # `AC` goes over `AB`'s points the other way.
    lines = paths(
        {(0, "one"): {AB: 4.0}, (1, "two"): {AC: 4.0}},
        {AB: [A, B], AC: [C, B, A]},
    )
    one, two = (line for _, _, line in lines)
    assert one[0][1] == one[-1][1] == -two[-1][1]


def test_a_line_alone_stays_on_its_path() -> None:
    ((_, width, line),) = paths({(0, "one"): {AB: 4.0}}, {AB: [A, B]})
    assert (width, line) == (4.0, [A, B])


def test_a_line_is_continuous_through_a_station() -> None:
    lines = paths(
        {(0, "one"): {AB: 4.0, BC: 2.0}, (1, "two"): {BC: 6.0}},
        {AB: [A, B], BC: [B, C]},
    )
    ends = [line for (color, _), _, line in lines if color == 0]
    assert ends[0][-1] == ends[1][0]


def test_labels_do_not_cover_each_other() -> None:
    labels = [Label("Station", (200.0, 200.0), []), Label("Next", (210.0, 200.0), [])]
    (first, a), (second, b) = placed(labels, [])
    assert [first, second] == labels
    assert a[0] + first.width <= b[0] or b[0] + second.width <= a[0] or a[1] != b[1]


def test_routes_end_where_enough_of_their_trips_do() -> None:
    def trips(route: str, stops: str) -> Pattern:
        return Pattern(route, "Weekday", tuple(stops), ())

    patterns = {trips("6", "AC"): 60, trips("6X", "CB"): 35, trips("6", "CD"): 5}
    assert terminals(patterns) == {"A": {"6"}, "B": {"6"}, "C": {"6"}}
