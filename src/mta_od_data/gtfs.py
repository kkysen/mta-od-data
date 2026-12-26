"""Fetch static GTFS feed versions for RAPTOR (see `raptor/raptor_design.md`)."""

from csv import DictReader
from hashlib import sha256
from io import TextIOWrapper
from pathlib import Path
from typing import Annotated, NotRequired, TypedDict
from zipfile import ZipFile

import json5
from typer import Option, Typer

from mta_od_data import DATA, ROOT
from mta_od_data.gtfs_replaced import Replaced
from mta_od_data.retry import retrieve

app = Typer()

VERSIONS_FILE = ROOT / "src" / "mta_od_data" / "gtfs_versions.json5"
DEFAULT_GTFS_DIR = DATA / "gtfs"
# Older versions, from the Internet Archive.
ARCHIVED_FILE = ROOT / "src" / "mta_od_data" / "gtfs_archived.json5"
ARCHIVED_GTFS_DIR = DATA / "gtfs-archived"
MOBILITY_DATABASE_FILES = "https://files.mobilitydatabase.org"


def load_versions(path: Path) -> dict[str, str]:
    """Each dataset ID in `path`, with its zip's sha256."""
    versions = json5.loads(path.read_text(), allow_duplicate_keys=False)
    if not (
        isinstance(versions, dict)
        and all(isinstance(k, str) and isinstance(v, str) for k, v in versions.items())
    ):
        raise ValueError(f"{path}: expected dataset IDs mapped to sha256 strings")
    return versions


class ArchivedFeed(TypedDict):
    """Where a feed in `gtfs_archived.json5` came from, and its zip's sha256.
    It's downloaded from a release (`downloads.archived_feeds`), not from `url`."""

    url: str
    sha256: str
    # The trains it's missing a long closure's changes to, and where to get them.
    replaced: NotRequired[Replaced]


def load_archived(path: Path = ARCHIVED_FILE) -> dict[str, ArchivedFeed]:
    """Each feed in `path`, by the name to save it under."""
    return json5.loads(path.read_text(), allow_duplicate_keys=False)


def check_sha256(zip_path: Path, expected: str) -> None:
    digest = sha256(zip_path.read_bytes()).hexdigest()
    if digest != expected:
        raise SystemExit(f"{zip_path}: sha256 {digest}, not the pinned {expected}")


def dataset_url(dataset_id: str) -> str:
    # `mdb-516-202510180014` lives under `mdb-516/`.
    feed_id = dataset_id.rsplit("-", 1)[0]
    return f"{MOBILITY_DATABASE_FILES}/{feed_id}/{dataset_id}/{dataset_id}.zip"


def service_range(zip_path: Path) -> tuple[str, str]:
    """The first and last dates of the service periods in `calendar.txt`, as `YYYYMMDD`.

    This doesn't use `feed_info.txt`, which older versions don't have.
    """
    with ZipFile(zip_path) as z, z.open("calendar.txt") as f:
        rows = list(DictReader(TextIOWrapper(f, encoding="utf-8-sig")))
    return min(r["start_date"] for r in rows), max(r["end_date"] for r in rows)


def download(url: str, expected_sha256: str, out: Path) -> None:
    """Downloads the zip at `url` to `out`, and checks it against `expected_sha256`."""
    print(f"fetching {url}")
    # Download next to `out` and rename into place,
    # so an interrupted fetch never leaves a truncated zip that looks complete.
    part = out.with_suffix(".zip.part")
    retrieve(url, part)
    # A bad download is left as `.zip.part`, never as the zip.
    check_sha256(part, expected_sha256)
    part.replace(out)


def fetch_version(
    dataset_id: str, expected_sha256: str, out_dir: Path, *, force: bool
) -> None:
    """Fetches the zip of `dataset_id` into `out_dir` if it's missing or `force` is set,
    and checks it against `expected_sha256` either way."""
    out = out_dir / f"{dataset_id}.zip"
    if out.exists() and not force:
        print(f"skip: {out} already exists (use --force to refetch)")
        check_sha256(out, expected_sha256)
    else:
        download(dataset_url(dataset_id), expected_sha256, out)
    start, end = service_range(out)
    print(f"{out}: service {start} to {end}")


@app.command("gtfs")
def fetch_gtfs(
    out_dir: Annotated[
        Path, Option(help="Directory to download feed zips into")
    ] = DEFAULT_GTFS_DIR,
    versions_file: Annotated[
        Path, Option(help="JSON5 map of Mobility Database dataset IDs to sha256")
    ] = VERSIONS_FILE,
    force: Annotated[bool, Option(help="Refetch zips that already exist")] = False,
) -> None:
    """Download every static GTFS feed version in the versions file.

    \b
    Examples:
        mta-od-data fetch gtfs
        mta-od-data fetch gtfs --force
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    for dataset_id, digest in load_versions(versions_file).items():
        fetch_version(dataset_id, digest, out_dir, force=force)
