from datetime import date
from pathlib import Path

import pytest
from pytest import approx
from routed_paths import write_riders, write_texts

from mta_od_data._raptor import PathRiders
from mta_od_data.analyze.common import connection
from mta_od_data.analyze.path_riders import (
    AS_ROUTED,
    Counting,
    FareEvasion,
    average_evasion,
    factors,
    filled,
    load_factors,
)


def riders_by_path(
    tmp_path: Path, day: date, paths: list[tuple[int, int, float]], c: Counting
) -> list[float]:
    """The riders on each of `paths`, counted by `c`.
    Each path is a `(next_day, origin, riders)` tuple going to complex 9."""
    write_riders(
        tmp_path / "riders.parquet",
        [(n, o, 9, i, riders) for i, (n, o, riders) in enumerate(paths)],
    )
    # Give each path its own leg, so that riders by leg are riders by path.
    write_texts(tmp_path / "texts.parquet", [f"{i} A>B" for i in range(len(paths))])
    loaded = PathRiders.load(
        [
            (
                tmp_path / "riders.parquet",
                tmp_path / "texts.parquet",
                1,
                [factors(day, c)],
            )
        ]
    )
    by_leg = dict(loaded.by_label([(i, i) for i in range(len(paths))]))
    return [round(riders, 9) for i in range(len(paths)) for riders in by_leg[i]]


def test_scaled_riders_by_each_rows_slice_factors(tmp_path: Path) -> None:
    # (month, day, complex, origin factor, destination factor)
    rows = [
        (9, "Tuesday", 1, 1.5, None),
        (9, "Tuesday", 9, None, 2.0),
        (10, "Wednesday", 1, 0.25, None),
        (10, "Wednesday", 9, None, 2.0),
        # Another month's Tuesday, which doesn't apply to this date.
        (10, "Tuesday", 1, 100.0, None),
        (10, "Tuesday", 9, None, 100.0),
    ]
    values = ", ".join(
        f"({m}, '{dow}', {c}, {o or 'NULL'}, {d or 'NULL'})" for m, dow, c, o, d in rows
    )
    file = tmp_path / "factors.parquet"
    connection().execute(
        f"""
        COPY (
            SELECT 2019 AS "Scaled To Year", m AS "Month", dow AS "Day of Week",
                c AS "Station Complex ID",
                o::DOUBLE AS "Origin Factor", d::DOUBLE AS "Destination Factor"
            FROM (VALUES {values}) t(m, dow, c, o, d)
        ) TO '{file}' (FORMAT parquet)
        """
    )
    scale = load_factors(file)
    assert scale.year == 2019
    # Tuesday, 2025-09-30: its hours 24 to 27 are hours 0 to 3
    # of Wednesday, October 1.
    # September Tuesday's factors give x3, October Wednesday's give x0.5,
    # and a complex with no trips in the slice gives x0.
    assert riders_by_path(
        tmp_path,
        date(2025, 9, 30),
        [(0, 1, 6.0), (0, 1, 4.0), (1, 1, 4.0), (0, 2, 4.0)],
        Counting(scale=scale),
    ) == [18.0, 12.0, 2.0, 0.0]
    with pytest.raises(ValueError, match="no OD factors"):
        factors(date(2025, 9, 29), Counting(scale=scale))


def test_fare_evaders_by_each_hours_quarter(tmp_path: Path) -> None:
    # Tuesday, 2025-09-30, in Q3; its hours 24 to 27 are October 1's, in Q4.
    rates = {(2025, 3): 0.1, (2025, 4): 0.2, (2019, 3): 0.25, (2019, 4): 0.5}
    for year, expected in [(None, [10.0, 10.0]), (2019, [12.0, 16.0])]:
        c = Counting(evasion=FareEvasion(rates=rates, year=year))
        paths = [(0, 1, 9.0), (1, 1, 8.0)]
        assert riders_by_path(tmp_path, date(2025, 9, 30), paths, c) == expected


def test_dates_average_by_their_days(tmp_path: Path) -> None:
    # The first two dates share their paths.
    # The third has its own paths, one of which is also one of theirs,
    # under another id.
    write_texts(tmp_path / "a.parquet", ["1 A>B", "1 A>B>C"])
    write_texts(tmp_path / "b.parquet", ["2 A>B", "1 A>B"])
    by_date = [
        ("a", 4, [(0, 1, 2, 0, 1.0), (1, 1, 2, 0, 1.0), (0, 1, 3, 1, 5.0)]),
        ("a", 5, [(0, 1, 2, 0, 4.0)]),
        ("b", 1, [(0, 1, 2, 0, 7.0), (0, 1, 2, 1, 2.0)]),
    ]
    once = factors(date(2025, 9, 30), AS_ROUTED)
    dates = []
    for i, (texts, days, rows) in enumerate(by_date):
        riders = tmp_path / f"path-riders-{i}.parquet"
        write_riders(riders, rows)
        dates.append((riders, tmp_path / f"{texts}.parquet", days, [once, once]))
    loaded = PathRiders.load(dates)
    assert (loaded.days, loaded.columns) == (10, 2)
    # Legs in the order first seen: `1 A>B`, `1 A>B>C`, `2 A>B`.
    got = loaded.by_label([(0, 0), (1, 1), (2, 2)])
    assert got == [(0, [3.0, 3.0]), (1, [2.0, 2.0]), (2, [0.7, 0.7])]


def test_a_quarter_with_no_rate_yet_takes_the_latest() -> None:
    evasion = FareEvasion(rates={(2026, 2): 0.2, (2026, 3): 0.1}, year=None)
    assert filled(evasion, date(2027, 2, 1)).rates == {
        (2026, 2): 0.2,
        (2026, 3): 0.1,
        (2026, 4): 0.1,
        (2027, 1): 0.1,
    }
    assert filled(evasion, date(2026, 9, 30)).rates == evasion.rates
    # June takes Q2's rate, and July to October take Q3's.
    assert average_evasion(evasion, "2026-06", "2026-10") == approx(0.6 / 5)
