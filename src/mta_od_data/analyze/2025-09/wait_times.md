# Wait Times

How long riders wait for trains on an average weekday (2025-09-01 to 2025-09-30). Riders are assumed not to time their arrival, which overstates waits where trains are infrequent. [How to read this](#how-to-read-this).

## Total Wait (First Platform and Transfers)

<details open>
<summary>Table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,181,287 | 4:10 | 3:27 | 5:41 | 8:17 | 10:15 |
| AM peak (7 to 10 am) | 957,146 | 3:36 | 3:02 | 5:01 | 7:15 | 8:45 |
| PM peak (4 to 7 pm) | 1,061,831 | 3:33 | 3:01 | 4:54 | 7:06 | 8:36 |
| Overnight (midnight to 5 am) | 83,263 | 10:40 | 9:46 | 15:09 | 19:42 | 23:08 |

</details>

## Wait on the First Platform

<details open>
<summary>Table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,181,287 | 3:12 | 2:34 | 4:27 | 6:41 | 8:08 |
| AM peak (7 to 10 am) | 957,146 | 2:48 | 2:17 | 3:57 | 5:54 | 7:09 |
| PM peak (4 to 7 pm) | 1,061,831 | 2:44 | 2:14 | 3:49 | 5:46 | 7:02 |
| Overnight (midnight to 5 am) | 83,263 | 8:15 | 7:30 | 12:15 | 16:31 | 18:21 |

</details>

## How to Read This

- **Total wait**: time from entering until leaving the train at the destination, minus riding and walking.
- **Wait on the first platform**: time from entering until the first train leaves, minus the walk to the platform.
- **`Period`**: the hours when riders enter.
- **`P75`**, **`P90`**, **`P95`**: the wait that 75%, 90%, or 95% of riders don't exceed.

Routed by `assign-range` over 22 weekdays. Percentiles use every rider's own wait, not each path's average, so they reflect how waits vary between departures.

Riders are assumed to enter evenly over their hour. Where trains are infrequent (overnight and on lines with long headways), riders do time their arrival to the schedule.

Produced by `mta-od-data analyze wait-times --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/wait_times.md`.
