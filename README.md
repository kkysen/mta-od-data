# MTA OD Data

The `mta-od-data` CLI analyzes the MTA's subway origin-destination (OD) ridership data:
how many riders go from each station to each other one.
It also assigns those riders to scheduled trains,
and counts them by station, platform, route, line, and train.

## Results

### Ridership

These count riders from August to December 2025, with fare evaders added back
([how to read them](raptor/README.md#the-reports-in-srcmta_od_dataridership)).

<details open>
<summary>Table</summary>

| Report | Riders by | September 2025 only |
| --- | --- | --- |
| [`peak_loads.md`](src/mta_od_data/ridership/peak_loads.md) | load against capacity | [Sep 2025](src/mta_od_data/ridership/2025-09/peak_loads.md), [Oct 2026](src/mta_od_data/ridership/2026-10/peak_loads.md), and [each kind of day](src/mta_od_data/ridership/2026-10/weekday/peak_loads.md) |
| [`by_platform.md`](src/mta_od_data/ridership/by_platform.md) | platform, also per m² of platform | [Sep 2025](src/mta_od_data/ridership/2025-09/by_platform.md) |
| [`by_station.md`](src/mta_od_data/ridership/by_station.md) | station | [Sep 2025](src/mta_od_data/ridership/2025-09/by_station.md) |
| [`by_line.md`](src/mta_od_data/ridership/by_line.md) | line, counting everyone who rides its track | [Sep 2025](src/mta_od_data/ridership/2025-09/by_line.md) |
| [`by_route.md`](src/mta_od_data/ridership/by_route.md) | route, also per km | [Sep 2025](src/mta_od_data/ridership/2025-09/by_route.md) |
| [`by_complex.md`](src/mta_od_data/ridership/by_complex.md) | station complex | [Sep 2025](src/mta_od_data/ridership/2025-09/by_complex.md) |
| [`by_station_direction.md`](src/mta_od_data/ridership/by_station_direction.md) | station and direction | [Sep 2025](src/mta_od_data/ridership/2025-09/by_station_direction.md) |
| [`by_line_and_route.md`](src/mta_od_data/ridership/by_line_and_route.md) | line, split by route | [Sep 2025](src/mta_od_data/ridership/2025-09/by_line_and_route.md) |
| [`by_trip.md`](src/mta_od_data/ridership/by_trip.md) | train, with each train's peak load | [Sep 2025](src/mta_od_data/ridership/2025-09/by_trip.md), [Oct 2026](src/mta_od_data/ridership/2026-10/by_trip.md), and [each kind of day](src/mta_od_data/ridership/2026-10/weekday/by_trip.md) |

</details>

### Deinterlining

Deinterlining means routes no longer cross between lines at a junction.
It makes service more reliable, but takes away some riders' one-seat rides.
Two analyses count those riders under each plan, compared with today:

- **Deinterlining** covers the whole system:
  every trip, in both directions, that starts or ends at a station on the plan's routes.
  It shows who gains and who loses a one-seat ride, and at which stations.
- **One-seat rides** covers only trips from the Brooklyn side of one junction to the other side,
  wherever they end.
  It shows which destinations riders could still reach on one train,
  or on one train and a short walk.

<details open>
<summary>Table</summary>

| Where | Plans | Deinterlining | One-seat rides |
| --- | --- | --- | --- |
| DeKalb Av | ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) on 4 Av express and ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) on Brighton, or the reverse | [2025](src/mta_od_data/analyze/dekalb_deinterlining.md), [2026](src/mta_od_data/analyze/2026/dekalb_deinterlining.md) | [2025](src/mta_od_data/analyze/dekalb_one_seat_rides.md) |
| Nostrand/Rogers Junction | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) on Nostrand Av and ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) on Eastern Pkwy, or the reverse | [2025](src/mta_od_data/analyze/nostrand_deinterlining.md) | [2025](src/mta_od_data/analyze/nostrand_one_seat_rides.md) |
| Queens Blvd | ![F](/src/mta_od_data/bullets/F.svg) through 63 St and ![M](/src/mta_od_data/bullets/M.svg) through 53 St | [2025](src/mta_od_data/analyze/fm_swap_deinterlining.md) | |

</details>

### Other Analyses

<details open>
<summary>Table</summary>

| Analysis | Question | Reports |
| --- | --- | --- |
| Regional flow | What share of riders enter, leave, or stay within the Congestion Relief Zone? | [2025](src/mta_od_data/analyze/regional_flow.md) |
| Free transfers | Which transfers that require leaving the system would save riders the most time if they were free? | [Aug-Dec 2025](src/mta_od_data/analyze/free_transfers.md), [Sep 2025](src/mta_od_data/analyze/2025-09/free_transfers.md) |
| Wait times | How long do riders wait for trains? | [Aug-Dec 2025](src/mta_od_data/analyze/wait_times.md), [Sep 2025](src/mta_od_data/analyze/2025-09/wait_times.md) |
| Junctions | How many riders go through 36 St in Queens, DeKalb Av, and Nostrand Av? | [Jan-Nov 2026](src/mta_od_data/analyze/junctions.md), [Oct 2026](src/mta_od_data/analyze/2026-10/junctions.md) |

</details>

## Setup

```sh
mise install        # uv and pre-commit, pinned in mise.toml
uv sync             # Python, dependencies, and the Rust extension (needs a Rust toolchain)
pre-commit install  # the git hooks
```

Then run the command for any report, for example:

```sh
uv run mta-od-data ridership --by line
```

## Commands

Run each as `uv run mta-od-data <command>`, and add `--help` to see every option.
Commands download or build their inputs when they need them.

<details open>
<summary>Table</summary>

| Command | What it does | Details |
| --- | --- | --- |
| `ridership` | counts riders where they travel | [reports](raptor/README.md#ridership) |
| `peak-loads` | compares train loads with capacity | [reports](raptor/README.md#peak-loads) |
| `raptor` | routes OD riders onto trains | [routing](raptor/README.md#raptor) |
| `analyze` | answers deinterlining, flow, transfer, and wait questions | [analyses](src/mta_od_data/analyze/README.md) |
| `scale-od` | scales the OD data to counted station entries | [scaling](src/mta_od_data/README.md#scale-od) |
| `fetch` | downloads the data | [downloads](src/mta_od_data/README.md#fetch) |
| `build` | rebuilds checked-in files from MTA and OpenStreetMap data | [built files](src/mta_od_data/README.md#build) |
| `repin` | updates a pinned source to a newer version | [pins](src/mta_od_data/README.md#repin) |

</details>

## Development

Every committed `.md` report is generated by code,
and its `Produced by` line gives the exact command that made it.
The git hooks lint, test, and check that reports are up to date ([tests](src/mta_od_data/README.md#tests)).
See also [how the pieces fit together](src/mta_od_data/README.md#how-the-pieces-fit-together).

## Design Docs

- [`raptor/raptor_design.md`](raptor/raptor_design.md):
  how RAPTOR assigns journeys to the OD data.
- [`raptor/incremental_design.md`](raptor/incremental_design.md):
  how to reroute and recount only what a commit's change can affect.
- [`src/mta_od_data/analyze/deinterlining_design.md`](src/mta_od_data/analyze/deinterlining_design.md):
  comparing deinterlining scenarios across the whole system.
