# `mta-od-data analyze`: OD Analyses

These commands read the OD Parquet (`data/mta_od_2025.parquet`).
`mta-od-data fetch od` builds it, and it's downloaded if it's missing.
Most commands read only that file, so they run without any routing.
`free-transfers`, `wait-times`, and `junctions` also read the routed journeys,
and route first if that hasn't been done with the current inputs yet.
Each takes `--csv-out` for row-level detail and `--markdown-out` for a report,
and every committed report here has a `Produced by` line with the exact command that made it.
Run any subcommand's `--help` for every option.

Two of the analyses are about deinterlining, and compare scenarios for it with today:
[`deinterlining`](#deinterlining) and [`one-seat-rides`](#one-seat-rides).
The rest are separate:
[`regional-flow`](#regional-flow), [`free-transfers`](#free-transfers),
[`wait-times`](#wait-times), and [`junctions`](#junctions).

## The Two Deinterlining Analyses

The MTA has floated deinterlining several subway junctions:
no longer letting two pairs of routes cross between trunks there,
in exchange for more reliable service.
(A trunk is a line that several routes share.)
Both analyses count one-seat rides (trips without a transfer) under each scenario,
but over different trips, so their totals and percentages can't be compared:

<details open>
<summary>Table</summary>

| | `deinterlining` | `one-seat-rides` |
| --- | --- | --- |
| Trips | any with an end at a station on the scenario's routes | from stations on those routes on one side of a junction, to anywhere on the other |
| Directions | both | one: out of Brooklyn |
| Short walk instead of a transfer | at either end | at the destination |
| A slower route, like the ![R](/src/mta_od_data/bullets/R.svg) | counts like any other | counts only if riders couldn't reach an express that serves the destination |
| Shows | who gains and loses a one-seat ride, by station pair and by station | where riders go, and how far that is from a station on their own trains |
| Scenarios | anything that changes which routes stop at a station | which pair of routes runs on each of two lines |
| Defined in | [`scenarios.json5`](scenarios.json5) | command-line flags |

</details>

The scenarios in the reports, by their category in [`scenarios.json5`](scenarios.json5):

- **DeKalb** (both analyses), at DeKalb Junction:
  - **![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express**, with the ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) on Brighton.
  - **![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express**, with the ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) on Brighton.
- **Nostrand** (both analyses), at Nostrand Junction:
  - **![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) Nostrand**, with the ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) on Eastern Pkwy, which the MTA plans.
  - **![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) Nostrand**, with the ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) on Eastern Pkwy.
- **![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) Swap** (`deinterlining` only):
  - **![F](/src/mta_od_data/bullets/F.svg) 63 St**, with the ![M](/src/mta_od_data/bullets/M.svg) through 53 St.

## `deinterlining`

Labels every OD pair with an origin or destination on the selected scenarios' routes
as a one-seat ride or a transfer,
under today's routing and under any number of scenarios that change which routes run where,
all in one pass over the same OD pairs.
It handles junctions that `one-seat-rides`, with its single boundary, can't describe.
A scenario changes which routes serve individual stations,
so it can describe express/local swaps within one trunk (Columbus Circle)
as well as swaps between whole lines.
Scenarios are in [`scenarios.json5`](scenarios.json5),
grouped into categories, each listing the routes it covers.
`--category` selects a category.
Every scenario is compared with today's actual routing,
and selecting two categories runs every combination of their scenarios.

```sh
uv run mta-od-data analyze deinterlining --category Nostrand
```

`--year` picks which year's OD data to use (default 2025).

DeKalb's report also has a section on just the trips through the junction:
those with one end at DeKalb Av or beyond it in Brooklyn, and the other end not.
It gives the net number of effective one-seat rides kept
(one-seat rides, plus trips that end a short walk away),
and the change with fare evaders counted too.

Design: [`deinterlining_design.md`](deinterlining_design.md).
Reports:
[`dekalb_deinterlining.md`](dekalb_deinterlining.md)
([2026's](2026/dekalb_deinterlining.md)),
[`nostrand_deinterlining.md`](nostrand_deinterlining.md),
[`fm_swap_deinterlining.md`](fm_swap_deinterlining.md).

## `one-seat-rides`

This answers two questions about weekday trips through one junction.
What share are one-seat rides (trips without a transfer), today and under each deinterlining scenario?
And of the riders without one,
what share are going somewhere a short walk from a station their own trains do reach?

```sh
uv run mta-od-data analyze one-seat-rides --routes B,D,N,Q,R \
    --primary-routes B,D,N,Q --trunk-b N,Q,R \
    --csv-out data/dekalb_weekday_pairs.csv \
    --markdown-out src/mta_od_data/analyze/dekalb_one_seat_rides.md
```

It works out the set of origin stations,
queries the Parquet for average weekday ridership between each origin and destination,
and prints a summary and breakdowns by origin and by destination.
All of this is set by command-line flags,
so the same command also handles other day types, other rules for picking stations, other data files,
and entirely different deinterlining scenarios (a different junction and different trunks).
See the module docstring for worked examples.

Reports:
[`dekalb_one_seat_rides.md`](dekalb_one_seat_rides.md),
[`nostrand_one_seat_rides.md`](nostrand_one_seat_rides.md).

How it classifies:

- **Origin set**: stations served by at least one route in `--routes`,
  on the `--origin-side` (default south) of `--boundary-complex-id`'s latitude
  (default Atlantic Av-Barclays Ctr).
  Latitude is only a stand-in for how the routes are actually laid out,
  but it cleanly separates the Brooklyn ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) branches from everything else
  without needing a GTFS feed.
- **Destination scope**: only destinations on the `--dest-side` (default north) of the same latitude,
  so only trips that actually cross the junction.
  Trips within Brooklyn that never reach it are excluded.
  By default, the boundary complex itself counts as a destination.
- **One-seat ride**: true if some route in `--routes` serves both origin and destination.
  `--primary-routes` (a subset of `--routes`) marks which routes actually cross the junction.
  A route in `--routes` but not `--primary-routes`
  (e.g. ![R](/src/mta_od_data/bullets/R.svg), which reaches Manhattan via the Montague St Tunnel)
  only makes a trip one-seat if the destination has no primary route
  that the origin could also reach without a transfer.
  If it does have one, riders are assumed to transfer to that faster route,
  since the OD data doesn't say who transfers.
- **Close one-seat ride**: a trip without a one-seat ride
  whose destination is within `--close-threshold-m`
  (default 300m, roughly one long Manhattan avenue block)
  of a station that the origin's own routes serve.
  The rider could stay on one train, get off there, and walk the rest.
  Under a scenario, the origin's own routes are the ones the scenario assigns it.
  The distance is a straight line between individual stations,
  not between the centers of station complexes.

## `regional-flow`

For any region, over every OD pair with no route filter,
what share of riders enter it from outside, leave it,
stay entirely within it, or never touch it?

```sh
uv run mta-od-data analyze regional-flow --region cbd
```

Report: [`regional_flow.md`](regional_flow.md).

A `Region` ([`regions.py`](regions.py)) is a name plus a test of whether a station is in it,
so the test can use whatever data is available. The current options are:

- **`--region cbd`** (the default): the station data's own `cbd` flag,
  which follows the actual boundary of Manhattan's Congestion Relief Zone.
  A latitude cutoff wouldn't work.
  Manhattan's grid is rotated from true north,
  so no single latitude cleanly separates "below 60th St."
  It would also wrongly include Roosevelt Island,
  which is south of 60th St by latitude but not in the zone.
  `cbd` correctly excludes it.
- **`--region manhattan`/`brooklyn`/`queens`/`bronx`/`staten-island`**:
  the station data's `borough` column.
- **`--region-borough M,Bk`**: a custom combination of boroughs (overrides `--region`).
- **`--region-bbox MIN_LAT,MIN_LON,MAX_LAT,MAX_LON`**: a lat/lon bounding box
  (overrides `--region`), for an ad hoc region like a rough Midtown.

Neighborhoods aren't supported yet,
because no authoritative boundary data is included here.
Support for GeoJSON polygons
(e.g. NYC's Neighborhood Tabulation Areas)
could be added as another kind of `Region` without changing the CLI.

## `free-transfers`

This finds which transfers that require leaving the system would save riders the most time if they were free,
and how much time.
It compares two routings of the OD data.
One is as things are today, where the only free transfers between complexes are those in `transfers.txt`.
In the other, every walk between complexes on the streets is free
(`mta-od-data raptor assign-range --street-walks`).
If either hasn't been done with the current inputs yet, it's routed first.

```sh
uv run mta-od-data analyze free-transfers
```

For each OD row, the time saved is its mean journey time today
minus the time of each of its journeys with free transfers.
The saving for each journey is split evenly between the transfers out of the system that it uses,
and totaled for each pair of complexes, in both directions together.
All the transfers are free at once, so two that serve the same riders split the savings.
The report also lists the complexes where the number of riders changing trains changes the most,
counted the same way as Riders Transferring in `mta-od-data ridership`.

Report: [`free_transfers.md`](free_transfers.md).

## `wait-times`

This measures how long riders wait for trains, in two ways:

- The total wait: the time from entering the system to leaving the train at the destination,
  minus the time spent riding and walking (the journeys' `wait_s`).
- The wait on the first platform: the time from entering until the first train arrives,
  minus the walk to the platform.

It reports the mean, median, P75, P90, and P95 for an average weekday,
all day, at the AM and PM peaks, and overnight.
If the routing hasn't been done with the current inputs yet, it's done first.

```sh
uv run mta-od-data analyze wait-times
```

The numbers are read from each date's `wait-histogram-<date>.parquet`,
which `mta-od-data raptor assign-range` writes next to the journeys.
It counts riders by how long they wait, in 10 s bins, and by the hour they enter.
Riders are assumed to enter evenly throughout the hour,
so the waits of a journey's riders who enter between two departures are spread evenly over a range.
The histogram counts every one of those waits.
Using only each journey's mean wait would understate the longest waits.
Assuming riders enter evenly overstates waits where trains are infrequent,
since riders there time their arrival to the schedule.

Report: [`wait_times.md`](wait_times.md).

## `junctions`

This counts how many riders are on trains through each junction that could be deinterlined:
36 St Junction in Queens (for the ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) swap), DeKalb Junction, and Nostrand Junction.
It also counts riders on the routes through DeKalb Junction.
The counts are for an average weekday of 2026, with and without fare evaders.
If the routing hasn't been done with the current inputs yet, it's done first.

```sh
uv run mta-od-data analyze junctions
```

A rider goes through a junction if a train they're on runs over one of its tracks,
from the last stop before the junction to the first stop after it,
whether or not the train stops at either.
Each rider is counted once per junction, and once for the routes through DeKalb Junction as a group.
Fare evaders are estimated using the MTA's evasion rate for each date's quarter.
For quarters with no published rate yet, the latest published rate is used.

Report: [`junctions.md`](junctions.md).
