"""The peak hour is the busiest 60 minutes, starting at any minute."""

from mta_od_data.ridership.peak_hours import Minutes, busiest, no_minutes


def at(riders: dict[int, float]) -> Minutes:
    each = no_minutes()
    for minute, n in riders.items():
        each[minute] = n
    return each


def test_the_peak_hour_can_start_at_any_minute() -> None:
    # The hour from 7:31 has all of these. The one from 7:30 or 8:00 doesn't.
    riders = at({7 * 60 + 31: 100, 8 * 60: 100, 8 * 60 + 30: 100, 8 * 60 + 31: 90})
    assert busiest([("x", riders)]) == {("x",): (7 * 60 + 31, 300)}


def test_rows_with_the_same_key_are_added() -> None:
    first, second = at({480: 5, 600: 8}), at({481: 5})
    rows = [("x", first), ("x", second), ("y", second)]
    assert busiest(rows) == {("x",): (480, 10), ("y",): (481, 5)}


def test_no_riders_have_no_peak_hour() -> None:
    assert busiest([("x", no_minutes())]) == {}


def test_a_peak_hour_can_be_the_last_of_the_day() -> None:
    assert busiest([("x", at({27 * 60 + 59: 5}))]) == {("x",): (27 * 60 + 59, 5)}
