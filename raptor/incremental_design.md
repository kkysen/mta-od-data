# Incremental Routing and Reports

How a commit could reroute and recount only what its change can reach,
instead of every origin on every date,
with results proven equal to a full run.

## Where the time goes now

Measured on 2026-11-18.
Since then, routing has dropped to a fifth of the CPU it took
(see `assign_days` in [`raptor_design.md`](raptor_design.md)),
so Stage 1 below, already dropped, is worth even less:

- Full routing, 25 dates, two runs (as today and with `--street-walks`): about 8:30,
  roughly 10 s a date, most of it `assign::route` over every origin.
- September alone, 5 dates, two runs: 1:17.
- A September regeneration of every report: 3:14 to 4:37.
  An earlier reading, that most of it was `ridership`'s `compute`, is wrong (see below).
- A commit changing nothing the reports read: about 5 s (all cached).

Measured later (2026-12-05, `main` at `d40914f`, September 2025),
all eight September `ridership` reports' `compute` in one process,
as the commit's snapshot tests run them:

- Uncached: 536 G instructions (`instructions:u`), 22.6 s wall, 72 s CPU, on 4 DuckDB threads.
  Instruction counts repeat within 0.5% from run to run.
- With path riders cached, as on a commit that doesn't change routing: 362 G, 16.2 s.
- By step, uncached:
  averaging path riders 32% (8.1 s),
  building ride and change events 26% (3.3 s),
  loading legs 8% (2.3 s),
  platform directions from the GTFS feeds 7% (2.6 s, independent of routing),
  route and line rows 11% (3.8 s),
  and train-based sums, platform loads, and crowded trains about 14% (about 2 s).
- Since `raptor` does the sums over paths (`sums.rs`, 2026-12-22):
  167 G instructions uncached, from 471 G just before, and 5.5 s wall, from 29.
- With everything cached, the commit hook's September snapshot tests
  (`pytest -m "e2e and not full"`) take 5.6 s in all.

So `compute` is about 22 s of a September regeneration that takes minutes,
which is not most of that time.
What dominates an uncached regeneration is most likely routing itself,
but that hasn't been measured (it needs a September reroute).
Stage 1 below was measured on two real changes and dropped:
it would save at most about a fifth of the routing.
Stage 2 is held, for the reasons in its Measured section.

## How routing is split today

`assign_dates` (`raptor/src/lib.rs`) groups the dates whose timetables route alike
(`Timetable::routes_like`), and assigns each group's OD rows at once with `assign_days`.

`assign_days` (`raptor/src/assign.rs`) takes each origin complex
independently and in parallel.
It runs a range query (`Labels::range`) over the whole service day
from that origin's stops to every destination's.
Then, for each destination with riders, it turns the journeys into departure intervals,
shares each date's OD rows' riders over them,
and adds each ride's riders to its train's loads (`TripLoads`).
The loads only accumulate: no origin reads another's loads.

So the natural unit of incremental work is an (origin complex, timetable group).
There are about 430 origins in a group,
and an origin's routes and split rows depend only on the timetable, the config,
and that origin's own OD rows.
One range query already covers all of the unit's departure times.

## Stage 1: reroute only the origins a change can affect

Stage 1 is dropped because of the measurements below (Measured).
This section is kept as a record of what it would take.

### What to keep from the previous run

Keep, for each timetable group, each origin's intervals, path texts, and legs.
The run's `paths-*.parquet` and `path-texts-*.parquet` already hold some of these in another form.
For the tests below, also keep a small summary per (origin, stop, round):

- the fewest seconds from leaving the origin to reaching the stop on that many rides,
  over the day's departures (`t_min`);
- the most seconds any departure takes to reach it (`t_max`), waits included;
- and which stops and footpaths any of the origin's kept journeys use.

Size: about 430 origins times about 1,500 stops (after platforms are split) times 5 rounds
(`max_rides`), two 4-byte numbers each.
That is about 30 MB a group,
small next to a run's 2.5 GB of Parquet (`~/.cache/mta-od-data/routing/<key>/`).
The stops and footpaths used per origin are a few thousand entries each, a few MB a group.

### Finding the affected origins

Compare the new timetable with the previous run's, and handle each kind of change:

- **A walk or transfer removed or made longer** (a footpath `(a, b, secs)`):
  only journeys using it get worse, and only destinations whose kept journeys used it
  can change.
  Journeys that it used to beat can also come back.
  Reroute every origin with a kept journey that walks it.
  The used-footpaths summary makes this test exact.
- **A walk or transfer added or made shorter**:
  such a change can only help a departure that reaches `a`
  and then reaches `b` sooner through it than without it.
  For a round `k`, it can't help origin `o` if `t_min(o, a, k) + secs >= t_max(o, b, k')`
  for every round `k' >= k`; reroute every origin it might help.
  This is a bound, not exact: it never skips an origin that changes,
  but may reroute some that don't.
  How many origins the bound rules out for a walk inside one complex is the first open question.
- **A timetable change** (a trip added, removed or retimed, a new feed version):
  a removed or slower trip is like a longer walk (reroute the origins whose journeys ride it);
  an added or faster one is like a shorter walk, bounded at the stops it serves.
  A new feed version changes too much: route it in full.
- **OD rows changed** (a new OD Parquet, new factors): there is no rerouting at all,
  only re-splitting of the origins whose rows changed.
  With a new extract, that is all of them.
- **The config** (`raptor/assign.json5`): speeds and stair times change every walk at once,
  and `max_rides` or weights change every query or every split, so route in full.
  Only a change to the split weights could be re-split without rerouting.
- **The code** (`raptor` itself, `routing.py`): always in full.

Each affected origin is rerouted with the new timetable.
Every other origin's routes and split rows are copied from the previous run.
The date's `trips`, `platform-waits`, and `wait-histogram` are then recomputed from the loads,
either as the sum of every origin's riders on each train,
or by updating them with the changed origins' old and new riders.

### Measured

The most stage 1 can save on a change is the work for the origins whose paths don't change.
This was counted on two real changes,
each between two cached September routing runs (5 dates).
For each date, the path rows, per (hour, origin, destination, path text,
riders rounded to 0.001), were compared between the two runs' `paths-<date>.parquet`
joined to their `path-texts-<date>.parquet`
(`.scratch/changed_origins.py` in the main checkout, not committed):

- New OSM indoor walks (at Atlantic Av, Broadway Jct, and others):
  423 of 424 origins' paths changed on each of the 5 dates, about 10% of path rows.
- Only South Ferry/Whitehall St's fallback transfer changed (`79544f0`'s level climbs):
  about 330 of 424 origins (78%) changed,
  but only about 1% of path rows (62,555 of 6,820,930 on 2025-09-22,
  much the same on the other 4 dates).

Even a change to one transfer reaches most origins,
since riders split across paths by their cost:
a path that gets a little cheaper or dearer shifts riders on every OD row that has it as a choice.
So even with all the summaries and bounds above,
rerouting by origin would save at most about a fifth of the routing,
and stage 1 is dropped.
The changed rows, though, are few, which is what stage 2 needs.

## Stage 2: recount only the changed rows

`ridership`'s `compute` and `free-transfers`' `compare` read every date's paths.
Most of what they produce are sums over (origin, destination, path, hour) rows:
riders by station, line, route, segment and hour, and time saved.
The new sums are the previous run's,
minus what the changed origins' old rows contributed, plus what their new rows contribute.

### What to keep

Keep the previous run's results before they're laid out,
which `cache.py` and `cached_compare` already pickle.
Break them down by origin, so that a changed origin's share can be taken out.
That is about 430 times each report's rows.
Most reports have a few thousand rows, so this is tens to hundreds of MB.
The changed origins' old rows can be read from the previous run's Parquet,
which stays in the cache.

### What isn't a plain sum

- Peaks (the busiest hour, the most crowded train): keep per-hour or per-train sums,
  and pick the peak afterwards.
- Ratios (time saved per rider, riders per m²): keep sums of the numerator and denominator.
- `DISTINCT` lists (routes, legs, lines used): keep a count for each name,
  and drop the name when its count reaches zero.
- If a result turns up that can't be broken down this way, recompute it in full.

### Measured

Profiled on the same run as "Where the time goes now".
One real routing change (2026-11-18, the level climbs) changed the riders of 0.9% of the
2.89M averaged September paths (25,809), which carry 0.6% of riders.

Stage 2 could skip loading legs, building events, and route and line rows for unchanged paths.
That is about 46% of `compute`:
from about 536 G to about 290 G instructions,
and from about 22 s to about 12 s.
It can't skip averaging path riders,
because that step reads every path to find the changes.
Nor can it skip the train-based steps without also diffing the trips files.

That saves about 10 s, and only on a commit that changes routing,
out of a regeneration that takes minutes, so stage 2 is held.
Platform directions and route service (7% of `compute`, and independent of routing)
spent their time parsing the GTFS feeds.
Those are now cached by content instead.

## Finer than an origin

Measured on 2026-12-23, on a full regeneration with nothing cached
(`pytest -m full`, 105 date runs on 23 timetables, 3:16).
Its instructions go to:

- splitting riders over paths, 30%;
- searching (`Labels::range`), 24%;
- the reports' sums, reading and writing Parquet, and the rest, 46%.

So no way of searching less can save more than about a quarter,
and dates whose trains are the same already share one search.

- **Rerouting only the destinations or hours a changed walk reaches**: not built.
  One search finds an origin's journeys to every destination,
  and nearly every origin has some journeys that change (Stage 1's Measured),
  so nearly all origins would still be searched, to find which.
  Skipping even all the searching and splitting would save at most about half,
  and would take keeping every origin's journeys from the run before.
- **Sharing the hours two timetables have in common**: not built.
  In the feeds from 2025-08 to 2026-11,
  a Friday's trains are exactly the other weekdays' until about 22:00.
  So, counting by departures and allowing 3 hours for each journey,
  43% (2025) to 48% (2026) of searching repeats another timetable's.
  Sharing it would save at most about 11% of a regeneration,
  minus the cost of searching the evening again to start the shared hours from,
  and of proving that no journey kept in them arrives after the trains differ.
- **Splitting once for all of a timetable's dates**: built (`Worker::set_splits`).
  How an hour's riders split depends on the timetable and weights, not the date.
  Each date's own riders are only multiplied by the split.
  Routing 8 dates alike takes 8.6% fewer instructions and about 10% fewer cycles,
  and routing one date takes the same as before.
  Also counting every date's waits at once, side by side in memory,
  made no clear difference in cycles, so that isn't done.

## Proving it equal to a full run

An incremental run is only an optimization,
so every result must be byte-identical to a full run's.

- On each PR that changes what the reports read,
  CI reroutes and recounts in full and compares the reports (`pytest -m full`),
  so an incremental result that differs fails CI.
- A test that runs both the full and the incremental path on a small fixture
  (a few origins, one changed walk)
  and compares the outputs exactly, for every kind of change above.
- At first, also a debug flag that runs both and diffs them on real data, per origin.

## Order to build it in

1. **Measure first (small, no new routing code).**
   From two routing runs already in the cache that differ by one change
   (`6d13139`'s walk directions, or `79544f0`'s level climbs),
   count the origins whose paths actually changed, per date.
   That's the most stage 1 can save on that change,
   and shows whether it's worth building.
   Done: most origins change (stage 1's Measured), so stage 1 is dropped.
2. **Stage 2 for the `ridership` recount**, held:
   it would save about 10 s of about 22 s, only on a commit that changes routing (Stage 2's Measured).
   Revisit if routing is made fast, or if a September reroute shows `compute` is most of a regeneration.
   It would work from the rows that changed between the previous routing run of the same dates and the new one.
   After that would come OD-only and report-only changes, where the changed rows are easy to find.
3. ~~**Stage 1 for removed or longer walks**, the exact case.~~ Dropped with stage 1.
4. ~~**Stage 1 for added or shorter walks**, with the bound, measuring how many origins it keeps.~~ Dropped with stage 1.
5. ~~**Timetable changes within a feed version.**~~ Dropped with stage 1.

## Open questions

- What dominates an uncached September regeneration?
  Routing is the likely answer, but that hasn't been measured.
  Measuring it needs a September reroute timed alongside the `compute` and test times above.
  Until then stage 2 stays held.

These were stage 1's questions, and are moot now that it's dropped.

- How many origins the added-walk bound rules out in practice:
  if it keeps most of them, stage 1 needs exact per-departure labels instead,
  which are far bigger (about 150 departures per (origin, stop)).
- Whether to store the per-origin summaries in the routing run's directory,
  or keyed separately so a run without them can still be reused.
- How to key an incremental run: on its inputs, like a full one,
  plus the previous run it was built from, so it's reproducible.
- The routing cache is already 48 GB (`~/.cache/mta-od-data/routing/`),
  as entries are never deleted; incremental runs that copy most of a run would add to that,
  unless unchanged origins' files are shared by hard links.
