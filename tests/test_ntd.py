from datetime import date

import pytest

from mta_od_data.gtfs import load_archived
from mta_od_data.ridership.ntd import (
    Annual,
    Ntd,
    compared,
    kind_of,
    load_ntd,
    month_rows,
    report,
)
from mta_od_data.ridership.usage import Use


def use(day: date, days: int) -> Use:
    return Use(day, days, 10.0 * days, 40.0 * days, 0.2 * days)


def test_only_whole_months_are_compared() -> None:
    ntd: Ntd = {
        "monthly_trips": {"2025-08": 1, "2025-09": 250},
        "annual": {},
        "costs": {},
    }
    uses = [use(date(2025, 8, 20), 21), use(date(2025, 9, 3), 30)]
    assert month_rows(uses, ntd) == [("September 2025", 300.0, 250)]


def test_difference_is_from_the_ntd() -> None:
    assert compared(90, 100) == ["90", "100", "−10.0%"]
    assert compared(1010, 1000) == ["1,010", "1,000", "+1.0%"]


def test_kinds_of_day() -> None:
    assert [kind_of(date(2025, 9, d)) for d in (5, 6, 7)] == [
        "weekday",
        "saturday",
        "sunday",
    ]


@pytest.mark.parametrize("months", [11, 12])
def test_yearly_numbers_are_only_shown_for_a_whole_year(months: int) -> None:
    annual: Annual = {
        "total": {"trips": 3000, "passenger_miles": 12000, "train_miles": 60},
        "weekday": {"trips": 10, "passenger_miles": 40, "train_miles": 1},
        "saturday": {"trips": 10, "passenger_miles": 40, "train_miles": 1},
        "sunday": {"trips": 10, "passenger_miles": 40, "train_miles": 1},
    }
    lengths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    uses = [
        use(date(2025, month, day), days)
        for month, length in enumerate(lengths[:months], 1)
        # A weekday, a Saturday, and a Sunday, among the month's days.
        for day, days in split(month, length)
    ]
    ntd: Ntd = {
        "monthly_trips": {f"2025-{m:02}": 300 for m in range(1, 13)},
        "annual": {"2025": annual},
        "costs": {},
    }
    text = report(uses, ntd, "ntd", "2025")
    # Ours are shown alone if the NTD's aren't.
    assert ("| Weekday | 10 | 10 | +0.0% |" in text) == (months == 12)
    assert ("| Weekday | 10 | 40 | 0 |" in text) == (months == 11)
    assert ("| Passenger-Miles | 14,600 | 12,000 |" in text) == (months == 12)


def split(month: int, length: int) -> list[tuple[int, int]]:
    first = {date(2025, month, d).weekday(): d for d in range(1, 8)}
    return [(first[0], length - 8), (first[5], 4), (first[6], 4)]


def test_ntd_has_every_month_of_its_years() -> None:
    ntd = load_ntd()
    for year, annual in ntd["annual"].items():
        monthly = [n for m, n in ntd["monthly_trips"].items() if m.startswith(year)]
        assert len(monthly) == 12
        assert sum(monthly) == annual["total"]["trips"]


def test_archived_feeds_are_in_name_order() -> None:
    # `version_for` uses the last version, by name, that covers a date.
    names = list(load_archived())
    assert names == sorted(names)
