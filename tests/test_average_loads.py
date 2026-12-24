"""How full the average train and the average rider's train are."""

from datetime import date

import pytest

from mta_od_data.analyze.common import connection
from mta_od_data.ridership import DEFAULT_LINES
from mta_od_data.ridership.average_loads import (
    Average,
    averages,
    highest_averages,
    hop_rows,
)
from mta_od_data.ridership.day_types import SUNDAY, WEEKDAY, Dates
from mta_od_data.ridership.peak_loads_compute import (
    Tracks,
    load_config,
    load_hops,
)

# An L's capacity: 8 cars of 145.
L = 8 * 145


def test_riders_weigh_the_fullest_trains_more() -> None:
    config = load_config(on=date(2025, 9, 30))
    # Two trains take 4 minutes from Bedford Av to 1 Av, one full and one empty.
    # Then they take 1 minute on to 3 Av, both half full.
    rows = [
        ("L", "N", "L08", "L06", 495, 2.0, 8.0, 4.0 * L, 4.0 * L * L),
        ("L", "N", "L06", "L05", 540, 2.0, 2.0, 1.0 * L, 0.5 * L * L),
        # Fewer riders the other way.
        ("L", "S", "L06", "L08", 510, 1.0, 4.0, 0.4 * L, 0.04 * L * L),
        # Just before and just after the hour.
        ("L", "N", "L08", "L06", 480, 1.0, 4.0, 0.9 * L, 0.2 * L * L),
        ("L", "N", "L08", "L06", 555, 1.0, 4.0, 0.1 * L, 0.1 * L * L),
    ]
    [route], [line] = averages(rows, Tracks(DEFAULT_LINES, config), config)
    assert (route.of, line.of) == ("L", "Canarsie")
    for got in (route, line):
        assert got.start == 495
        peak, both = got.peak_direction, got.both
        assert peak.average_train(peak.aw2) == pytest.approx(5 / 10)
        assert peak.average_rider(peak.aw2) == pytest.approx(4.5 / 5)
        assert both.average_train(both.aw2) == pytest.approx(5.4 / 14)
        assert both.average_rider(both.aw2) == pytest.approx(4.54 / 5.4)


def test_a_line_has_its_own_routes_but_not_strays() -> None:
    config = load_config(on=date(2025, 9, 30))
    # On 4 Av's local tracks from 45 St to 53 St.
    rows = [
        (route, "S", "R39", "R40", 495, minutes, minutes, minutes, minutes)
        for route, minutes in [("W", 4.0), ("N", 16.0), ("R", 80.0)]
    ]
    _, [line] = averages(rows, Tracks(DEFAULT_LINES, config), config)
    assert (line.of, line.routes) == ("4 Av local", ("R", "N"))


def test_trains_count_in_the_minute_they_leave() -> None:
    seven = 7 * 3600
    stops = ", ".join(
        f"(0, 't{i}', 0, 'L', 'N', {n}, '{stop}', {after!r}, {start + at}, "
        f"{start + at}, {load}, 2, 2.0)"
        for i, start in enumerate([seven - 60, seven])
        for n, (stop, after, at, load) in enumerate(
            [("L08", "L06", 0, 100.0), ("L06", "L05", 240, 50.0), ("L05", "", 300, 0.0)]
        )
    )
    connection().execute(
        f"""
        CREATE OR REPLACE TEMP TABLE trip_stops AS
        SELECT * REPLACE (nullif(next_stop, '') AS next_stop)
        FROM (VALUES {stops}) t(d, trip_id, day, route_id, dir, stop_sequence, stop_id,
            next_stop, arrival, departure, load, days, w)
        """
    )
    try:
        load_hops()
        # There are 2 days. On each, a train leaves Bedford Av at 6:59 and 7:00 AM,
        # and each leaves 1 Av 4 minutes later.
        assert hop_rows(Dates((0,), 2)) == [
            ("L", "N", "L06", "L05", 423, 1.0, 1.0, 50.0, 2500.0),
            ("L", "N", "L06", "L05", 424, 1.0, 1.0, 50.0, 2500.0),
            ("L", "N", "L08", "L06", 419, 1.0, 4.0, 400.0, 40000.0),
            ("L", "N", "L08", "L06", 420, 1.0, 4.0, 400.0, 40000.0),
        ]
        # Another date has no rows.
        assert hop_rows(Dates((1,), 2)) == []
    finally:
        connection().execute("DROP TABLE trip_stops")


def test_the_highest_average_is_on_the_day_its_fullest() -> None:
    config = load_config(on=date(2025, 9, 30))
    tracks = Tracks(DEFAULT_LINES, config)

    def on(riders: float) -> list[Average]:
        row = ("L", "N", "L08", "L06", 495, 1.0, 4.0, 4 * riders, 4 * riders**2)
        return averages([row], tracks, config)[0]

    [got] = highest_averages({WEEKDAY: on(100), SUNDAY: on(200)})
    assert (got.day, got.peak_direction.rider_minutes) == (SUNDAY, 800)
