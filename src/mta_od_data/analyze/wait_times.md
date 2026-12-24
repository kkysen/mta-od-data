# Wait Times

How long riders wait for trains on an average weekday (2025-08-11 to 2025-12-31). Riders are assumed not to time their arrival, which overstates waits where trains are infrequent. [How to read this](#how-to-read-this).

## Total Wait (First Platform and Transfers)

<details open>
<summary>Table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,054,991 | 4:07 | 3:25 | 5:37 | 8:11 | 10:08 |
| AM peak (7 to 10 am) | 893,836 | 3:35 | 3:01 | 5:00 | 7:13 | 8:41 |
| PM peak (4 to 7 pm) | 1,029,401 | 3:30 | 2:58 | 4:50 | 7:01 | 8:30 |
| Overnight (midnight to 5 am) | 82,474 | 10:38 | 9:43 | 15:06 | 19:41 | 23:06 |

</details>

## Wait on the First Platform

<details open>
<summary>Table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,054,991 | 3:12 | 2:34 | 4:27 | 6:41 | 8:08 |
| AM peak (7 to 10 am) | 893,836 | 2:49 | 2:18 | 3:58 | 5:55 | 7:10 |
| PM peak (4 to 7 pm) | 1,029,401 | 2:44 | 2:14 | 3:49 | 5:46 | 7:03 |
| Overnight (midnight to 5 am) | 82,474 | 8:15 | 7:29 | 12:14 | 16:30 | 18:21 |

</details>

## How to Read This

- **Total wait**: time from entering until leaving the train at the destination, minus riding and walking.
- **Wait on the first platform**: time from entering until the first train leaves, minus the walk to the platform.
- **`Period`**: the hours when riders enter.
- **`P75`**, **`P90`**, **`P95`**: the wait that 75%, 90%, or 95% of riders don't exceed.

Routed by `assign-range` over 103 weekdays. Percentiles use every rider's own wait, not each path's average, so they reflect how waits vary between departures.

Riders are assumed to enter evenly over their hour. Where trains are infrequent (overnight and on lines with long headways), riders do time their arrival to the schedule.

Produced by `mta-od-data analyze wait-times --markdown-out src/mta_od_data/analyze/wait_times.md`.
