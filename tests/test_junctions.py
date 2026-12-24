from datetime import date
from pathlib import Path

import pytest
from pytest import approx
from routed_paths import write_riders, write_texts

from mta_od_data.analyze import junctions_compute
from mta_od_data.analyze.junctions import total
from mta_od_data.analyze.junctions_compute import count
from mta_od_data.analyze.path_riders import (
    filled,
    load_fare_evasion,
)

DEKALB = "DeKalb Junction (B,D,N,Q)"
NOSTRAND = "Nostrand Junction (2,3,4,5)"


def write_date(tmp_path: Path, day: date, days: int, paths: dict[str, float]) -> str:
    """Write a date's paths and their riders, and return its manifest row."""
    write_texts(tmp_path / f"texts-{day}.parquet", list(paths))
    write_riders(
        tmp_path / f"path-riders-{day}.parquet",
        [(0, 1, 2, i, riders) for i, riders in enumerate(paths.values())],
    )
    return f"{day},{days},paths-{day}.parquet,texts-{day}.parquet"


def test_riders_count_once_on_trains_over_the_tracks(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(junctions_compute, "CACHE", tmp_path / "cache")
    january = write_date(
        tmp_path,
        date(2026, 1, 5),
        3,
        {
            # Over the bridge one way and back the other, so counted once.
            "Q Q01>R30 | walk R30>R30 | D R31>D22": 10.0,
            # The other direction, without stopping at DeKalb Av.
            "N R31>Q01": 1.0,
            # Through the tunnel, so not over the junction, and not on its routes.
            "R R29>R30>R31": 100.0,
            # On its routes, but nowhere near it.
            "B D14>D15": 5.0,
            # A walk isn't a train.
            "walk Q01>R30": 1000.0,
            "2 239>241": 7.0,
        },
    )
    october = write_date(tmp_path, date(2026, 10, 6), 1, {"D D22>R31": 50.0})
    manifest = tmp_path / "manifest.csv"
    manifest.write_text(f"date,days,paths,path_texts\n{january}\n{october}\n")

    by_month = count(manifest)
    january_average = by_month["2026-01"]
    assert january_average.average(DEKALB).paid == approx(11)
    assert january_average.average(NOSTRAND).paid == approx(7)
    assert january_average.average("B, D, N, or Q").paid == approx(16)
    assert january_average.average("Q").paid == approx(10)
    # Each date is weighted by the days it stands for.
    every = total(by_month)
    assert every.average(DEKALB).paid == approx((3 * 11 + 50) / 4)
    rates = filled(load_fare_evasion(None), date(2026, 10, 31)).rates
    assert every.average(DEKALB).all == approx(
        (3 * 11 / (1 - rates[2026, 1]) + 50 / (1 - rates[2026, 4])) / 4
    )

    # Each month is cached on its own, and found again wherever its files are.
    def recount(*args: object) -> junctions_compute.Counted:
        raise AssertionError("counted again")

    monkeypatch.setattr(junctions_compute, "count_month", recount)
    linked = tmp_path / "linked"
    linked.mkdir()
    for file in tmp_path.glob("*-2026-10-06.parquet"):
        (linked / file.name).hardlink_to(file)
    (linked / "manifest.csv").write_text(f"date,days,paths,path_texts\n{october}\n")
    assert count(linked / "manifest.csv") == {"2026-10": by_month["2026-10"]}
