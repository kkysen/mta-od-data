# Design: RAPTOR Journey Assignment for the OD Data

Assign every OD trip in the MTA origin-destination dataset
to the concrete journeys (trains, transfers, walks) a rider could have taken,
using static GTFS timetables and RAPTOR.

This design is separate from `analyze/` and deinterlining.
Deinterlining can consume its output later
(see `src/mta_od_data/analyze/deinterlining_design.md`,
"GTFS and RAPTOR sequencing"),
but nothing here depends on scenarios.

## Inputs and outputs

**Inputs:**

- Static GTFS for the subway, a feed version valid on the chosen service date.
  GTFS-RT is out of scope for now;
  the timetable layer should not assume static-only,
  so RT can replace it later.
- The OD Parquet produced by `prepare.py` (`data/mta_od_2025.parquet`,
  currently all of 2025):
  (year, month, day of week, hour, origin complex, destination complex, ridership).
  The OD data is an average per (month, day of week, hour),
  not per calendar date.
- A curated transfer-time table (see below).

**Output:** Parquet, one row per journey leg, keyed by
(OD row, journey index), with:

- journey share of the OD row's ridership,
- leg kind (`ride`, `transfer`, `access`, `egress`),
- for rides: `trip_id`, route, board/alight stop, board/alight time,
- for transfers: from/to stop, walk time, wait time.

Plus a per-journey summary table
(arrival time, ride count, total walk, total wait, generalized cost)
so most analyses never touch legs.

## Prior art

### Anita's model (`nycriders`, `circularsquare/maps`, `riders/nycriders/build.py`)

The visualization at `https://anita.garden/nycriders/`.
The repo has no license,
so we use it only as a reference and reuse none of its code.
It has the same overall shape as this design
(GTFS weekday schedule + OD, RAPTOR per OD-hour, assign riders to trips).
These are the ideas we take from it:

- patterns keyed on (route, direction, exact stop sequence);
- midnight-wrapped copies of trips with times >= 24:00;
- a cap on rounds (theirs is 3, i.e. 2 transfers),
  though not their value: riders do make 4-ride trips, so ours was 4 and is now 5
  (`max_rides` in `raptor/assign.json5`);
- the author ships a patched `stop_times_fixed.txt`,
  so expect the raw feed to need cleaning
  (their README: "timetables are a bit wonky").

Problems to avoid:

- **Single backpointer map across rounds.**
  `journey[stop]` is overwritten by later rounds,
  so the extracted path can disagree with the computed arrival.
  We keep per-round labels.
- **Earliest-arrival only**: it keeps no Pareto set over transfers.
- **Same-stop transfers are free** in every direction
  (`tau_prev` boards directly at the alighting stop).
- **One sampled departure per OD row**:
  every rider in a (origin, destination, hour) row takes the same path,
  from a random departure second.
  We use rRAPTOR over the whole hour instead (see below).
- `service_id == "Weekday"` is hard-coded.

### MTA's own assignment model

`https://www.mta.info/article/where-everybody-subway-going`
and the technical documentation it links
(`https://data.ny.gov/api/views/r7qk-6tcy/files/5cbd3068-979b-461b-a40d-56ad184c4823`).
The OD data we have is the *input* to this model's step 2.
Relevant points:

- Paths are chosen by **perceived time**:
  actual time plus multipliers on waiting, walking, and crowding,
  and **separate transfer multipliers** for
  cross-platform same-direction transfers,
  same-line opposite-direction transfers,
  and transfers across a complex.
- Riders are split into two classes, "speed-first" and "comfort-first",
  each with its own parameter set.
- A small **per-stop-passed penalty**
  keeps riders on the express until the last transfer point
  when total time ties.
- Crowding is handled by ~15 iterations of multi-class Frank-Wolfe
  with Dijkstra on a time-expanded network.
- It uses a **walking-time table for transfers**
  ("relatively static data on the subway system")
  that is not published.
- The parameter values themselves are not published.

We copy the cost *structure* (transfer classes, two rider classes,
the passing-stop tie-breaker) without crowding, at least initially.

## Algorithm

### Timetable

1. Pick a service date for each OD slice:
   a representative date for (year, month, day of week),
   e.g. the second such weekday of the month, avoiding holidays.
   Resolve active `service_id`s through
   `calendar.txt` + `calendar_dates.txt` for that date,
   never by matching `service_id` names.
2. Expand each `frequencies.txt` trip, when loading the feed,
   into one trip per departure from `start_time` every `headway_secs` until before `end_time`,
   as if the feed had listed them.
   This is exact for `exact_times=1`.
   For `exact_times=0`, which promises only headways,
   starting at `start_time` is an approximation.
3. Build patterns: trips grouped by (route, direction, stop sequence),
   sorted by departure; verify FIFO (no overtaking within a pattern)
   and split a pattern if it isn't.
4. A date's service day runs from 04:00 to 04:00 the next morning
   (`SERVICE_DAY_START`), around when the subway is quietest,
   so a night counts with the evening before it, as the MTA plans service.
   Its timetable has every trip that runs during the service day, shifted onto the date's clock,
   so times are signed seconds. These are:
   the date's own trips, including those past midnight (`24:xx` to `27:xx`);
   the previous date's trips still running at 04:00, shifted by -24h;
   and the next date's trips starting before 07:00 (`DEPARTURES_UNTIL`), shifted by +24h,
   for riders entering just before 04:00.
   The date's own trips ending before 04:00 belong to the previous service day.
   The MTA files trips starting after midnight under the new date's service
   (`...-Sunday-00_000600_...`), so these don't double up;
   the timetable reports any trip whose times exactly match another trip's.
   On a feed version's first or last date the previous or next date is outside it,
   and its trips are missing (reported, not an error).
   Consecutive versions abut (one ends 2025-11-01, the next starts 2025-11-02),
   so a later fix could take those trips from the neighboring version.
   On the 2025-10-18 version, 2025-09-10 (a Wednesday) has 8137 of its own trips,
   none from Tuesday, and 1213 from Thursday, with no duplicates.
   The service day's OD rows are the date's hours 4 to 23
   and the next date's hours 0 to 3, numbered 24 to 27,
   because the OD data's hours belong to calendar dates.
   So a Friday's rows end with the small hours of the average Saturday,
   and the small hours of the average Monday go to the Sunday before, not to Monday.

GTFS times count from "noon minus 12h", not wall-clock midnight,
so on service days with a daylight-saving change
(Saturdays 2025-11-01 and 2026-03-07, as the change is at 02:00 Sunday)
their times are an hour off the OD data's wall-clock hours.
The representative-date rule must skip those.

Some versions cover the same dates,
so the commands pick
the latest-fetched version whose calendar covers the date,
and `raptor feed` picks the latest one listed.

On the 2025-10-18 version, a Wednesday has 9350 trips
in 211 patterns, none needing a FIFO split.

Stops are the directional platform stops (`101N`, `101S`),
not parent stations:
transfer cost depends on direction (see below),
and parents would hide that.
OD complexes map to their set of directional stops
via the station reference CSV's `gtfs_stop_id`.

### Transfers

**Phase 2 takes `transfers.txt` at its word**,
and keys it on parent stops, as the feed does:

- a same-stop row (`127,127,2,0`) is the minimum time
  between alighting and boarding at that stop,
  kept separate from footpaths so RAPTOR charges it
  (Anita's model makes every same-stop change free);
- a stop with no same-stop row gets the feed's most common same-stop time,
  180s on the 2026-08 version
  (33 served stops on the 2025-10-18 version, which are single-line stops);
- a row with no `min_transfer_time` gets the most common time
  of its kind, same-stop or between stops;
- other rows are footpaths;
- `transfer_type` 3 (not possible) rows are dropped.

A row on a station applies to each of its directional stops:
a same-stop row is each one's minimum change time,
and a row between stations is a footpath between each pair of their stops.
Changing between two of a station's stops, such as uptown to downtown,
takes the station's same-stop time, as when the station was one stop.

The timetable reports asymmetric footpaths
and footpaths not transitively closed,
since RAPTOR relaxes footpaths once a round and assumes closure.
No version so far has either.

`transfers: "osm"`, the default in `raptor/assign.json5`,
times transfers using OSM's platforms instead.
Its rules started from Anita's:
changing trains on one platform is free,
whether at one stop or across an island to the other direction's trains.
Changing to another of the station's platforms means going up and over:
a flight of stairs up, the walk across between the two stops, and a flight down.
Anita's model doesn't have this, since it makes every change within a station free.
A flight climbs one level, 3.3 m, at 30 degrees, so it is 6.6 m along its slope.
At `speeds`' 1.1 mph up and 1.6 mph down (`raptor/assign.json5`),
a flight up and a flight down take 23s together.
3.3 m is the median of the flights measured on LiDAR maps,
which are 3.1 to 3.4 m from platform to mezzanine.

The platforms are OSM's, looked up in `platforms.csv` by each train's previous and next stops.
A stop whose trains use several platforms is split into one stop for each.
Penn Station's uptown 2 is an example:
it is on the 3's express island by day and the 1's local platform late at night.
If either stop's platform is unknown, changing between them counts as up and over.

When OSM's `level`s (`platform_levels.csv`) put two platforms on different levels,
the change instead climbs the flights between them, up or down,
across the walk between their stops.
For platforms stacked one right over another,
the change takes a flight of stairs a level instead,
up or down by OSM's levels, about 13s a level up and 9s down,
whether in one station or a complex.
Platforms count as stacked if OSM's are on different levels
and overlap by at least half the smaller one.
The platforms at 7 Av on 53 St and at 81 St, and Jamaica Center's E over its J/Z, are a level apart,
those at W 4 St are two apart, and the 6 over the 4/5 at 59 St on Lexington is three.
59 St-Columbus Circle's 1 and A/B/C/D, which cross at an angle, don't count,
nor does 74 St-Broadway's 7, on the el over Jackson Hts-Roosevelt Av.

`transfers.txt`'s footpaths between different stations are kept.
Every other pair of a complex's stops gets a footpath
timed like one between a station's platforms:
their straight-line distance at `speeds`' 3 mph walk,
plus the flights up or down between their platforms' OSM `level`s,
or a flight up and down where the platforms are on one level or a level is unknown.
This replaces Anita's flat 60s on top of the walk.
Only South Ferry's 1 and Whitehall St's R and W have no `transfers.txt` row on any version so far,
both on OSM's level -3, 127 m apart.
That change now takes 117s, where the flat 60s made it 154s.

These estimates don't say where the stairs meet the platform,
so each one starts with an average walk along the platform riders leave (`platform_walks.rs`).
The walk depends on the length of the platform edge
where the rider's train stops (`data/platform_edges.csv`).
Riders anywhere along the train walk 0.3 of that length.
That fraction is the average at the platforms measured off LiDAR maps and 3D models:
0.31 by pair of platforms and 0.32 by station.
OSM's indoor ways give 0.29 and 0.28.
Riders who plan their car walk their bell curve's average, about 14 m (`cars`).
So a 600 ft platform's walk is 26s, 0.19 of its length,
which is the average where the stairs are known.
The Staten Island Railway's platforms have no measured edges, so they get no walk.

Where OSM maps a station's insides well enough to join two platforms,
the walk along OSM's indoor ways between them (`raptor/osm_walks.csv`, `mta-od-data osm-walks`)
replaces these estimates.
Pairs of platforms that OSM doesn't join keep the estimates.
OSM's walks only replace existing walks and never add new ones.
OSM doesn't map fare gates,
so a walk it finds between complexes may cross an unpaid mezzanine.
Free transfers are only the MTA's complexes and the passages.

Two indoor floors a level apart that share a side
are treated as a passage sloping from one level to the next,
like the one from 42 St-Port Authority to Times Sq.
On that passage, the walk from the downtown A, C, and E to the uptown 1, 2, and 3
is 285 m on the level, 13.2 m of stairs up, and 6.6 m down.
That total is close to the 293 m between the two stations' GTFS coordinates.
At `speeds` it takes 4:08.
The walk to the uptown N, Q, R, and W takes 5:36, over 350 m with an escalator up.
A fast walker timed each of the two walks once,
from getting off one train to getting on the next, including the wait for it.
They took 2:44 and 4:17, 66% and 76% of the times above,
which is what walking at 4 to 4.5 mph instead of 3 would give.
So the timings support the mapped length, but not the walking speed in `speeds`.

OSM often draws a flight of stairs as one way
together with its landings and the floor up to it.
At 14 St-Union Sq, one is as long as 23 m,
where the 3D model has 11 m of stairs and 11 m on the level.
So a flight's length comes from the levels it climbs at 30 degrees, 6.6 m each,
whatever OSM draws, and any extra drawn length is walked on the level.
A flight with no `incline` and no tagged footway at either end
climbs toward the end that's only in an area on its upper level,
like Atlantic Av-Barclays Ctr's stairs from the mezzanine down to the 2/3.

So far OSM joins only 66 of the 720 pairs of platforms
whose outlines are within 150 m of each other.
Most stations' insides aren't in OSM, such as Jay St-MetroTech's or Court Sq's.
Ways with only a `layer` and no `level` are left out, because such ways are often the street's.

Walks read by hand off Candy Chan's station drawings
(`raptor/drawn_walks.csv`, `mta-od-data drawn-walks`) take precedence over OSM's.
For each station, a table records where along each platform its stairs land,
what they join, and how high each level is (`src/mta_od_data/station_drawings/`).
30 stations have such tables.
Nostrand Av's (A/C) is read from the MTA's platform screen door study instead.
Changing direction there goes through the mezzanine at Bedford Av,
which is 90 m past the end of the platforms.
The comments at the top of each say where its heights come from, what is assumed, and what is left out.
Most heights are the MTA's, for its elevators and escalators.
Where nothing gives one, a level is assumed to be 10.8 ft (3.3 m).
At Atlantic Av, Borough Hall, Fulton St, and Herald Sq,
the stairs are where OSM has them, and the drawing says what they join.

Where a drawing and OSM put a platform in different places, the MTA's point for the station decides.
At Broadway Junction (the A/C), Franklin Av (the shuttle), Myrtle-Wyckoff (the L),
and Lexington Av/59 St (the N/R/W), it's within 6 m of the drawing and 30 to 55 m from OSM.
At 14 St/8 Av, it's 32 m from OSM and 11 m from the drawing, so that table uses the MTA's.

A single escalator is only ridden the way the MTA says it runs.
Only 168 St needs elevators, between the 1 and the A/C.
Each is taken to be 60s, including the wait, the same as in `pathways.txt` walks.

For Grand Central-42 St, the drawing's view from above fits OSM's 4/5/6 platforms within 1 m.
Its heights are the MTA's for its elevators and escalators,
not the drawing's, which are a sixth deeper.
At 4 Av-9 St, riders walk between the F/G and the R through the halls at street level.
From the 4/5/6 to the 7 takes 48 to 60s from the nearest stairs.
From the shuttle to the 4/5/6 takes about 2 minutes, mostly its passage.

`pathways.txt` walks take precedence over the drawings',
and walks measured off LiDAR maps and 3D models (`raptor/lidar_walks.csv`)
take precedence over all of these.

A walk from OSM or LiDAR may have several paths between two platforms,
one for each way off the first.
Each path records where along the platform it leaves (`along_m`, of `platform_m`).
Riders changing trains are a mix (`cars` in `raptor/assign.json5`, `raptor/src/cars.rs`).
A share of them, half, plan their car,
in a bell curve around where the quickest path leaves.
In a survey of Seoul's morning peak,
53.4% did so for the walk where they get off.
The rest are anywhere along the train.
From each spot, a rider walks along the platform to whichever path is quickest from there,
and the transfer takes the average,
so there is no need to track which car each rider is in.
The MTA's platform screen door study draws where trains stop
(`raptor/platform_trains.csv`, `mta-od-data platform-plans`),
and riders are spread along those trains at the 158 platforms where
the drawn train is as long as today's.
At other platforms, the train is taken to fill the platform.
Every source measures along a platform from its west end,
so that its stairs and trains are at the same end in all of them.
Platforms are rarely more than 20 m longer than their trains,
so this changes transfers by 3 s at most.

Some transfers have no walk from any of these sources, only OSM's levels.
They start with an average walk along the platform, 0.3 of its length for riders who don't plan their car,
unless the study's plan shows which stairs lead to the other platforms
(`raptor/platform_stairs.csv`).
Then riders walk to the nearest of those stairs.
That's so at five stations, where it takes 5 to 19 s off each transfer:
34 St-Penn Station (A/C/E), Lexington Av/63 St, Coney Island-Stillwell Av,
and the stacked platforms at Nostrand Av (3) and Kingston Av.
The nearest stairs of any kind would be too short a walk:
at 5 Av, the 7's platform has six stairs, and only one leads to the measured transfer.
So the stairs at the other platforms in the study aren't used, though they're in the tables
(`src/mta_od_data/platform_plans/`).

A walk with no record of where it leaves the platform takes the quickest path's time,
as if riders were already there.

Under either `transfers` setting, `pathways.txt` comes first, in feeds that have it.
The MTA's feed doesn't yet, so this is tested on the MBTA's.
From each served stop, Dijkstra over every station's pathways at once
finds the quickest walk to every other stop it reaches within 20 minutes on foot,
so a walk can run from one station to another,
like from Park St to Downtown Crossing through the Winter St concourse.
Each such walk replaces `transfers.txt`'s time between those stops,
and changing at a stop that pathways reach is free.
If pathways reach two of a station's stops but give no walk between them,
they have no footpath (26 pairs on the MBTA's),
not even the station's same-stop time, which is 0s on the MBTA's.
Stops that pathways don't reach keep `transfers.txt`'s times, or OSM's.
The copies of one GTFS stop that were split by platform keep OSM's times between them,
as pathways can't tell them apart.

- Pathways are one-way unless `is_bidirectional`:
  the MBTA's are all one-way, and the two directions don't always match.
- 93% of the MBTA's have no `traversal_time`. Without one,
  a walkway takes its length at 3 mph (1.34 m/s), on the level;
  stairs take 0.6s a step (a guess), or their length at 1.2 m/s with no step count;
  an elevator takes 60s; and a gate takes 3s.
- A walk over walkways alone between two of a station's platforms is free.
  They must be one platform, such as an island's two sides or a row of Green Line berths,
  since anything else means crossing tracks.
- Going out through an exit gate and back in through a fare gate is allowed.
  Such a walk is chosen by its time plus `fare_gate_penalty_min`, 10 minutes (a placeholder),
  and the cost model charges the penalty on top of the walk, once each time.
  Walking in from a bus stop outside the paid area, or out to one, doesn't count as going out and back in.
- Boarding areas (`location_type` 4) are treated as their platforms,
  and counted in `mta-od-data raptor timetable`'s report.

On the MBTA's 2026-10-27 version, 321 served stops have pathways,
with 1,344 walks between them,
518 across one platform and 18 out and back in.
Those 18 are between Courthouse's two platforms,
and between the Orange or Green Line and the commuter rail, which has its own gates,
at North Station and Ruggles.

Some passages inside the fare gates join complexes that the MTA lists apart,
which neither the station data nor `transfers.txt` joins.
They are listed in `raptor/passages.json5`,
and added after all of the above, under any `transfers` setting (`passages.rs`).
So far there is one, the 42 St Connection,
from 42 St-Bryant Pk's B, D, F, and M platform up a level to Times Sq's shuttle platform.
A passage is timed like a complex's other walks between platforms under OSM:
the straight-line distance between its ends at `speeds`' 3 mph walk,
platform middle to platform middle,
plus a flight of stairs a level, about 190s for the 42 St Connection.
A rider starting on the platform at one of its ends
first takes the average walk along that platform to the passage.
Every stop in either complex gets a footpath through the passage to every stop in the other,
using each complex's own walks to and from the passage's ends,
because RAPTOR takes only one footpath per change.

A passage is open while its route runs at its far end on the date,
from the route's first departure to its last arrival there,
not counting the previous or next date's.
This is because the 42 St Connection is reached through the shuttle's platforms,
which close overnight with the shuttle:
it was open 05:51 to 23:58 on 2026-09-16, a Wednesday.
RAPTOR walks such a footpath only if the walk starts while the passage is open,
and looks this up only from stops that have one.
`ridership` treats the complexes a passage joins as one virtual complex.

With `--street-walks`, riders can also change trains between complexes over the streets,
going out through one entrance and in through another, with no fare
(`walks.rs`, from `subway-sheds`).
These walks are computed on each run,
so they always use the run's configured speeds and spread of riders along the train.

Each entrance takes its time to the platforms (`data/station_access.csv`):
its climb by the station's depth and the fare gates.
The depth adds up the elevators and escalators along the way,
going by which floors the MTA says each one joins (`DEPTHS` in `src/mta_od_data/access.py`).
Going in, riders board right where the stairs reach the platform.
Going out, the time is the average from riders' spots along the train to there (`cars`).
The stairs reach the platform as far from its middle as the entrance is,
or at its end, with a corridor beyond walked both ways.

The platform's length is that of the edge of the platform OSM outlines
where the stop's trains stop (`data/platform_edges.csv`, by GTFS stop and platform).
Each direction has its own, as an island's two edges differ where it curves.
A platform that OSM maps in pieces is taken whole,
and lengths are measured along the edge, so a curved one along the curve.
A stop whose platform isn't known takes the station's longest,
or else a full-length train's, 600 ft in the B Division and 510 ft in the A.

Where a 3D model measures the times, as at 14 St-Union Sq,
each platform has its own from each entrance, in and out
(`raptor/lidar_access.csv`, from `mta-od-data lidar-access`),
through the fare gates in 3s.
In, riders board wherever on the platform the stairs or escalator lands.
Out, the time is the average from riders' spots along the train, as for a transfer off the platform.
A platform's stops use that platform's own entrance times,
and only stops on platforms no model measures use their station's.

The streets are walked at 3 mph between stations within 15 minutes of each other,
to every stop of each station reached,
not just the closest on each pattern, as R5 keeps them.
This matters where a station is near two adjacent stops of one line,
like Broadway (G), which is between Hewes St and Lorimer St (J,M):
the transfer is walked to whichever stop a rider wants,
not all to whichever is a few seconds closer.
Stops already joined by a footpath keep it, like `transfers.txt`'s free ones or a passage.
These street walks are only for changing trains.
RAPTOR walks them only after a ride,
so a rider entering at one station doesn't walk out to another to board the first train,
and a journey ends by leaving a train at its destination, never by walking there.

The rest of this section is the plan for making transfer times accurate later.

GTFS `transfers.txt` is not good enough on its own.
The current feed (2026-08 version) has 613 rows.
504 of them are a flat 180s,
and 463 are same-parent-stop rows (`101,101,2,180`).
It has no `pathways.txt`.

The 59 rows with `min_transfer_time = 0`
are the express/local cross-platform stations
(`123` 72 St, `127` Times Sq, `132` 14 St, `227` Chambers, ...).
But they are keyed on the *parent* stop,
so taken literally they also make
a downtown 1 to uptown 2 at 72 St free.

Rules:

- **Same-direction at a `0` parent stop** (`123S` -> `123S`): 0s walk.
- **Opposite direction at the same parent**: a nonzero walk time
  (stairs/mezzanine), default from GTFS's 180s until curated.
- **Between parents in a complex**: GTFS value, else
  base + distance / walk speed (as Anita's model does),
  until curated.
- **Curated overrides**: `raptor/data/transfer_times.csv`,
  keyed on directional stop IDs,
  with a `source` column (GTFS, measured, OSM-derived, estimate)
  so we know which numbers are real.

We found no public dataset of platform-to-platform walk times.
Candidates to seed the curated table:
OSM platform/stair geometry,
Wikipedia station layout diagrams (for which platforms are shared),
and measured walks.

A zero walk time is not a zero-cost transfer:
the journey still uses another round,
and the cost model still charges a transfer penalty
(smaller for cross-platform, per the MTA's transfer classes).

#### Next steps for transfer times

In order:

1. Find where 96 St's underpass stairs land along the platforms.
   They're 21 steps, 11 ft, down. Candy Chan has no drawing of the station.
   The headhouse's stairs, 35 steps or 18 ft up, are roughly 1 and 3 cars from the north end.
   Also replace the drawings with 3D models, where Sabrina Mielke has them.
2. Find how near the stairs riders who plan their car stand (`plan_sigma_m`, now about a car),
   by counting riders by car.

The transfers timed so far can't show how many riders plan their car (`cars`).
One rider, who does plan, timed all of them, so only counts of riders by car could show it.
The timings also include waiting for the train and pacing the platform.

These questions are settled, so don't ask them again:

- 42 St-Port Authority's transfer goes up and over a mezzanine of normal height.
- Where two escalators are side by side and their directions are unknown,
  the one on the right runs up, as seen standing at the bottom facing up.
- An entrance's time includes its street stairs.
- Mielke's `.blend` model of 14 St-Union Sq stays local, not committed.

### rRAPTOR

Range RAPTOR per (origin complex, hour):
run RAPTOR for every departure in the hour, latest first,
reusing labels across departures (standard rRAPTOR),
from all directional stops of the origin complex.
Labels are per round `k` (at most `max_rides` rides, 5 by default and in `assign.json5`),
with a backpointer per (round, stop),
so every Pareto-optimal (arrival, rides) journey per departure
is extractable without ambiguity.

Of journeys arriving at the same time in the same round,
the one boarding its last train earliest wins.
This means changing from a local to an express at the first cross-platform chance,
not after riding past it.
For example, from Fulton St to Bleecker St on the 5,
a rider changes to the 6 at Brooklyn Bridge, not 14 St.
Riding further first is never better, and nothing else breaks the tie.

A journey is dominated, and dropped,
if another one departs no earlier and arrives no later, with no more rides.
The journeys that remain for each (OD, hour)
are the non-dominated journeys over the hour.

For now, departure times are uniform within the hour.
Anita's model skews them toward the busier neighboring hour,
which would be cheap to add later, as a weight per departure second.

### Splitting ridership across the trade-off set

The Pareto set alone doesn't say what share of riders takes each journey.
Each candidate journey `j` gets a generalized cost

    C_j = in_vehicle + w_wait * wait + w_walk * walk
          + sum over transfers of penalty(transfer class)
          + p_stop * stops_passed

and the OD row's ridership is split by multinomial logit,
`share_j ∝ exp(-theta * C_j)`,
over the candidates usable from each departure,
integrated uniformly across departures in the hour.
This is computed once per rider class (speed-first, comfort-first)
with that class's weights, then mixed by class fraction.

All weights live in one config file (`raptor/assign.json5`),
so tuning is a config change, not a code change.

They start **neutral**: wait and walk weigh the same as riding,
and there is no transfer penalty,
so riders split by travel time alone.
Any other starting value would be invented:
the MTA describes its multipliers but doesn't publish them,
and doesn't regularly publish per-line ridership to calibrate against
(producing those figures is a large part of why this project exists).
A flat transfer penalty also wouldn't fit:
a cross-platform transfer costs nothing,
and one to an express can even be preferred (a negative penalty),
so penalties need to be per transfer class,
which needs directional stops first.
The logit scale has no neutral value;
0.2/min is a placeholder without a source.

RAPTOR itself optimizes only arrival time and number of rides.
Transfer *quality* enters through walk time in the timetable
and the penalty in `C_j`,
so a journey with a bad transfer can be Pareto-optimal
yet get a small share.
If that turns out to drop good journeys
(e.g. one with an extra cross-platform transfer and the same arrival),
switch to McRAPTOR with generalized cost as a third criterion.

## Phases

Each phase is its own commit(s), verified before the next.
Complexity is added only once the simple version works end to end.

1. **GTFS fetch**: `mta-od-data fetch gtfs` downloads every
   Mobility Database version listed in
   `src/mta_od_data/gtfs_versions.json5` into `data/gtfs/`.
   The manifest is kept by hand for now; the Mobility Database API
   (free account, token) can replace it later.
2. **Timetable**: load one feed, resolve services for one date,
   build FIFO patterns. Stops are at the parent level,
   and transfers come straight from `transfers.txt`.
   `mta-od-data raptor timetable --date <date>` prints what it found.
3. **RAPTOR**: plain round-based earliest arrival, per-round labels,
   max 4 rides (3 at first, as in Anita's model, and now 5), unit-tested on tiny hand-built feeds.
   Round `k` keeps a label only if it beats every round before it,
   so the rounds reaching a target are its Pareto set over (arrival, rides).
   Each round has two labels per stop:
   arriving by train, and ready to board,
   which is arrival plus the stop's change time, or a footpath's walk time
   (not both: `transfers.txt` times between stops are the whole transfer).
   `mta-od-data raptor route --date <date> --origin <stop> --destination <stop> --depart <time>`
   prints a query's journeys.
4. **rRAPTOR**: all departures in an hour, Pareto (arrival, rides) set.
   Runs go from the latest departure to the earliest, lowering labels that are never reset.
   So a label lowered in the run at `d` is a journey leaving at `d`
   that beats every journey leaving later with no more rides.
   Unlike in phase 3, pruning is per round, not across all rounds:
   a label must beat those of its own round and of rounds with fewer rides.
   Otherwise a later departure's 3-ride arrival
   would prune an earlier departure's 1-ride journey arriving at the same time,
   although neither dominates the other.
   The departures run are every train departure at an origin,
   and those at a stop one footpath away, less the walk.
   `mta-od-data raptor profile --date <date> --origin <stop> --destination <stop> --after <time> --before <time>`
   prints a window's journeys.
   A journey is a chain of the rides that reached each stop, each the one its run found.
   So journeys that share rides share their records,
   and nothing is copied out until it's needed.
   Each stop's trains are kept in one list sorted by departure.
   A round remembers which trains it has already caught, along with every later one,
   so it only looks at the earlier trains that the current run newly reaches.
5. **OD slice**: `mta-od-data raptor od --date <date>`
   reads the OD Parquet's rows for the date's (year, month, day of week)
   with the `parquet` crate,
   and maps each complex to its stops via `data/stations.csv`'s
   `gtfs_stop_id`/`complex_id`, reporting stops the timetable lacks or doesn't serve.
   For 2025-09-10 (a Wednesday): 1,510,563 rows, 4,323,207.1421 riders,
   424 origins, matching DuckDB; every stop maps and is served; ~2.4s.
   No row has the same origin and destination.
6. **Assignment**: `mta-od-data raptor assign --date <date>`
   splits the date's OD rows across their journeys
   and writes path-level Parquet (`data/raptor/paths-<date>.parquet`):
   with one row per (hour, origin, destination, path)
   and hours 4 to 27 of the service day.
   Each row has the riders (`DECIMAL(9,4)`, as in the OD Parquet)
   and the mean wait, in-vehicle, and walk time, in whole seconds.
   The feed, date, and config text are in the file's metadata.
   Paths are identified by `path_id`, which refers to `path-texts-<date>.parquet` beside it
   (`path_id`, `path`).
   That file is written once for all dates routed alike,
   and named in each date's metadata and in the manifest.
   Rows are sorted by (origin, destination, path, hour),
   and the integer columns are delta-encoded where that's smaller.
   Everything is compressed with zstd at `--zstd-level`,
   which is 1, the fastest, by default (use e.g. 9 for outputs to keep).
   A path is its rides as `<route> <board>><each stop passed>><alight>`
   and walks as `walk <from>><to>`,
   by GTFS stop ID (names repeat: `127` and `R16` are both Times Sq-42 St).
   Because every passed stop is listed,
   riders on a stretch of track are found from consecutive stops on it,
   whatever their origin and destination.
   Nothing has to be inferred from where they board or alight.
   Every report but `free-transfers` sums riders over paths without regard to hour.
   So `path-riders-<date>.parquet` has each path's riders over the day,
   with those before and after midnight apart (fare evasion and OD factors go by date),
   and those reports read only that file.
   Dates that `free-transfers` doesn't route (`junctions`' 2026)
   are routed without the hourly paths,
   which are most of a date's size (`routed(hourly=False)`).
   Each date's `trips-<date>.parquet` has every train's riders at each of its stops:
   how many board, alight, and are on board as it leaves.
   These come from each ride's train, and the trip IDs are the date's own.
   Riders are added up as integer billionths, so the sum is the same in any order.
   Each train's load therefore ends at exactly 0, which writing the file checks.
   A train's riders at a stop match the paths' rides starting and ending there.
   - One profile per origin complex over the service day
     (through `DEPARTURES_UNTIL`, for riders entering late),
     to every destination complex at once.
   - Riders enter uniformly over their row's hour,
     with no time from fare gate to platform.
     A rider entering at `t` chooses among the Pareto set over (arrival, rides)
     of journeys departing at or after `t`.
     That set changes only at departures,
     and every journey's cost depends on `t` the same way,
     so shares are constant between consecutive departures.
   - A rider arrives on alighting at any stop of the destination complex.
   - A same-stop change counts its minimum change time as walk, not wait.
   - Only Pareto journeys get riders:
     a second route with the same rides arriving later gets none,
     until McRAPTOR.
   - Unassigned riders are reported by cause
     (no served stop, unreachable in `max_rides`, entering after the last departure),
     and assigned plus unassigned must equal the input,
     except for the rounding of each path's riders to a ten-thousandth:
     paths with a sliver of a row's riders round down, losing ~2 riders a date.
   For 2025-09-10 with neutral weights:
   4,323,207.1421 riders in, 34.0016 unassigned
   (1.9 unreachable in 3 rides, 32.1 after the last departure),
   conservation error 1e-6;
   51.8% 1 ride, 40.6% 2, 7.6% 3; mean journey 25.5 min;
   5.2M path rows; ~7s to assign on 12 cores, ~19s in all.
   That was with at most 3 rides.
   With at most 4, over August to December 2025's 25 dates,
   0.7% of riders take 4 rides (29.6k of 4.05M an average weekday),
   mostly riders who had taken 2- and 3-ride paths.
   The 1.3 riders a day who were unreachable in 3 rides all reach their destination,
   and the 5.7 a day who entered after the last departure now find a journey.
   Ridership by line changes by -0.1% to +1.9% (the G most),
   the Franklin Av shuttle's by +14%, and SAS Phase 1's by -0.02%.
   Routing takes ~1.7 times as long, and the run takes 55s, not 41s.
   `mta-od-data raptor assign-range --from <date> --to <date>` assigns
   each (month, day of week) in the range on one date,
   for Monday to Friday, or Monday to Sunday for `peak-loads` and `ridership --by trip`.
   It writes `data/raptor/paths-<date>.parquet`, their `path-texts-<date>.parquet`,
   and `data/raptor/manifest.csv`
   (date, feed, the paths and their texts' files,
   how many of the month's dates in the range share its weekday,
   and the run's rider totals),
   so an average over the range weights each date by its `days`.
   Routing depends only on the timetable, not the config,
   and only splitting weighs its journeys by the config.
   Still, an origin's rows are split as soon as it's routed, on the same thread (`assign_days`),
   and its journeys are then dropped.
   Most journeys are for hours or destinations nobody goes in or to,
   and keeping every origin's journeys took over 4 GB and most of the time.
   Riders are added up along the journeys' shared rides, from the last back to the first,
   rather than along each journey in turn,
   and a path only gets a text and a `path_id` if a rider takes it.
   For 2025-09-16, loading, assigning, and writing took 2.1s in all on 12 cores,
   and 4.2s with `--street-walks`.
   That is 17 s and 26 s of CPU time, down from 79 s and 135 s
   when all of each date's journeys were found first.
   Dates whose timetables route alike
   (the same stops, patterns, trip times, and transfers,
   whatever the trip IDs or feed version)
   are routed once, and each origin's journeys take all of those dates' OD rows.
   A feed version's Mondays to Thursdays mostly share one timetable,
   and Fridays, which run into Saturday, have another.
   August 2025 to December 2025 has 25 dates on 6 distinct timetables.
   The date chosen is the middle usable one.
   A date is usable if a feed version covers it and both its neighbors
   (the latest-fetched such version, from `data/gtfs/`);
   there is no `calendar_dates.txt` exception (holiday) on it or on the next date,
   whose early trips its service day runs;
   and there is no daylight-saving change in its service day.
   These conditions are the representative-date rule.
   The OD data averages each (month, day of week) over all its dates, holidays included,
   while the timetable is that of an ordinary date.
   `mta-od-data ridership --by complex|station|station-direction|platform|route|line`
   reads the manifest
   and averages each path's riders over its dates, weighted by `days`,
   then totals them by what `--by` names:
   for a place, its riders on and off
   (platforms are OSM's, from `mta-od-data build platforms`);
   for a route, its journeys;
   and for a named line (`src/mta_od_data/ridership/lines.json5`),
   the journeys with a ride between two consecutive stops that are both on it,
   such as Second Av Subway Phase 1's R14, B08, Q03, Q04, and Q05.
   `raptor` does the sums over paths (`sums.rs`), as it does for `analyze free-transfers`,
   with a path as its legs' numbers and riders as integers.
   SQL does only the rest, over a few hundred thousand rows by leg,
   because splitting, joining, and grouping millions of paths' texts in SQL
   took most of the reports' time.
   The reports for each `--by` are committed in `src/mta_od_data/ridership/`.
   `--by trip` reads the trips files instead.
   It reports each route's most crowded trains by their average load at their busiest.
   Trains on different dates are the same train
   if they have the same route, direction, first departure, and stops.
   Every report decides its busiest hour by when the riders' trains are there.
   It counts riders, in a column of their own,
   as if the OD data scaled by `mta-od-data scale-od`'s factors (to 2019's counted entries)
   had been routed, without routing it.
   This works because, with no crowding, riders' choices don't depend on how many ride.
   `scale-od` scales each OD row by its origin's and destination's factors
   in its (month, weekday) slice, so each path's riders scale by them too.
   The result matches a routed run on the scaled OD data to a rider,
   except for a Friday's hours 24 to 27.
   Saturday isn't scaled, so this column scales those hours as Friday does,
   while routing the scaled OD data drops them.
   Once crowding is modeled, scaled OD data will need its own routing.
   `ridership` likewise adds fare evaders, who are absent from the OD data,
   unless `--no-fare-evasion` is given.
   Each path's riders are divided by 1 minus the evasion rate in its date's quarter
   (data.ny.gov's `6kj3-ijvb`, fetched to `data/fare_evasion.csv`).
   In the scaled column, the rate is that quarter's in the year scaled to,
   which the factors record.
7. **Later, in any order**:
   directional stops and the transfer rules above;
   curated `transfer_times.csv`;
   per-class transfer penalties (0 cross-platform, possibly negative to an express)
   and the two rider classes;
   a basis for the cost weights and logit scale, which are now neutral or placeholders;
   passing-stop tie-breaker;
   supplemented-feed planned work;
   departure-time skew within the hour;
   McRAPTOR if needed; crowding.

## Implementation

The core is in Rust,
because Anita's pure Python model needs 8 worker processes
and we want full-year, all-hours runs.
Parallelize across origin complexes with `rayon`.
Read/write Parquet with `arrow`/`parquet` crates
(or `polars` if it saves enough code).

A Python extension module, `mta_od_data._raptor`, through PyO3,
built by `maturin` as the package's build backend
(in release mode, even for an editable install),
so `uv sync` rebuilds it whenever the crate changes.
Path rows stay in Rust, which writes their Parquet:
Python gets back only a date's summary,
so the boundary carries no per-row data.
The calls release the GIL, so `rayon` gets every core.
Python drives the crate: it has the `mta-od-data raptor` commands,
and `assign-range`'s picking of dates and its manifest.
`assign_dates` takes all of a range's dates at once, to group them by timetable.
It loads the next timetable's OD rows while this one's dates are assigned,
and writes several dates' paths while assigning the next's.
A path Parquet's row groups are encoded in parallel.

Layout: a Cargo crate at `raptor/`,
with GTFS loading, timetable building, transfers, rRAPTOR,
and assignment as separate modules,
each unit-tested on tiny hand-built feeds
(two lines, one cross-platform transfer, one opposite-direction transfer).

## GTFS archive

The OD data is for 2025.

- **Mobility Database** `mdb-516` (regular feed): **used for now.**
  The zips have public URLs that need no key:
  `https://files.mobilitydatabase.org/mdb-516/<dataset id>/<dataset id>.zip`.
  Listing versions needs the API (token),
  so the versions are listed by hand in `src/mta_od_data/gtfs_versions.json5`.
  History starts with the 2025-10-18 snapshot,
  whose service starts 2025-08-11,
  so the reports cover only August (partial) through December 2025.
  Older versions also lack `feed_info.txt`,
  so service ranges come from `calendar.txt`.
- **Transitland** `f-dr5r-nyctsubway` (regular feed):
  77 versions back to 2016, covering all of 2025,
  via the REST API (`/api/v2/rest/feed_versions/<sha1>/download`).
  Not used, as downloading them isn't free.
- **Internet Archive**, copies of the MTA's own downloads (regular feed):
  used for January 1 to August 10, 2025,
  only by `mta-od-data ntd --full-year` (`src/mta_od_data/gtfs_archived.json5`).
  We keep copies on the `mta-gtfs-archive` release, which it downloads from.
  It has no regular feed for January 18 to March 22,
  but a supplemented one saved on February 15 has the regular timetable too,
  outside the week or so of planned work it adds.
  That timetable still has the usual A and Rockaway Park shuttle,
  though the Rockaways were cut off from January 17 to May 19,
  so `gtfs_replaced.py` replaces them with the March 29 feed's.
- **Mobility Database** `mdb-511` (supplemented):
  daily snapshots, but only the most recent ones are visible.

**Regular vs supplemented.**
The supplemented feed is not a delta to combine with the regular one:
it *is* the regular feed with planned work for roughly the next week
merged in, superseding the affected trips.
So for a given date, the right feed is
the supplemented snapshot fetched shortly before that date,
which needs daily snapshots we mostly don't have for 2025.

The choice of feed also matters less than it seems:
the OD data averages over every (say) Wednesday in a month,
so per-date planned work would have to be averaged too,
meaning RAPTOR per actual date, weighted together.
Doing that is a reasonable later phase.
Phase 1 uses the regular feed and one representative date per
(month, day of week).

## Open questions

- **Representative date** rule per (month, day of week).
- **Initial cost weights** and the logit `theta`.
- **Crowding**: out of scope initially; revisit if assignments
  load trains far past capacity.
