# Free Transfers That Require Leaving the System

This report shows which transfers that require leaving the system would save riders the most time if they were free, on an average weekday (103 weekdays, routed by `assign-range`). It compares two routings. One is today's, where the only free transfers that require leaving the system are between Lexington Av/59 St and 63 St, and between Junius St and Livonia Av. The other makes every walk between station complexes on the streets free (out one entrance and in another), all at once.

A path is one way of making a trip between an origin and a destination. The time a path saves is today's average journey time for that origin-destination (OD) row minus the path's own journey time, both from entering the system to leaving the train. That saving is split evenly between the transfers that require leaving the system that the path makes. Two transfers that serve the same riders split those riders, so either one alone would save more than its share here. Transfers between stations within a complex take the fixed times in `transfers.txt`, mostly 3:00, until the MTA publishes pathways. See `free_transfers_compute.py` for details.

Produced by `mta-od-data analyze free-transfers --markdown-out src/mta_od_data/analyze/free_transfers.md`.

## Summary

<details open>
<summary>Table</summary>

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,054,989 |
| Riders making a free transfer that requires leaving the system | (6.4%) 260,420 |
| Rider time saved a day (h:mm) | 10,762:28 |
| By riders making a free transfer | 7,299:40 |
| By other riders, who change paths (not attributed to a transfer) | 3,462:48 |
| Time saved per rider making a free transfer | 1:41 |

</details>

## 50 Transfers Saving the Most

`Each way` counts riders in each direction: first from the complex named first under `Transfer` to the other, then the reverse.

<details open>
<summary>Table</summary>

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (![G](/src/mta_od_data/bullets/G.svg)) ↔ Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 5:59 | 11,978 | 5,672 / 6,307 | 715:29 | 3:35 |
| 2 | Broadway (![G](/src/mta_od_data/bullets/G.svg)) ↔ Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 4:40 | 6,624 | 3,045 / 3,579 | 635:09 | 5:45 |
| 3 | Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) ↔ Broadway (![G](/src/mta_od_data/bullets/G.svg)) | 4:38 | 5,041 | 1,268 / 3,773 | 563:57 | 6:43 |
| 4 | Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) ↔ Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8:02 | 2,981 | 1,412 / 1,569 | 430:42 | 8:40 |
| 5 | Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) ↔ Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 3:56 | 7,762 | 4,658 / 3,104 | 378:52 | 2:56 |
| 6 | Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)) ↔ Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9:33 | 1,452 | 800 / 653 | 339:37 | 14:02 |
| 7 | 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg) ![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 5:50 | 10,904 | 5,446 / 5,457 | 308:16 | 1:42 |
| 8 | 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) ↔ 50 St (![1](/src/mta_od_data/bullets/1.svg)) | 3:12 | 11,648 | 7,215 / 4,433 | 242:30 | 1:15 |
| 9 | 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 3:49 | 10,764 | 5,745 / 5,018 | 228:41 | 1:16 |
| 10 | Chambers St/WTC/Park Pl/Cortlandt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 2:11 | 9,518 | 4,259 / 5,260 | 218:28 | 1:23 |
| 11 | 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 7:46 | 1,926 | 843 / 1,083 | 197:06 | 6:08 |
| 12 | Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) ↔ Chambers St/WTC/Park Pl/Cortlandt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 3:18 | 6,734 | 4,797 / 1,937 | 191:06 | 1:42 |
| 13 | Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) ↔ Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 6:03 | 5,377 | 2,691 / 2,686 | 173:40 | 1:56 |
| 14 | 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 5:37 | 2,149 | 1,031 / 1,118 | 169:26 | 4:44 |
| 15 | 145 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 145 St (![1](/src/mta_od_data/bullets/1.svg)) | 8:09 | 4,253 | 2,252 / 2,001 | 167:55 | 2:22 |
| 16 | Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 4:55 | 5,914 | 3,359 / 2,556 | 160:50 | 1:38 |
| 17 | 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 9:43 | 1,874 | 832 / 1,043 | 138:41 | 4:26 |
| 18 | 116 St (![6](/src/mta_od_data/bullets/6.svg)) ↔ 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 10:56 | 2,399 | 885 / 1,514 | 126:24 | 3:10 |
| 19 | Longwood Av (![6](/src/mta_od_data/bullets/6.svg)) ↔ Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8:40 | 1,003 | 555 / 448 | 124:31 | 7:27 |
| 20 | Rector St (![1](/src/mta_od_data/bullets/1.svg)) ↔ Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 3:13 | 4,068 | 2,037 / 2,031 | 119:26 | 1:46 |
| 21 | Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Bedford Park Blvd (![4](/src/mta_od_data/bullets/4.svg)) | 5:03 | 1,339 | 526 / 814 | 118:20 | 5:18 |
| 22 | 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) ↔ 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 7:23 | 2,028 | 1,495 / 533 | 111:50 | 3:18 |
| 23 | Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) ↔ Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 3:18 | 4,618 | 2,440 / 2,178 | 102:11 | 1:20 |
| 24 | Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)) | 5:13 | 1,113 | 490 / 623 | 92:36 | 4:59 |
| 25 | Flushing Av (![G](/src/mta_od_data/bullets/G.svg)) ↔ Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 8:51 | 820 | 75 / 745 | 86:00 | 6:18 |
| 26 | 110 St (![6](/src/mta_od_data/bullets/6.svg)) ↔ 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 11:57 | 1,771 | 868 / 903 | 81:09 | 2:45 |
| 27 | 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) ↔ 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 11:24 | 1,724 | 1,098 / 626 | 79:31 | 2:46 |
| 28 | 110 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 8:48 | 748 | 494 / 254 | 79:25 | 6:22 |
| 29 | Fulton St (![G](/src/mta_od_data/bullets/G.svg)) ↔ Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 6:59 | 1,194 | 817 / 377 | 79:13 | 3:59 |
| 30 | Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)) | 5:25 | 734 | 283 / 451 | 76:17 | 6:14 |
| 31 | Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) ↔ Canal St (![1](/src/mta_od_data/bullets/1.svg)) | 3:22 | 2,238 | 1,315 / 924 | 74:14 | 1:59 |
| 32 | Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) ↔ Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9:51 | 314 | 224 / 90 | 73:28 | 14:03 |
| 33 | Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) ↔ DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 6:31 | 5,226 | 2,925 / 2,301 | 69:20 | 0:48 |
| 34 | Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) ↔ Metropolitan Av/Lorimer St (![G](/src/mta_od_data/bullets/G.svg) ![L](/src/mta_od_data/bullets/L.svg)) | 9:59 | 1,168 | 531 / 637 | 68:42 | 3:32 |
| 35 | 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 9:52 | 1,533 | 709 / 824 | 66:06 | 2:35 |
| 36 | Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ Broadway-Lafayette St/Bleecker St (![6](/src/mta_od_data/bullets/6.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 3:34 | 4,322 | 2,038 / 2,283 | 63:35 | 0:53 |
| 37 | Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 2:29 | 1,631 | 907 / 724 | 56:57 | 2:06 |
| 38 | 145 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 145 St (![3](/src/mta_od_data/bullets/3.svg)) | 11:33 | 470 | 296 / 174 | 52:23 | 6:41 |
| 39 | Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) ↔ Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 7:17 | 1,268 | 561 / 707 | 51:53 | 2:27 |
| 40 | Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) ↔ Jamaica Center (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 9:44 | 743 | 394 / 349 | 51:34 | 4:10 |
| 41 | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ 50 St (![1](/src/mta_od_data/bullets/1.svg)) | 2:44 | 6,533 | 2,885 / 3,648 | 49:44 | 0:27 |
| 42 | Borough Hall/Court St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 5:25 | 4,076 | 2,057 / 2,019 | 49:20 | 0:44 |
| 43 | 96 St (![6](/src/mta_od_data/bullets/6.svg)) ↔ 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 6:39 | 1,069 | 956 / 113 | 49:05 | 2:45 |
| 44 | Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)) ↔ Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 8:35 | 1,173 | 576 / 596 | 48:12 | 2:28 |
| 45 | 57 St (![M](/src/mta_od_data/bullets/M.svg)) ↔ 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg) ![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 8:49 | 2,747 | 1,662 / 1,086 | 45:45 | 1:00 |
| 46 | Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ Franklin Av (![C](/src/mta_od_data/bullets/C.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 6:55 | 1,046 | 435 / 610 | 45:31 | 2:37 |
| 47 | City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ Chambers St/WTC/Park Pl/Cortlandt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 3:11 | 2,280 | 1,422 / 858 | 41:45 | 1:06 |
| 48 | Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Burnside Av (![4](/src/mta_od_data/bullets/4.svg)) | 7:07 | 762 | 473 / 289 | 40:23 | 3:11 |
| 49 | 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) ↔ 23 St (![1](/src/mta_od_data/bullets/1.svg)) | 4:27 | 1,686 | 733 / 953 | 38:32 | 1:22 |
| 50 | 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ 103 St (![1](/src/mta_od_data/bullets/1.svg)) | 10:25 | 604 | 235 / 369 | 37:21 | 3:43 |

</details>

## 50 Complexes Where Transfers Change the Most

How many riders change trains at each complex, today and with free walks. Each change from one train to the next counts once at the complex where the rider gets off and once at the complex where they get on, or only once if those are the same. Riders Transferring in `mta-od-data ridership` counts changes the same way. Unlike it, this table covers only the riders above, as routed, without fare evaders, and it uses only the MTA's station complexes, not combined ones like Times Sq's.

<details open>
<summary>Table</summary>

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![7](/src/mta_od_data/bullets/7.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![S](/src/mta_od_data/bullets/S.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 275,333 | 217,906 | -57,427 |
| 2 | 50 St (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 22,596 | +22,596 |
| 3 | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 10,563 | 32,217 | +21,654 |
| 4 | Fulton St (![G](/src/mta_od_data/bullets/G.svg)) | 0 | 14,685 | +14,685 |
| 5 | Chambers St/WTC/Park Pl/Cortlandt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 12,224 | 26,103 | +13,879 |
| 6 | 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![L](/src/mta_od_data/bullets/L.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 208,466 | 194,847 | -13,620 |
| 7 | 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 6,716 | 19,852 | +13,137 |
| 8 | Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 0 | 12,895 | +12,895 |
| 9 | Broadway (![G](/src/mta_od_data/bullets/G.svg)) | 0 | 12,202 | +12,202 |
| 10 | 42 St-Bryant Pk/5 Av (![7](/src/mta_od_data/bullets/7.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 47,840 | 36,506 | -11,334 |
| 11 | 14 St/6 Av (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![F](/src/mta_od_data/bullets/F.svg) ![L](/src/mta_od_data/bullets/L.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 72,688 | 61,681 | -11,007 |
| 12 | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 79 | 10,210 | +10,131 |
| 13 | Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 30,071 | 40,020 | +9,949 |
| 14 | 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 21,973 | 13,412 | -8,561 |
| 15 | 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 42,422 | 50,791 | +8,370 |
| 16 | 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 32,051 | 23,906 | -8,145 |
| 17 | Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 67,397 | 59,689 | -7,708 |
| 18 | Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 101 | 7,649 | +7,547 |
| 19 | Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![7](/src/mta_od_data/bullets/7.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 121,959 | 114,805 | -7,154 |
| 20 | Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) | 0 | 7,014 | +7,014 |
| 21 | Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 64,200 | 57,200 | -7,000 |
| 22 | 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 59,466 | 52,505 | -6,961 |
| 23 | Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 0 | 6,358 | +6,358 |
| 24 | 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 19,326 | 13,003 | -6,323 |
| 25 | Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 23 | 6,242 | +6,218 |
| 26 | Lexington Av/59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 95,506 | 89,404 | -6,102 |
| 27 | Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 5,959 | +5,959 |
| 28 | Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 2,465 | 8,225 | +5,761 |
| 29 | Rector St (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 5,343 | +5,343 |
| 30 | 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 18,840 | 13,743 | -5,097 |
| 31 | Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 15,597 | 20,618 | +5,021 |
| 32 | Brooklyn Bridge-City Hall/Chambers St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 12,235 | 17,190 | +4,955 |
| 33 | 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 2,777 | 7,683 | +4,906 |
| 34 | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 26,785 | 31,647 | +4,862 |
| 35 | Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 52,995 | 57,820 | +4,825 |
| 36 | 23 St (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 4,760 | +4,760 |
| 37 | Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 107,449 | 112,104 | +4,655 |
| 38 | Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8,698 | 13,342 | +4,644 |
| 39 | Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 6 | 4,540 | +4,535 |
| 40 | City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 0 | 4,298 | +4,298 |
| 41 | 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 56 | 4,346 | +4,290 |
| 42 | 145 St (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 4,253 | +4,253 |
| 43 | 57 St (![M](/src/mta_od_data/bullets/M.svg)) | 244 | 4,306 | +4,062 |
| 44 | W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 73,464 | 77,316 | +3,852 |
| 45 | Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 15,474 | 11,735 | -3,739 |
| 46 | Jackson Hts-Roosevelt Av/74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 135,880 | 132,352 | -3,528 |
| 47 | Franklin Av/Botanic Garden (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 23,182 | 19,665 | -3,516 |
| 48 | Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 57,327 | 53,847 | -3,480 |
| 49 | Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg) ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 17,340 | 13,880 | -3,460 |
| 50 | Court Sq-23 St (![7](/src/mta_od_data/bullets/7.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 51,488 | 54,913 | +3,425 |

</details>
