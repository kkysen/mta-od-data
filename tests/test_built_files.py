"""Each checked-in file a `build` command writes
must match what the command builds now.

Every command runs through the CLI's own `app`, in this process,
into `tmp_path`, so the checked-in files are never rewritten here:
the failure says which command to run to review and commit the difference.
Each fetches the inputs it reads when they're missing
(Geofabrik's ~500MB New York extract, the GTFS feeds, data.ny.gov, the MBTA's feed),
so they're marked `e2e`, like the reports, and skipped by `SKIP=pytest-e2e`.
Every input is pinned:
the extract, the feeds' versions, and data.ny.gov's CSVs checked in to `data/`,
so this fails only when a command or one of those inputs changes, until it's rebuilt.
"""

from pathlib import Path

import pytest

from mta_od_data import DATA, ROOT
from mta_od_data.cli import app
from mta_od_data.mbta import DEFAULT_FIXTURE
from mta_od_data.platforms import (
    DEFAULT_AREAS_OUT,
    DEFAULT_LEVELS_OUT,
    DEFAULT_OUT,
    DEFAULT_STACKED_OUT,
)

pytestmark = pytest.mark.e2e


def build(*args: str) -> None:
    with pytest.raises(SystemExit) as exit:
        app(args=["build", *args], prog_name="mta-od-data")
    assert exit.value.code in (0, None), f"`mta-od-data build {' '.join(args)}` failed"


def assert_unchanged(checked_in: Path, fresh: Path, command: str) -> None:
    assert fresh.read_text() == checked_in.read_text(), (
        f"{checked_in.relative_to(ROOT)} is stale: "
        f"run `uv run mta-od-data build {command}` and commit the result"
    )


def test_platforms_are_up_to_date(tmp_path: Path) -> None:
    checked_in = [
        DEFAULT_OUT,
        DEFAULT_AREAS_OUT,
        DEFAULT_STACKED_OUT,
        DEFAULT_LEVELS_OUT,
    ]
    build(
        "platforms",
        "--out",
        str(tmp_path / DEFAULT_OUT.name),
        "--areas-out",
        str(tmp_path / DEFAULT_AREAS_OUT.name),
        "--stacked-out",
        str(tmp_path / DEFAULT_STACKED_OUT.name),
        "--levels-out",
        str(tmp_path / DEFAULT_LEVELS_OUT.name),
    )
    for path in checked_in:
        assert_unchanged(path, tmp_path / path.name, "platforms")


def test_station_access_is_up_to_date(tmp_path: Path) -> None:
    build(
        "station-access",
        "--out",
        str(tmp_path / "station_access.csv"),
        "--edges-out",
        str(tmp_path / "platform_edges.csv"),
    )
    for name in ["station_access.csv", "platform_edges.csv"]:
        assert_unchanged(DATA / name, tmp_path / name, "station-access")


def test_mbta_fixture_is_up_to_date(tmp_path: Path) -> None:
    build("mbta-fixture", "--fixture", str(tmp_path))
    for path in sorted(DEFAULT_FIXTURE.iterdir()):
        assert_unchanged(path, tmp_path / path.name, "mbta-fixture")
    assert sorted(p.name for p in tmp_path.iterdir()) == sorted(
        p.name for p in DEFAULT_FIXTURE.iterdir()
    )
