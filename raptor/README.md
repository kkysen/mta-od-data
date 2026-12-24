# RAPTOR: Routing the OD Data Onto Trains

MTA's origin-destination data says how many riders go from each station complex to each other,
by month, day of week, and hour,
but not which trains they take.
This crate routes every OD row onto the journeys a rider could have taken
(trains, transfers, walks) on that day's GTFS timetable, using RAPTOR,
and splits the row's riders across them.
From that, `mta-od-data ridership` counts riders by station, platform, route, line, and train.

How it works, and why, is in [`raptor_design.md`](raptor_design.md).
This explains what it produces and how to read it.

## Running it

```sh
uv run mta-od-data raptor assign-range --from 2025-08-11 --to 2025-12-31
uv run mta-od-data build platforms             # each route's stops' OSM platforms
```

The reports don't read `data/raptor/`:
`uv run mta-od-data ridership --by route`, or any report's own `Produced by` line,
routes the reports' dates itself, into `~/.cache/mta-od-data/routing/`,
if they haven't been on what routing reads now.

`assign-range` fetches the GTFS versions it's missing into `data/gtfs/` (as `mta-od-data fetch gtfs` does),
and builds or downloads the OD Parquet (`data/mta_od_2025.parquet`) if it's missing.
The cost weights for splitting riders are in [`assign.json5`](assign.json5).

## The other `raptor` subcommands

`assign-range` is the one the reports need.
The rest are for inspecting a step of it, one date or one pair of stops at a time
(`uv run mta-od-data raptor <subcommand> --help` for their options):

- `feed`: load the latest static GTFS feed version and summarize it.
- `timetable`: build one service date's timetable and report what it found.
- `route`: earliest-arrival journeys between two stops, one per number of rides.
- `profile`: every Pareto-optimal journey between two stops departing in a window.
- `od`: load the OD rows for a date's service day, 04:00 to 04:00,
  and map their station complexes to the date's timetable.
- `assign`: split a single date's OD rows across their journeys, and write the paths taken.

## What `assign-range` writes, in `data/raptor/`

The OD data is an average for each (month, day of week),
so each one is routed on a single representative date:
an ordinary date in that month with that weekday,
with no holiday on it or the next date, and no clock change
(see "representative-date rule" in [`raptor_design.md`](raptor_design.md)).
August to December 2025 is 25 dates, Monday to Friday.
`by_trip.md` and `peak_loads.md` route its Saturdays and Sundays too, 10 more.

- **`manifest.csv`**: one row per routed date.
  - `date`, and the `year`, `month`, and `day_of_week` of the OD data it stands for.
  - `days`: how many dates in the range it stands for (October 2025's Wednesday stands for 5),
    so an average over the range weights each date by it.
  - `feed`: the GTFS version routed on.
  - `paths`, `path_texts`, `trips`: the date's files, below.
  - `riders_in`, `riders_assigned`: the OD riders, and those routed onto a journey.
  - `unassigned_no_stops`, `unassigned_unreachable`, `unassigned_no_departure`:
    the rest, by why, normally a few riders a date:
    no stop served, not reachable within `assign.json5`'s `max_rides` rides, or entering after the last train.
- **`paths-<date>.parquet`**: the date's riders on each path,
  by (`hour`, `origin`, `destination`, `path_id`).
  - `hour`: the hour riders enter, 4 to 27 on the service day's clock (27 is 3 AM the next morning).
  - `origin`, `destination`: OD complex IDs.
  - `rides`: how many trains the path takes.
  - `riders`: the average riders that hour on that path.
  - `wait_s`, `in_vehicle_s`, `walk_s`: mean seconds waiting, on trains, and walking.
- **`path-riders-<date>.parquet`**: the same riders over the whole day,
  by (`next_day`, `origin`, `destination`, `path_id`), for summing over paths:
  a third of the rows and a sixth of the size.
  - `next_day`: 1 for riders entering from midnight on, on the next date, or 0.
- **`path-texts-<date>.parquet`**: each `path_id`'s path, of those any rider takes,
  shared by every date whose timetables route alike (25 dates, 6 files).
  A path is its legs separated by ` | `:
  a ride is `<route> <stop>><stop>>...`, listing every stop the train stops at,
  and a walk is `walk <from>><to>`, by GTFS stop ID.
  For example `N R01>R03>R04>R05 | N R05>R04>R03>R01`.
  Listing each stop is what lets riders on a stretch of track be counted.
- **`trips-<date>.parquet`**: every train's riders at each of its stops.
  - `trip_id`, `route_id`, `direction_id` (0 is northbound), `stop_sequence`, `stop_id`.
  - `day`: 0 for the date's own trips, -1 for the previous date's still running after midnight.
  - `arrival`, `departure`: seconds on the service day's clock.
  - `boardings`, `alightings`, `load`: riders getting on, off, and on board as it leaves.
- **`platform-waits-<date>.parquet`**: riders waiting to board at the start of each minute.
  - `route_id`, `direction_id`, `stop_id`, `next_stop`: where they board,
    which tell the platform, as for the reports' platforms.
  - `minute`: on the service day's clock, 240 being 4 AM.
  - `riders`: those waiting then:
    riders entering wait from when they enter, evenly over their hour, until their train,
    and transfers from when their last train reaches the stop, or they walk to it.
    Only minutes with any.
- **`wait-histogram-<date>.parquet`**: riders by how long they wait, by the hour they enter.
  - `hour`: on the service day's clock, 4 to 27, as the paths'.
  - `kind`: `total`, the paths' `wait_s`, or `first_platform`,
    from entering, less the walks to it, until the first train leaves;
    the total less the first is the transfers'.
  - `bin_s`: where its 10 s bin starts; 10800 (3 hours) is one bin of every longer wait.
  - `riders`, and `mean_s`, their mean wait, so a mean over bins is exact.
    Riders entering between two departures wait evenly over a range,
    so every rider's wait is counted, not each path's mean.
    Only bins with any.
- **`street-transfers-<date>.csv`**: with `--street-walks`,
  the walks between complexes on the streets it adds, out one entrance and in another,
  walked each run at `assign.json5`'s speeds.
- **`assign-range.log`**: the run's log.

`data/raptor-gtfs/` is the same run with `transfers: "gtfs"`,
transfer times from `transfers.txt` at its word, kept to compare against.

## The reports, in [`src/mta_od_data/ridership/`](../src/mta_od_data/ridership/)

Each is generated by `mta-od-data ridership`, never hand-edited;
its `Produced by` line is its exact command,
and `tests/test_analyze_snapshots.py` checks every commit leaves it current.
Each also has its charts beside it, `<report>-<chart>.svg`, linked at its end:
its rows ranked by each of its measures, every row,
each bar labelled with its number in the table.

Every number but `by_trip.md`'s and `peak_loads.md`'s is an average weekday over the routed range (Aug-Dec 2025),
with fare evaders added, since the OD data leaves them out
(each date's riders over 1 less that quarter's evasion rate).
Most reports have two columns of riders:

- **Aug-Dec 2025**: as in the OD data.
- **2019**: as if the OD data were scaled to 2019's counted station entries,
  before the pandemic (`mta-od-data scale-od`).

The **Peak Hour** is the hour, by when it starts, with the most riders in the first column,
counted when their trains are there, and **Riders in Peak Hour** (or On + Off) is how many.

Computed rows are cached in `~/.cache/mta-od-data/ridership/`,
so changing a report's wording or names re-renders it in under a second
(see `ridership/cache.py`).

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
  A route counts at a platform only if a tenth of its daytime trains there stop at it,
  so a route that's local only overnight isn't listed,
  nor is one the MTA doesn't list at the station by day,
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

For platforms only, how busy each is for its size:

- **Area (m²)**: its OpenStreetMap outline's area
  ([`platform_areas.csv`](../src/mta_od_data/ridership/platform_areas.csv)).
  A platform mapped in pieces, like Newkirk Plaza's southbound, in four, has all their area.
  An outline under a quarter of another platform's at its station
  is taken to be mapped only in part,
  so it has that platform's area instead, marked † (none is, now).
- **On + Off per m²**, **On + Off in Peak Hour per m²**:
  riders getting on or off over the day, or the peak hour, per m² of platform.
  That's throughput for its size, not how many stand on it at once.
- **Most On Platform At**, **Most On Platform**, **Most On Platform per m²**:
  the minute it's fullest, and how many are on it then, in all and per m².
  That's riders waiting there (`platform-waits-<date>.parquet`)
  and those who got off in the minute before, leaving it.
  There's no crowding: no rider waits for a later train because one's too full.

### By route: [`by_route.md`](../src/mta_od_data/ridership/by_route.md)

Each route's journeys, counting a journey once however many of its rides are on the route.
Routes with express variants count as the route (`6`),
then as their local (`6L`) and express (`6X`) separately.

- **Route-km**: the km of track the route regularly runs, each stretch once.
- **Per Route-km**: riders per km of route.
- **Trips**: trains a weekday.
- **Train-km**: km run by all its trains.
- **Per Train-km**: riders per train-km, how full its trains run on average.
- **Per Car\*-km**: that per car-km, where a car is 60 ft of train, about one B Division car,
  so routes with different train lengths compare
  ([`train_lengths.json5`](../src/mta_od_data/ridership/train_lengths.json5)).

### By line: [`by_line.md`](../src/mta_od_data/ridership/by_line.md), [`by_line_and_route.md`](../src/mta_od_data/ridership/by_line_and_route.md)

Journeys riding a named stretch of track at all, defined in [`lines.json5`](../src/mta_od_data/ridership/lines.json5):
a journey counts if a ride goes between two stops one after the other on the line,
including riders passing through without stopping.
`by_line_and_route.md` splits each line's riders by the route they ride on it.

The lines are every named trunk (Lexington Av, Queens Blvd, Brighton, ...),
plus the 53 St and 63 St tunnels, the Manhattan Bridge, and SAS Phase 1 (57 St-7 Av to 96 St).
Some trunks are also split into their stretches, each counting only its own hops:
Hillside Av and Queens Blvd east and west of Forest Hills-71 Av,
Culver north and south of Church Av,
and the ![A](/src/mta_od_data/bullets/A.svg)'s Lefferts, Far Rockaway, and Rockaway Park branches.
A trunk with express tracks is also two lines, `<trunk> local` and `<trunk> express`,
for riders on each track over the stretch where it has both:
a ride skipping a station is on the express tracks,
and one between express stations with nothing between them is on whichever its route runs on by day,
the ![A](/src/mta_od_data/bullets/A.svg)'s express tracks or the ![C](/src/mta_od_data/bullets/C.svg)'s local ones between Canal St and Chambers St.
The ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)'s skip-stop is on the local tracks.

### By train: [`by_trip.md`](../src/mta_od_data/ridership/by_trip.md)

Each route's most crowded train, from the trips files.
A train is the same across dates if it has the same route, direction, first departure, and stops.
Only trains fullest on their route's usual line count:
between stations at least a tenth of the route's trains stop at,
so not the few rush-hour Rs to 96 St fullest via Second Av,
though an ![E](/src/mta_od_data/bullets/E.svg) to Jamaica-179 St fullest on Queens Blvd counts.

- **Train**: its first departure and its terminals.
- **Peak Load**: riders on board at its fullest, averaged over the days it runs.
- **Train Length (ft)**, **Peak per Car\***: its length, and that load per 60 ft car of it.
- **Peak Between**, **Leaving At**: where and when it's that full.
- **Days Run**: how many of the range's days of its kind it ran on.

Each route's is on whichever of an average weekday, Saturday, or Sunday it's highest on,
and [October 2026's](../src/mta_od_data/ridership/2026-10/by_trip.md) has each kind of day's too,
as `peak_loads.md` does.

### Peak loads: [`peak_loads.md`](../src/mta_od_data/ridership/peak_loads.md)

Where each route and each physical track has the most riders in an hour, each way,
and how many ride into and out of Manhattan, its core below 60 St, and Midtown,
against what the trains there hold,
from [`mta-od-data peak-loads`](../src/mta_od_data/ridership/peak_loads.py).

- **Peak Hour**: the 60 minutes with the most riders, starting on any quarter hour.
- **Riders per Hour**: everyone on board leaving **From** for **To** in it, one way.
- **Guideline**, **AW2**, **AW3**: those trains' capacity,
  from NYCT's loading guidelines and car specifications
  ([`peak_loads.json5`](../src/mta_od_data/ridership/peak_loads.json5)).
  The guideline is less than AW2 where a route's trains come more than 4 minutes apart.

`peak_loads.md` has each on whichever of an average weekday, Saturday, or Sunday it's highest on.
[October 2026's](../src/mta_od_data/ridership/2026-10/peak_loads.md) also has a report for each kind of day,
in folders beside it and linked from it: weekdays, weekends, and each day of the week,
all from one run (`--each-day`).
On a weekend, every hour is against the off-peak guideline.

Each section has two tables: **by Ridership**, of the hour with the most riders,
and **by % of Capacity**, of the hour with the fullest trains of AW2.
An hour with fewer than 3 trains only adds a row if it's fuller, and doesn't replace the other.
They can be different hours, or days: the ![F](/src/mta_od_data/bullets/F.svg) has the most riders on a weekday,
but in October 2026 is fullest on a Saturday, with a third of the trains.

It also has how full trains are over the whole of each route and line in its peak hour,
for the average train and the average rider, by the minutes they ride
([`average_loads.py`](../src/mta_od_data/ridership/average_loads.py)).

A track's trains are every route's on it,
with the express and local tracks apart, and a tunnel's or bridge's counted together,
from [`lines.json5`](../src/mta_od_data/ridership/lines.json5).
Manhattan is the island, without Marble Hill or Roosevelt Island.

Checked against NYMTC's counts in "Hub Bound Travel Data 2024",
of one fall day's riders into the core:
from 8 to 9 AM it has 254,745 on the subway,
and the report for September 2025 215,750, 85% of them,
and from 5 to 6 PM out of it, 225,363, and 196,442 from 5:15 PM, 87%.
By track, each in its own busiest hour, it has 100% of the ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)'s from the Upper East Side in the morning,
99% of the ![7](/src/mta_od_data/bullets/7.svg)'s, 96% of the ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)'s from the Upper West Side, 92% of the ![L](/src/mta_od_data/bullets/L.svg)'s,
85% of those by 53 St, and 80% of the ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)'s from Brooklyn.
The farthest off are the ![1](/src/mta_od_data/bullets/1.svg)'s, with 72%, the ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)'s from Brooklyn, with 76%,
and 63 St's, with 113%, the ![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg) together.
Some of the shortfall may be from riders entering evenly through their hour,
which flattens the peak within it.

## Caveats

- The routing is a model, not observed:
  riders take the fastest journeys on the timetable as scheduled,
  split by [`assign.json5`](assign.json5)'s cost weights,
  which are neutral placeholders for now.
  There's no crowding, delays, or planned work.
- Routing starts at the platform:
  there's no time from fare gate to platform, and riders enter evenly through their hour.
- An express route running local at night is still counted on the express tracks
  between express stations with no station between, like the ![A](/src/mta_od_data/bullets/A.svg) from 42 St to 34 St.
- Only August to December 2025 is routed,
  since earlier GTFS versions haven't been fetched.
