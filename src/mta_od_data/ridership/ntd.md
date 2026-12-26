# Ridership Compared With the National Transit Database

How our routed riders compare with what the MTA reports to the National Transit Database (NTD), from 2025-08-11 to 2025-12-31. We count 0.2% more unlinked trips than it does. [How to read this](#how-to-read-this).

## Unlinked Trips by Month

<details open>
<summary>Table</summary>

| Month | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| September 2025 | 203,434,875 | 202,495,480 | +0.5% |
| October 2025 | 210,793,221 | 211,953,701 | −0.5% |
| November 2025 | 193,008,756 | 192,922,925 | +0.0% |
| December 2025 | 201,933,983 | 200,497,987 | +0.7% |

</details>

## How to Read This

- **Unlinked trips** are rides on one train each, so a journey with a transfer has two.
- **Passenger-miles** are how far all the riders ride, and **train-miles** how far all the trains run.
- Train-miles come only from the timetable, not from any riders, so they check our GTFS and track lengths, not our routing.
- Ours include fare evaders, and leave out the Staten Island Railway, which the NTD counts separately.
- Our trains run the regular timetable, without planned work or canceled trains.
- The two aren't fully independent. The NTD's numbers, the OD data, and the fare evasion rates all come from the MTA, so they can share its mistakes.

The NTD's numbers, and where they're from, are in `ntd.json5`.

Produced by `mta-od-data ntd --markdown-out src/mta_od_data/ridership/ntd.md`
