# Ridership Compared With the National Transit Database

How our routed riders compare with what the MTA reports to the National Transit Database (NTD), from 2026-10-01 to 2026-10-31. We count 0.2% fewer unlinked trips than it does. [How to read this](#how-to-read-this).

## Unlinked Trips by Month

<details open>
<summary>Table</summary>

| Month | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| October 2026 | 224,632,047 | 224,997,012 | −0.2% |

</details>

## Average Day

<details open>
<summary>Table</summary>

| Day | Unlinked Trips | Passenger-Miles | Train-Miles |
| --- | ---: | ---: | ---: |
| All Days | 7,246,195 | 25,020,421 | 117,047 |
| Weekday | 8,182,055 | 28,446,597 | 129,935 |
| Saturday | 5,750,746 | 19,150,308 | 88,893 |
| Sunday | 3,968,275 | 13,514,092 | 81,361 |

</details>

## How to Read This

- **Unlinked trips** are rides on one train each, so a journey with a transfer has two.
- **Passenger-miles** are how far all the riders ride, and **train-miles** how far all the trains run.
- Train-miles come only from the timetable, not from any riders, so they check our GTFS and track lengths, not our routing.
- Ours include fare evaders, and leave out the Staten Island Railway, which the NTD counts separately.
- Our trains run the regular timetable, without planned work or canceled trains.
- The NTD only publishes averages by kind of day for whole years, so the "Average Day" table has nothing to compare with and shows only our numbers. Our weekday average includes holidays.
- The two aren't fully independent. The NTD's numbers, the OD data, and the fare evasion rates all come from the MTA, so they can share its mistakes.

The NTD's numbers, and where they're from, are in `ntd.json5`.

Produced by `mta-od-data ntd --month 2026-10 --markdown-out src/mta_od_data/ridership/2026-10/ntd.md`
