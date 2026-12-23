"""`repin osm`: Geofabrik publishes a New York extract of the 1st of each month,
so look in its listing for one newer than the pinned one,
and if there is, fetch it, check it against Geofabrik's md5,
upload it to the `osm-extract` release,
and repin `platforms.py` to it by name and sha256.

Only the listing is read to find it;
the extract itself (about 500MB) only once there's a newer one,
as Geofabrik publishes no sha256 to pin it by.
"""

import re
from hashlib import md5, sha256
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import urlopen

from typer import Typer

from mta_od_data import ROOT
from mta_od_data.platforms import (
    DEFAULT_EXTRACT,
    EXTRACT,
    EXTRACT_RELEASE,
    EXTRACT_URL,
)
from mta_od_data.repin.release import upload_new
from mta_od_data.retry import is_transient, retrieve, with_retries

app = Typer()

PIN_FILE = ROOT / "src" / "mta_od_data" / "platforms.py"
LISTING = urljoin(EXTRACT_URL, ".")
# The extract of the 1st of a month: `new-york-261101.osm.pbf` is 2026-11-01's.
MONTHLY = re.compile(r"\bnew-york-\d{4}01\.osm\.pbf\b")
NAME_PIN = re.compile(r'^EXTRACT = "[^"]*"$', re.MULTILINE)
SHA256_PIN = re.compile(r'^EXTRACT_SHA256 = "[0-9a-f]{64}"$', re.MULTILINE)


def fetch_text(url: str) -> str:
    def attempt() -> str:
        with urlopen(url, timeout=60) as response:
            return response.read().decode()

    return with_retries(attempt, is_transient, f"fetching {url}")


def newest_monthly(listing: str, pinned: str) -> str | None:
    """The newest 1st-of-the-month extract named in `listing`, Geofabrik's page,
    if newer than `pinned`.
    By name: `YYMMDD` sorts by date this century."""
    newest = max(MONTHLY.findall(listing), default=pinned)
    return newest if newest > pinned else None


def listed_md5(md5_file: str, name: str) -> str:
    """The md5 that Geofabrik's `<name>.md5`, `<md5>  <name>`, gives `name`."""
    match = re.fullmatch(rf"([0-9a-f]{{32}})\s+\*?{re.escape(name)}\s*", md5_file)
    if match is None:
        raise ValueError(f"not an md5 line for {name}: {md5_file!r}")
    return match.group(1)


def repinned(source: str, name: str, digest: str) -> str:
    """`source`, the text of `platforms.py`, pinned to extract `name` by `digest`."""
    for pin, line in [
        (NAME_PIN, f'EXTRACT = "{name}"'),
        (SHA256_PIN, f'EXTRACT_SHA256 = "{digest}"'),
    ]:
        source, count = pin.subn(line, source)
        if count != 1:
            raise ValueError(f"expected one line like `{line}`, found {count}")
    return source


def fetch_checked(url: str, extract: Path, expected_md5: str) -> str:
    """`url` downloaded to `extract`, checked against `expected_md5`,
    and its sha256; left as `.part` beside it if the md5 is wrong."""
    extract.parent.mkdir(parents=True, exist_ok=True)
    part = extract.with_name(f"{extract.name}.part")
    print(f"fetching {url}")
    retrieve(url, part)
    md5_digest = md5(usedforsecurity=False)
    sha256_digest = sha256()
    with part.open("rb") as f:
        while chunk := f.read(1 << 20):
            md5_digest.update(chunk)
            sha256_digest.update(chunk)
    if md5_digest.hexdigest() != expected_md5:
        raise SystemExit(
            f"{part}: md5 {md5_digest.hexdigest()}, not Geofabrik's {expected_md5}"
        )
    part.replace(extract)
    return sha256_digest.hexdigest()


def repin(
    pin_file: Path = PIN_FILE,
    pinned: str = EXTRACT,
    data: Path = DEFAULT_EXTRACT.parent,
) -> bool:
    """Whether Geofabrik has a newer monthly extract than `pinned`;
    if it has, it's fetched into `data`, uploaded, and `pin_file` is repinned to it."""
    newest = newest_monthly(fetch_text(LISTING), pinned)
    if newest is None:
        print(f"{pinned} is the newest monthly extract in {LISTING}")
        return False
    url = urljoin(LISTING, newest)
    print(f"{newest} is newer than the pinned {pinned}")
    expected_md5 = listed_md5(fetch_text(f"{url}.md5"), newest)
    digest = fetch_checked(url, data / newest, expected_md5)
    # Before it's pinned, so a pin is never moved to an asset that isn't there.
    upload_new(EXTRACT_RELEASE, data / newest)
    pin_file.write_text(repinned(pin_file.read_text(), newest, digest))
    print(f"repinned {pin_file} to {newest}, sha256 {digest}")
    return True


@app.command("osm")
def repin_osm() -> None:
    """Look in Geofabrik's listing for a New York extract of the 1st of a month
    newer than the pinned one, and if there is, fetch it to `data/osm/`,
    upload it to the `osm-extract` release, and repin `platforms.py` to it.
    Needs `gh` signed in with permission to upload to the release."""
    repin()
