# Wait times

How long riders wait for trains on an average weekday (103 weekdays, as `assign-range` routes them), in all and on the first platform alone: from entering until leaving the train at the destination, less riding and walking, and from entering, less the walk to it, until the first train. Every rider's wait, not each path's mean, so the percentiles count how waits spread between departures. Hours are when riders enter.

Riders are taken to enter evenly over their hour, not timing their arrival for a train. That overstates waits where trains are infrequent, overnight and on lines with long headways, since riders there time their arrival to the schedule.

Produced by `mta-od-data analyze wait-times --markdown-out src/mta_od_data/analyze/wait_times.md`.

## Total wait (first platform and transfers)

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,054,991 | 4:07 | 3:25 | 5:37 | 8:12 | 10:08 |
| AM peak (7 to 10 am) | 893,836 | 3:35 | 3:01 | 5:00 | 7:13 | 8:41 |
| PM peak (4 to 7 pm) | 1,029,401 | 3:30 | 2:58 | 4:50 | 7:01 | 8:31 |
| Overnight (midnight to 5 am) | 82,474 | 10:39 | 9:43 | 15:07 | 19:42 | 23:08 |

## Wait on the first platform

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,054,991 | 3:12 | 2:34 | 4:27 | 6:41 | 8:08 |
| AM peak (7 to 10 am) | 893,836 | 2:49 | 2:18 | 3:58 | 5:55 | 7:10 |
| PM peak (4 to 7 pm) | 1,029,401 | 2:44 | 2:14 | 3:49 | 5:47 | 7:03 |
| Overnight (midnight to 5 am) | 82,474 | 8:15 | 7:29 | 12:14 | 16:30 | 18:21 |
