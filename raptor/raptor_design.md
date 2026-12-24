# Design: RAPTOR Journey Assignment for the OD Data

Assign every OD trip in the MTA origin-destination dataset
to the concrete journeys (trains, transfers, walks) a rider could have taken,
using static GTFS timetables and RAPTOR.

This is deliberately separate from `analyze/` and deinterlining.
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
No license on the repo, so reference only, no code reuse.
Same overall shape as this design
(GTFS weekday schedule + OD, RAPTOR per OD-hour, assign riders to trips).
Worth keeping:

- patterns keyed on (route, direction, exact stop sequence);
- midnight-wrapped copies of trips with times >= 24:00;
- a cap on rounds (theirs is 3, i.e. 2 transfers),
  though not their value: 4-ride trips are real, so ours is 4;
- the author ships a patched `stop_times_fixed.txt`,
  so expect the raw feed to need cleaning
  (their README: "timetables are a bit wonky").

Problems to avoid:

- **Single backpointer map across rounds.**
  `journey[stop]` is overwritten by later rounds,
  so the extracted path can disagree with the computed arrival.
  We keep per-round labels.
- **Earliest-arrival only**, no Pareto set over transfers.
- **Same-stop transfers are free** in every direction
  (`tau_prev` boards directly at the alighting stop).
- **One sampled departure per OD row**:
  every rider in a (origin, destination, hour) row takes the same path,
  from a random departure second.
  We use rRAPTOR over the whole hour instead (see below).
- `service_id == "Weekday"` hard-coded.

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
   This is exact for `exact_times=1`;
   for `exact_times=0`, which promises only headways,
   starting at `start_time` is an approximation.
3. Build patterns: trips grouped by (route, direction, stop sequence),
   sorted by departure; verify FIFO (no overtaking within a pattern)
   and split a pattern if it isn't.
4. A date's service day runs from 04:00 to 04:00 the next morning
   (`SERVICE_DAY_START`), around when the subway is quietest,
   so a night counts with the evening before it, as the MTA plans service.
   Its timetable has every trip running in it, shifted onto the date's clock,
   so times are signed seconds:
   the date's own, including those past midnight (`24:xx` to `27:xx`);
   the previous date's still running at 04:00, shifted by -24h;
   and the next date's starting before 07:00 (`DEPARTURES_UNTIL`), shifted by +24h,
   for riders entering just before 04:00.
   The date's own trips ending before 04:00 are the previous service day's.
   The MTA files trips starting after midnight under the new date's service
   (`...-Sunday-00_000600_...`), so these don't double up;
   the timetable reports any trip with exactly another's times.
   On a feed version's first or last date the previous or next date is outside it,
   and its trips are missing (reported, not an error).
   Consecutive versions abut (one ends 2025-11-01, the next starts 2025-11-02),
   so taking those trips from the neighboring version is a later fix.
   On the 2025-10-18 version, 2025-09-10 (a Wednesday) is 8137 of its trips,
   none from Tuesday, and 1213 from Thursday, with no duplicates.
   The service day's OD rows are the date's hours 4 to 23
   and the next date's hours 0 to 3, as hours 24 to 27:
   the OD data's hours are of calendar dates.
   So a Friday's rows end with the average Saturday's small hours,
   and a Monday's lose the average Monday's to the Sunday before.

GTFS times count from "noon minus 12h", not wall-clock midnight,
so on service days with a daylight-saving change
(Saturdays 2025-11-01 and 2026-03-07, as the change is at 02:00 Sunday)
they're an hour off the OD data's wall-clock hours.
The representative-date rule must skip those.

Some versions cover the same dates,
so the commands pick
the latest-fetched version whose calendar covers the date,
and `raptor feed` the latest one listed.

On the 2025-10-18 version, a Wednesday is 9350 trips
in 211 patterns, none needing a FIFO split.

Stops are the directional platform stops (`101N`, `101S`),
not parent stations:
transfer cost depends on direction (see below),
and parents would hide that.
OD complexes map to their set of directional stops
via the station reference CSV's `gtfs_stop_id`.

### Transfers

**Phase 2 takes `transfers.txt` at its word**,
keyed on parent stops as the feed does:

- a same-stop row (`127,127,2,0`) is the minimum time
  between alighting and boarding at that stop,
  kept separate from footpaths so RAPTOR charges it
  (Anita's model makes every same-stop change free);
- a stop with no same-stop row gets the feed's most common same-stop time,
  180s on the 2026-08 version
  (33 served stops on the 2025-10-18 version, single-line stops);
- a row with no `min_transfer_time` gets the most common time
  of its kind, same-stop or between stops;
- other rows are footpaths;
- `transfer_type` 3 (not possible) rows are dropped.

A row on a station applies to each of its directional stops:
a same-stop row is each one's minimum change time,
and a row between stations is a footpath between each pair of their stops.
Changing to another of a station's stops, as uptown to downtown,
takes its same-stop time, as when the station was one stop.

The timetable reports asymmetric footpaths
and footpaths not transitively closed,
since RAPTOR relaxes footpaths once a round and assumes closure.
Every version so far has none of either.

`transfers: "osm"`, the default in `raptor/assign.json5`,
times transfers by OSM's platforms instead, begun as Anita's rules:
changing trains on one platform is free,
at one stop or across an island to the other direction's;
changing to another of the station's platforms, up and over,
takes a flight of stairs up, the walk across between the two stops, and a flight down,
which Anita's model doesn't have (it makes every change within a station free).
A flight is a level, 3.3 m, at 30 degrees: 6.6 m along its slope,
at `speeds`' 1.1 mph up and 1.6 mph down (`raptor/assign.json5`), 23s up and down.
3.3 m is the median of the flights LiDAR maps measure, 3.1 to 3.4 m platform to mezzanine.
Platforms are OSM's, from `platforms.csv` by each train's stops before and after,
and a stop whose trains use several is split into one for each,
as Penn's uptown 2, on the 3's express island by day and the 1's local platform late at night.
Two stops whose platforms aren't both known are up and over.
Two platforms on different levels by OSM's `level`s (`platform_levels.csv`)
instead climb the flights between them, up or down, across the walk between their stops.
Platforms stacked one right over another take a flight of stairs a level instead,
up or down by OSM's levels, about 13s a level up and 9s down,
whether in one station or a complex:
OSM's on different levels and overlapping by at least half the smaller one,
as 7 Av's on 53 St, 81 St's, or Jamaica Center's E over its J/Z, a level apart,
W 4 St's, two, or the 6 over the 4/5 at 59 St on Lexington, three,
but not 59 St-Columbus Circle's 1 and A/B/C/D, crossing at an angle,
nor 74 St-Broadway's 7, on the el over Jackson Hts-Roosevelt Av.
`transfers.txt`'s footpaths between different stations are kept,
and every other pair of a complex's stops gets a footpath
as between a station's platforms:
their straight-line distance at `speeds`' 3 mph walk,
up or down the flights between their platforms' OSM `level`s,
or up a flight and down where those are on one level or unknown,
not Anita's flat 60s on top of the walk.
Only South Ferry's 1 and Whitehall St's R and W have no `transfers.txt` row on any version so far,
both on OSM's level -3, 127 m apart: 117s, not 154s.
As these guesses don't know where the stairs meet the platform,
each starts with an average walk along the platform riders leave (`platform_walks.rs`),
by the length of the edge its trains stop at (`data/platform_edges.csv`):
riders anywhere along the train walk 0.3 of it,
as they do on average at the platforms measured off LiDAR maps and 3D models,
0.31 by pair of platforms and 0.32 by station, or 0.29 and 0.28 by OSM's indoor ways;
and those who plan their car walk their bell curve's average, about 14 m (`cars`).
So a 600 ft platform's walk is 26s, 0.19 of it, as it is on average where the stairs are known.
The Staten Island Railway's platforms, with no measured edges, get none.
Cross-platform changes are free under both.

Over these guesses, where OSM maps a station's insides well enough to join two platforms,
the walk along OSM's indoor ways between them (`raptor/osm_walks.csv`, `mta-od-data osm-walks`)
is taken as right; pairs OSM doesn't join keep the guesses.
It only replaces a walk there already is, never adds one,
as OSM doesn't map fare gates, so a walk it finds between complexes
may cross an unpaid mezzanine; free transfers are the MTA's complexes, and the passages.
Two indoor floors a level apart sharing a side
are a passage sloping from one level to the next, as 42 St-Port Authority's to Times Sq.
That one's walk from the downtown A, C, and E to the uptown 1, 2, and 3 is 285 m on the level,
13.2 m of stairs up, and 6.6 m down, near the 293 m between the two stations' GTFS coordinates.
At `speeds` it's 4:08, and to the uptown N, Q, R, and W 5:36, over 350 m with an escalator up.
A fast walker timed them once each, from getting off to getting on, waits for the train included,
at 2:44 and 4:17, 66% and 76% of those,
as at 4 to 4.5 mph, not 3, so they bear out its length, not `speeds`.
OSM draws many flights with their landings and the floor up to them as one,
up to 23 m at 14 St-Union Sq where the 3D model has 11 m of stairs and 11 m on the level,
so a flight is as long as its levels climb at 30 degrees, 6.6 m each, whatever OSM draws,
and what it's drawn longer than that is walked on the level.
A flight with no `incline` and no tagged footway at either end
climbs toward the end that's only in an area on its upper level,
as Atlantic Av-Barclays Ctr's from the mezzanine down to the 2/3.
Only 66 of 720 pairs of platforms whose outlines are within 150 m are joined so far:
most stations' insides aren't in OSM, as Jay St-MetroTech's or Court Sq's,
and ways with only a `layer`, no `level`, are left out, as they're often the street's.
Over OSM's come walks read by hand off Candy Chan's station drawings
(`raptor/drawn_walks.csv`, `mta-od-data drawn-walks`),
from a table a station of where along each platform its stairs land,
what they join, and how high each level is (`src/mta_od_data/station_drawings/`):
Grand Central-42 St, whose view from above fits OSM's 4/5/6 platforms within 1 m,
with the MTA's heights for its elevators and escalators, not the drawing's, a sixth deeper,
and 4 Av-9 St, whose halls at street level are the way between its F/G and R.
From the 4/5/6 to the 7 is 48 to 60s from the nearest stairs,
and from the shuttle to the 4/5/6 about 2 minutes, mostly its passage.
Pathways come over those, and walks measured off LiDAR maps and 3D models (`raptor/lidar_walks.csv`) over all.

OSM's and LiDAR's walks may have several paths between two platforms,
one for each way off the first, each with where along the platform it leaves (`along_m`, of `platform_m`).
Riders changing trains are a mix (`cars` in `raptor/assign.json5`, `raptor/src/cars.rs`):
a share plan their car, in a bell curve around where the quickest path leaves,
half of them, as 53.4% did for the walk where they get off by a survey of Seoul's morning peak,
and the rest are anywhere along the train, taken to fill the platform.
From each spot a rider walks along the platform to whichever path is quickest from there,
and the transfer takes the average, with no need to track which car each rider is in.
A walk without those spots is the quickest path from where it leaves, as if riders were right there.

`pathways.txt`, where a feed has it, comes first under either,
which the MTA's doesn't yet, so it's tested on the MBTA's.
From each served stop, Dijkstra over every station's pathways at once
finds the quickest walk to every other it reaches within 20 minutes on foot,
so a walk can run from one station to another,
as Park St to Downtown Crossing through the Winter St concourse.
Each replaces `transfers.txt`'s time between those stops,
and changing at a stop pathways reach is free;
two of a station's stops pathways reach with no walk between them have no footpath
(26 pairs on the MBTA's), not the station's same-stop time, 0s on the MBTA's;
stops they don't reach keep `transfers.txt`'s, or OSM's.
One GTFS stop's copies split by platform keep OSM's between them,
as pathways can't tell them apart.

- Pathways are one-way unless `is_bidirectional`:
  the MBTA's are all one-way, and not always alike each way.
- Without a `traversal_time`, as 93% of the MBTA's,
  a walkway takes its length at 3 mph (1.34 m/s), on the level,
  stairs 0.6s a step (a guess), or their length at 1.2 m/s with no count,
  an elevator 60s, and a gate 3s.
- A walk over walkways alone between two of a station's platforms is free:
  they're one platform, as an island's two sides or a row of Green Line berths,
  since anything else means crossing tracks.
- Going out through an exit gate and back in through a fare gate is allowed,
  chosen by its time plus `fare_gate_penalty_min`, 10 minutes (a placeholder),
  and the cost model charges the penalty on top of the walk, once each time.
  Walking in from a bus stop outside the paid area, or out to one, is no going out and back in.
- Boarding areas (`location_type` 4) are taken as their platforms,
  and counted in `mta-od-data raptor timetable`'s report.

On the MBTA's 2026-10-27 version, 321 served stops have pathways,
with 1,344 walks between them,
518 across one platform and 18 out and back in:
between the Orange or Green Line and the commuter rail at North Station and Ruggles,
behind gates of their own, and between Courthouse's two platforms.

Passages inside the fare gates between complexes the MTA lists apart,
which neither the station data nor `transfers.txt` joins,
are in `raptor/passages.json5`, after the above under any transfers (`passages.rs`):
so far the 42 St Connection,
from 42 St-Bryant Pk's B, D, F, and M platform up a level to Times Sq's shuttle platform.
A passage is timed as a complex's other walks between platforms are under OSM's:
its ends' straight-line distance at `speeds`' 3 mph walk, platform middle to platform middle,
plus a flight of stairs a level, about 190s for the 42 St Connection,
after the average walk along the platform to it from a train at its end.
Every stop of either complex gets a footpath to every stop of the other through it,
by its complex's own walks to and from the passage's ends,
as RAPTOR takes one footpath a change.
A passage is open while its route runs at its far end on the date,
from its first departure to its last arrival there, not the previous or next date's,
as the 42 St Connection is reached through the shuttle's platforms, closed overnight with it:
05:51 to 23:58 on 2026-09-16, a Wednesday.
RAPTOR walks such a footpath only when it starts while open,
looked up only from stops that have one.
`ridership` takes the same passages' complexes as one virtual complex.

With `--street-walks`, trains change between complexes on the streets too,
out through one entrance and in through another, with no fare (`walks.rs`, from `subway-sheds`),
walked each run, so always at its config's speeds and spread of riders along the train:
each entrance takes its time to the platforms (`data/station_access.csv`):
its climb by the station's depth and the fare gates,
in, boarding right where the stairs reach the platform,
out, on average from riders' spots along the train to there (`cars`),
the stairs reaching the platform as far from its middle as the entrance is,
or at its end, with a corridor beyond walked both ways,
on the edge of the platform OSM outlines where the stop's trains stop,
each direction's its own, as an island's two edges differ where it curves
(`data/platform_edges.csv`, by GTFS stop and platform),
whole where OSM maps one in pieces,
measured along the edge, so a curved one along the curve,
the station's longest for a stop whose platform isn't known,
or else a full-length train's, 600 ft in the B Division and 510 ft in the A;
or, where a 3D model measures them, as 14 St-Union Sq's,
each platform its own from each entrance, in and out
(`raptor/lidar_access.csv`, from `mta-od-data lidar-access`),
through the fare gates in 3s:
in, to wherever on the platform the stairs or escalator lands, where riders board;
out, on average from riders' spots along the train, as a transfer off the platform.
A platform's stops walk from its own entrance times,
and only stops on platforms no model measures from their station's,
and the streets are walked at 3 mph between stations within 15 minutes of each other,
to every stop of each station reached,
not just the closest on each pattern as R5 keeps them,
so a transfer between stations near two adjacent stops of one line, like Broadway (G)'s
between Hewes St and Lorimer St (J,M), is walked to whichever a rider wants,
not all to whichever is a few seconds closer.
Stops a footpath joins already keep it, like `transfers.txt`'s free ones or a passage.
They're only for changing trains:
a rider entering at one station doesn't walk out to another to board the first train,
as RAPTOR walks them only after a ride,
and a journey ends leaving a train at its destination, never walking there.

Everything below is the plan for making it accurate later.

GTFS `transfers.txt` is not good enough on its own.
Current feed (2026-08 version):
613 rows, 504 of them a flat 180s,
463 are same-parent-stop rows (`101,101,2,180`),
no `pathways.txt`.

The 59 rows with `min_transfer_time = 0`
are exactly the express/local cross-platform stations
(`123` 72 St, `127` Times Sq, `132` 14 St, `227` Chambers, ...).
But they are keyed on the *parent* stop,
so taken literally they also make
a downtown 1 to uptown 2 at 72 St free.

Rules:

- **Same-direction at a `0` parent stop** (`123S` -> `123S`): 0s walk.
- **Opposite direction at the same parent**: real walk time
  (stairs/mezzanine), default from GTFS's 180s until curated.
- **Between parents in a complex**: GTFS value, else
  base + distance / walk speed (as Anita's model does),
  until curated.
- **Curated overrides**: `raptor/data/transfer_times.csv`,
  keyed on directional stop IDs,
  with a `source` column (GTFS, measured, OSM-derived, estimate)
  so we know which numbers are real.

No public dataset of platform-to-platform walk times turned up.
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

1. Measure 96 St's underpass and overpass, which Candy Chan has no drawing of,
   but whose stairs are counted: 35 steps, 18 ft, from the platforms up to the headhouse,
   and 21, 11 ft, down to the underpass; what's left is where along the platforms they land,
   and more of the complexes she does, where OSM joins no platforms.
2. Find how near the stairs riders who plan their car stand (`plan_sigma_m`, now about a car),
   by counting riders by car.

The transfers timed so far can't tell how many riders plan their car (`cars`):
they're all of one rider, who does, so only counts of riders by car could,
and they include waiting for the train and pacing the platform.

Settled, so not to be asked again:

- 42 St-Port Authority's transfer goes up and over a mezzanine of normal height.
- Of escalators side by side whose directions are unknown,
  the right one, standing at the bottom facing up, runs up.
- An entrance's time takes in its street stairs.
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
the one boarding its last train earliest wins:
changing from a local to an express at the first cross-platform chance,
not after riding past it,
as Fulton St to Bleecker St on the 5 and changing to the 6 at Brooklyn Bridge, not 14 St.
Riding further first is never better, and nothing else breaks the tie.

Each journey is dominated by another departing no earlier
and arriving no later, with no more rides, and dropped.
What's left per (OD, hour) is the set of
non-dominated journeys over the hour.

Departure times within the hour are uniform for now
(Anita's model skews toward the busier neighboring hour;
cheap to add later, as a weight per departure second).

### Splitting ridership across the trade-off set

The Pareto set alone gives no shares.
Each candidate journey `j` gets a generalized cost

    C_j = in_vehicle + w_wait * wait + w_walk * walk
          + sum over transfers of penalty(transfer class)
          + p_stop * stops_passed

and the OD row's ridership is split by multinomial logit,
`share_j ∝ exp(-theta * C_j)`,
over the candidates usable from each departure,
integrated uniformly across departures in the hour.
Run once per rider class (speed-first, comfort-first)
with that class's weights, then mixed by class fraction.

All weights live in one config file (`raptor/assign.json5`),
so tuning is a config change, not a code change.

They start **neutral**: wait and walk weigh the same as riding,
and there is no transfer penalty,
so riders split by travel time alone.
Any other starting value would be invented:
the MTA describes its multipliers but doesn't publish them,
and doesn't regularly publish per-line ridership to calibrate against
(producing that is much of this project's point).
A flat transfer penalty is also the wrong shape:
a cross-platform transfer costs nothing,
and one to an express can even be preferred (a negative penalty),
so penalties need to be per transfer class,
which needs directional stops first.
The logit scale has no neutral value;
0.2/min is a placeholder without a source.

Note the criteria RAPTOR itself optimizes are only (arrival, rides).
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
   A hand-kept manifest for now; the Mobility Database API
   (free account, token) can replace it later.
2. **Timetable**: load one feed, resolve services for one date,
   build FIFO patterns. Stops at the parent level;
   transfers straight from `transfers.txt`.
   `mta-od-data raptor timetable --date <date>` prints what it found.
3. **RAPTOR**: plain round-based earliest arrival, per-round labels,
   max 4 rides (3 at first, as Anita's model), unit-tested on tiny hand-built feeds.
   Round `k` keeps a label only if it beats every round before it,
   so the rounds reaching a target are its Pareto set over (arrival, rides).
   Each round has two labels per stop:
   arriving by train, and ready to board,
   which is arrival plus the stop's change time, or a footpath's walk time
   (not both: `transfers.txt` times between stops are the whole transfer).
   `mta-od-data raptor route --date <date> --origin <stop> --destination <stop> --depart <time>`
   prints a query's journeys.
4. **rRAPTOR**: all departures in an hour, Pareto (arrival, rides) set.
   Runs go latest departure first, lowering labels never reset,
   so a label lowered in the run at `d` is a journey leaving at `d`
   that beats every journey leaving later with no more rides.
   Pruning is per round (a label must beat its own round and fewer rides),
   not across all rounds as in phase 3:
   otherwise a later departure's 3-ride arrival
   would prune an earlier departure's 1-ride journey arriving at the same time,
   which neither dominates.
   Departures run are every train departure at an origin,
   or at a stop one footpath away less the walk.
   `mta-od-data raptor profile --date <date> --origin <stop> --destination <stop> --after <time> --before <time>`
   prints a window's journeys.
   A journey is a chain of the rides that reached each stop, each the one its run found,
   so journeys sharing rides share their records, and none is copied out until it's needed.
   Each stop's trains are one sorted list,
   and a round only looks at those caught since the last run, later by departure.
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
   per (hour, origin, destination, path),
   with hours 4 to 27 of the service day,
   the riders (`DECIMAL(9,4)`, as the OD Parquet's),
   and mean wait, in-vehicle, and walk seconds (whole),
   with the feed, date, and config text in the file's metadata.
   Paths are by `path_id`, into `path-texts-<date>.parquet` beside it
   (`path_id`, `path`), written once for every date routed alike
   and named in the date's metadata and the manifest.
   Rows are sorted by (origin, destination, path, hour),
   and the integer columns delta-encoded where that's smaller,
   all zstd at `--zstd-level` (1, fastest, by default; e.g. 9 for outputs to keep).
   A path is its rides as `<route> <board>><each stop passed>><alight>`
   and walks as `walk <from>><to>`,
   by GTFS stop ID (names repeat: `127` and `R16` are both Times Sq-42 St).
   Listing every stop passed means riders on a stretch of track
   are found from consecutive stops on it,
   whatever their origin and destination,
   not inferred from where they board or alight.
   Every report but `free-transfers` only sums riders over paths, not by hour,
   so `path-riders-<date>.parquet` has each path's over the day,
   before and after midnight apart (fare evasion and OD factors go by date),
   and they read that alone.
   Dates `free-transfers` doesn't route (`junctions`' 2026) are routed without the hourly paths,
   most of a date's size (`routed(hourly=False)`).
   Each date's `trips-<date>.parquet` has every train's riders at each of its stops:
   boarding, alighting, and on board as it leaves (its trip ID the date's own),
   from each ride's train.
   Riders add up as integer billionths, the same in any order,
   so each train's load ends at exactly 0, as writing it checks.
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
     but for rounding each path's riders to a ten-thousandth:
     paths with a sliver of a row's riders round down, ~2 riders a date.
   For 2025-09-10 with neutral weights:
   4,323,207.1421 riders in, 34.0016 unassigned
   (1.9 unreachable in 3 rides, 32.1 after the last departure),
   conservation error 1e-6;
   51.8% 1 ride, 40.6% 2, 7.6% 3; mean journey 25.5 min;
   5.2M path rows; ~7s to assign on 12 cores, ~19s in all.
   That was with at most 3 rides.
   At 4, over August to December 2025's 25 dates,
   0.7% of riders take 4 rides (29.6k of 4.05M an average weekday),
   mostly from 2- and 3-ride paths;
   the 1.3 a day unreachable in 3 rides all reach,
   and the 5.7 a day entering after the last departure find one.
   Lines change by -0.1% to +1.9% (the G most), the Franklin Av shuttle by +14%,
   and SAS Phase 1 by -0.02%;
   routing takes ~1.7 times as long, and the run 55s, not 41s.
   `mta-od-data raptor assign-range --from <date> --to <date>` assigns
   every (month, weekday Monday to Friday, or to Sunday for `peak-loads` and `ridership --by trip`) in the range on one date each,
   writing `data/raptor/paths-<date>.parquet`, their `path-texts-<date>.parquet`,
   and `data/raptor/manifest.csv`
   (date, feed, the paths and their texts' files, how many of the month's dates in the range share its weekday,
   and the run's rider totals),
   so an average over the range weights each date by its `days`.
   Routing depends only on the timetable, not the config,
   and only splitting weighs its journeys by the config.
   But an origin's rows are split as soon as it's routed, on the same thread (`assign_days`),
   and its journeys are then dropped:
   most are for hours or destinations nobody goes in or to,
   and keeping every origin's took over 4 GB, and most of the time.
   Riders are added up along the journeys' shared rides, from the last back to the first,
   rather than along each journey in turn,
   and a path only gets a text and a `path_id` if a rider takes it.
   For 2025-09-16, loading, assigning, and writing took 2.1s in all on 12 cores,
   and 4.2s with `--street-walks`, 17 s and 26 s of CPU,
   from 79 s and 135 s when each date's journeys were all found first.
   Dates whose timetables route alike
   (the same stops, patterns, trip times, and transfers,
   whatever the trip IDs or feed version)
   are routed once, each origin's journeys taking all of their OD rows from it:
   a feed version's Mondays to Thursdays mostly share one,
   and Fridays, running into Saturday, another.
   August 2025 to December 2025 is 25 dates on 6 distinct timetables.
   The date is the middle usable one:
   covered with both neighbors by a feed version
   (the latest-fetched such, from `data/gtfs/`),
   with no `calendar_dates.txt` exception (holidays) on it or the next date,
   whose early trips its service day runs on,
   and no daylight-saving change in its service day.
   This is the representative-date rule.
   The OD data averages each (month, day of week) over all its dates, holidays included,
   while the timetable is that of an ordinary one.
   `mta-od-data ridership --by complex|station|station-direction|platform|route|line`
   reads the manifest
   and averages each path's riders over its dates, weighted by `days`,
   then totals them by what `--by` names:
   a place's riders on and off (a platform's from OSM, `mta-od-data build platforms`),
   a route's journeys,
   or a named line's (`src/mta_od_data/ridership/lines.json5`) journeys
   with a ride between two consecutive stops both on it,
   e.g. Second Av Subway Phase 1's R14, B08, Q03, Q04, and Q05.
   `raptor` does the sums over paths (`sums.rs`), as it does `analyze free-transfers`',
   with a path as its legs' numbers and riders as integers,
   and SQL only the rest, over a few hundred thousand rows by leg:
   splitting, joining, and grouping millions of paths' texts in SQL
   took most of the reports' time.
   Its reports for each `--by` are committed beside it.
   `--by trip` reads the trips files instead:
   each route's most crowded trains by their average load at their busiest,
   a train the same across dates with the same route, direction,
   first departure, and stops.
   Every report's busiest hour is by when its riders' trains are there.
   It counts riders, in a column of their own,
   as if routed with the OD data scaled by `mta-od-data scale-od`'s factors
   (to 2019's counted entries), without routing:
   with no crowding, riders' choices don't depend on how many ride,
   and `scale-od` scales each OD row by its origin's and destination's factors
   in its (month, weekday) slice, so each path's riders scale by them too.
   That matches a routed run on the scaled OD data to a rider,
   but for a Friday's hours 24 to 27:
   Saturday isn't scaled, so they scale as Friday does
   rather than dropping, as routing the scaled OD data drops them.
   Once crowding is modeled, scaled OD data will need its own routing.
   It likewise counts fare evaders, absent from the OD data, unless `--no-fare-evasion`:
   each path's riders over 1 less the evasion rate in its date's quarter
   (data.ny.gov's `6kj3-ijvb`, fetched to `data/fare_evasion.csv`),
   or in the scaled column, that quarter's in the year scaled to,
   which the factors record.
7. **Later, in any order**:
   directional stops and the transfer rules above;
   curated `transfer_times.csv`;
   per-class transfer penalties (0 cross-platform, possibly negative to an express)
   and the two rider classes;
   a basis for the cost weights and logit scale, now neutral or placeholder;
   passing-stop tie-breaker;
   supplemented-feed planned work;
   departure-time skew within the hour;
   McRAPTOR if needed; crowding.

## Implementation

Rust, for the core:
Anita's model needs 8 worker processes for pure Python,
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
Python drives it: the `mta-od-data raptor` commands,
and `assign-range`'s picking of dates and its manifest.
`assign_dates` takes all of a range's dates at once, to group them by timetable;
the next timetable's OD rows load while this one's dates are assigned,
and it writes several dates' paths while assigning the next's.
A path Parquet's row groups are encoded in parallel.

Layout: a Cargo crate at `raptor/`,
with GTFS loading, timetable building, transfers, rRAPTOR,
and assignment as separate modules,
each unit-tested on tiny hand-built feeds
(two lines, one cross-platform transfer, one opposite-direction transfer).

## GTFS archive

The OD data is 2025.

- **Mobility Database** `mdb-516` (regular feed): **used for now.**
  Public zip URLs, no key:
  `https://files.mobilitydatabase.org/mdb-516/<dataset id>/<dataset id>.zip`.
  Listing versions needs the API (token),
  so they're kept by hand in `src/mta_od_data/gtfs_versions.json5`.
  History starts with the 2025-10-18 snapshot,
  whose service starts 2025-08-11,
  so only the August (partial) through December 2025 OD months
  are routable until older feeds are found.
  Older versions also lack `feed_info.txt`,
  so service ranges come from `calendar.txt`.
- **Transitland** `f-dr5r-nyctsubway` (regular feed):
  77 versions back to 2016, covering all of 2025,
  via the REST API (`/api/v2/rest/feed_versions/<sha1>/download`)
  with a free API key. Next to try, for January through early August 2025.
- **Mobility Database** `mdb-511` (supplemented):
  daily snapshots, but only the most recent ones are visible.

**Regular vs supplemented.**
The supplemented feed is not a delta to combine with the regular one:
it *is* the regular feed with planned work for roughly the next week
merged in, superseding the affected trips.
So for a given date, the right feed is
the supplemented snapshot fetched shortly before that date,
which needs daily snapshots we mostly don't have for 2025.

It also matters less than it seems:
the OD data averages over every (say) Wednesday in a month,
so per-date planned work would have to be averaged too,
meaning RAPTOR per actual date, weighted together.
That's a reasonable later phase.
Phase 1 uses the regular feed and one representative date per
(month, day of week).

## Open questions

- **Transitland API key**: needed for January through early August 2025.
- **Representative date** rule per (month, day of week).
- **Initial cost weights** and the logit `theta`.
- **Crowding**: out of scope initially; revisit if assignments
  load trains far past capacity.
