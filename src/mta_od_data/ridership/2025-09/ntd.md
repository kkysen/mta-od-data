# Ridership Compared With the National Transit Database

How our routed riders compare with what the MTA reports to the National Transit Database (NTD), from 2025-09-01 to 2025-09-30. We count 0.5% more unlinked trips than it does. [How to read this](#how-to-read-this).

## Unlinked Trips by Month

<details open>
<summary>Table</summary>

| Month | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| September 2025 | 203,434,875 | 202,495,480 | +0.5% |

</details>

## How to Read This

- **Unlinked trips** are rides on one train each, so a journey with a transfer has two.
- **Passenger-miles** are how far all the riders ride, and **train-miles** how far all the trains run.
- Train-miles come only from the timetable, not from any riders, so they check our GTFS and track lengths, not our routing.
- Ours include fare evaders, and leave out the Staten Island Railway, which the NTD counts separately.
- Our trains run the regular timetable, without planned work or canceled trains.
- The two aren't fully independent. The NTD's numbers, the OD data, and the fare evasion rates all come from the MTA, so they can share its mistakes.

The NTD's numbers, and where they're from, are in `ntd.json5`.

Produced by `mta-od-data ntd --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/ntd.md`
