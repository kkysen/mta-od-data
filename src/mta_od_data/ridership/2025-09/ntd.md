# Ridership Compared With the National Transit Database

How our routed riders compare with what the MTA reports to the National Transit Database (NTD), from 2025-09-01 to 2025-09-30. We count 0.5% more unlinked trips than it does. [How to read this](#how-to-read-this).

## Unlinked Trips by Month

<details open>
<summary>Table</summary>

| Month | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| September 2025 | 203,434,875 | 202,495,480 | +0.5% |

</details>

## Average Day

<details open>
<summary>Table</summary>

| Day | Unlinked Trips | Passenger-Miles | Train-Miles |
| --- | ---: | ---: | ---: |
| All Days | 6,781,162 | 23,764,296 | 116,568 |
| Weekday | 7,604,243 | 26,706,914 | 128,090 |
| Saturday | 5,150,189 | 17,676,222 | 88,648 |
| Sunday | 3,885,193 | 13,667,972 | 81,120 |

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

Produced by `mta-od-data ntd --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/ntd.md`
