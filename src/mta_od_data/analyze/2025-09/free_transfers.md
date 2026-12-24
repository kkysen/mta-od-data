# Free Transfers That Require Leaving the System

This report shows which transfers that require leaving the system would save riders the most time if they were free, on an average weekday (22 weekdays, routed by `assign-range`). It compares two routings. One is today's, where the only free transfers that require leaving the system are between Lexington Av/59 St and 63 St, and between Junius St and Livonia Av. The other makes every walk between station complexes on the streets free (out one entrance and in another), all at once.

A path is one way of making a trip between an origin and a destination. The time a path saves is today's average journey time for that origin-destination (OD) row minus the path's own journey time, both from entering the system to leaving the train. That saving is split evenly between the transfers that require leaving the system that the path makes. Two transfers that serve the same riders split those riders, so either one alone would save more than its share here. Transfers between stations within a complex take the fixed times in `transfers.txt`, mostly 3:00, until the MTA publishes pathways. See `free_transfers_compute.py` for details.

Produced by `mta-od-data analyze free-transfers --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/free_transfers.md`.

## Summary

<details open>
<summary>Table</summary>

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,181,290 |
| Riders making a free transfer that requires leaving the system | (6.3%) 264,143 |
| Rider time saved a day (h:mm) | 10,980:41 |
| By riders making a free transfer | 7,487:45 |
| By other riders, who change paths (not attributed to a transfer) | 3,492:56 |
| Time saved per rider making a free transfer | 1:42 |

</details>

## 50 Transfers Saving the Most

`Each way` counts riders in each direction: first from the complex named first under `Transfer` to the other, then the reverse.

<details open>
<summary>Table</summary>

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (![G](/src/mta_od_data/bullets/G.svg)) ↔ Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 5:59 | 12,411 | 5,839 / 6,572 | 745:44 | 3:36 |
| 2 | Broadway (![G](/src/mta_od_data/bullets/G.svg)) ↔ Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 4:40 | 6,833 | 3,205 / 3,628 | 655:18 | 5:45 |
| 3 | Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) ↔ Broadway (![G](/src/mta_od_data/bullets/G.svg)) | 4:38 | 5,204 | 1,315 / 3,890 | 580:58 | 6:42 |
| 4 | Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) ↔ Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8:02 | 3,167 | 1,470 / 1,698 | 445:32 | 8:26 |
| 5 | Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) ↔ Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 3:56 | 8,137 | 4,830 / 3,307 | 387:23 | 2:51 |
| 6 | Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)) ↔ Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9:33 | 1,530 | 845 / 685 | 368:02 | 14:26 |
| 7 | 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg) ![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 5:50 | 11,174 | 5,554 / 5,620 | 314:51 | 1:41 |
| 8 | 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) ↔ 50 St (![1](/src/mta_od_data/bullets/1.svg)) | 3:12 | 11,853 | 7,392 / 4,461 | 246:06 | 1:15 |
| 9 | Chambers St/WTC/Park Pl/Cortlandt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 2:11 | 9,588 | 4,373 / 5,216 | 218:59 | 1:22 |
| 10 | 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 3:49 | 10,130 | 5,459 / 4,671 | 215:08 | 1:16 |
| 11 | 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 7:46 | 2,073 | 920 / 1,153 | 206:09 | 5:58 |
| 12 | Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) ↔ Chambers St/WTC/Park Pl/Cortlandt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 3:18 | 6,847 | 4,932 / 1,916 | 193:06 | 1:42 |
| 13 | 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 5:37 | 2,340 | 1,109 / 1,231 | 181:13 | 4:39 |
| 14 | 145 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 145 St (![1](/src/mta_od_data/bullets/1.svg)) | 8:09 | 4,460 | 2,378 / 2,082 | 178:05 | 2:24 |
| 15 | Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) ↔ Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 6:03 | 5,662 | 2,840 / 2,822 | 175:30 | 1:52 |
| 16 | Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 4:55 | 5,832 | 3,385 / 2,446 | 160:19 | 1:39 |
| 17 | 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 9:43 | 1,877 | 804 / 1,073 | 136:53 | 4:23 |
| 18 | Longwood Av (![6](/src/mta_od_data/bullets/6.svg)) ↔ Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8:40 | 1,058 | 594 / 464 | 132:53 | 7:32 |
| 19 | 116 St (![6](/src/mta_od_data/bullets/6.svg)) ↔ 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 10:56 | 2,396 | 910 / 1,486 | 126:43 | 3:10 |
| 20 | Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Bedford Park Blvd (![4](/src/mta_od_data/bullets/4.svg)) | 5:03 | 1,373 | 545 / 828 | 120:30 | 5:16 |
| 21 | Rector St (![1](/src/mta_od_data/bullets/1.svg)) ↔ Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 3:13 | 4,102 | 2,018 / 2,084 | 119:32 | 1:45 |
| 22 | 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) ↔ 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 7:23 | 2,167 | 1,607 / 559 | 117:24 | 3:15 |
| 23 | Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) ↔ Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 3:18 | 4,692 | 2,445 / 2,248 | 100:06 | 1:17 |
| 24 | Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)) | 5:13 | 1,125 | 455 / 670 | 94:16 | 5:02 |
| 25 | Flushing Av (![G](/src/mta_od_data/bullets/G.svg)) ↔ Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 8:51 | 847 | 76 / 772 | 89:09 | 6:19 |
| 26 | 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) ↔ 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 11:24 | 1,831 | 1,155 / 676 | 83:15 | 2:44 |
| 27 | Fulton St (![G](/src/mta_od_data/bullets/G.svg)) ↔ Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 6:59 | 1,245 | 851 / 393 | 82:39 | 3:59 |
| 28 | Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)) | 5:25 | 788 | 303 / 485 | 81:54 | 6:14 |
| 29 | 110 St (![6](/src/mta_od_data/bullets/6.svg)) ↔ 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 11:57 | 1,773 | 857 / 916 | 80:47 | 2:44 |
| 30 | Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) ↔ Canal St (![1](/src/mta_od_data/bullets/1.svg)) | 3:22 | 2,415 | 1,499 / 916 | 75:51 | 1:53 |
| 31 | 110 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 8:48 | 734 | 496 / 238 | 74:39 | 6:06 |
| 32 | Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) ↔ Metropolitan Av/Lorimer St (![G](/src/mta_od_data/bullets/G.svg) ![L](/src/mta_od_data/bullets/L.svg)) | 9:59 | 1,223 | 545 / 678 | 70:43 | 3:28 |
| 33 | Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) ↔ Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9:51 | 313 | 223 / 91 | 70:26 | 13:29 |
| 34 | Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) ↔ DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 6:31 | 5,345 | 2,897 / 2,448 | 66:37 | 0:45 |
| 35 | Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ Broadway-Lafayette St/Bleecker St (![6](/src/mta_od_data/bullets/6.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 3:34 | 4,304 | 2,013 / 2,291 | 64:15 | 0:54 |
| 36 | 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 9:52 | 1,534 | 691 / 843 | 63:46 | 2:30 |
| 37 | 57 St (![M](/src/mta_od_data/bullets/M.svg)) ↔ 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg) ![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 8:49 | 3,075 | 1,934 / 1,142 | 58:44 | 1:09 |
| 38 | Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 2:29 | 1,634 | 876 / 758 | 56:07 | 2:04 |
| 39 | 145 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 145 St (![3](/src/mta_od_data/bullets/3.svg)) | 11:33 | 499 | 318 / 181 | 55:42 | 6:41 |
| 40 | Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) ↔ Jamaica Center (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 9:44 | 771 | 414 / 357 | 53:23 | 4:09 |
| 41 | Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) ↔ Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 7:17 | 1,297 | 549 / 748 | 51:03 | 2:22 |
| 42 | 96 St (![6](/src/mta_od_data/bullets/6.svg)) ↔ 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 6:39 | 1,095 | 986 / 109 | 50:56 | 2:47 |
| 43 | Borough Hall/Court St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 5:25 | 4,173 | 2,055 / 2,118 | 50:40 | 0:44 |
| 44 | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ 50 St (![1](/src/mta_od_data/bullets/1.svg)) | 2:44 | 6,589 | 2,939 / 3,650 | 48:55 | 0:27 |
| 45 | Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)) ↔ Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 8:35 | 1,258 | 626 / 632 | 48:14 | 2:18 |
| 46 | Dyckman St (![A](/src/mta_od_data/bullets/A.svg)) ↔ Dyckman St (![1](/src/mta_od_data/bullets/1.svg)) | 7:53 | 592 | 262 / 330 | 44:39 | 4:31 |
| 47 | Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Burnside Av (![4](/src/mta_od_data/bullets/4.svg)) | 7:07 | 800 | 508 / 292 | 43:38 | 3:16 |
| 48 | Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ Franklin Av (![C](/src/mta_od_data/bullets/C.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 6:55 | 1,097 | 412 / 685 | 42:46 | 2:20 |
| 49 | City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) ↔ Chambers St/WTC/Park Pl/Cortlandt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 3:11 | 2,269 | 1,453 / 816 | 42:17 | 1:07 |
| 50 | 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) ↔ 103 St (![1](/src/mta_od_data/bullets/1.svg)) | 10:25 | 633 | 246 / 387 | 37:38 | 3:34 |

</details>

## 50 Complexes Where Transfers Change the Most

How many riders change trains at each complex, today and with free walks. Each change from one train to the next counts once at the complex where the rider gets off and once at the complex where they get on, or only once if those are the same. Riders Transferring in `mta-od-data ridership` counts changes the same way. Unlike it, this table covers only the riders above, as routed, without fare evaders, and it uses only the MTA's station complexes, not combined ones like Times Sq's.

<details open>
<summary>Table</summary>

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![7](/src/mta_od_data/bullets/7.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![S](/src/mta_od_data/bullets/S.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 275,937 | 218,078 | -57,859 |
| 2 | 50 St (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 22,714 | +22,714 |
| 3 | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 10,625 | 31,948 | +21,323 |
| 4 | Fulton St (![G](/src/mta_od_data/bullets/G.svg)) | 0 | 15,180 | +15,180 |
| 5 | Chambers St/WTC/Park Pl/Cortlandt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 11,880 | 25,917 | +14,037 |
| 6 | 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![L](/src/mta_od_data/bullets/L.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 213,469 | 199,872 | -13,597 |
| 7 | Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 0 | 13,363 | +13,363 |
| 8 | 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 7,624 | 20,774 | +13,149 |
| 9 | Broadway (![G](/src/mta_od_data/bullets/G.svg)) | 0 | 12,594 | +12,594 |
| 10 | 42 St-Bryant Pk/5 Av (![7](/src/mta_od_data/bullets/7.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 46,526 | 35,375 | -11,150 |
| 11 | 14 St/6 Av (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![F](/src/mta_od_data/bullets/F.svg) ![L](/src/mta_od_data/bullets/L.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 73,008 | 62,211 | -10,798 |
| 12 | Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 31,939 | 42,087 | +10,148 |
| 13 | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 81 | 10,220 | +10,139 |
| 14 | 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 22,889 | 14,075 | -8,814 |
| 15 | 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 33,551 | 25,115 | -8,436 |
| 16 | Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 69,986 | 61,978 | -8,008 |
| 17 | Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 107 | 7,888 | +7,781 |
| 18 | 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 44,791 | 52,233 | +7,442 |
| 19 | Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![7](/src/mta_od_data/bullets/7.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 128,483 | 121,168 | -7,314 |
| 20 | Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) | 0 | 7,312 | +7,312 |
| 21 | 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 61,477 | 54,244 | -7,234 |
| 22 | Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 70,892 | 63,822 | -7,070 |
| 23 | Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 25 | 6,462 | +6,437 |
| 24 | Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 0 | 6,421 | +6,421 |
| 25 | 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 19,692 | 13,305 | -6,387 |
| 26 | Lexington Av/59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 99,779 | 93,474 | -6,305 |
| 27 | Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 2,707 | 8,542 | +5,835 |
| 28 | Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 5,763 | +5,763 |
| 29 | 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 19,910 | 14,476 | -5,433 |
| 30 | Rector St (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 5,346 | +5,346 |
| 31 | Brooklyn Bridge-City Hall/Chambers St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 12,309 | 17,293 | +4,984 |
| 32 | Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 110,859 | 115,812 | +4,953 |
| 33 | Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 14,516 | 19,430 | +4,914 |
| 34 | 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 2,787 | 7,685 | +4,897 |
| 35 | Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 55,463 | 60,288 | +4,825 |
| 36 | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 28,185 | 32,948 | +4,763 |
| 37 | Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9,155 | 13,885 | +4,730 |
| 38 | 23 St (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 4,600 | +4,600 |
| 39 | Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 6 | 4,515 | +4,509 |
| 40 | 145 St (![1](/src/mta_od_data/bullets/1.svg)) | 0 | 4,460 | +4,460 |
| 41 | 57 St (![M](/src/mta_od_data/bullets/M.svg)) | 293 | 4,744 | +4,451 |
| 42 | 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 58 | 4,489 | +4,431 |
| 43 | City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 0 | 4,281 | +4,281 |
| 44 | Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 59,432 | 55,460 | -3,972 |
| 45 | Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 15,950 | 12,106 | -3,844 |
| 46 | W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 73,549 | 77,297 | +3,748 |
| 47 | Franklin Av/Botanic Garden (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 23,812 | 20,179 | -3,633 |
| 48 | Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![J](/src/mta_od_data/bullets/J.svg) ![L](/src/mta_od_data/bullets/L.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 64,157 | 60,568 | -3,588 |
| 49 | Jackson Hts-Roosevelt Av/74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 141,816 | 138,262 | -3,555 |
| 50 | Court Sq-23 St (![7](/src/mta_od_data/bullets/7.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 54,498 | 57,973 | +3,475 |

</details>
