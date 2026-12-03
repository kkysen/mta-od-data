# Wait times

How long riders wait for trains on an average weekday (103 weekdays, as `assign-range` routes them), in all and on the first platform alone: from entering until leaving the train at the destination, less riding and walking, and from entering, less the walk to it, until the first train. Every rider's wait, not each path's mean, so the percentiles count how waits spread between departures. Hours are when riders enter.

Riders are taken to enter evenly over their hour, not timing their arrival for a train. That overstates waits where trains are infrequent, overnight and on lines with long headways, since riders there time their arrival to the schedule.

Produced by `mta-od-data analyze wait-times --markdown-out src/mta_od_data/analyze/wait_times.md`.

## Total wait (first platform and transfers)

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,054,991 | 4:07 | 3:24 | 5:37 | 8:11 | 10:08 |
| AM peak (7 to 10 am) | 893,836 | 3:35 | 3:01 | 4:59 | 7:13 | 8:41 |
| PM peak (4 to 7 pm) | 1,029,401 | 3:30 | 2:58 | 4:49 | 7:00 | 8:30 |
| Overnight (midnight to 5 am) | 82,474 | 10:38 | 9:42 | 15:06 | 19:41 | 23:07 |

## Wait on the first platform

| Period | Riders a day | Mean | Median | P75 | P90 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All day | 4,054,991 | 3:12 | 2:34 | 4:27 | 6:41 | 8:07 |
| AM peak (7 to 10 am) | 893,836 | 2:48 | 2:17 | 3:58 | 5:55 | 7:10 |
| PM peak (4 to 7 pm) | 1,029,401 | 2:44 | 2:14 | 3:49 | 5:46 | 7:02 |
| Overnight (midnight to 5 am) | 82,474 | 8:15 | 7:29 | 12:13 | 16:30 | 18:20 |
