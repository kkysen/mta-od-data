# MTA OD Data

Analyses of MTA's public subway origin-destination (OD) ridership data,
which says how many riders go from each station complex to each other,
by month, day of week, and hour,
but not which trains they take.
The `mta-od-data` CLI converts that data to Parquet,
analyzes it directly (deinterlining scenarios, flows across a region),
routes it onto the GTFS timetable's trains,
and from the routed paths counts riders by station, platform, route, line, and train.

Every committed `.md` report is generated, not hand-written:
each has its own `Produced by` line with its exact invocation,
and [the snapshot tests](#tests) keep them from drifting.

## Results

### Ridership

Average weekday riders by where they actually ride, with fare evaders added back,
over August to December 2025,
from [`ridership`](#ridership), with how to read them in
[`raptor/README.md`](raptor/README.md#the-reports-in-srcmta_od_dataridership).
Each also has a version over September 2025 alone, which the commit hooks check on every commit.

<details open>
<summary>Table</summary>

| Report | Riders by | September 2025 only |
| --- | --- | --- |
| [`by_complex.md`](src/mta_od_data/ridership/by_complex.md) | station complex | [Sep 2025](src/mta_od_data/ridership/2025-09/by_complex.md) |
| [`by_station.md`](src/mta_od_data/ridership/by_station.md) | station | [Sep 2025](src/mta_od_data/ridership/2025-09/by_station.md) |
| [`by_station_direction.md`](src/mta_od_data/ridership/by_station_direction.md) | station and direction | [Sep 2025](src/mta_od_data/ridership/2025-09/by_station_direction.md) |
| [`by_platform.md`](src/mta_od_data/ridership/by_platform.md) | platform, and per m² of it | [Sep 2025](src/mta_od_data/ridership/2025-09/by_platform.md) |
| [`by_route.md`](src/mta_od_data/ridership/by_route.md) | route, and per km | [Sep 2025](src/mta_od_data/ridership/2025-09/by_route.md) |
| [`by_line.md`](src/mta_od_data/ridership/by_line.md) | line, over its track | [Sep 2025](src/mta_od_data/ridership/2025-09/by_line.md) |
| [`by_line_and_route.md`](src/mta_od_data/ridership/by_line_and_route.md) | line, split by route | [Sep 2025](src/mta_od_data/ridership/2025-09/by_line_and_route.md) |
| [`by_trip.md`](src/mta_od_data/ridership/by_trip.md) | train, and its peak load | [Sep 2025](src/mta_od_data/ridership/2025-09/by_trip.md), [Oct 2026](src/mta_od_data/ridership/2026-10/by_trip.md), and [each kind of day's](src/mta_od_data/ridership/2026-10/weekday/by_trip.md) |
| [`peak_loads.md`](src/mta_od_data/ridership/peak_loads.md) | hour at each route's and track's peak load point, each route's and line's average in its peak hour, between each two stations, and into and out of Manhattan, its core, and Midtown, against capacity | [Sep 2025](src/mta_od_data/ridership/2025-09/peak_loads.md), [Oct 2026](src/mta_od_data/ridership/2026-10/peak_loads.md), and [each kind of day's](src/mta_od_data/ridership/2026-10/weekday/peak_loads.md) |

</details>

### Analyses

From [`analyze`](#analyze), detailed in [`analyze/README.md`](src/mta_od_data/analyze/README.md).
The last two route, and have a version over September 2025 alone too.

<details open>
<summary>Table</summary>

| Report | Question |
| --- | --- |
| [`dekalb_one_seat_rides.md`](src/mta_od_data/analyze/dekalb_one_seat_rides.md) | Deinterlining the ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) at DeKalb Av: who loses a one-seat ride, and how far is the other trunk? |
| [`nostrand_one_seat_rides.md`](src/mta_od_data/analyze/nostrand_one_seat_rides.md) | The same for the ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) at Nostrand/Rogers Junction |
| [`dekalb_deinterlining.md`](src/mta_od_data/analyze/dekalb_deinterlining.md) ([2026](src/mta_od_data/analyze/2026/dekalb_deinterlining.md)) | One-seat rides and transfers under each DeKalb Av scenario |
| [`nostrand_deinterlining.md`](src/mta_od_data/analyze/nostrand_deinterlining.md) | One-seat rides and transfers under each Nostrand/Rogers Junction scenario |
| [`fm_swap_deinterlining.md`](src/mta_od_data/analyze/fm_swap_deinterlining.md) | One-seat rides and transfers under an ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) swap |
| [`regional_flow.md`](src/mta_od_data/analyze/regional_flow.md) | What share of riders enter, leave, or stay within the Congestion Relief Zone? |
| [`free_transfers.md`](src/mta_od_data/analyze/free_transfers.md) ([Sep 2025](src/mta_od_data/analyze/2025-09/free_transfers.md)) | Which transfers out of the system would save the most time if free? |
| [`wait_times.md`](src/mta_od_data/analyze/wait_times.md) ([Sep 2025](src/mta_od_data/analyze/2025-09/wait_times.md)) | How long do riders wait for trains? |
| [`junctions.md`](src/mta_od_data/analyze/junctions.md) ([Oct 2026](src/mta_od_data/analyze/2026-10/junctions.md)) | How many riders go through the junctions deinterlining is about? |

</details>

## Setup

```sh
mise install        # uv and pre-commit, pinned in mise.toml
uv sync             # Python, dependencies, and the Rust extension
pre-commit install  # the git hooks, see Tests below
```

[`src/mta_od_data/`](src/mta_od_data/) is a package with a `mta-od-data` entry point,
built by `maturin`, which compiles the [`raptor`](raptor/) crate as the `mta_od_data._raptor` extension,
so `uv sync` needs a Rust toolchain.
Run `uv run mta-od-data --help`, or any subcommand's `--help`, for every option.

Then run any report's command, e.g.:

```sh
uv run mta-od-data ridership --by line
```

## How the pieces fit together

```text
OD CSV ──fetch od──> data/mta_od_2025.parquet ──analyze──> src/mta_od_data/analyze/*.md
                              │
GTFS (fetch gtfs) ──raptor assign-range──> routed paths
                                                  │
entry counts ──scale-od──> OD factors             │
OSM (build platforms) ──> platforms.csv           │
                         └──────────ridership──> src/mta_od_data/ridership/*.md
```

No step has to be run before another:
each command builds what it reads when it's missing or out of date
([`builds.py`](src/mta_od_data/builds.py)).
Downloads, and the OD Parquet, are kept in the gitignored `data/` once fetched.
The OD Parquet is downloaded from a GitHub release
rather than built from MTA's 27GB CSV
([details](src/mta_od_data/README.md#the-prepared-parquet-as-a-release-asset)).
What's derived from them, like the routing and the OD factors the reports read,
is cached on disk outside the repo, in `~/.cache/mta-od-data/`,
each keyed on everything it was built from,
so it's built again only when one of those changes,
and routing only the dates it changes.
What goes unused for both a week and ten commits is deleted when something new is built.
`~/.cache/mta-od-data/` also holds `analyze`'s scans of the OD data and `ridership`'s computed rows,
and `.scratch/duckdb/`, in the repo, is DuckDB's spill directory.

## Commands

### `ridership`

Average weekday riders by where they actually ride,
over `raptor assign-range`'s routed dates,
`--by` complex, station, station direction, platform, route, line, or trip,
with fare evaders added back and a column per OD scaling.
It routes the reports' dates first if they haven't been on what routing reads now.

```sh
uv run mta-od-data ridership --by line
```

`peak-loads` reports how full each route's and line's trains are on average in its peak hour,
each route's and track's peak load point,
the peak load between each two stations next to each other on a track,
and the loads into and out of Manhattan, its core, and Midtown,
against the trains' guideline, AW2, and AW3 capacity,
of an average weekday, Saturday, or Sunday, whichever is highest.
With `--each-day`, it writes each kind of day's too: weekdays, weekends, and each day of the week.

```sh
uv run mta-od-data peak-loads
```

Details: [the reports and how to read them](raptor/README.md#the-reports-in-srcmta_od_dataridership).

### `raptor`

Routes each OD row onto the journeys a rider could have taken
(trains, transfers, walks) on that day's GTFS timetable, using RAPTOR,
and splits its riders across them.
`assign-range` routes a representative date per (month, weekday) into `data/raptor/`
(the reports route their own, into the cache);
the other subcommands inspect one step at a time.

```sh
uv run mta-od-data raptor assign-range --from 2025-08-11 --to 2025-12-31
```

Details: [`raptor/README.md`](raptor/README.md), and the design in [`raptor/raptor_design.md`](raptor/raptor_design.md).

### `analyze`

These read only the OD Parquet, so they run without any routing,
except `free-transfers` and `wait-times`,
which build the routing first if it hasn't been on what routing reads now.
Details: [`analyze/README.md`](src/mta_od_data/analyze/README.md).

- [`one-seat-rides`](src/mta_od_data/analyze/README.md#one-seat-rides):
  for weekday trips crossing one junction,
  what share are one-seat rides,
  and of riders who'd lose one under a deinterlining scenario,
  what share end a short walk from the other trunk anyway?

  ```sh
  uv run mta-od-data analyze one-seat-rides --routes B,D,N,Q,R --primary-routes B,D,N,Q --trunk-b N,Q,R
  ```

- [`deinterlining`](src/mta_od_data/analyze/README.md#deinterlining):
  classifies every OD pair on the selected scenarios' routes as one-seat or transfer,
  under today's routing and each route-override scenario
  in [`scenarios.json5`](src/mta_od_data/analyze/scenarios.json5),
  selected by `--category`.

  ```sh
  uv run mta-od-data analyze deinterlining --category Nostrand
  ```

- [`regional-flow`](src/mta_od_data/analyze/README.md#regional-flow):
  for any region (the Congestion Relief Zone, a borough, a bounding box),
  what share of riders enter it, leave it, stay within it, or never touch it?

  ```sh
  uv run mta-od-data analyze regional-flow --region cbd
  ```

- [`free-transfers`](src/mta_od_data/analyze/README.md#free-transfers):
  which transfers out of the system would save riders the most time if they were free,
  and how much:
  routed as today, against with every walk between complexes on the streets free.

  ```sh
  uv run mta-od-data analyze free-transfers
  ```

- [`wait-times`](src/mta_od_data/analyze/README.md#wait-times):
  how long riders wait for trains, in all and on the first platform alone:
  mean and percentiles of every rider's wait,
  all day, at the peaks, and overnight.

  ```sh
  uv run mta-od-data analyze wait-times
  ```

### `scale-od`

Fits factors, per complex and (month, weekday) slice,
scaling the OD data's trips to another year's counted station entries
(from mta.info's ridership spreadsheet, a pinned copy of it on the `station-ridership` release),
or with `--to-counts`, leveling it to its own year's counts.
`ridership` fits the ones it scales to 2019 by itself, through the cache,
so it needs no `scale-od` run first.

```sh
uv run mta-od-data scale-od --year 2019 --out data/mta_od_scaled_to_2019.factors.parquet
```

Details: [`scale_od.py`](src/mta_od_data/scale_od.py) and `--help`.

### `fetch`

Downloads data into the gitignored `data/`:
`fetch od` the OD extract and station reference data, converted to Parquet,
`fetch gtfs` the GTFS timetables `raptor` routes on,
and `fetch mbta` the MBTA's GTFS, which has the pathways the MTA's doesn't.
Every other command fetches what it reads when it's missing,
so these are only to fetch ahead.
To skip `fetch od`, download its output instead ([details](src/mta_od_data/README.md#the-prepared-parquet-as-a-release-asset)).

```sh
uv run mta-od-data fetch od
```

Details: [`src/mta_od_data/README.md`](src/mta_od_data/README.md#fetch), and `--help`.

### `build`

Rebuilds the files checked in to review and commit,
from the MTA's and OpenStreetMap's data:
`build platforms` each route's stops' OSM platforms (`platforms.csv` and the areas beside it),
`build station-access` each entrance's time to the platforms (`station_access.csv` and `platform_edges.csv`),
and `build mbta-fixture` the small MBTA GTFS fixture `raptor`'s tests read.
Each reads only pinned inputs:
Geofabrik's extract of one date, the pinned GTFS versions,
and the data.ny.gov CSVs checked in to `data/`,
so they build the same files on every checkout until those are moved.
[`tests/test_built_files.py`](tests/test_built_files.py) fails when a checked-in file differs from what its command builds now.
It builds into the cache, keyed on what each command reads,
so a commit that changes none of a command's inputs checks its files in no time.

```sh
uv run mta-od-data build platforms
```

Details: [`src/mta_od_data/README.md`](src/mta_od_data/README.md#build), and `--help`.

### `repin`

Moves a pinned upstream source to what upstream publishes now, if it's moved on,
for [`data-freshness.yml`](.github/workflows/data-freshness.yml),
which checks each source weekly and opens a PR per stale one:
`repin mbta` the MBTA GTFS version, when the MBTA edits it in place,
and `repin osm` Geofabrik's extract, to its newest of the 1st of a month.

```sh
uv run mta-od-data repin osm
```

Details: [`src/mta_od_data/README.md`](src/mta_od_data/README.md#repin), and `--help`.

## Tests

`pre-commit install` installs the git hooks in [`.pre-commit-config.yaml`](.pre-commit-config.yaml):
`ruff`, `ty`, `pyrefly`, and `pytest` ([`tests/`](tests/)) for Python,
and `cargo fmt`, `cargo clippy`, and `cargo test` for the Rust crates
([`raptor`](raptor/), and [`streets`](streets/), for walking OpenStreetMap's streets).
[`tests/test_analyze_snapshots.py`](tests/test_analyze_snapshots.py)
reruns every `analyze` and `ridership` report and diffs it against its committed `.md`,
Check-only, like every other hook here:
it fails with a diff and the command to regenerate the reports
rather than rewriting the snapshot itself.
Each report builds what it reads, as its command does,
so a commit changing what routes reruns the routing in the hook,
for the dates it checks, and one changing nothing it reads reruns nothing.

Those snapshot tests are marked `e2e` (see `pytest.ini_options` in [`pyproject.toml`](pyproject.toml)),
because they can route, which takes very long.
They are their own hook, `pytest-e2e`, beside `pytest` for every other test (`-m "not e2e"`),
so `SKIP=pytest-e2e git commit` runs only the cheap tests.

The reports that route, `ridership`'s, `free-transfers`', and `wait-times`',
are checked on each commit for September 2025 alone (`--month 2025-09`),
from versions of them in a `2025-09/` folder beside each:
a fifth of the routing, and still a record of how each commit moves their numbers.
Their full reports are checked only in CI,
which skips them in a PR if they've passed on the same code and data before:
after a change to what routes, `uv run pytest -m full` checks them locally, in about 4:00.
What changes a month's report almost always changes its full one,
so regenerate both, whichever failed:

```sh
uv run pytest tests/test_analyze_snapshots.py --regenerate
```

It writes every report that's out of date, in about 4:00 if it has to route again.

## Design docs

- [`raptor/raptor_design.md`](raptor/raptor_design.md):
  RAPTOR journey assignment for the OD data.
- [`raptor/incremental_design.md`](raptor/incremental_design.md):
  rerouting and recounting only what a commit's change can reach.
- [`src/mta_od_data/analyze/deinterlining_design.md`](src/mta_od_data/analyze/deinterlining_design.md):
  the systemwide, scenario-based deinterlining comparator.
