"""`route_range`'s manifest, with the routing itself faked."""

from csv import DictReader
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from zipfile import ZipFile

import pytest

from mta_od_data import routing
from mta_od_data._raptor import Version
from mta_od_data.routing import route_range


@dataclass(frozen=True, slots=True)
class FakeSummary:
    path_texts: Path
    report: str = "routed\n"
    riders_in: float = 1.0
    riders_assigned: float = 1.0
    unassigned_no_stops: float = 0.0
    unassigned_unreachable: float = 0.0
    unassigned_no_departure: float = 0.0


def test_manifest_names_files_where_they_will_be(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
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
    building = tmp_path / "abc.partial"
    final = tmp_path / "abc"
    manifest = route_range(
        days,
        tmp_path / "od.parquet",
        tmp_path / "stations.csv",
        tmp_path / "platforms.csv",
        tmp_path / "assign.json5",
        1,
        None,
        building,
        named=final,
    )
    assert manifest == building / "manifest.csv"
    rows = list(DictReader(manifest.open()))
    assert [(r["date"], r["days"], r["day_of_week"]) for r in rows] == [
        ("2025-09-17", "4", "Wednesday"),
        ("2025-09-18", "5", "Thursday"),
    ]
    assert rows[0]["paths"] == str(final / "paths-2025-09-17.parquet")
    assert rows[0]["path_texts"] == str(final / "path-texts-2025-09-17.parquet")
    assert rows[0]["trips"] == str(final / "trips-2025-09-17.parquet")
