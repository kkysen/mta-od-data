"""Test that `routed` routes again only when what it reads changes,
with the routing faked.
The same is tested for each `build` command's output,
which is built for tests to check."""

from collections.abc import Callable
from csv import DictReader
from datetime import date
from pathlib import Path
from shutil import rmtree
from zipfile import ZipFile

import pytest
from routed_run import write_run

from mta_od_data import builds
from mta_od_data.builds import (
    built_mbta_fixture,
    built_platforms,
    built_station_access,
    routed,
)
from mta_od_data.routing import Pick


def write_feed(gtfs: Path, name: str, start: date, end: date) -> None:
    """Write a feed version that has only a calendar, from `start` to `end`."""
    days = "monday,tuesday,wednesday,thursday,friday,saturday,sunday"
    with ZipFile(gtfs / f"{name}.zip", "w") as feed:
        feed.writestr("stops.txt", "stop_id\n")
        feed.writestr("trips.txt", "trip_id\n")
        feed.writestr("stop_times.txt", "trip_id\n")
        feed.writestr(
            "calendar.txt",
            f"service_id,{days},start_date,end_date\n"
            f"daily,1,1,1,1,1,1,1,{start:%Y%m%d},{end:%Y%m%d}\n",
        )


def write_platforms(inputs: Path, platform: str, trains: int) -> None:
    (inputs / "platforms" / "platforms.csv").write_text(
        "route,prev_stop,stop,next_stop,direction,platform,trains\n"
        f"1,101,103,104,S,{platform},{trains}\n"
    )


@pytest.fixture
def runs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> list[list[date]]:
    """Fake the routing, with a cache and inputs of the test's own,
    and return the dates of each run."""
    inputs = tmp_path / "inputs"
    (inputs / "gtfs").mkdir(parents=True)
    write_feed(inputs / "gtfs", "2025-08", date(2025, 8, 1), date(2026, 1, 31))
    (inputs / "od.parquet").write_bytes(b"od")
    for name in ["stations.csv", "access.csv", "platform_edges.csv", "streets.osm.pbf"]:
        (inputs / name).write_text(name)
    # In a directory of its own,
    # since `raptor` reads the platform CSVs next to `platforms.csv`.
    (inputs / "platforms").mkdir()
    write_platforms(inputs, "w1", 10)
    for name in ["stacked_platforms", "platform_levels"]:
        (inputs / "platforms" / f"{name}.csv").write_text(name)
    monkeypatch.setattr(builds, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(builds, "gtfs_feeds", lambda: inputs / "gtfs")

    def od_parquet(path: Path) -> Path:
        return inputs / "od.parquet"

    monkeypatch.setattr(builds, "od_parquet", od_parquet)

    def streets(stations: Path) -> Path:
        return inputs / "streets.osm.pbf"

    monkeypatch.setattr(builds, "streets", streets)
    monkeypatch.setattr(builds, "DEFAULT_STATIONS", inputs / "stations.csv")
    monkeypatch.setattr(
        builds, "DEFAULT_PLATFORMS", inputs / "platforms" / "platforms.csv"
    )
    monkeypatch.setattr(builds, "DEFAULT_ACCESS", inputs / "access.csv")
    routings: list[list[date]] = []

    def route_range(picks: list[Pick], *args: object) -> None:
        out_dir = args[-2]
        assert isinstance(out_dir, Path)
        routings.append([day for day, _, _ in picks])
        out_dir.mkdir()
        write_run(out_dir, [(day, days) for day, _, days in picks])

    monkeypatch.setattr(builds, "route_range", route_range)
    return routings


def picked(manifest: Path) -> list[date]:
    with manifest.open(newline="") as f:
        return [date.fromisoformat(row["date"]) for row in DictReader(f)]


def test_routed_once(runs: list[list[date]], tmp_path: Path) -> None:
    manifest = routed()
    assert routed() == manifest
    assert manifest.parent.parent == tmp_path / "cache" / "routing"
    # One run routes each (month, weekday) from August to December.
    assert runs == [picked(manifest)]
    assert len(runs[0]) == 25


def test_feed_versions_not_read_again(
    runs: list[list[date]], monkeypatch: pytest.MonkeyPatch
) -> None:
    manifest = routed()

    def pick_dates(*args: object) -> list[Pick]:
        raise AssertionError("read every feed version again")

    monkeypatch.setattr(builds, "pick_dates", pick_dates)
    assert routed() == manifest


def test_only_dates_not_yet_routed_are(runs: list[list[date]]) -> None:
    september = routed(start=date(2025, 9, 1), end=date(2025, 9, 30))
    every = routed()
    assert runs[0] == picked(september)
    assert len(runs[0]) == 5
    assert runs[1] == [day for day in picked(every) if day.month != 9]
    # Every date's been routed, but not in one run.
    autumn = routed(start=date(2025, 9, 1), end=date(2025, 11, 30))
    assert len(picked(autumn)) == 15
    assert len(runs) == 2


def test_routed_again_when_inputs_change(
    runs: list[list[date]], tmp_path: Path
) -> None:
    first = routed()
    (tmp_path / "inputs" / "stations.csv").write_text("other stations")
    assert routed() != first
    assert runs[1] == runs[0]
    # The first run is kept, and used again once its inputs are back.
    (tmp_path / "inputs" / "stations.csv").write_text("stations.csv")
    assert routed() == first
    assert len(runs) == 2


def test_platforms_trains_are_not_routed_on(
    runs: list[list[date]], tmp_path: Path
) -> None:
    first = routed()
    write_platforms(tmp_path / "inputs", "w1", 11)
    assert routed() == first
    write_platforms(tmp_path / "inputs", "w2", 11)
    assert routed() != first


def test_interrupted_routing_starts_over(
    runs: list[list[date]], tmp_path: Path
) -> None:
    [run] = {routed().parent.name}
    cache = tmp_path / "cache"
    rmtree(cache)
    half = cache / "routed-dates" / f"{run}.partial"
    half.mkdir(parents=True)
    (half / "paths-2025-08-18.parquet").write_text("half")
    assert routed().exists()
    assert not half.exists()
    assert runs[1] == runs[0]


def test_weekends_are_routed_only_if_asked(runs: list[list[date]]) -> None:
    routed()
    every = picked(routed(weekends=True))
    assert len(every) == 35
    # The weekdays were already routed.
    assert runs[1] == [day for day in every if day.weekday() >= 5]


def test_flags_are_their_own_runs(runs: list[list[date]]) -> None:
    assert routed() != routed(street_walks=True)
    assert routed() != routed(hourly=False)
    assert runs[1] == runs[0]


@pytest.mark.parametrize("name", ["osm_walks.csv", "passages.json5"])
def test_routed_again_for_what_raptor_reads_beside_its_config(
    runs: list[list[date]],
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    name: str,
) -> None:
    config = tmp_path / "inputs" / "raptor" / "assign.json5"
    config.parent.mkdir()
    config.write_text("config")
    (config.parent / name).write_text("walks")
    monkeypatch.setattr(builds, "DEFAULT_CONFIG", config)
    first = routed()
    (config.parent / name).write_text("other walks")
    assert routed() != first


def test_entrances_only_with_street_walks(
    runs: list[list[date]], tmp_path: Path
) -> None:
    plain = routed()
    walked = routed(street_walks=True)
    (tmp_path / "inputs" / "access.csv").write_text("other times")
    assert routed() == plain
    assert routed(street_walks=True) != walked
    # With or without street walks,
    # transfer walks along platforms depend on the platform edges' lengths.
    (tmp_path / "inputs" / "platform_edges.csv").write_text("other lengths")
    assert routed() != plain


def test_routed_again_only_for_a_feed_version_it_routes_on(
    runs: list[list[date]], tmp_path: Path
) -> None:
    gtfs = tmp_path / "inputs" / "gtfs"
    first = routed()
    write_feed(gtfs, "2026-02", date(2026, 2, 1), date(2026, 5, 31))
    assert routed() == first
    # This version is newer and covers December,
    # so only December's dates are routed again, on it.
    write_feed(gtfs, "2026-03", date(2025, 11, 30), date(2026, 1, 31))
    second = routed()
    assert second != first
    december = [day for day in picked(second) if day.month == 12]
    assert runs[1:] == [december]
    # The same version, edited.
    write_feed(gtfs, "2026-03", date(2025, 11, 30), date(2026, 2, 28))
    assert routed() not in {first, second}
    assert runs[1:] == [december, december]


@pytest.fixture
def built(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Fake inputs for each `build` command, and fake builds,
    which write `built` to each of their files."""
    inputs = tmp_path / "inputs"
    (inputs / "gtfs").mkdir(parents=True)
    (inputs / "gtfs" / "feed.zip").write_bytes(b"feed")
    for name in [
        "mbta.zip",
        "stations.csv",
        "entrances.csv",
        "lifts.csv",
        "platforms.csv",
    ]:
        (inputs / name).write_text(name)
    monkeypatch.setattr(builds, "CACHE", tmp_path / "cache")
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
        (built_platforms, ["gtfs/feed.zip"]),
        (
            built_station_access,
            [
                "stations.csv",
                "entrances.csv",
                "lifts.csv",
                "platforms.csv",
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
        # The new text is longer, so the size changes too,
        # for inputs that are keyed by their `stat`.
        (built / name).write_text(f"other {name}")
        entries.add(build())
    assert len(entries) == len(reads) + 1
    assert all(entry.is_dir() for entry in entries)


@pytest.mark.parametrize("build", [built_platforms, built_station_access])
def test_built_again_when_the_extract_is_repinned(
    built: Path, build: Callable[[], Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    first = build()
    monkeypatch.setattr(builds, "EXTRACT_SHA256", "0" * 64)
    assert build() != first


def test_streets_cut_need_no_extract(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    stations = tmp_path / "stations.csv"
    stations.write_text("gtfs_latitude,gtfs_longitude\n40.7,-74.0\n")
    fetched: list[Path] = []

    def fetch_extract() -> Path:
        fetched.append(tmp_path / "extract.osm.pbf")
        return fetched[-1]

    def filter_streets(extract: Path, dest: Path, bounds: object) -> int:
        dest.write_text("streets")
        return 1

    monkeypatch.setattr(builds, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(builds, "fetch_extract", fetch_extract)
    monkeypatch.setattr(builds, "filter_streets", filter_streets)
    first = builds.streets(stations)
    assert builds.streets(stations) == first
    assert len(fetched) == 1
    monkeypatch.setattr(builds, "EXTRACT_SHA256", "0" * 64)
    assert builds.streets(stations) != first
    assert len(fetched) == 2
