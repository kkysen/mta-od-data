# `mta-od-data analyze`: OD Analyses

These read the OD Parquet (`data/mta_od_2025.parquet`),
built by `mta-od-data fetch od` or downloaded when it's missing.
Most read only that, so they run without any routing;
`free-transfers`, `wait-times`, and `junctions` read the routed paths too,
and route first if they haven't been on what routing reads now.
Each takes `--csv-out` for row-level detail and `--markdown-out` for a report,
and every committed report here has its own `Produced by` line with its exact invocation.
Run any subcommand's `--help` for every option.

MTA has floated "deinterlining" several subway junctions:
no longer letting two route pairs cross between trunks,
in exchange for more reliable service.
`one-seat-rides` and `deinterlining` quantify what that means for riders.
Two junctions are tracked by both:

- **DeKalb Av**: no longer letting ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) (6 Av express trunk)
  and ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) (Broadway express trunk) trains cross between trunks in Manhattan,
  for weekday trips on ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)
  originating south of Atlantic Av-Barclays Ctr in Brooklyn.
- **Nostrand/Rogers Junction**: MTA's planned reroute of ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) to the Nostrand Av Line
  and ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) to Eastern Pkwy/New Lots
  (today's actual routing interlines ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)),
  for weekday trips on ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) originating south of Franklin Av.

## `one-seat-rides`

For weekday trips crossing one junction,
what share are one-seat rides,
and of riders who'd lose one under a deinterlining scenario,
what share end a short walk from the *other* trunk anyway?

```sh
uv run mta-od-data analyze one-seat-rides --routes B,D,N,Q,R \
    --primary-routes B,D,N,Q --trunk-b N,Q,R \
    --csv-out data/dekalb_weekday_pairs.csv \
    --markdown-out src/mta_od_data/analyze/dekalb_one_seat_rides.md
```

It resolves the origin station set,
queries the Parquet for average-weekday ridership by (origin, destination) pair,
and prints a summary plus per-origin and per-destination breakdowns.
Everything is parameterized via CLI flags,
so the same command covers other day types, other station criteria, other data extracts,
and other deinterlining scenarios entirely (different junction, different trunk pairs).
See the module docstring for worked examples.

Reports:
[`dekalb_one_seat_rides.md`](dekalb_one_seat_rides.md),
[`nostrand_one_seat_rides.md`](nostrand_one_seat_rides.md).

How it classifies:

- **Origin set**: stations served by at least one route in `--routes`,
  on the `--origin-side` (default south) of `--boundary-complex-id`'s latitude
  (default Atlantic Av-Barclays Ctr).
  This is a latitude-based proxy, not real route topology,
  but it cleanly separates the Brooklyn ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) branches from everything else
  without needing a GTFS feed.
- **Destination scope**: destinations on `--dest-side` (default north) of the same latitude,
  i.e. trips that actually cross the junction;
  intra-Brooklyn trips that never reach it are excluded.
  The boundary complex itself counts as a valid destination by default.
- **One-seat ride**: true if some route in `--routes` serves both origin and destination.
  `--primary-routes` (a subset of `--routes`) marks which routes actually cross the junction.
  A route in `--routes` but not `--primary-routes`
  (e.g. ![R](/src/mta_od_data/bullets/R.svg), which reaches Manhattan via the Montague St Tunnel)
  only makes a trip one-seat if no primary route serves the destination either;
  otherwise a real transfer at the junction is assumed,
  matching actual rider behavior even though the OD data has no transfer field.
- **Close to the other trunk**: for one-seat trips,
  `--trunk-a`/`--trunk-b` (default ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) / ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) define the two trunks.
  A trip whose one-seat connection doesn't use any primary route at all is trivially close
  (deinterlining can't affect a trip that never crosses the junction).
  Otherwise, a destination already served by both trunks
  (e.g. Herald Sq, Atlantic Av-Barclays Ctr) is trivially close (0m).
  A single-trunk destination is compared by haversine distance,
  using per-physical-station coordinates,
  against every station on the other trunk systemwide,
  and flagged close within `--close-threshold-m`
  (default 300m, roughly one long Manhattan avenue block).

## `regional-flow`

For any region, systemwide (every OD pair, no route filter):
what share of riders enter it from outside, leave it for outside,
stay entirely within it, or never touch it at all?

```sh
uv run mta-od-data analyze regional-flow --region cbd
```

Report: [`regional_flow.md`](regional_flow.md).

A `Region` ([`regions.py`](regions.py)) is a name plus a predicate over a station,
so its containment test can be backed by whatever's available. Currently:

- **`--region cbd`** (the default): the station data's own curated `cbd` flag,
  i.e. Manhattan's real Congestion Relief Zone boundary, not a latitude cut.
  Manhattan's grid is rotated relative to true north,
  so no single latitude cleanly separates "below 60th St,"
  and a latitude cut would also wrongly include Roosevelt Island
  (south of 60th St by latitude, but not part of the zone),
  which `cbd` correctly excludes.
- **`--region manhattan`/`brooklyn`/`queens`/`bronx`/`staten-island`**:
  the station data's `borough` column.
- **`--region-borough M,Bk`**: a custom combination of boroughs (overrides `--region`).
- **`--region-bbox MIN_LAT,MIN_LON,MAX_LAT,MAX_LON`**: a lat/lon bounding box
  (overrides `--region`), for an ad hoc region like a rough Midtown.

Neighborhood-level regions aren't built in yet:
there's no authoritative boundary data bundled here.
A geojson-polygon backend
(e.g. NYC's Neighborhood Tabulation Areas)
would slot into the same `Region` abstraction without changing the CLI.

## `deinterlining`

Classifies every OD pair with either end on the selected scenarios' routes
as one-seat or transfer,
under today's routing and any number of route-override scenarios,
in one pass over the same OD pairs,
for junctions `one-seat-rides`' single-boundary shape can't express.
A scenario overrides which routes serve individual stations,
so it covers express/local swaps at a single trunk (Columbus Circle)
as well as corridor swaps.
Scenarios live in [`scenarios.json5`](scenarios.json5),
grouped into categories that `--category` selects by,
each declaring the routes it covers.
Today's real routing is always compared against,
and selecting two categories runs every combination of them.

```sh
uv run mta-od-data analyze deinterlining --category Nostrand
```

`--year` picks which year's OD data to compare them on, 2025's by default.

DeKalb's report also has the trips through the junction alone:
those with one end at DeKalb Av or beyond it in Brooklyn, and the other not.
It gives how many effective one-seat rides are kept, net,
and the change with fare evaders counted too.

Design: [`deinterlining_design.md`](deinterlining_design.md).
Reports:
[`dekalb_deinterlining.md`](dekalb_deinterlining.md)
([2026's](2026/dekalb_deinterlining.md)),
[`nostrand_deinterlining.md`](nostrand_deinterlining.md),
[`fm_swap_deinterlining.md`](fm_swap_deinterlining.md).

## `free-transfers`

Which transfers out of the system would save riders the most time if they were free,
and how much:
the OD data routed as today, where the only free ones are what `transfers.txt` has,
against routed with every walk between complexes on the streets free
(`mta-od-data raptor assign-range --street-walks`).
Both are routed first if they haven't been on what routing reads now.

```sh
uv run mta-od-data analyze free-transfers
```

Each OD row's time saved is its mean journey as today less each of its paths' with free transfers,
split evenly between the transfers out of the system a path makes,
and grouped by the two complexes each joins, either way.
Every transfer is free at once, so two serving the same riders split them.
It also lists the complexes whose riders changing trains there change the most,
counted as `mta-od-data ridership`'s Riders Transferring counts them.

Report: [`free_transfers.md`](free_transfers.md).

## `wait-times`

How long riders wait for trains:
in all, from entering until leaving the train at the destination, less riding and walking
(the paths' `wait_s`),
and on the first platform alone, from entering, less the walk to it, until the first train.
Mean, median, P75, P90, and P95, all day, at the AM and PM peaks, and overnight,
on an average weekday.
The routing is built first if it hasn't been on what routing reads now.

```sh
uv run mta-od-data analyze wait-times
```

Read from each date's `wait-histogram-<date>.parquet`,
which `mta-od-data raptor assign-range` writes beside its paths:
riders by how long they wait, in 10 s bins, by the hour they enter.
Riders enter evenly over their hour, so a journey's riders entering between two departures
wait evenly over a range, and the histogram counts every rider's wait,
where the paths' per-path means would understate the tail.
That uniform arrival overstates waits where trains are infrequent,
since riders there time their arrival to the schedule.

Report: [`wait_times.md`](wait_times.md).

## `junctions`

How many riders are on trains through each junction deinterlining is about,
36 St in Queens (the ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) swap's), DeKalb Av, and Nostrand Av,
and on the routes through DeKalb Av, on an average weekday of 2026,
with and without fare evaders.
It's routed first if it hasn't been on what routing reads now.

```sh
uv run mta-od-data analyze junctions
```

A rider goes through a junction if a train they're on runs over one of its tracks,
from the last stop before it to the first after it, whether or not it stops at either.
Each counts once per junction, and once for all the routes together.
Fare evaders are counted by the MTA's rate in each date's quarter,
or the latest published in those after it.

Report: [`junctions.md`](junctions.md).
