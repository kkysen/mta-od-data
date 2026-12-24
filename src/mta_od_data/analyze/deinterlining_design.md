# Design: A Systemwide, Scenario-Based Deinterlining Comparator

Why `deinterlining.py` (next to this file) exists alongside
`one_seat_rides.py`, and why it's shaped the way it is.

The figures in this document are from when each decision was made,
so some differ slightly from the current reports.

## Context

`one-seat-rides` was built for one junction: DeKalb Junction.
Adding a second (Nostrand) and trying a third (Columbus Circle)
showed that its model doesn't generalize.
That model consists of one latitude boundary,
two named corridors merging into two named trunks,
and reassigns routes on the origin side only.

- **DeKalb and Nostrand fit**: each has two physically distinct
  origin corridors meeting at one junction and continuing
  to two destination trunks.
  Nostrand needed only new flag values, with no code changes.
- **Columbus Circle doesn't fit**: deinterlining it
  is an express/local swap on a single shared trunk
  (which two of A/B/C/D stop between 59 St and 145 St),
  not a corridor swap.
  There is no origin-side split to use,
  since every CPW local station has the same routes today.
  Also, `--corridor-a-assigned`/`--corridor-b-assigned`
  only reassign routes on the origin side,
  never the routes serving a destination.
- **149 St-Grand Concourse** is an even bigger change:
  two physically separate changes
  (a Manhattan shuttle conversion at 135 St,
  a Bronx route redistribution at 149 St),
  involving three routes
  and possibly a synthetic "shuttle" route absent from the source station
  data.

## Why systemwide, not another boundary+corridor variant

`regional_flow.py` already has a design that suits this.
Its OD pairs query doesn't filter by origin or destination.
It classifies every pair
with a pluggable `Region.contains(station) -> bool` (`regions.py`).
So instead of stretching the boundary-and-corridor model
to cover layouts with no natural geographic boundary,
the comparator replaces `Region.contains`
with a lookup of a scenario's effective routes.

## Which pairs are in scope

Systemwide doesn't mean every pair in the extract:
a pair is in scope if either end is served by one of the comparison's routes
under any scenario in it.

Testing either end, and not only the origin, matters
because a swap changes a trip the same way in either direction.
Scoping by origin counted the outbound half of a commute
and dropped the return trip.
For the DeKalb category that's 1,576,111 riders/weekday against 2,332,194.

## Which pairs are reported

Fetching pairs by either end doesn't mean reporting them that way,
and the two need to differ.

A pair with only one end on the comparison's routes
can never be a one-seat ride under any scenario:
that needs the two ends to share a route,
which puts both of them in scope.
So these pairs add to the total but never to the direct one-seat riders.
(They can still have a close one-seat ride, and that can differ between scenarios.)
For the DeKalb category, they are 1,494,786 of the 2,332,194 riders.
When every pair was reported together,
the effective share was 31.0% under every scenario,
while the same swap moved it from 73.2% to 70.8% among both-ends riders.
Reporting them together also put
`Times Sq-42 St/PABT (N,Q,R) -> Grand Central-42 St ()`
at the top of every detailed table,
a trip no scenario here can move.

So the both-ends numbers come first:
they are the headline comparison table,
and each scenario's pair and destination tables cover only those pairs.
The either-end numbers follow as context,
showing how much of the system a plan affects.

Both-ends is broader than its name suggests.
It keeps every trip these routes could carry from start to finish,
including the large majority that keep their one-seat ride in every scenario.
For example, 59 St-Columbus Circle to 86 St
stays a one-seat ride under every CPW swap,
and belongs in the denominator for that reason.
Keeping only pairs with an end at an overridden station
would capture everything that changes,
but would be the wrong denominator,
since it drops all such related but unchanged trips.

The split only affects reporting. There is no second pass:
one query and one classification,
with each pair added to both sets of totals.
`RiderStats` computes both, so the two tables can't drift apart.
`ODPair.both_ends` records which rows are both-ends,
so the CSV contains everything in the tables and more.
Direct one-seat riders are identical in both,
for the reason given above;
the wider scope only ever adds transfer trips.

### What both-ends scope leaves out

Both-ends scope leaves out two kinds of trip,
and neither is currently reported:

- Trips that cross the junction to a destination off the routes
  (Grand Central, Fulton St, 14 St/8 Av).
  `one-seat-rides` counts these, since it restricts only the origin side;
  for DeKalb they are 58,967 riders/weekday.
  They can never change under any scenario, so leaving them out only loses context.
- Trips with both ends on the routes
  that no scenario can touch,
  e.g. 95 St to Whitehall St on an R that never crosses DeKalb.
  These are the rows a per-pair delta report would show as zero.

## Why the numbers differ so much from `one-seat-rides`

The two scopes overlap much less than you might expect from their shared subject.
`one-seat-rides` is
origin on the routes and south of Atlantic Av, destination anywhere north:
163,203 riders/weekday.
Both-ends here is 837,408, and decomposes by side of that same boundary as:

<details open>
<summary>Table</summary>

| Bucket | Riders/weekday | Share |
| --- | --- | --- |
| north to north | 546,052 | 65.2% |
| south to north (the `one-seat-rides` direction) | 104,236 | 12.4% |
| north to south (the return direction) | 102,771 | 12.3% |
| south to south | 84,349 | 10.1% |

</details>

So they share only 104,236 riders.
Both-ends adds 733,172 that `one-seat-rides` can't include,
and `one-seat-rides` adds the 58,967 noted above.

The north-to-north bucket, two thirds of the total,
is most of why the direct one-seat rate is 73.2% here and 41.1% there.
It consists of short Manhattan trips within one trunk
(Times Sq to Union Sq, Herald Sq to Rockefeller Ctr)
that are trivially one-seat rides.
Every trip in `one-seat-rides` crosses the junction,
so it covers only the hardest trips.
A smaller factor, not measured, is that
`one-seat-rides`' primary-route fallback (see Classification below)
counts fewer trips as one-seat rides.

## What a comparison reports

A comparison reports each scenario's totals,
and then what changed, which is what the tool is for.

A scenario's own tables report totals.
At first the tool reported only those totals,
so a reader had to subtract two rows by hand
to get the number they wanted.
The subtraction also hides more than it shows.
A net of -19,757 direct one-seat riders for `B/D 4 Av Express`
says nothing about how many riders *gained* one (5,754 did),
nor whether those who lost one kept a walkable alternative.

Neither a signed delta nor a pair of lost and gained columns can show all of this,
because there are more than two outcomes.
Each rider has a before and an after,
each one of three states (`Outcome`): direct, close, or far.
`direct -> close` and `direct -> far`
lower the direct count equally,
but are very different for a rider.
For DeKalb they are 9,252 riders and 18,390 riders,
and a plan has to justify what it does to the second group.
So the report is a 3x3 transition matrix
with gained/lost/net under it,
and a table of the pairs that moved.

Every rider count in a comparison, including each matrix cell,
is also shown as a percentage of the same both-ends total.
So a cell and a table column can be compared without arithmetic.

The comparison tables do show deltas,
as both a rider count and a percentage.
The deltas are only a convenience,
computed from numbers already in the table.

`Current` is the baseline every change is measured against.
Scenario files don't need to declare it.
`combine_scenarios` offers `CURRENT` as an option in every category,
so the combination that leaves every category unchanged comes first.
`ScenarioComparisonResult.baseline` asserts this
by checking that the scenario overrides nothing, not by its name,
which is only a label.

A combination's name joins only the names from categories it changes.
`Current + A/C CPW Express` and `A/C CPW Express`
describe the same routing,
and the first form would grow with every category selected,
so unchanged categories are left out.
If every category is unchanged, the name is `Current`,
not `Current + Current`.

A changed pair is named by the routes serving it today.
Naming it by the scenario's routes made rows contradict themselves,
such as a `Was direct` row labelled with two route sets sharing no route.
Its distance is the scenario's, since that is the walk a rider would then face.

## A scenario is a route-override map

A scenario overrides the current routes
only for the stations a deinterlining plan actually changes;
every other station keeps its current routes.
This is more general than the corridor approach.
Route overrides cover every layout found so far,
including Columbus Circle's,
which couldn't be expressed before and needs no extra code.

Overrides are add/remove pairs rather than replacement route lists,
so an author writes only what changes.

## Classification

Unlike `classify_one_seat`, this classification has no primary/non-primary fallback:
a trip is one-seat if the two ends share any route,
even a "slower" one like the R.
Every one-seat ride a rider has counts as one,
with no assumption they would or should have taken a faster alternative.

Dropping the fallback also avoids bugs.
Both classification bugs found in `one_seat_rides.py` came from it:
`86 St (R) -> DeKalb Av` wrongly required a transfer,
and `4 Av-9 St` picked up a spurious `B` as an assumed express partner.
It also removes `origin_express_partners`,
`prefer_primary`'s role in preferring expresses,
and `xfer_applicable_routes`,
along with the bugs they could have.
"Close one-seat" for a genuine transfer,
where the two ends share no route, is unaffected.

### Close one-seat is symmetric, and measured at both ends

A rider with no one-seat ride has two ways to walk into one,
and no reason to prefer either:

- walk at the destination end:
  ride your own corridor to the station nearest the destination,
  and walk from there;
- walk at the origin end:
  walk to the nearest station served by a route reaching the destination,
  and ride that one seat the whole way.

At first only the first walk was measured,
as in `one_seat_rides.py`,
where limiting scope to the origin side made it the only one possible.
It reported
`Times Sq-42 St/PABT <-> 59 St-Columbus Circle` as far, 413m,
although a rider can walk 191m to 42 St-Bryant Pk and takes a B or D.
Taking the shorter of the two raised close one-seat
from 49,159 to 86,527 riders/weekday among DeKalb's both-ends riders
under `Current`,
and stopped the two scenarios tying at 79.0% effective:
`Current` now reads 83.5% against `B/D 4 Av Express`'s 82.0%,
so the swap now shows as a net loss, where it had shown no change.

Measuring the origin end also exposed an existing bug:
the corridor lookup ignored the scenario.
`assigned_points` chose corridor stations by their current
`daytime_routes`, never the scenario's,
so a walk could be measured to a station
the scenario had just moved that route away from.
Nothing caught it while only destinations were measured,
because for DeKalb no destination-side Manhattan station is overridden,
and current and effective routes agreed everywhere the lookup looked.
The overridden stations are at the origin end.
The corrected `B/D 4 Av Express` figure above is 82.0%;
before the fix the same run read 84.5%,
and reported that no rider
lost a one-seat ride without a walkable substitute.
So anything that decides which stations serve a route
has to go through `Scenario.routes_of`,
because scenarios change those routes.

Measuring both ends also makes the metric symmetric:
`A -> B` and `B -> A` offer the same two walks.
So every column of the pair table except the rider count
describes the pair, not a direction,
and the two directions are reported as one row.

`dist_m` is a plain `float`, never `None`.
An end with no corridor to measure against is not a distance of zero,
and rendering it as `0m` said the opposite of what was meant
(that the station is on the corridor).
Usually at least one end can be measured.
Neither end can be measured if a scenario takes every compared route away from a station
and the other end of the trip has none of them either.
`shortest_walk` then returns `NO_WALK`, which counts as `far`.
A one-seat ride does have a distance of 0m,
because its route stops at both ends and there is no walk.

## Relationship to `one-seat-rides`

The two commands stay separate while this one is being proven,
so nothing is deleted or replaced
until the replacement is shown to be better in every respect.
Both ask whether a trip is a one-seat ride,
one systemwide and one for a boundary and corridors.
We should revisit that duplication:
this could replace `one-seat-rides`,
`one-seat-rides` could become a thin wrapper
for the detailed boundary report,
or there might be a reason to keep both.

A new command name is warranted when RAPTOR lands,
since the tool then answers a qualitatively different question.

## Known gap: the route data is weekday-only

`daytime_routes`, the only route field either station reference CSV has,
is documented (per its `data.ny.gov` metadata)
as the subway routes serving a station **during weekdays**.
So every run uses weekday route membership,
whatever `--day-type` or `--days` says,
and gives no warning.
This affects every command here, not just this one, and is unfixed.

Static GTFS (`calendar.txt`/`trips.txt`)
would give service-day-aware membership.

## GTFS and RAPTOR sequencing

**RAPTOR comes later.**
One-seat classification is a set intersection;
RAPTOR is only needed
for transfer-count, transfer-quality, and trip-time questions
(Herald Sq being a shorter transfer than Atlantic Av;
a 4 Av-to-Brighton rider making two easy cross-platform transfers
rather than one bad one).

Deferring it wastes no effort.
Static GTFS ingestion is RAPTOR's main input anyway,
and is worth having by itself to fix the gap above.
The classification logic that RAPTOR would eventually replace
is just a set intersection, so it is cheap to replace later.

GTFS-RT is a different, harder problem, and not needed for any of this.

## Still open

- **Synthetic routes** (149 St's shuttle):
  how a scenario declares a route with no geo/platform data,
  and how the close-one-seat distance search degrades
  when it can't look one up.
  `min_dist_to_corridor` returns `None` for an unmeasurable end
  rather than crashing,
  and `shortest_walk` then uses the other end.
  If neither end can be measured, the trip counts as `far`.
  So a synthetic route makes the result less precise, but the trip is still counted.
