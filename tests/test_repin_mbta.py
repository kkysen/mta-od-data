"""`repin mbta` fetches the pinned MBTA GTFS again.
If the file has been edited, it uploads it as a new release asset,
never overwriting an existing one, and repins `mbta.py`."""

import hashlib
from pathlib import Path

import pytest

from mta_od_data import mbta
from mta_od_data.repin import mbta as repin_mbta
from mta_od_data.repin import release
from mta_od_data.repin.mbta import PIN_FILE, asset_name, repin, repinned

PINNED = hashlib.sha256(b"pinned").hexdigest()
EDITED = hashlib.sha256(b"edited").hexdigest()


def test_asset_named_as_mbta_names_it() -> None:
    assert asset_name(mbta.SHA256) == mbta.ASSET


def test_repinned_moves_only_the_hash() -> None:
    source = PIN_FILE.read_text()
    moved = repinned(source, EDITED)
    assert f'SHA256 = "{EDITED}"' in moved
    assert moved.replace(EDITED, mbta.SHA256) == source


def test_repinned_needs_one_pin() -> None:
    with pytest.raises(ValueError, match="found 0"):
        repinned("URL = 1\n", EDITED)


class Upstream:
    """Fake the MBTA serving `content`, and a release that has `assets`.
    Records the uploads."""

    def __init__(
        self, monkeypatch: pytest.MonkeyPatch, content: bytes, assets: set[str]
    ) -> None:
        self.uploads: list[Path] = []
        self.uploaded: list[bytes] = []

        def fetch(feed: Path) -> Path:
            feed.write_bytes(content)
            return feed

        def gh(args: list[str]) -> str:
            if args[:2] == ["release", "view"]:
                return "".join(f"{a}\n" for a in assets)
            assert args[:3] == ["release", "upload", mbta.RELEASE]
            assert "--clobber" not in args
            self.uploads.append(Path(args[3]))
            self.uploaded.append(Path(args[3]).read_bytes())
            return ""

        monkeypatch.setattr(repin_mbta, "fetch_from_mbta", fetch)
        monkeypatch.setattr(release, "gh", gh)


@pytest.fixture
def pin_file(tmp_path: Path) -> Path:
    pin_file = tmp_path / "mbta.py"
    pin_file.write_text(f'URL = "x"\nSHA256 = "{PINNED}"\n')
    return pin_file


def test_unchanged_left_alone(
    tmp_path: Path, pin_file: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    upstream = Upstream(monkeypatch, b"pinned", set())
    feed = tmp_path / "data" / "feed.zip"
    assert not repin(feed, pin_file, PINNED)
    assert upstream.uploads == []
    assert not feed.exists()
    assert PINNED in pin_file.read_text()


def test_edited_uploaded_and_repinned(
    tmp_path: Path, pin_file: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    upstream = Upstream(monkeypatch, b"edited", {asset_name(PINNED)})
    feed = tmp_path / "data" / "feed.zip"
    assert repin(feed, pin_file, PINNED)
    assert [p.name for p in upstream.uploads] == [asset_name(EDITED)]
    assert upstream.uploaded == [b"edited"]
    assert feed.read_bytes() == b"edited"
    assert pin_file.read_text() == f'URL = "x"\nSHA256 = "{EDITED}"\n'
    assert [p.name for p in feed.parent.iterdir()] == ["feed.zip"]


def test_asset_already_uploaded_not_again(
    tmp_path: Path, pin_file: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    upstream = Upstream(monkeypatch, b"edited", {asset_name(EDITED)})
    feed = tmp_path / "feed.zip"
    assert repin(feed, pin_file, PINNED)
    assert upstream.uploads == []
    assert EDITED in pin_file.read_text()
