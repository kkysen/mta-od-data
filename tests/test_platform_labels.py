"""A platform is named by its own routes, not all of its station's routes."""

from mta_od_data.analyze.common import Names
from mta_od_data.ridership import platform_labels

NAMES = Names(
    station={
        "A28": "34 St-Penn Station (A,C,E)",
        "718": "Queensboro Plaza (7)",
        "R09": "Queensboro Plaza (N,W)",
        "L06": "1 Av (L)",
        "F11": "5 Av/53 St (E,F)",
        "F01": "Jamaica-179 St (F)",
    },
    complex_of={},
    complex={},
    stop={
        "A28": "34 St-Penn Station",
        "718": "Queensboro Plaza",
        "R09": "Queensboro Plaza",
        "L06": "1 Av",
        "F11": "5 Av/53 St",
        "F01": "Jamaica-179 St",
    },
    routes={
        "A28": frozenset("ACE"),
        "718": frozenset("7"),
        "R09": frozenset("NW"),
        "L06": frozenset("L"),
        "F11": frozenset("EF"),
        "F01": frozenset("F"),
    },
    direction={
        ("A28", "N"): "Uptown",
        ("A28", "S"): "Downtown",
        ("718", "N"): "Outbound",
        ("718", "S"): "Manhattan",
        ("R09", "N"): "Astoria",
        ("R09", "S"): "Manhattan",
        ("F01", "N"): "Last Stop",
        ("F01", "S"): "Manhattan",
        ("F11", "N"): "Queens",
        ("F11", "S"): "Downtown",
    },
)


def test_an_express_platform_has_only_the_express() -> None:
    rows = [
        ("island", "A28", "N", ["A"], [0.5]),
        ("island", "A28", "S", ["A"], [0.5]),
        ("up", "A28", "N", ["C", "E"], [0.4, 0.6]),
        ("down", "A28", "S", ["C", "E"], [0.4, 0.6]),
    ]
    assert platform_labels(NAMES, rows) == {
        "island": "34 St-Penn Station, Uptown & Downtown [A]",
        "up": "34 St-Penn Station, Uptown C,E",
        "down": "34 St-Penn Station, Downtown C,E",
    }


def test_a_platform_two_stations_share_has_both_ones_routes() -> None:
    rows = [
        ("out", "718", "N", ["7", "7X"], [0.4, 0.2]),
        ("out", "R09", "N", ["N", "W"], [0.2, 0.2]),
        ("in", "718", "S", ["7", "7X"], [0.4, 0.2]),
        ("in", "R09", "S", ["N", "W"], [0.2, 0.2]),
    ]
    assert platform_labels(NAMES, rows) == {
        "out": "Queensboro Plaza, Outbound [7] & Astoria N,W",
        "in": "Queensboro Plaza, Manhattan 7,N,W",
    }


def test_a_stations_only_platform_has_no_direction() -> None:
    rows = [("p", "L06", d, ["L"], [0.5]) for d in "NS"]
    assert platform_labels(NAMES, rows) == {"p": "1 Av (L)"}


def test_only_a_few_rerouted_trains_are_left_out() -> None:
    # The M isn't listed there now, but it still has over a quarter of the trains.
    # The F's and R's shares are small, and only the F is listed there.
    rows = [("p", "F11", "N", ["E", "F", "M", "R"], [0.6, 0.02, 0.28, 0.1])]
    assert platform_labels(NAMES, rows) == {"p": "5 Av/53 St (E,F,M)"}


def test_a_last_stop_is_not_a_direction() -> None:
    rows = [("in", "F01", "S", ["F"], [1.0]), ("off", "F01", "N", ["F"], [1.0])]
    assert platform_labels(NAMES, rows) == {
        "in": "Jamaica-179 St, Manhattan [F]",
        "off": "Jamaica-179 St (F)",
    }
