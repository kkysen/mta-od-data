# The `mta-od-data` Package

The [top-level `README.md`](../../README.md) gives an overview of the CLI's subcommands.
This file describes `fetch`, `build`, and `repin`, whose modules are in this folder.
[`analyze/README.md`](analyze/README.md) describes the `analyze` subcommands,
and [`raptor/README.md`](../../raptor/README.md) describes `raptor` and `ridership`.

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
from depths published elsewhere where those are blank,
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
