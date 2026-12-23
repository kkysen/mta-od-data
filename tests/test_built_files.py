"""Each checked-in file a `build` command writes
must match what the command builds now.

Each command builds into the cache (`builds.built_platforms` and the rest),
keyed on everything it reads, so the checked-in files are never rewritten here,
and a commit that changes none of a command's inputs checks it in no time:
the failure says which command to run to review and commit the difference.
Each fetches the inputs it reads when they're missing
(Geofabrik's ~500MB New York extract, the GTFS feeds, data.ny.gov, the MBTA's feed),
and builds again in minutes when one changes,
so they're marked `e2e`, like the reports, and skipped by `SKIP=pytest-e2e`.
Every input is pinned:
the extract, the feeds' versions, and data.ny.gov's CSVs checked in to `data/`,
so this fails only when a command or one of those inputs changes, until it's rebuilt.
"""

from pathlib import Path

import pytest

from mta_od_data import ROOT
from mta_od_data.access import EDGES, TABLE
from mta_od_data.builds import built_mbta_fixture, built_platforms, built_station_access
from mta_od_data.mbta import DEFAULT_FIXTURE
from mta_od_data.platforms import (
    DEFAULT_AREAS_OUT,
    DEFAULT_LEVELS_OUT,
    DEFAULT_OUT,
    DEFAULT_STACKED_OUT,
)

pytestmark = pytest.mark.e2e


def assert_unchanged(checked_in: Path, fresh: Path, command: str) -> None:
    assert fresh.read_text() == checked_in.read_text(), (
        f"{checked_in.resolve().relative_to(ROOT.resolve())} is stale: "
        f"run `uv run mta-od-data build {command}` and commit the result"
    )


def test_platforms_are_up_to_date() -> None:
    fresh = built_platforms()
    for path in [
        DEFAULT_OUT,
        DEFAULT_AREAS_OUT,
        DEFAULT_STACKED_OUT,
        DEFAULT_LEVELS_OUT,
    ]:
        assert_unchanged(path, fresh / path.name, "platforms")


def test_station_access_is_up_to_date() -> None:
    fresh = built_station_access()
    for path in [TABLE, EDGES]:
        assert_unchanged(path, fresh / path.name, "station-access")


def test_mbta_fixture_is_up_to_date() -> None:
    fresh = built_mbta_fixture()
    for path in sorted(DEFAULT_FIXTURE.iterdir()):
        assert_unchanged(path, fresh / path.name, "mbta-fixture")
    assert sorted(p.name for p in fresh.iterdir()) == sorted(
        p.name for p in DEFAULT_FIXTURE.iterdir()
    )
