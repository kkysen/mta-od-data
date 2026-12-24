# The `mta-od-data` Package

The CLI's subcommands are overviewed in the [top-level `README.md`](../../README.md).
`fetch`'s, `build`'s, and `repin`'s are detailed here, in their modules beside this file.
`analyze`'s are detailed in [`analyze/README.md`](analyze/README.md),
and `raptor`'s and `ridership`'s in [`raptor/README.md`](../../raptor/README.md).

## `fetch`

Everything `fetch` downloads goes under the gitignored `data/`.
Every other command fetches what it reads when it's missing,
so these are only to fetch ahead, or to refresh.

### `fetch od`

Fetches the station reference CSVs
(the complexes, the stations, and the entrances and elevators and escalators `build station-access` reads)
and converts a year's OD CSV into Parquet (`data/mta_od_<year>.parquet`)
for fast repeated querying.
`--year` picks the year (default 2025, 2021 on),
and the CSV is downloaded to `data/mta_od_<year>.csv` when missing;
`--out` moves the Parquet.
`--stations-only` refetches just the station reference data.
To skip the conversion, download its output instead
([the release asset](#the-prepared-parquet-as-a-release-asset)).

```sh
uv run mta-od-data fetch od
```

What it reads:

- **OD ridership**: MTA's "Subway Origin-Destination Ridership Estimate" extract
  (not committed here, see [`.gitignore`](../../.gitignore): it's a 27GB CSV).
  Each row is an (origin station complex, destination station complex, date, hour)
  with an estimated rider count.
  `fetch od` downloads it from data.ny.gov to `data/mta_od_<year>.csv` when missing
  (2025 vintage used here; there's a separate dataset per year, 2021 on),
  or skip it and download the Parquet `fetch od` builds from it (below).
- **Station reference data**: fetched automatically from data.ny.gov by `fetch od`.
  The "Subway Stations and Complexes" dataset
  (resource `5f5g-n3cz`, one row per station complex:
  borough, routes served, lat/long),
  plus the per-physical-station dataset (resource `39hk-dx4f`),
  which is needed because a complex can merge multiple physical stations
  (e.g. Times Sq-42 St/Port Authority Bus Terminal)
  whose combined centroid can sit well away from any actual platform.
  And every subway entrance (resource `i9wp-a4ja`)
  and every elevator and escalator (resource `94fv-bak7`),
  which `build station-access` reads.

The Parquet comes out considerably smaller than the extract it's built from
(1.5GB to 351MB for 2025), losslessly:

- The origin/destination name, latitude, longitude, and point columns are dropped:
  each is functionally determined by the complex ID beside it,
  so they are the station reference CSVs repeated once per row,
  and `analyze` joins them by complex ID instead.
- `Timestamp` is dropped too:
  it holds one synthesized label per (year, month, day of week, hour) group,
  which `DayCoverage` reconstructs from those columns.
- Ridership is stored as `DECIMAL(9, 4)`,
  exact for every value in the extract,
  and packed as an integer rather than as a `DOUBLE` that never compresses.
- Rows are sorted by year, month, and day of week, then by origin/destination pair,
  which runs the ID columns into long constant stretches: ~190MB by itself.
  The days first, so that `raptor` reads only the parts of the file with the days it routes.

#### The prepared Parquet, as a release asset

`data/mta_od_2025.parquet` is too big to commit (351MB for the 2025 extract),
but small enough to download in seconds, so it lives as an asset on the `od-data` GitHub release.
Any command reading it downloads it when it's missing,
in CI too, where the reports are run again, routing included, whenever anything they read changes.
Anyone (including a fresh clone) can get it without rebuilding from the 27GB CSV:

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

Other years' extracts are assets beside it, each built to its own Parquet,
e.g. 2026's (January to November, 331MB):

```sh
uv run mta-od-data fetch od --year 2026
gh release upload od-data data/mta_od_2026.parquet --clobber

gh release download od-data --pattern mta_od_2026.parquet --dir data
```

### `fetch gtfs`

Downloads every static GTFS feed version listed in
[`gtfs_versions.json5`](gtfs_versions.json5) to `data/gtfs/`,
the timetables `raptor` routes on and `build platforms` maps.
Those fetch any missing themselves, so this is only to fetch them ahead.
Each version has a sha256 in that file, and every zip, fetched or already there, is checked against it:
a mismatch stops with an error, and a bad download is never kept as the zip.
The zips are kept as the MTA published them:
the reports route on a copy without its known mistakes,
listed in [`gtfs_corrections.json5`](gtfs_corrections.json5).

```sh
uv run mta-od-data fetch gtfs
```

See also [`raptor/README.md`](../../raptor/README.md#running-it).

### `fetch mbta`

Fetches a pinned MBTA GTFS version to `data/mbta-gtfs/` (~22MB; it has `pathways.txt`, unlike MTA's),
checked against its pinned hash.
It comes from the `mbta-gtfs` release, not the MBTA's server,
whose assets are named `<feed date>-<first 8 hex of the sha256>.zip` and never overwritten:
a repin uploads a new asset beside the old ones.
With the whole version fetched, `cargo test -- --ignored` in `raptor/` checks its pathways tests too.

```sh
uv run mta-od-data fetch mbta
```

## `build`

Everything `build` writes is checked in, to review and commit:
what the MTA or OSM change doesn't change routing until it's rebuilt and committed.
Each command fetches the inputs it reads when they're missing.
[`tests/test_built_files.py`](../../tests/test_built_files.py) fails when a checked-in file differs from what its command builds now.
It builds into the cache (`builds.built_platforms` and the rest),
keyed on each command's code, the checked-in files and GTFS feeds it reads by content,
the OSM extract by its pinned hash, and the MBTA's feed by size and modification time,
so a commit that changes none of them checks its files in no time.

### `build platforms`

Maps each route's consecutive stops, in every feed version,
to the OpenStreetMap platforms its trains stop at
(© OpenStreetMap contributors, under the [ODbL](https://www.openstreetmap.org/copyright)),
read from [Geofabrik's New York extract](https://download.geofabrik.de/north-america/us/new-york.html)
of the 1st of a month, pinned by name and checksum in `platforms.py`
(~500MB, downloaded from the `osm-extract` release to `data/osm/` when it has to be cut),
through its subway, cut from it once and kept in the cache (`platforms.subway_map`),
as are each feed's trips' stops (`platforms.feed_stops`),
writing the checked-in [`platforms.csv`](ridership/platforms.csv)
that `ridership --by platform` reads,
and the platforms' areas, stacked platforms, and levels beside it.

```sh
uv run mta-od-data build platforms
```

See also [`raptor/README.md`](../../raptor/README.md).

### `build station-access`

Times each station entrance between the street and the platforms,
for changing trains between complexes on the streets,
writing the checked-in [`station_access.csv`](../../data/station_access.csv) to review,
and [`platform_edges.csv`](../../data/platform_edges.csv), each stop's length of platform edge:
the climb from the MTA's [entrances](https://data.ny.gov/d/i9wp-a4ja)
and the heights of its [elevators and escalators](https://data.ny.gov/d/94fv-bak7),
depths published elsewhere where those are blank,
and the levels OSM puts platforms on.
It reads only pinned inputs,
so it builds the same files on every checkout:
the entrances and the elevators and escalators checked in as `data/entrances.csv` and `data/lifts.csv`
(refetched by `fetch od --stations-only`),
and OSM's platforms from Geofabrik's pinned extract, as `build platforms` does.

```sh
uv run mta-od-data build station-access
```

See also [`access.py`](access.py).

### `build mbta-fixture`

Cuts from the pinned MBTA GTFS version (fetched if missing, as `fetch mbta` does)
the checked-in fixture RAPTOR's pathways tests read,
four downtown Boston stations.

```sh
uv run mta-od-data build mbta-fixture
```

See also [`raptor/tests/data/mbta-downtown/README.md`](../../raptor/tests/data/mbta-downtown/README.md).

## `repin`

Each upstream source is pinned, so it goes stale silently when upstream moves on.
[`data-freshness.yml`](../../.github/workflows/data-freshness.yml) checks each weekly, in a job of its own,
and opens a PR moving its pin, with what the move rebuilds and the tests' outcome,
on one branch per source, force-pushed, so each has at most one open PR.
The station reference CSVs are refetched with `fetch od --stations-only`;
the rest are checked by a `repin` command, in [`repin/`](repin/),
which moves the pin only when upstream has moved on.

### `repin mbta`

Refetches the pinned MBTA GTFS version from the MBTA, which sometimes edits a feed in place.
If its sha256 has changed, it uploads it to the `mbta-gtfs` release as a new asset
(unless an earlier run has, never over one),
moves it to `data/mbta-gtfs/`, and repins `mbta.py` to it.
`build mbta-fixture` then rebuilds the fixture from it.
Only edits to the pinned version are tracked, not newer feeds.
It needs `gh` signed in with permission to upload to the release.

```sh
uv run mta-od-data repin mbta
```

### `repin osm`

Looks in [Geofabrik's listing](https://download.geofabrik.de/north-america/us/new-york/)
for a New York extract of the 1st of a month newer than the one pinned in `platforms.py`.
If there is one, it fetches it to `data/osm/` (~500MB, as Geofabrik publishes no sha256 to pin it by),
checks it against Geofabrik's md5, uploads it to the `osm-extract` release
(which everything else downloads it from, as Geofabrik keeps it only a few months and can't always be reached),
and repins `platforms.py` to it by name and sha256.
`build platforms` and `build station-access` then rebuild their files from it;
the reports that route, and the walks cut from OSM
(`osm-walks`, `lidar-walks`, and `lidar-access`), are left for a local run.
It needs `gh` signed in with permission to upload to the release.

```sh
uv run mta-od-data repin osm
```
