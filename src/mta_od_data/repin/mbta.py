"""`repin mbta`: the MBTA edits an archived feed in place now and then,
so refetch the pinned one from the MBTA, and if its sha256 has changed,
upload it to the `mbta-gtfs` release as a new asset and repin `mbta.py` to it.

Only edits to the pinned file are tracked, not newer feeds:
the fixture's day and stations are chosen for this one.
"""

import re
import subprocess
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlparse

from typer import Typer

from mta_od_data import ROOT
from mta_od_data.mbta import DEFAULT_FEED, RELEASE, SHA256, URL, fetch_from_mbta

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


def gh(args: list[str]) -> str:
    """`gh` run with `args`, its output, failing on a nonzero exit."""
    return subprocess.run(
        ["gh", *args], check=True, capture_output=True, text=True
    ).stdout


def release_assets() -> set[str]:
    out = gh(["release", "view", RELEASE, "--json", "assets", "--jq", ".assets[].name"])
    return set(out.split())


def repin(
    feed: Path = DEFAULT_FEED, pin_file: Path = PIN_FILE, pinned: str = SHA256
) -> bool:
    """Whether the MBTA's copy of the pinned feed has changed;
    if it has, it's uploaded (unless already there), moved to `feed`,
    and `pin_file` is repinned to it."""
    feed.parent.mkdir(parents=True, exist_ok=True)
    # Beside `feed`, on the same disk, so it moves there without a copy.
    with TemporaryDirectory(dir=feed.parent) as tmp:
        fresh = fetch_from_mbta(Path(tmp) / "fresh.zip")
        digest = file_sha256(fresh)
        if digest == pinned:
            print(f"{URL} is unchanged: sha256 {digest}")
            return False
        print(f"{URL} has changed: sha256 {digest}, not the pinned {pinned}")
        # Uploaded first, so a pin is never moved to an asset that isn't there.
        # Never overwritten: an earlier run may have uploaded this one already.
        asset = fresh.rename(Path(tmp) / asset_name(digest))
        if asset.name in release_assets():
            print(f"{asset.name} is already in the {RELEASE} release")
        else:
            print(f"uploading {asset.name} to the {RELEASE} release")
            gh(["release", "upload", RELEASE, str(asset)])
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
