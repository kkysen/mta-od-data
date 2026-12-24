"""`fetch_spreadsheet` downloads the pinned station ridership spreadsheet
from its release."""

from hashlib import sha256
from pathlib import Path

import pytest

from mta_od_data import scale_od
from mta_od_data.scale_od import fetch_spreadsheet


@pytest.fixture
def downloads(monkeypatch: pytest.MonkeyPatch) -> list[tuple[str, str]]:
    """Fake downloads of release assets, each holding `spreadsheet`,
    and return the list of those downloaded."""
    fetched: list[tuple[str, str]] = []

    def release_asset(release: str, asset: str, path: Path) -> Path:
        fetched.append((release, asset))
        path.write_bytes(b"spreadsheet")
        return path

    monkeypatch.setattr(scale_od, "release_asset", release_asset)
    return fetched


def test_downloaded_once(
    tmp_path: Path, downloads: list[tuple[str, str]], monkeypatch: pytest.MonkeyPatch
) -> None:
    pinned = sha256(b"spreadsheet").hexdigest()
    monkeypatch.setattr(scale_od, "SPREADSHEET_SHA256", pinned)
    path = tmp_path / "data" / "spreadsheet.xlsx"
    assert fetch_spreadsheet(path).read_bytes() == b"spreadsheet"
    assert fetch_spreadsheet(path) == path
    assert downloads == [(scale_od.SPREADSHEET_RELEASE, scale_od.SPREADSHEET_ASSET)]


def test_other_than_the_pinned_refused(
    tmp_path: Path, downloads: list[tuple[str, str]]
) -> None:
    path = tmp_path / "spreadsheet.xlsx"
    path.write_bytes(b"edited")
    with pytest.raises(SystemExit, match="not the pinned"):
        fetch_spreadsheet(path)
    assert downloads == []
