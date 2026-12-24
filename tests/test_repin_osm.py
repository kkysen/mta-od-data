"""`repin osm` finds a newer 1st-of-the-month extract in Geofabrik's listing,
checks it against Geofabrik's md5, and repins `platforms.py` by name and sha256."""

from hashlib import md5, sha256
from pathlib import Path

import pytest

from mta_od_data import platforms
from mta_od_data.repin import osm as repin_osm
from mta_od_data.repin.osm import (
    LISTING,
    PIN_FILE,
    listed_md5,
    newest_monthly,
    repin,
    repinned,
)

BASE = "https://download.geofabrik.de/north-america/us/new-york/"


def listing(*names: str) -> str:
    return "\n".join(f'<a href="{BASE}{n}">{n}</a>' for n in names)


def test_listing_is_the_extracts_directory() -> None:
    assert LISTING == BASE


def test_newest_monthly_skips_daily_and_other_formats() -> None:
    page = listing(
        "new-york-260101.osm.pbf",
        "new-york-261101.osm.pbf",
        "new-york-261101.osm.pbf.md5",
        "new-york-261201.osm.pbf",
        "new-york-261201.osm.pbf.md5",
        "new-york-261208.osm.pbf",
        "new-york-270101-free.shp.zip",
        "new-york-latest.osm.pbf",
    )
    assert newest_monthly(page, "new-york-261101.osm.pbf") == "new-york-261201.osm.pbf"


def test_none_newer_than_the_pin() -> None:
    page = listing("new-york-261001.osm.pbf", "new-york-261101.osm.pbf")
    assert newest_monthly(page, "new-york-261101.osm.pbf") is None
    assert newest_monthly("", "new-york-261101.osm.pbf") is None


def test_listed_md5() -> None:
    line = "291fbaf46ea99afb6f51ef287e650cdc  new-york-261201.osm.pbf\n"
    assert (
        listed_md5(line, "new-york-261201.osm.pbf")
        == "291fbaf46ea99afb6f51ef287e650cdc"
    )
    with pytest.raises(ValueError, match="not an md5 line"):
        listed_md5(line, "new-york-261101.osm.pbf")


def test_repinned_moves_both_lines_only() -> None:
    source = PIN_FILE.read_text()
    digest = "0" * 64
    moved = repinned(source, "new-york-261201.osm.pbf", digest)
    assert 'EXTRACT = "new-york-261201.osm.pbf"' in moved
    assert f'EXTRACT_SHA256 = "{digest}"' in moved
    assert (
        moved.replace("new-york-261201.osm.pbf", platforms.EXTRACT).replace(
            digest, platforms.EXTRACT_SHA256
        )
        == source
    )


def test_repinned_needs_each_pin() -> None:
    with pytest.raises(ValueError, match="found 0"):
        repinned('EXTRACT = "x"\n', "y", "0" * 64)


PINNED = "new-york-261101.osm.pbf"
NEWER = "new-york-261201.osm.pbf"


class Geofabrik:
    """Fake Geofabrik serving `pages` and `extract`.
    Records the URLs fetched,
    and the release, name, and content of each upload."""

    def __init__(
        self, monkeypatch: pytest.MonkeyPatch, pages: dict[str, str], extract: bytes
    ) -> None:
        self.fetched: list[str] = []
        self.uploaded: list[tuple[str, str, bytes]] = []

        def fetch_text(url: str) -> str:
            self.fetched.append(url)
            return pages[url]

        def retrieve(url: str, path: Path) -> None:
            self.fetched.append(url)
            path.write_bytes(extract)

        monkeypatch.setattr(repin_osm, "fetch_text", fetch_text)

        def upload_new(release: str, asset: Path) -> None:
            self.uploaded.append((release, asset.name, asset.read_bytes()))

        monkeypatch.setattr(repin_osm, "retrieve", retrieve)
        monkeypatch.setattr(repin_osm, "upload_new", upload_new)


@pytest.fixture
def pin_file(tmp_path: Path) -> Path:
    pin_file = tmp_path / "platforms.py"
    pin_file.write_text(f'EXTRACT = "{PINNED}"\nEXTRACT_SHA256 = "{"1" * 64}"\n')
    return pin_file


def test_up_to_date_reads_only_the_listing(
    tmp_path: Path, pin_file: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    geofabrik = Geofabrik(monkeypatch, {BASE: listing(PINNED)}, b"")
    before = pin_file.read_text()
    assert not repin(pin_file, PINNED, tmp_path / "osm")
    assert geofabrik.fetched == [BASE]
    assert geofabrik.uploaded == []
    assert pin_file.read_text() == before
    assert not (tmp_path / "osm").exists()


def test_newer_fetched_and_repinned(
    tmp_path: Path, pin_file: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    extract = b"extract"
    pages = {
        BASE: listing(PINNED, NEWER),
        f"{BASE}{NEWER}.md5": f"{md5(extract).hexdigest()}  {NEWER}\n",
    }
    geofabrik = Geofabrik(monkeypatch, pages, extract)
    assert repin(pin_file, PINNED, tmp_path / "osm")
    assert geofabrik.fetched == [BASE, f"{BASE}{NEWER}.md5", f"{BASE}{NEWER}"]
    assert (tmp_path / "osm" / NEWER).read_bytes() == extract
    assert geofabrik.uploaded == [(platforms.EXTRACT_RELEASE, NEWER, extract)]
    assert pin_file.read_text() == (
        f'EXTRACT = "{NEWER}"\nEXTRACT_SHA256 = "{sha256(extract).hexdigest()}"\n'
    )


def test_md5_mismatch_refused(
    tmp_path: Path, pin_file: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    pages = {
        BASE: listing(PINNED, NEWER),
        f"{BASE}{NEWER}.md5": f"{md5(b'other').hexdigest()}  {NEWER}\n",
    }
    geofabrik = Geofabrik(monkeypatch, pages, b"extract")
    before = pin_file.read_text()
    with pytest.raises(SystemExit, match="not Geofabrik's"):
        repin(pin_file, PINNED, tmp_path / "osm")
    assert geofabrik.uploaded == []
    assert pin_file.read_text() == before
    assert not (tmp_path / "osm" / NEWER).exists()
