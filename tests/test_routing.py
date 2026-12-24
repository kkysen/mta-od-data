"""Test `route_range`'s manifest, with the routing itself faked,
and splitting runs into their dates and joining them again."""

from csv import DictReader
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from zipfile import ZipFile

import pytest
from routed_run import KINDS, write_run

from mta_od_data import routing
from mta_od_data._raptor import Version
from mta_od_data.routing import join_runs, read_rows, route_range, split_run, write_rows


@dataclass(frozen=True, slots=True)
class FakeSummary:
    path_texts: Path
    report: str = "routed\n"
    riders_in: float = 1.0
    riders_assigned: float = 1.0
    unassigned_no_stops: float = 0.0
    unassigned_unreachable: float = 0.0
    unassigned_no_departure: float = 0.0


def test_manifest_of_each_date(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    with ZipFile(tmp_path / "feed.zip", "w") as zipped:
        zipped.writestr("stops.txt", "stop_id\n")
        zipped.writestr("trips.txt", "trip_id\n")
        zipped.writestr("stop_times.txt", "trip_id\n")
        zipped.writestr(
            "calendar.txt",
            "service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,"
            "start_date,end_date\n"
            "daily,1,1,1,1,1,1,1,20250901,20250930\n",
        )
    feed = Version.open(tmp_path / "feed.zip")
    days = [(date(2025, 9, 17), feed, 4), (date(2025, 9, 18), feed, 5)]

    def assign_dates(
        jobs: list[tuple[Version, date, Path]], *_: object
    ) -> list[FakeSummary]:
        return [
            FakeSummary(out.with_name(f"path-texts-{day}.parquet"))
            for _, day, out in jobs
        ]

    monkeypatch.setattr(routing, "assign_dates", assign_dates)
    run = tmp_path / "abc"
    manifest = route_range(
        days,
        tmp_path / "od.parquet",
        tmp_path / "stations.csv",
        tmp_path / "platforms.csv",
        tmp_path / "assign.json5",
        1,
        None,
        run,
    )
    assert manifest == run / "manifest.csv"
    rows = list(DictReader(manifest.open()))
    assert [(r["date"], r["days"], r["day_of_week"]) for r in rows] == [
        ("2025-09-17", "4", "Wednesday"),
        ("2025-09-18", "5", "Thursday"),
    ]
    assert rows[0]["paths"] == str(run / "paths-2025-09-17.parquet")
    assert rows[0]["path_texts"] == str(run / "path-texts-2025-09-17.parquet")
    assert rows[0]["trips"] == str(run / "trips-2025-09-17.parquet")


def test_runs_split_and_joined(tmp_path: Path) -> None:
    days = [date(2025, 9, 16), date(2025, 9, 17), date(2025, 9, 18)]
    # Two dates routed together share a texts file.
    # A third is routed separately, with a texts file of the same name.
    together = tmp_path / "together"
    together.mkdir()
    write_run(together, [(days[0], 1), (days[1], 1)])
    apart = tmp_path / "apart"
    apart.mkdir()
    write_run(apart, [(days[0], 1), (days[2], 1)], "again")
    for run, day in [(together, days[0]), (together, days[1]), (apart, days[2])]:
        split_run(run, day, tmp_path / str(day))
        assert len(read_rows(tmp_path / str(day))) == 1
    assert {f.name for f in (tmp_path / str(days[1])).iterdir()} == {
        "manifest.csv",
        # The shared texts file, named for the other date.
        "path-texts-2025-09-16.parquet",
        *(f"{kind}-2025-09-17.parquet" for kind in KINDS),
    }

    final = tmp_path / "final"
    weighed = [(tmp_path / str(day), i) for i, day in enumerate(days, 3)]
    join_runs(weighed, final, tmp_path / "moved")
    rows = read_rows(final)
    assert [(r["date"], r["days"]) for r in rows] == [
        ("2025-09-16", "3"),
        ("2025-09-17", "4"),
        ("2025-09-18", "5"),
    ]
    texts = [Path(r["path_texts"]) for r in rows]
    assert [t.name for t in texts] == [
        "path-texts-2025-09-16.parquet",
        "path-texts-2025-09-16.parquet",
        "path-texts-2025-09-18.parquet",
    ]
    assert {t.parent for t in texts} == {tmp_path / "moved"}
    assert (final / texts[0].name).read_text() == "routed texts"
    assert (final / texts[2].name).read_text() == "again texts"
    assert (final / "paths-2025-09-18.parquet").read_text() == "again paths 2025-09-18"


def test_run_without_hourly_paths_joined(tmp_path: Path) -> None:
    day = date(2025, 9, 17)
    run = tmp_path / "run"
    run.mkdir()
    write_run(run, [(day, 1)])
    (run / f"paths-{day}.parquet").unlink()
    write_rows(run, [row | {"paths": ""} for row in read_rows(run)])
    split_run(run, day, tmp_path / "split")
    join_runs([(tmp_path / "split", 4)], tmp_path / "final", tmp_path / "moved")
    [row] = read_rows(tmp_path / "final")
    assert row["paths"] == ""
    assert not (tmp_path / "final" / f"paths-{day}.parquet").exists()
    assert (tmp_path / "final" / f"path-riders-{day}.parquet").exists()
