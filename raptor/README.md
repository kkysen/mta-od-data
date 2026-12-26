# RAPTOR: Routing the OD Data Onto Trains

The MTA's origin-destination (OD) data says how many riders go between station complexes,
but not which trains they take.
This crate (a Rust package) assigns them to trains with the RAPTOR routing algorithm.
[`raptor_design.md`](raptor_design.md) explains how and why.

## The reports, in [`src/mta_od_data/ridership/`](../src/mta_od_data/ridership/)

`mta-od-data ridership` generates these reports, except `peak_loads.md`,
which `mta-od-data peak-loads` generates,
`intensity.md`, which `mta-od-data intensity` generates,
`operating_cost.md`, which `mta-od-data operating-cost` generates,
and `ntd.md`, which `mta-od-data ntd` generates.
They're never edited by hand.
A report's `Produced by` line is the exact command that made it,
and `tests/test_analyze_snapshots.py` checks that every commit leaves it up to date,
except `2025/ntd.md`, which covers the whole year and is only rebuilt occasionally.
Each report's charts are beside it, as `<report>-<chart>.svg`, and shown above its table.
They rank the report's rows by each of its measures, with every row included,
and label each bar with its number in the table.

Except in `by_trip.md` and `peak_loads.md`,
every number is for an average weekday over the routed range (Aug-Dec 2025).
Fare evaders are added, since the OD data leaves them out:
each date's riders are divided by 1 minus that quarter's evasion rate.
Most reports have two columns of riders:

- **Aug-Dec 2025**: as in the OD data.
- **2019**: as if the OD data were scaled to 2019's counted station entries,
  before the pandemic (`mta-od-data scale-od`).

The **Peak Hour** is the 60 minutes with the most riders in the first column,
shown by the time it starts, which can be any minute.
Riders are counted when their trains are there.
**Riders in Peak Hour** (or **On + Off in Peak Hour**) is how many riders that hour has.

### Peak loads: [`peak_loads.md`](../src/mta_od_data/ridership/peak_loads.md)

This report shows how full trains are:
where each route and each physical track has the most riders in an hour, in each direction,
the peak load between each two neighboring stations on a track,
and how many ride into and out of Manhattan, its core below 60 St, and Midtown.
It compares these numbers with how many riders the trains there can hold.

- **Peak Hour**: the 60 minutes with the most riders, which can start at any minute.
- **Riders per Hour**: everyone on board the trains leaving **From** for **To** during that hour,
  in one direction.
- **Guideline**, **AW2**, **AW3**: how many riders those trains can hold,
  by three measures of capacity
  (AW2 allows 3 square feet per standing rider, and AW3, a crush load, 2),
  from NYCT's loading guidelines and car specifications
  ([`peak_loads.json5`](../src/mta_od_data/ridership/peak_loads.json5)).
  The guideline is less than AW2 where a route's trains come more than 4 minutes apart.

In `peak_loads.md`, each row is from whichever of an average weekday, Saturday, or Sunday
it's highest on.
It and [October 2026's](../src/mta_od_data/ridership/2026-10/peak_loads.md) also have a report for each kind of day,
in folders beside them and linked from them: weekdays, weekends, and each day of the week,
each period's all from one run (`--each-day`).
The reports for each kind of day have the interstation tables, but not their charts, which are large.
They link to those of the report they're beside instead.
On a weekend, every hour is compared with the off-peak guideline.

Each section has two tables: **by Ridership**, of the hour with the most riders,
and **by % of Capacity**, of the hour with the fullest trains of AW2.
An hour with fewer than 3 trains only adds a row if it's fuller,
and doesn't replace the other row.
They can be different hours, or days: the ![F](/src/mta_od_data/bullets/F.svg) has the most riders on a weekday,
but in October 2026 is fullest on a Saturday, with a third of the trains.

The report also shows how full trains are over the whole of each route and line in its peak hour,
for the average train and the average rider, each counted by the minutes they ride
([`average_loads.py`](../src/mta_od_data/ridership/average_loads.py)).

A track's trains include every route's trains on it.
Express and local tracks are counted separately,
and a tunnel's or bridge's tracks are counted together,
as defined in [`lines.json5`](../src/mta_od_data/ridership/lines.json5).
Manhattan here means the island, without Marble Hill or Roosevelt Island.

These numbers were checked against NYMTC's "Hub Bound Travel Data 2024",
which counts one fall day's riders into and out of the core.
From 8:00 to 9:00 AM, NYMTC counts 254,745 riders on the subway into the core,
and the report for September 2025 has 85% as many, 215,750.
From 5:00 to 6:00 PM out of the core, NYMTC counts 225,363,
and the report has 87% as many, 196,442, in the hour from 5:15 PM.
Track by track, each in its own busiest hour, the report has
100% of NYMTC's count on the ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) from the Upper East Side in the morning,
99% on the ![7](/src/mta_od_data/bullets/7.svg),
96% on the ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) from the Upper West Side,
92% on the ![L](/src/mta_od_data/bullets/L.svg),
85% through 53 St,
and 80% on the ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) from Brooklyn.
The farthest off are the ![1](/src/mta_od_data/bullets/1.svg), at 72%,
the ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) from Brooklyn, at 76%,
and 63 St, at 113% for the ![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg) together.
Some of the shortfall may be because the model has riders enter evenly through their hour,
which flattens the peak within it.

### By place: [`by_complex.md`](../src/mta_od_data/ridership/by_complex.md), [`by_station.md`](../src/mta_od_data/ridership/by_station.md), [`by_station_direction.md`](../src/mta_od_data/ridership/by_station_direction.md), [`by_platform.md`](../src/mta_od_data/ridership/by_platform.md)

From the whole complex (Times Sq-42 St/PABT) down to one platform.

- A **complex** is everything connected inside fare control.
- A **station** is one line's station within it, e.g. `Times Sq-42 St (1,2,3)`.
- A **station direction** is a station's trains one way, e.g. `Uptown`.
  These are GTFS's `N` and `S`, with MTA's own label for each.
- A **platform** is a physical platform, from OpenStreetMap,
  so an island counts both of its directions together.
  A platform is named by its station and its own routes, not all of the station's,
  and, if the station has several, the directions its trains go:
  the center one at 34 St-Penn Station is `Uptown & Downtown` ![A](/src/mta_od_data/bullets/A.svg),
  and one at Queensboro Plaza is `Outbound` ![7](/src/mta_od_data/bullets/7.svg) `& Astoria` ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg).
  A route is listed at a platform only if at least a tenth
  of the route's daytime trains at the station stop at that platform,
  so a route that's local only overnight isn't listed.
  A route the MTA doesn't list at the station by day is also left out,
  unless it's at least 15% of the platform's trains.
  [`direction_labels.json5`](../src/mta_od_data/ridership/direction_labels.json5) fixes MTA's labels
  where they don't fit a route, like the ![G](/src/mta_od_data/bullets/G.svg) at Hoyt-Schermerhorn Sts.

The columns:

- **On + Off**: riders boarding and alighting there, in each column of riders.
- **On**, **Off**: those separately.
- **Transfers On + Off**: boardings and alightings that are transfers,
  not the journey's first boarding or last alighting.
- **Riders Transferring**: riders changing from one ride to the next there,
  each change once at the place it gets off at and once at the place it gets on at,
  or once if those are the same place.
  So a change from the ![7](/src/mta_od_data/bullets/7.svg) to the ![N](/src/mta_od_data/bullets/N.svg) at Queensboro Plaza counts once at each of its two stations,
  and once at its complex.
- **Staying On**: riders on trains that stop there and who stay on.

For platforms only, these columns show how busy each one is for its size:

- **Area (m²)**: its OpenStreetMap outline's area
  ([`platform_areas.csv`](../src/mta_od_data/ridership/platform_areas.csv)).
  If a platform is mapped in pieces, its area is the total of all of them,
  as for Newkirk Plaza's southbound platform, mapped in four.
  An outline with less than a quarter of the area of another platform's at its station
  is assumed to be only partly mapped,
  so it gets that platform's area instead, marked † (no platform is marked now).
- **On + Off per m²**, **On + Off in Peak Hour per m²**:
  riders getting on or off over the day, or the peak hour, per m² of platform.
  That's throughput for its size, not how many stand on it at once.
- **Most On Platform At**, **Most On Platform**, **Most On Platform per m²**:
  the minute the platform is fullest, how many are on it then, and how many per m².
  This counts the riders waiting there (`platform-waits-<date>.parquet`)
  and those who got off in the minute before and are leaving.
  The model has no crowding: no rider waits for a later train because one is too full.

### By line: [`by_line.md`](../src/mta_od_data/ridership/by_line.md), [`by_line_and_route.md`](../src/mta_od_data/ridership/by_line_and_route.md)

These count the journeys that ride any part of a named stretch of track,
defined in [`lines.json5`](../src/mta_od_data/ridership/lines.json5).
A journey counts if one of its rides goes between two consecutive stops on the line,
including riders passing through without stopping.
`by_line_and_route.md` splits each line's riders by the route they ride on it.

The lines are every named trunk (Lexington Av, Queens Blvd, Brighton, ...),
plus the 53 St and 63 St tunnels, the Manhattan Bridge, and SAS Phase 1 (57 St-7 Av to 96 St).
Some trunks are also split into shorter stretches, each counting only its own hops:
Queens Blvd into Hillside Av and its parts east and west of Forest Hills-71 Av,
Culver north and south of Church Av,
and the ![A](/src/mta_od_data/bullets/A.svg)'s Lefferts, Far Rockaway, and Rockaway Park branches.
A trunk with express tracks is also split into two lines, `<trunk> local` and `<trunk> express`,
which count the riders on each set of tracks over the stretch where the trunk has both.
A ride that skips a station is on the express tracks.
A ride between two express stations with no station between them
is on whichever tracks its route runs on by day.
For example, between Canal St and Chambers St,
that's the express tracks for the ![A](/src/mta_od_data/bullets/A.svg)
and the local tracks for the ![C](/src/mta_od_data/bullets/C.svg).
The ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)'s skip-stop rides are on the local tracks.

### By route: [`by_route.md`](../src/mta_od_data/ridership/by_route.md)

Each route's riders are counted by journey:
a journey counts once, however many of its rides are on the route.
A route with express variants is listed as a whole (`6`),
and then as its local (`6L`) and express (`6X`) separately.

- **Route-km**: the km of track the route regularly runs, each stretch once.
- **Per Route-km**: riders per km of route.
- **Trips**: trains a weekday.
- **Train-km**: km run by all its trains.
- **Per Train-km**: riders per train-km, how full its trains run on average.
- **Per Car\*-km**: the same per car-km, where a car is 60 ft of train, about one B Division car,
  so that routes with different train lengths can be compared
  ([`train_lengths.json5`](../src/mta_od_data/ridership/train_lengths.json5)).

### By train: [`by_trip.md`](../src/mta_od_data/ridership/by_trip.md)

This lists each route's most crowded train, from the trips files.
Trains on different dates count as the same train
if they have the same route, direction, first departure, and stops.
A train counts only if it's fullest on its route's usual line,
meaning between stations that at least a tenth of the route's trains stop at.
So the few rush-hour R trains to 96 St that are fullest on Second Av don't count,
but an ![E](/src/mta_od_data/bullets/E.svg) to Jamaica-179 St that's fullest on Queens Blvd does.

- **Train**: its first departure and its terminals.
- **Peak Load**: riders on board when it's fullest, averaged over the days it runs.
- **Train Length (ft)**, **Peak per Car\***: its length, and that load per 60 ft of its length.
  Which cars a train has isn't known, so a route that runs more than one length has their average.
- **Peak Between**, **Leaving At**: where and when it's that full.
- **Days Run**: how many of the range's days of its kind it ran on.

Each route's row is from whichever of an average weekday, Saturday, or Sunday
has its highest load.
[October 2026's](../src/mta_od_data/ridership/2026-10/by_trip.md) also covers each kind of day,
as `peak_loads.md` does.

### Caveats

- The routing is a model, not an observation of what riders did:
  riders take the fastest journeys on the timetable as scheduled,
  split by [`assign.json5`](assign.json5)'s cost weights,
  which are neutral placeholders for now.
  There's no crowding, delays, or planned work.
- Routing starts at the platform:
  there's no time from fare gate to platform, and riders enter evenly through their hour.
- An express route running local at night is still counted on the express tracks
  between express stations with no station between, like the ![A](/src/mta_od_data/bullets/A.svg) from 42 St to 34 St.
- The main reports only cover August to December 2025,
  since earlier GTFS versions haven't been fetched.

## Running It

### `ridership`

Counts average weekday riders where they travel,
over the dates that `raptor assign-range` routes.
`--by` sets what to count them by: complex, station, station direction, platform, route, line, or trip.

```sh
uv run mta-od-data ridership --by line
```

This command, or the one on any report's `Produced by` line,
routes the report's dates itself, into `~/.cache/mta-od-data/routing/`,
if they haven't been routed with the current inputs yet.
So you don't need to run `assign-range` first: the reports don't read `data/raptor/`.

Computed rows are cached in `~/.cache/mta-od-data/ridership/`,
so changing a report's wording or names re-renders it in under a second
(see `ridership/cache.py`).

### `peak-loads`

Writes [`peak_loads.md`](#peak-loads-peak_loadsmd), routing first if needed, as `ridership` does.
With `--each-day`, it also writes a report for weekdays, weekends, and each day of the week.

```sh
uv run mta-od-data peak-loads
```

### `raptor`

For every OD row, finds the journeys (trains, transfers, and walks) that its riders could have taken
on that day's GTFS timetable, and splits the riders among them.
`assign-range` routes one representative date for each (month, weekday) into `data/raptor/`,
with the same routing that the reports use.

```sh
uv run mta-od-data raptor assign-range --from 2025-08-11 --to 2025-12-31
uv run mta-od-data build platforms             # each route's stops' OSM platforms
```

`assign-range` fetches the GTFS versions it's missing into `data/gtfs/` (as `mta-od-data fetch gtfs` does),
and builds or downloads the OD Parquet (`data/mta_od_2025.parquet`) if it's missing.
The cost weights for splitting riders are in [`assign.json5`](assign.json5).

The other subcommands are for inspecting a step of the routing, one date or one pair of stops at a time
(`uv run mta-od-data raptor <subcommand> --help` for their options):

- `feed`: load the latest static GTFS feed version and summarize it.
- `timetable`: build one service date's timetable and report what it found.
- `route`: earliest-arrival journeys between two stops, one per number of rides.
- `profile`: every Pareto-optimal journey between two stops departing in a window.
- `od`: load the OD rows for a date's service day, 04:00 to 04:00,
  and map their station complexes to the date's timetable.
- `assign`: split a single date's OD rows across their journeys, and write the paths taken.

## What `assign-range` writes, in `data/raptor/`

The OD data gives an average for each month and day of the week,
so each of those is routed on a single representative date:
an ordinary date in that month with that weekday,
with no holiday on it or the next date, and no clock change
(see "representative-date rule" in [`raptor_design.md`](raptor_design.md)).
August to December 2025 has 25 such dates, for Monday to Friday.
`by_trip.md` and `peak_loads.md` route its Saturdays and Sundays too, 10 more.

- **`manifest.csv`**: one row per routed date.
  - `date`, and the `year`, `month`, and `day_of_week` of the OD data it stands for.
  - `days`: how many dates in the range it stands for (October 2025's Wednesday stands for 5),
    so an average over the range weights each date by it.
  - `feed`: the GTFS version routed on.
  - `paths`, `path_texts`, `trips`: the names of the date's files, described below.
  - `riders_in`, `riders_assigned`: the OD riders, and those routed onto a journey.
  - `unassigned_no_stops`, `unassigned_unreachable`, `unassigned_no_departure`:
    the riders who weren't routed, by reason, normally a few a date:
    no stop served, not reachable within `assign.json5`'s `max_rides` rides,
    or entering after the last train.
- **`paths-<date>.parquet`**: the date's riders on each path,
  by (`hour`, `origin`, `destination`, `path_id`).
  - `hour`: the hour riders enter, 4 to 27 on the service day's clock (27 is 3 AM the next morning).
  - `origin`, `destination`: OD complex IDs.
  - `rides`: how many trains the path takes.
  - `riders`: the average riders that hour on that path.
  - `wait_s`, `in_vehicle_s`, `walk_s`: mean seconds waiting, on trains, and walking.
- **`path-riders-<date>.parquet`**: the same riders summed over the whole day,
  by (`next_day`, `origin`, `destination`, `path_id`), for totaling by path.
  It has a third of the rows and is a sixth of the size.
  - `next_day`: 1 for riders entering from midnight on, on the next date, and 0 otherwise.
- **`path-texts-<date>.parquet`**: the text of each `path_id`'s path, for the paths any rider takes.
  Dates whose timetables route the same way share a file (the 25 dates have 6 files).
  A path is its legs separated by ` | `:
  a ride is `<route> <stop>><stop>>...`, listing every stop the train stops at,
  and a walk is `walk <from>><to>`, by GTFS stop ID.
  For example `N R01>R03>R04>R05 | N R05>R04>R03>R01`.
  Listing each stop is what lets riders on a stretch of track be counted.
- **`trips-<date>.parquet`**: every train's riders at each of its stops.
  - `trip_id`, `route_id`, `direction_id` (0 is northbound), `stop_sequence`, `stop_id`.
  - `day`: 0 for the date's own trips,
    -1 for the previous date's trips still running after midnight,
    and 1 for the next date's trips, which riders entering late at night can take.
  - `arrival`, `departure`: seconds on the service day's clock.
  - `boardings`, `alightings`, `load`: riders getting on, off, and on board as it leaves.
- **`platform-waits-<date>.parquet`**: riders waiting to board at the start of each minute.
  - `route_id`, `direction_id`, `stop_id`, `next_stop`: where they board.
    These identify the platform, in the same way as for the reports' platforms.
  - `minute`: on the service day's clock, 240 being 4 AM.
  - `riders`: those waiting then.
    A rider entering there (evenly over their hour) waits from entering until their train.
    A transferring rider waits from when their last train reaches the stop,
    or from when they've walked to it.
    Minutes with no one waiting are left out.
- **`wait-histogram-<date>.parquet`**: riders by how long they wait, by the hour they enter.
  - `hour`: on the service day's clock, 4 to 27, as the paths'.
  - `kind`: `total` is the paths' `wait_s`.
    `first_platform` is the wait from entering until the first train leaves,
    not counting the walks to it.
    The total minus `first_platform` is the waiting at transfers.
  - `bin_s`: where its 10 s bin starts; 10800 (3 hours) is one bin of every longer wait.
  - `riders`, and `mean_s`, their mean wait, so a mean over bins is exact.
    Riders entering between two departures have waits spread evenly over a range,
    and the histogram counts every rider's own wait, not just each path's mean.
    Empty bins are left out.
- **`street-transfers-<date>.csv`**: written only with `--street-walks`.
  These are the walks over the streets between complexes that the flag adds,
  out through one entrance and in through another.
  They're walked on each run, at `assign.json5`'s speeds.
- **`assign-range.log`**: the run's log.

`data/raptor-gtfs/` holds the same run with `transfers: "gtfs"`,
which takes the transfer times in `transfers.txt` at their word.
It's kept for comparison.
