"""`routed` routes again only when what it reads changes, with the routing faked,
and the same of what each `build` command writes, for the tests to check."""

from collections.abc import Callable
from datetime import date
from pathlib import Path

import pytest

from mta_od_data import builds
from mta_od_data.builds import (
    built_mbta_fixture,
    built_platforms,
    built_station_access,
    routed,
)


@pytest.fixture
def runs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> list[Path]:
    """Each run routed, into a cache and from inputs of its own."""
    inputs = tmp_path / "inputs"
    (inputs / "gtfs").mkdir(parents=True)
    (inputs / "gtfs" / "feed.zip").write_bytes(b"feed")
    (inputs / "od.parquet").write_bytes(b"od")
    for name in ["stations.csv", "access.csv", "platform_edges.csv", "streets.osm.pbf"]:
        (inputs / name).write_text(name)
    # Alone, as `raptor` reads the platform CSVs beside it.
    (inputs / "platforms").mkdir()
    (inputs / "platforms" / "platforms.csv").write_text("platforms")
    monkeypatch.setattr(builds, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(builds, "gtfs_feeds", lambda: inputs / "gtfs")
    monkeypatch.setattr(builds, "od_parquet", lambda: inputs / "od.parquet")

    def streets(stations: Path) -> Path:
        return inputs / "streets.osm.pbf"

    monkeypatch.setattr(builds, "streets", streets)
    monkeypatch.setattr(builds, "DEFAULT_STATIONS", inputs / "stations.csv")
    monkeypatch.setattr(
        builds, "DEFAULT_PLATFORMS", inputs / "platforms" / "platforms.csv"
    )
    monkeypatch.setattr(builds, "DEFAULT_ACCESS", inputs / "access.csv")
    built: list[Path] = []

    def route_range(start: date, *args: object) -> Path:
        *_, out_dir, named = args
        assert isinstance(out_dir, Path) and isinstance(named, Path)
        built.append(named)
        out_dir.mkdir()
        (out_dir / "manifest.csv").write_text(f"date\n{start}\n")
        return out_dir / "manifest.csv"

    monkeypatch.setattr(builds, "route_range", route_range)
    return built


def test_routed_once(runs: list[Path], tmp_path: Path) -> None:
    manifest = routed()
    assert routed() == manifest
    assert runs == [manifest.parent]
    assert manifest.parent.parent == tmp_path / "cache" / "routing"
    assert manifest.read_text() == "date\n2025-08-11\n"


def test_routed_again_when_inputs_change(runs: list[Path], tmp_path: Path) -> None:
    first = routed()
    (tmp_path / "inputs" / "stations.csv").write_text("other stations")
    second = routed()
    assert second != first
    assert runs == [first.parent, second.parent]
    # The first is kept, and read again for its own inputs.
    (tmp_path / "inputs" / "stations.csv").write_text("stations.csv")
    assert routed() == first
    assert len(runs) == 2


def test_flags_and_dates_are_their_own_runs(runs: list[Path]) -> None:
    plain = routed()
    walked = routed(street_walks=True)
    shorter = routed(end=date(2025, 9, 30))
    assert len({plain, walked, shorter}) == 3
    assert len(runs) == 3


def test_entrances_only_with_street_walks(runs: list[Path], tmp_path: Path) -> None:
    plain = routed()
    walked = routed(street_walks=True)
    (tmp_path / "inputs" / "access.csv").write_text("other times")
    assert routed() == plain
    assert routed(street_walks=True) != walked


@pytest.fixture
def built(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Each `build` command's inputs, of its own, and its build faked:
    the inputs it read, joined, in each file it writes."""
    inputs = tmp_path / "inputs"
    (inputs / "gtfs").mkdir(parents=True)
    (inputs / "gtfs" / "feed.zip").write_bytes(b"feed")
    for name in [
        "extract.osm.pbf",
        "mbta.zip",
        "stations.csv",
        "entrances.csv",
        "lifts.csv",
        "platforms.csv",
    ]:
        (inputs / name).write_text(name)
    monkeypatch.setattr(builds, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(builds, "fetch_extract", lambda: inputs / "extract.osm.pbf")
    monkeypatch.setattr(builds, "gtfs_feeds", lambda: inputs / "gtfs")
    monkeypatch.setattr(builds, "fetch_feed", lambda: inputs / "mbta.zip")
    monkeypatch.setattr(builds, "stations_csv", lambda: inputs / "stations.csv")
    monkeypatch.setattr(builds, "entrances_csv", lambda: inputs / "entrances.csv")
    monkeypatch.setattr(builds, "lifts_csv", lambda: inputs / "lifts.csv")
    monkeypatch.setattr(builds, "DEFAULT_PLATFORMS", inputs / "platforms.csv")

    def write(*outs: Path) -> None:
        for out in outs:
            out.parent.mkdir(exist_ok=True)
            out.write_text("built")

    monkeypatch.setattr(builds, "build_platforms", write)
    monkeypatch.setattr(builds, "build_station_access", write)

    def fixture(out: Path) -> None:
        write(out / "stops.txt")

    monkeypatch.setattr(builds, "build_mbta_fixture", fixture)
    return inputs


@pytest.mark.parametrize(
    ("build", "reads"),
    [
        (built_platforms, ["gtfs/feed.zip", "extract.osm.pbf"]),
        (
            built_station_access,
            [
                "stations.csv",
                "entrances.csv",
                "lifts.csv",
                "platforms.csv",
                "extract.osm.pbf",
            ],
        ),
        (built_mbta_fixture, ["mbta.zip"]),
    ],
)
def test_built_again_when_each_input_changes(
    built: Path, build: Callable[[], Path], reads: list[str]
) -> None:
    first = build()
    assert build() == first
    entries = {first}
    for name in reads:
        # Longer, so its size changes too, for what's keyed by `stat`.
        (built / name).write_text(f"other {name}")
        entries.add(build())
    assert len(entries) == len(reads) + 1
    assert all(entry.is_dir() for entry in entries)
