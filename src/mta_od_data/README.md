# The `mta-od-data` Package

This covers `scale-od`, `fetch`, `build`, and `repin`,
[how the pieces fit together](#how-the-pieces-fit-together), and the [tests](#tests).
See also [`analyze`](analyze/README.md), and [`raptor`, `ridership`, and `peak-loads`](../../raptor/README.md).

## `scale-od`

Fits factors that scale the OD data's trips
to another year's counted station entries,
for each station complex and (month, weekday) slice.
The entries come from the mta.info ridership spreadsheet,
a pinned copy of which is on the `station-ridership` release.
With `--to-counts`, it instead levels the data to its own year's counts.
`ridership` fits the factors it needs to scale to 2019 itself, using the cache,
so you don't need to run `scale-od` first.

```sh
uv run mta-od-data scale-od --year 2019 --out data/mta_od_scaled_to_2019.factors.parquet
```

See also [`scale_od.py`](scale_od.py) and `--help`.

## `fetch`

`fetch` saves everything it downloads under the gitignored `data/`.
Every other command downloads what it needs when it's missing,
so you only need `fetch` to download ahead of time or to refresh.

### `fetch od`

Downloads the station reference CSVs:
the complexes, the stations, and the entrances, elevators, and escalators that `build station-access` reads.
It also converts a year's OD CSV into Parquet (`data/mta_od_<year>.parquet`)
for fast repeated querying.
`--year` picks the year (2021 or later, default 2025).
The CSV is downloaded to `data/mta_od_<year>.csv` if it's missing.
`--out` changes where the Parquet is written.
`--stations-only` downloads only the station reference data again.
To skip the conversion, you can download the finished Parquet instead
([the release asset](#the-prepared-parquet-as-a-release-asset)).

```sh
uv run mta-od-data fetch od
```

What it reads:

- **OD ridership**: MTA's "Subway Origin-Destination Ridership Estimate" extract
  (not committed here, see [`.gitignore`](../../.gitignore): it's a 27GB CSV).
  Each row is an (origin station complex, destination station complex, date, hour)
  with an estimated rider count.
  `fetch od` downloads it from data.ny.gov to `data/mta_od_<year>.csv` when it's missing.
  The 2025 data is used here, and each year from 2021 on has its own dataset.
  You can also skip this and download the Parquet that `fetch od` builds from it (below).
- **Station reference data**: `fetch od` downloads these from data.ny.gov:
  - "Subway Stations and Complexes"
    (resource `5f5g-n3cz`, one row per station complex:
    borough, routes served, and latitude and longitude).
  - The per-station dataset (resource `39hk-dx4f`).
    It's needed because a complex can combine several physical stations
    (e.g. Times Sq-42 St/Port Authority Bus Terminal),
    and the center of the complex can be far from any actual platform.
  - Every subway entrance (resource `i9wp-a4ja`)
    and every elevator and escalator (resource `94fv-bak7`),
    which `build station-access` reads.

The Parquet is much smaller than the extract it's built from
(351MB instead of 1.5GB for 2025), with no information lost:

- The origin and destination name, latitude, longitude, and point columns are dropped.
  Each is determined by the complex ID next to it,
  so they just repeat the station reference CSVs on every row.
  `analyze` looks them up by complex ID instead.
- `Timestamp` is dropped too.
  It's a single made-up value for each (year, month, day of week, hour) group,
  and `DayCoverage` rebuilds it from those columns.
- Ridership is stored as `DECIMAL(9, 4)`,
  which holds every value in the data exactly.
  It's stored as an integer, which compresses, unlike a `DOUBLE`.
- Rows are sorted by year, month, and day of week, then by origin and destination.
  This puts long runs of identical values in the ID columns, which alone saves ~190MB.
  Sorting by day first lets `raptor` read only the parts of the file that have the days it routes.

#### The prepared Parquet, as a release asset

`data/mta_od_2025.parquet` is too big to commit (351MB for 2025),
but small enough to download in seconds, so it's attached to the `od-data` GitHub release.
Any command that reads it downloads it if it's missing.
CI does too, where the reports are run again, including routing, whenever anything they read changes.
Anyone, including a fresh clone, can get it without rebuilding it from the 27GB CSV:

```sh
gh release download od-data --pattern mta_od_2025.parquet --dir data
```

Publish (or replace) it from a machine that has run `fetch od`:

```sh
# first time only
gh release create od-data --title 'OD dataset' \
    --notes 'Parquet built by `mta-od-data fetch od` from the 2025 extract.'

gh release upload od-data data/mta_od_2025.parquet --clobber
```

Other years are attached to the same release, each as its own Parquet.
For example, 2026 (January to November, 331MB):

```sh
uv run mta-od-data fetch od --year 2026
gh release upload od-data data/mta_od_2026.parquet --clobber

gh release download od-data --pattern mta_od_2026.parquet --dir data
```

### `fetch gtfs`

Downloads every static GTFS feed version listed in
[`gtfs_versions.json5`](gtfs_versions.json5) to `data/gtfs/`.
These are the timetables that `raptor` routes on and `build platforms` maps.
Both download any missing versions themselves, so you only need this to download them ahead of time.
That file lists a sha256 for each version, and every zip is checked against it, whether just downloaded or already there.
A mismatch stops with an error, and a bad download is never saved as the zip.
The zips are kept exactly as the MTA published them.
The reports route on a copy with the MTA's known mistakes fixed,
which are listed in [`gtfs_corrections.json5`](gtfs_corrections.json5).

```sh
uv run mta-od-data fetch gtfs
```

See also [`raptor/README.md`](../../raptor/README.md#running-it).

### `fetch mbta`

Downloads a pinned version of the MBTA's GTFS to `data/mbta-gtfs/` (~22MB)
and checks it against its pinned hash.
Unlike the MTA's feed, it includes `pathways.txt`.
It comes from the `mbta-gtfs` release, not the MBTA's server.
The assets there are named `<feed date>-<first 8 hex of the sha256>.zip` and are never overwritten:
a repin uploads a new asset next to the old ones.
Once the whole feed is downloaded, `cargo test -- --ignored` in `raptor/` also runs its pathways tests.

```sh
uv run mta-od-data fetch mbta
```

## `build`

Everything `build` writes is checked in so it can be reviewed and committed.
A change from the MTA or OSM doesn't affect routing until the files are rebuilt and committed.
Each command reads only pinned inputs:
Geofabrik's extract from a particular date, the pinned GTFS versions,
and the data.ny.gov CSVs checked in to `data/`.
So every checkout builds the same files until those pins move.
Each command downloads its inputs if they're missing.
[`tests/test_built_files.py`](../../tests/test_built_files.py) fails when a checked-in file differs from what its command builds now.
The test builds into the cache (`builds.built_platforms` and similar functions).
The cache key covers each command's code, the contents of the checked-in files and GTFS feeds it reads,
the pinned hash of the OSM extract, and the size and modification time of the MBTA's feed.
So if a commit changes none of these, checking the files is nearly instant.

### `build platforms`

For every feed version, finds the OpenStreetMap platforms
where each route's trains stop, for each pair of consecutive stops
(© OpenStreetMap contributors, under the [ODbL](https://www.openstreetmap.org/copyright)).
The platforms come from [Geofabrik's New York extract](https://download.geofabrik.de/north-america/us/new-york.html)
from the 1st of a month, pinned by name and checksum in `platforms.py`.
The extract (~500MB) is downloaded from the `osm-extract` release to `data/osm/` only when the subway needs to be cut from it.
That subway data is cut once and kept in the cache (`platforms.subway_map`),
as are the stops of each feed's trips (`platforms.feed_stops`).
It writes the checked-in [`platforms.csv`](ridership/platforms.csv),
which `ridership --by platform` reads,
and files beside it with the platforms' areas, stacked platforms, and levels.

```sh
uv run mta-od-data build platforms
```

See also [`raptor/README.md`](../../raptor/README.md).

### `build station-access`

Computes how long it takes to get between the street and the platforms at each station entrance.
This is used for changing trains between complexes by walking on the streets.
It writes two checked-in files to review:
[`station_access.csv`](../../data/station_access.csv),
and [`platform_edges.csv`](../../data/platform_edges.csv), with the length of platform edge at each stop.
The height of each climb comes from the MTA's [entrances](https://data.ny.gov/d/i9wp-a4ja)
and [elevators and escalators](https://data.ny.gov/d/94fv-bak7) datasets,
from depths published elsewhere or added up by hand where those don't cover the whole climb,
and from the levels OSM puts platforms on.
It reads only pinned inputs,
so every checkout builds the same files:
the entrances and the elevators and escalators checked in as `data/entrances.csv` and `data/lifts.csv`
(refetched by `fetch od --stations-only`),
and OSM's platforms from Geofabrik's pinned extract, as `build platforms` does.

```sh
uv run mta-od-data build station-access
```

See also [`access.py`](access.py).

### `build mbta-fixture`

Cuts a small test fixture, four downtown Boston stations, out of the pinned MBTA GTFS version
(downloading it first if it's missing, as `fetch mbta` does).
The fixture is checked in, and RAPTOR's pathways tests read it.

```sh
uv run mta-od-data build mbta-fixture
```

See also [`raptor/tests/data/mbta-downtown/README.md`](../../raptor/tests/data/mbta-downtown/README.md).

## `repin`

Each upstream source is pinned, so it can go out of date without anyone noticing when a newer version is published.
[`data-freshness.yml`](../../.github/workflows/data-freshness.yml) checks each source weekly, in its own job.
If there's a newer version, it opens a PR that moves the pin,
saying what that rebuilds and whether the tests passed.
Each source has its own branch, which is force-pushed, so each has at most one open PR.
The station reference CSVs are downloaded again with `fetch od --stations-only`.
The other sources are checked by a `repin` command, in [`repin/`](repin/),
which moves the pin only if there's a newer version.

### `repin mbta`

Downloads the pinned MBTA GTFS version again from the MBTA, which sometimes edits a feed without renaming it.
If its sha256 has changed, it uploads the file to the `mbta-gtfs` release as a new asset
(unless an earlier run already did; it never overwrites an asset),
moves it to `data/mbta-gtfs/`, and updates the pin in `mbta.py`.
Then `build mbta-fixture` rebuilds the fixture from it.
This only tracks edits to the pinned version, not newer feeds.
It needs `gh` signed in with permission to upload to the release.

```sh
uv run mta-od-data repin mbta
```

### `repin osm`

Looks in [Geofabrik's listing](https://download.geofabrik.de/north-america/us/new-york/)
for a New York extract of the 1st of a month newer than the one pinned in `platforms.py`.
If there is one, it downloads it to `data/osm/` (~500MB, since Geofabrik publishes no sha256 to pin it by),
checks it against Geofabrik's md5, and uploads it to the `osm-extract` release.
Everything else downloads it from that release,
because Geofabrik keeps an extract for only a few months and can't always be reached.
It then updates the pin in `platforms.py` with the new name and sha256.
`build platforms` and `build station-access` then rebuild their files from the new extract.
The reports that route, and the walks cut from OSM
(`osm-walks`, `lidar-walks`, and `lidar-access`), are left for you to run locally.
It needs `gh` signed in with permission to upload to the release.

```sh
uv run mta-od-data repin osm
```

## How the Pieces Fit Together

This folder is a Python package with a `mta-od-data` command.
It's built by `maturin`,
which compiles the [`raptor`](../../raptor/) crate as the `mta_od_data._raptor` extension,
so `uv sync` needs a Rust toolchain.

```text
OD CSV ──fetch od──> data/mta_od_2025.parquet ──analyze──> src/mta_od_data/analyze/*.md
                              │
GTFS (fetch gtfs) ──raptor assign-range──> routed paths
                                                  │
entry counts ──scale-od──> OD factors             │
OSM (build platforms) ──> platforms.csv           │
                         └──────────ridership──> src/mta_od_data/ridership/*.md
```

You don't have to run these steps in order.
Each command builds its inputs when they're missing or out of date
([`builds.py`](builds.py)).
Downloads and the OD Parquet are kept in the gitignored `data/`.
The OD Parquet is downloaded from a GitHub release,
which avoids building it from MTA's 27GB CSV
([details](#the-prepared-parquet-as-a-release-asset)).

Results derived from these files, such as the routing and the OD factors that the reports read,
are cached outside the repo, in `~/.cache/mta-od-data/`.
Each cache entry is keyed on everything it was built from,
so it's rebuilt only when one of those inputs changes,
and only the dates affected by a change are routed again.
When something new is built, entries unused for both a week and ten commits are deleted.
`~/.cache/mta-od-data/` also holds the results of `analyze`'s queries on the OD data and `ridership`'s computed rows.
DuckDB spills to `.scratch/duckdb/` in the repo.

## Tests

`pre-commit install` installs the git hooks in [`.pre-commit-config.yaml`](../../.pre-commit-config.yaml):
`ruff`, `ty`, `pyrefly`, and `pytest` ([`tests/`](../../tests/)) for Python,
and `cargo fmt`, `cargo clippy`, and `cargo test` for the Rust crates
([`raptor`](../../raptor/), and [`streets`](../../streets/), for walking OpenStreetMap's streets).
[`tests/test_analyze_snapshots.py`](../../tests/test_analyze_snapshots.py)
reruns every `analyze` and `ridership` report and compares it with the committed `.md`.
Like every other hook here, it only checks:
if a report differs, it fails, shows the diff, and prints the command to regenerate the reports.
Each report builds its inputs, just as its command does.
So a commit that changes something routing reads reruns the routing in the hook,
for the dates it checks, and a commit that changes nothing routing reads reruns no routing.

These snapshot tests are marked `e2e` (see `pytest.ini_options` in [`pyproject.toml`](../../pyproject.toml)),
because they can run routing, which takes a long time.
They have their own hook, `pytest-e2e`, separate from `pytest`, which runs all the other tests (`-m "not e2e"`).
So `SKIP=pytest-e2e git commit` runs only the quick tests.

For the reports that need routing (the `ridership` reports, `free-transfers`, and `wait-times`),
each commit checks only September 2025 (`--month 2025-09`),
using the versions in the `2025-09/` folder beside each report.
This takes a fifth of the routing and still records how each commit changes the numbers.
The full reports are checked only in CI,
which skips them in a PR if they've already passed on the same code and data.
After a change to anything routing reads, `uv run pytest -m full` checks them locally, in about 4:00.
A change to a month's report almost always changes the full report too,
so whichever one failed, regenerate both:

```sh
uv run pytest tests/test_analyze_snapshots.py --regenerate
```

It rewrites every report that's out of date, which takes about 4:00 if it has to route again.
