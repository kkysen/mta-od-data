# Wait times

How long riders wait for trains on an average weekday (22 weekdays, as `assign-range` routes them), in all and on the first platform alone: from entering until leaving the train at the destination, less riding and walking, and from entering, less the walk to it, until the first train. Every rider's wait, not each path's mean, so the percentiles count how waits spread between departures. Hours are when riders enter.

Riders are taken to enter evenly over their hour, not timing their arrival for a train. That overstates waits where trains are infrequent, overnight and on lines with long headways, since riders there time their arrival to the schedule.

Produced by `mta-od-data analyze wait-times --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/wait_times.md`.

## Total wait (first platform and transfers)

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,181,287 | 4:07 | 3:24 | 5:37 | 8:11 | 10:08 |
| AM peak (7 to 10 am) | 957,146 | 3:34 | 3:00 | 4:58 | 7:10 | 8:39 |
| PM peak (4 to 7 pm) | 1,061,831 | 3:30 | 2:58 | 4:50 | 7:01 | 8:31 |
| Overnight (midnight to 5 am) | 83,263 | 10:38 | 9:43 | 15:06 | 19:40 | 23:04 |

## Wait on the first platform

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,181,287 | 3:12 | 2:34 | 4:27 | 6:41 | 8:09 |
| AM peak (7 to 10 am) | 957,146 | 2:48 | 2:17 | 3:57 | 5:53 | 7:08 |
| PM peak (4 to 7 pm) | 1,061,831 | 2:44 | 2:14 | 3:50 | 5:46 | 7:02 |
| Overnight (midnight to 5 am) | 83,263 | 8:16 | 7:30 | 12:15 | 16:31 | 18:21 |
