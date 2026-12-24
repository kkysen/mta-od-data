# Wait Times

How long riders wait for trains on an average weekday (22 weekdays, as `assign-range` routes them), in all and on the first platform alone: from entering until leaving the train at the destination, less riding and walking, and from entering, less the walk to it, until the first train. Every rider's wait, not each path's mean, so the percentiles count how waits spread between departures. Hours are when riders enter.

Riders are taken to enter evenly over their hour, not timing their arrival for a train. That overstates waits where trains are infrequent, overnight and on lines with long headways, since riders there time their arrival to the schedule.

Produced by `mta-od-data analyze wait-times --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/wait_times.md`.

## Total wait (first platform and transfers)

<details open>
<summary>The table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,181,287 | 4:07 | 3:25 | 5:37 | 8:12 | 10:09 |
| AM peak (7 to 10 am) | 957,146 | 3:34 | 3:00 | 4:58 | 7:11 | 8:40 |
| PM peak (4 to 7 pm) | 1,061,831 | 3:31 | 2:58 | 4:50 | 7:01 | 8:31 |
| Overnight (midnight to 5 am) | 83,263 | 10:39 | 9:44 | 15:07 | 19:41 | 23:05 |

</details>

## Wait on the first platform

<details open>
<summary>The table</summary>

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,181,287 | 3:12 | 2:34 | 4:27 | 6:41 | 8:09 |
| AM peak (7 to 10 am) | 957,146 | 2:48 | 2:17 | 3:57 | 5:54 | 7:09 |
| PM peak (4 to 7 pm) | 1,061,831 | 2:45 | 2:15 | 3:50 | 5:47 | 7:03 |
| Overnight (midnight to 5 am) | 83,263 | 8:16 | 7:30 | 12:16 | 16:31 | 18:21 |

</details>
