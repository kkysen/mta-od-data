"""The downloaded files that the reports read, fetched into `data/` when missing.
They're kept there rather than in the cache,
because a download needn't be fetched again,
and the MTA's or the Mobility Database's copy can change or disappear.
Geofabrik's extract and the station ridership spreadsheet
are downloaded from releases too,
but by the code that reads them
(`platforms.fetch_extract`, `scale_od.fetch_spreadsheet`).

The OD Parquet is handled here too.
It's converted from a 27 GB CSV by `fetch od`
or downloaded from the `od-data` release, and both give the same file.
This module is separate from `builds`,
so that the `analyze` commands that read only the OD Parquet
don't import everything that routing does.
"""

from pathlib import Path

from mta_od_data.artifacts import CACHE, cached, key, modules
from mta_od_data.gtfs import (
    ARCHIVED_FILE,
    ARCHIVED_GTFS_DIR,
    DEFAULT_GTFS_DIR,
    VERSIONS_FILE,
    check_sha256,
    fetch_version,
    load_archived,
    load_versions,
)
from mta_od_data.gtfs_replaced import write_replaced
from mta_od_data.prepare import (
    COMPLEXES_URL,
    DEFAULT_COMPLEXES_CSV,
    DEFAULT_ENTRANCES_CSV,
    DEFAULT_LIFTS_CSV,
    DEFAULT_PARQUET,
    DEFAULT_STATIONS_CSV,
    DEFAULT_YEAR,
    ENTRANCES_URL,
    LIFTS_URL,
    STATIONS_URL,
    convert_od_to_parquet,
    fetch_csv,
    od_csv,
)
from mta_od_data.retry import run_download

# The release that holds the OD Parquets (see `README.md`).
OD_RELEASE = "od-data"
# The release that holds the feeds in `gtfs_archived.json5`, as `<name>.zip`.
ARCHIVED_RELEASE = "mta-gtfs-archive"


def release_asset(release: str, asset: str, path: Path) -> Path:
    """Downloads `asset` from `release` to `path`, with retries.
    `path` is only written once the whole file has arrived."""
    print(f"downloading {asset} from the {release} release")
    part = path.with_name(f"{path.name}.part")
    run_download(
        [
            "gh",
            "release",
            "download",
            release,
            "--pattern",
            asset,
            "--output",
            str(part),
            "--clobber",
        ],
        f"downloading {asset}",
    )
    part.replace(path)
    return path


def od_parquet(path: Path = DEFAULT_PARQUET) -> Path:
    """The path of an OD Parquet, created if it's missing.
    The 2025 one is converted from the extract's CSV if that exists.
    Otherwise the Parquet is downloaded from the release,
    which has each year's under its file name."""
    if path.exists():
        return path
    if path == DEFAULT_PARQUET and od_csv(DEFAULT_YEAR).exists():
        convert_od_to_parquet(od_csv(DEFAULT_YEAR), path, False, None)
        return path
    return release_asset(OD_RELEASE, path.name, path)


def complexes_csv() -> Path:
    """The complex reference CSV, fetched from data.ny.gov if it's missing."""
    return fetch_reference(COMPLEXES_URL, DEFAULT_COMPLEXES_CSV)


def stations_csv() -> Path:
    """The station reference CSV, fetched from data.ny.gov if it's missing."""
    return fetch_reference(STATIONS_URL, DEFAULT_STATIONS_CSV)


def entrances_csv() -> Path:
    """Every subway entrance, fetched from data.ny.gov if it's missing."""
    return fetch_reference(ENTRANCES_URL, DEFAULT_ENTRANCES_CSV)


def lifts_csv() -> Path:
    """Every elevator and escalator, fetched from data.ny.gov if it's missing."""
    return fetch_reference(LIFTS_URL, DEFAULT_LIFTS_CSV)


def fetch_reference(url: str, path: Path) -> Path:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        fetch_csv(url, path, force=False)
    return path


def gtfs_feeds(gtfs_dir: Path = DEFAULT_GTFS_DIR) -> Path:
    """Returns `gtfs_dir`, after fetching into it
    every feed version in `gtfs_versions.json5` that's missing,
    and checking each against its pinned sha256."""
    gtfs_dir.mkdir(parents=True, exist_ok=True)
    for dataset_id, digest in load_versions(VERSIONS_FILE).items():
        zip_path = gtfs_dir / f"{dataset_id}.zip"
        if zip_path.exists():
            check_sha256(zip_path, digest)
        else:
            fetch_version(dataset_id, digest, gtfs_dir, force=False)
    return gtfs_dir


def archived_feeds(gtfs_dir: Path = ARCHIVED_GTFS_DIR) -> Path:
    """A folder of the feeds in `gtfs_archived.json5`,
    with the trains that a feed has `replaced`.
    Each feed that's missing from `gtfs_dir` is downloaded into it from the release,
    and each is checked against its pinned sha256."""
    gtfs_dir.mkdir(parents=True, exist_ok=True)
    archived = load_archived()
    saved = {name: gtfs_dir.resolve() / f"{name}.zip" for name in archived}
    for name, feed in archived.items():
        if saved[name].exists():
            check_sha256(saved[name], feed["sha256"])
        else:
            # A bad download is left as `.zip.part`, never as the zip.
            part = saved[name].with_suffix(".zip.part")
            release_asset(ARCHIVED_RELEASE, saved[name].name, part)
            check_sha256(part, feed["sha256"])
            part.replace(saved[name])

    def build(tmp: Path) -> None:
        tmp.mkdir()
        for name, feed in archived.items():
            out = tmp / saved[name].name
            if replaced := feed.get("replaced"):
                write_replaced(saved[name], saved[replaced["feed"]], out, replaced)
            else:
                out.symlink_to(saved[name])

    entry = key(
        [*modules("mta_od_data.gtfs_replaced"), ARCHIVED_FILE, *saved.values()], [], ()
    )
    return cached(CACHE / "gtfs-archived" / entry, build)
