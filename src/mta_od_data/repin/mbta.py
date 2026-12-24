"""`repin mbta`.

The MBTA sometimes edits an archived feed in place.
So this refetches the pinned feed from the MBTA,
and if its sha256 has changed, uploads it to the `mbta-gtfs` release as a new asset
and repins `mbta.py` to it.

Only edits to the pinned file are tracked, not newer feeds,
because the fixture's day and stations are chosen for this one.
"""

import re
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlparse

from typer import Typer

from mta_od_data import ROOT
from mta_od_data.mbta import DEFAULT_FEED, RELEASE, SHA256, URL, fetch_from_mbta
from mta_od_data.repin.release import upload_new

app = Typer()

PIN_FILE = ROOT / "src" / "mta_od_data" / "mbta.py"
PIN = re.compile(r'^SHA256 = "[0-9a-f]{64}"$', re.MULTILINE)


def asset_name(digest: str) -> str:
    """The release asset for the pinned feed with `digest`,
    named as `mbta.ASSET` is: `<feed date>-<first 8 hex of its sha256>.zip`."""
    return f"{Path(urlparse(URL).path).stem}-{digest[:8]}.zip"


def repinned(source: str, digest: str) -> str:
    """`source`, the text of `mbta.py`, with `SHA256` set to `digest`."""
    text, count = PIN.subn(f'SHA256 = "{digest}"', source)
    if count != 1:
        raise ValueError(f"expected one `SHA256 = ...` line, found {count}")
    return text


def file_sha256(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            digest.update(chunk)
    return digest.hexdigest()


def repin(
    feed: Path = DEFAULT_FEED, pin_file: Path = PIN_FILE, pinned: str = SHA256
) -> bool:
    """Returns whether the MBTA's copy of the pinned feed has changed.
    If it has, this uploads it (unless it's already on the release),
    moves it to `feed`, and repins `pin_file` to it."""
    feed.parent.mkdir(parents=True, exist_ok=True)
    # Next to `feed`, on the same disk, so it can be moved there without a copy.
    with TemporaryDirectory(dir=feed.parent) as tmp:
        fresh = fetch_from_mbta(Path(tmp) / "fresh.zip")
        digest = file_sha256(fresh)
        if digest == pinned:
            print(f"{URL} is unchanged: sha256 {digest}")
            return False
        print(f"{URL} has changed: sha256 {digest}, not the pinned {pinned}")
        # Upload before repinning, so the pin never points to an asset that isn't there.
        asset = fresh.rename(Path(tmp) / asset_name(digest))
        upload_new(RELEASE, asset)
        asset.replace(feed)
    pin_file.write_text(repinned(pin_file.read_text(), digest))
    print(f"repinned {pin_file} to {digest}")
    return True


@app.command("mbta")
def repin_mbta() -> None:
    """Refetch the pinned MBTA GTFS from the MBTA, and if it's been edited,
    upload it to the `mbta-gtfs` release and repin `mbta.py` to it.
    Needs `gh` signed in with permission to upload to the release."""
    repin()
