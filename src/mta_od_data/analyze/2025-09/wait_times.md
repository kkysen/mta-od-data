# Wait Times

This report shows how long riders wait for trains on an average weekday (22 weekdays, routed by `assign-range`). The total wait is the time from entering until leaving the train at the destination, minus riding and walking. The wait on the first platform is the time from entering until the first train leaves, minus the walk to the platform. Both use every rider's own wait, not each path's average, so the percentiles reflect how waits vary between departures. Hours are the hours when riders enter.

Riders are assumed to enter evenly over their hour, without timing their arrival to catch a train. This overstates waits where trains are infrequent (overnight and on lines with long headways), since riders there do time their arrival to the schedule.

Produced by `mta-od-data analyze wait-times --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/wait_times.md`.

## Total Wait (First Platform and Transfers)

<details open>
<summary>Table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,181,287 | 4:07 | 3:25 | 5:37 | 8:12 | 10:09 |
| AM peak (7 to 10 am) | 957,146 | 3:34 | 3:00 | 4:58 | 7:11 | 8:40 |
| PM peak (4 to 7 pm) | 1,061,831 | 3:31 | 2:58 | 4:50 | 7:01 | 8:31 |
| Overnight (midnight to 5 am) | 83,263 | 10:39 | 9:44 | 15:07 | 19:41 | 23:05 |

</details>

## Wait on the First Platform

<details open>
<summary>Table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,181,287 | 3:12 | 2:34 | 4:27 | 6:41 | 8:09 |
| AM peak (7 to 10 am) | 957,146 | 2:48 | 2:17 | 3:57 | 5:54 | 7:09 |
| PM peak (4 to 7 pm) | 1,061,831 | 2:45 | 2:15 | 3:50 | 5:47 | 7:03 |
| Overnight (midnight to 5 am) | 83,263 | 8:16 | 7:30 | 12:16 | 16:31 | 18:21 |

</details>
