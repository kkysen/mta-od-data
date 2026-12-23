"""What the reports read that's downloaded, fetched when missing into `data/`,
where it's kept rather than in the cache: a download needn't be fetched again,
and the MTA's or the Mobility Database's copy can change or go.
Geofabrik's extract, from a release too,
and the station ridership spreadsheet are fetched beside
what reads them (`platforms.fetch_extract`, `scale_od.fetch_spreadsheet`).

The OD Parquet is here too: it's converted from a 27 GB CSV by `fetch od`
or downloaded from the `od-data` release, and both give the same file.
Apart from `builds`, so that the `analyze` commands reading only it
don't import all that routing does.
"""

from pathlib import Path

from mta_od_data.gtfs import (
    DEFAULT_GTFS_DIR,
    VERSIONS_FILE,
    check_sha256,
    fetch_version,
    load_versions,
)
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

# The release the OD Parquet is an asset of (see `README.md`).
OD_RELEASE = "od-data"


def release_asset(release: str, asset: str, path: Path) -> Path:
    """The release's `asset`, downloaded whole to `path`, with retries."""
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
    """An OD Parquet, built from the 2025 extract's CSV if it's missing and that one,
    or else downloaded from the release, which has each year's by its name."""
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
    """`gtfs_dir`, with every feed version in `gtfs_versions.json5` fetched into it,
    each checked against its pinned sha256."""
    gtfs_dir.mkdir(parents=True, exist_ok=True)
    for dataset_id, digest in load_versions(VERSIONS_FILE).items():
        zip_path = gtfs_dir / f"{dataset_id}.zip"
        if zip_path.exists():
            check_sha256(zip_path, digest)
        else:
            fetch_version(dataset_id, digest, gtfs_dir, force=False)
    return gtfs_dir
