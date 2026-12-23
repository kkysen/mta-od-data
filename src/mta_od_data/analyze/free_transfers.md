# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (103 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --markdown-out src/mta_od_data/analyze/free_transfers.md`.

## Summary

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,054,989 |
| Riders making a free transfer out of the system | (6.5%) 261,643 |
| Rider time saved a day (h:mm) | 10,650:53 |
| By riders making a free transfer | 7,159:20 |
| By the rest, splitting differently (not attributed) | 3,491:33 |
| Time saved per rider making one | 1:39 |

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:58 | 12,300 | 5,592 / 6,708 | 749:28 | 3:39 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:38 | 6,551 | 3,024 / 3,527 | 629:58 | 5:46 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:36 | 5,015 | 1,297 / 3,718 | 561:56 | 6:43 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:00 | 3,233 | 1,365 / 1,868 | 443:00 | 8:13 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:54 | 7,690 | 4,572 / 3,118 | 375:19 | 2:56 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:31 | 1,405 | 810 / 595 | 313:16 | 13:22 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:49 | 10,855 | 5,446 / 5,409 | 294:25 | 1:38 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:10 | 11,485 | 7,077 / 4,408 | 221:21 | 1:09 |
| 9 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:10 | 9,473 | 4,204 / 5,268 | 216:36 | 1:22 |
| 10 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:34 | 10,580 | 5,619 / 4,961 | 215:26 | 1:13 |
| 11 | 116 St (B,C) ↔ 116 St (2,3) | 7:44 | 1,909 | 835 / 1,075 | 194:40 | 6:07 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:16 | 6,585 | 4,821 / 1,764 | 178:37 | 1:38 |
| 13 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:02 | 5,290 | 2,604 / 2,687 | 174:38 | 1:59 |
| 14 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:08 | 4,214 | 2,246 / 1,968 | 165:21 | 2:21 |
| 15 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:35 | 2,094 | 995 / 1,099 | 162:36 | 4:40 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:54 | 5,923 | 3,344 / 2,579 | 152:36 | 1:33 |
| 17 | 135 St (B,C) ↔ 135 St (2,3) | 9:41 | 1,877 | 837 / 1,040 | 138:16 | 4:25 |
| 18 | 116 St (6) ↔ 116 St (2,3) | 10:54 | 2,468 | 923 / 1,545 | 132:31 | 3:13 |
| 19 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:17 | 5,380 | 2,425 / 2,955 | 124:50 | 1:24 |
| 20 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:02 | 1,357 | 526 / 831 | 119:22 | 5:17 |
| 21 | Rector St (1) ↔ Wall St (4,5) | 3:11 | 4,018 | 2,038 / 1,980 | 116:57 | 1:45 |
| 22 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:38 | 985 | 549 / 436 | 114:46 | 6:59 |
| 23 | 86 St (4,5,6) ↔ 86 St (Q) | 7:22 | 1,998 | 1,473 / 525 | 110:49 | 3:20 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:12 | 1,133 | 500 / 633 | 93:29 | 4:57 |
| 25 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:55 | 1,832 | 881 / 951 | 87:42 | 2:52 |
| 26 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:49 | 807 | 73 / 734 | 84:23 | 6:16 |
| 27 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:57 | 1,211 | 827 / 384 | 80:12 | 3:58 |
| 28 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:46 | 740 | 492 / 249 | 78:37 | 6:22 |
| 29 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:30 | 5,830 | 3,568 / 2,262 | 78:23 | 0:48 |
| 30 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:23 | 742 | 286 / 456 | 76:12 | 6:10 |
| 31 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:21 | 1,745 | 1,131 / 614 | 74:21 | 2:33 |
| 32 | Canal St (A,C,E) ↔ Canal St (1) | 3:20 | 2,143 | 1,231 / 912 | 70:07 | 1:58 |
| 33 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:50 | 308 | 219 / 89 | 69:29 | 13:32 |
| 34 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 9:58 | 1,151 | 517 / 635 | 66:45 | 3:29 |
| 35 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:33 | 4,306 | 2,021 / 2,284 | 64:27 | 0:54 |
| 36 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:37 | 1,504 | 691 / 813 | 63:34 | 2:32 |
| 37 | Rector St (R,W) ↔ Wall St (4,5) | 2:27 | 1,617 | 894 / 724 | 55:43 | 2:04 |
| 38 | 49 St (N,R,W) ↔ 50 St (1) | 2:42 | 6,638 | 2,950 / 3,688 | 51:22 | 0:28 |
| 39 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:15 | 1,256 | 545 / 711 | 50:42 | 2:25 |
| 40 | Canal St (A,C,E) ↔ Franklin St (1) | 4:00 | 1,430 | 1,061 / 369 | 50:33 | 2:07 |
| 41 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:32 | 454 | 290 / 165 | 50:00 | 6:36 |
| 42 | 96 St (6) ↔ 96 St (Q) | 6:38 | 1,074 | 963 / 111 | 47:13 | 2:38 |
| 43 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:43 | 726 | 384 / 342 | 44:36 | 3:41 |
| 44 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 3,939 | 2,046 / 1,892 | 43:24 | 0:40 |
| 45 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:10 | 2,283 | 1,427 / 856 | 42:04 | 1:06 |
| 46 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:52 | 1,044 | 440 / 604 | 41:43 | 2:24 |
| 47 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:05 | 779 | 482 / 296 | 40:52 | 3:09 |
| 48 | Dyckman St (A) ↔ Dyckman St (1) | 7:52 | 527 | 236 / 291 | 39:48 | 4:32 |
| 49 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:34 | 1,099 | 538 / 562 | 38:31 | 2:06 |
| 50 | 103 St (B,C) ↔ 103 St (1) | 10:23 | 617 | 249 / 369 | 37:30 | 3:39 |

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 269,583 | 213,272 | -56,311 |
| 2 | 50 St (1) | 12 | 23,062 | +23,050 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,916 | 32,288 | +21,371 |
| 4 | Fulton St (G) | 0 | 14,743 | +14,743 |
| 5 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 209,729 | 195,421 | -14,309 |
| 6 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 12,292 | 26,005 | +13,713 |
| 7 | Hoyt St (2,3) | 0 | 13,578 | +13,578 |
| 8 | 50 St (C,E) | 7,989 | 20,855 | +12,866 |
| 9 | Broadway (G) | 0 | 12,086 | +12,086 |
| 10 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 47,730 | 36,519 | -11,212 |
| 11 | 14 St/6 Av (1,2,3,F,L,M) | 72,933 | 62,158 | -10,775 |
| 12 | Hoyt-Schermerhorn Sts (A,C,G) | 31,042 | 41,641 | +10,599 |
| 13 | 49 St (N,R,W) | 86 | 10,361 | +10,275 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 22,023 | 13,422 | -8,600 |
| 15 | 149 St-Hostos (2,4,5) | 32,426 | 24,003 | -8,423 |
| 16 | 7 Av (B,D,E) | 45,136 | 53,021 | +7,886 |
| 17 | Lorimer St (J,M) | 83 | 7,545 | +7,462 |
| 18 | Jay St-MetroTech (A,C,F,R) | 66,353 | 59,032 | -7,321 |
| 19 | Lexington Av/63 St (M,Q) | 64,305 | 57,213 | -7,092 |
| 20 | 125 St (4,5,6) | 58,583 | 51,558 | -7,025 |
| 21 | Lafayette Av (C) | 0 | 6,639 | +6,639 |
| 22 | Wall St (4,5) | 0 | 6,404 | +6,404 |
| 23 | 4 Av-9 St (F,G,R) | 17,934 | 11,680 | -6,254 |
| 24 | Hewes St (J,M) | 54 | 6,229 | +6,174 |
| 25 | Lexington Av/59 St (4,5,6,N,R,W) | 102,213 | 96,081 | -6,132 |
| 26 | Canal St (A,C,E) | 2,458 | 8,580 | +6,122 |
| 27 | Christopher St-Stonewall (1) | 0 | 5,777 | +5,777 |
| 28 | Grand Central-42 St (4,5,6,7,S) | 99,755 | 94,019 | -5,736 |
| 29 | DeKalb Av (B,Q,R) | 27,077 | 32,472 | +5,395 |
| 30 | Rector St (1) | 0 | 5,237 | +5,237 |
| 31 | Queens Plaza (E,F,R) | 15,339 | 20,570 | +5,231 |
| 32 | 168 St-Washington Hts (1,A,C) | 18,937 | 13,780 | -5,157 |
| 33 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 12,868 | 17,979 | +5,110 |
| 34 | 34 St-Penn Station (1,2,3) | 4,299 | 9,028 | +4,728 |
| 35 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 105,770 | 110,460 | +4,690 |
| 36 | Nevins St (2,3,4,5) | 9,838 | 14,486 | +4,648 |
| 37 | Queensboro Plaza (7,N,W) | 56,690 | 61,282 | +4,592 |
| 38 | 23 St (1) | 0 | 4,534 | +4,534 |
| 39 | Prince St (R,W) | 6 | 4,521 | +4,515 |
| 40 | 116 St (2,3) | 29 | 4,411 | +4,382 |
| 41 | City Hall (R,W) | 0 | 4,297 | +4,297 |
| 42 | 145 St (1) | 0 | 4,214 | +4,214 |
| 43 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 139,378 | 135,435 | -3,943 |
| 44 | Fulton St (2,3,4,5,A,C,J,Z) | 57,485 | 53,579 | -3,906 |
| 45 | Court Sq-23 St (7,E,F,G) | 51,788 | 55,539 | +3,751 |
| 46 | Myrtle-Wyckoff Avs (L,M) | 15,402 | 11,683 | -3,720 |
| 47 | 57 St (M) | 206 | 3,915 | +3,709 |
| 48 | W 4 St-Wash Sq (A,B,C,D,E,F,M) | 81,487 | 85,122 | +3,635 |
| 49 | Delancey St-Essex St (F,J,M,Z) | 17,278 | 13,802 | -3,475 |
| 50 | Hunts Point Av (6) | 2,997 | 6,441 | +3,444 |
