# Wait Times

How long riders wait for trains on an average weekday (2025-08-11 to 2025-12-31). Riders are assumed not to time their arrival, which overstates waits where trains are infrequent. [How to read this](#how-to-read-this).

## Total Wait (First Platform and Transfers)

<details open>
<summary>Table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,054,991 | 4:10 | 3:27 | 5:41 | 8:16 | 10:14 |
| AM peak (7 to 10 am) | 893,836 | 3:38 | 3:03 | 5:03 | 7:17 | 8:46 |
| PM peak (4 to 7 pm) | 1,029,401 | 3:33 | 3:00 | 4:53 | 7:05 | 8:35 |
| Overnight (midnight to 5 am) | 82,474 | 10:40 | 9:44 | 15:08 | 19:43 | 23:09 |

</details>

## Wait on the First Platform

<details open>
<summary>Table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,054,991 | 3:12 | 2:34 | 4:26 | 6:40 | 8:07 |
| AM peak (7 to 10 am) | 893,836 | 2:49 | 2:18 | 3:58 | 5:55 | 7:10 |
| PM peak (4 to 7 pm) | 1,029,401 | 2:44 | 2:14 | 3:48 | 5:46 | 7:02 |
| Overnight (midnight to 5 am) | 82,474 | 8:14 | 7:28 | 12:13 | 16:29 | 18:20 |

</details>

## How to Read This

- **Total wait**: time from entering until leaving the train at the destination, minus riding and walking.
- **Wait on the first platform**: time from entering until the first train leaves, minus the walk to the platform.
- **`Period`**: the hours when riders enter.
- **`P75`**, **`P90`**, **`P95`**: the wait that 75%, 90%, or 95% of riders don't exceed.

Routed by `assign-range` over 103 weekdays. Percentiles use every rider's own wait, not each path's average, so they reflect how waits vary between departures.

Riders are assumed to enter evenly over their hour. Where trains are infrequent (overnight and on lines with long headways), riders do time their arrival to the schedule.

Produced by `mta-od-data analyze wait-times --markdown-out src/mta_od_data/analyze/wait_times.md`.
