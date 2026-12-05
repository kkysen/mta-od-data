# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (103 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --markdown-out src/mta_od_data/analyze/free_transfers.md`.

## Summary

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,054,989 |
| Riders making a free transfer out of the system | (6.4%) 260,591 |
| Rider time saved a day (h:mm) | 10,592:40 |
| By riders making a free transfer | 7,109:24 |
| By the rest, splitting differently (not attributed) | 3,483:16 |
| Time saved per rider making one | 1:38 |

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:58 | 12,309 | 5,600 / 6,710 | 749:41 | 3:39 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:38 | 6,538 | 3,005 / 3,533 | 628:46 | 5:46 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:36 | 4,983 | 1,309 / 3,673 | 556:58 | 6:42 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:01 | 2,923 | 1,365 / 1,558 | 410:44 | 8:26 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:55 | 7,715 | 4,596 / 3,119 | 375:12 | 2:55 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:32 | 1,459 | 810 / 648 | 326:15 | 13:25 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:50 | 10,856 | 5,447 / 5,409 | 294:24 | 1:38 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:12 | 11,490 | 7,081 / 4,409 | 221:16 | 1:09 |
| 9 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:11 | 9,503 | 4,228 / 5,275 | 216:40 | 1:22 |
| 10 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:34 | 10,580 | 5,619 / 4,961 | 215:26 | 1:13 |
| 11 | 116 St (B,C) ↔ 116 St (2,3) | 7:46 | 1,910 | 835 / 1,075 | 194:36 | 6:07 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:16 | 6,753 | 4,840 / 1,913 | 184:08 | 1:38 |
| 13 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:02 | 5,295 | 2,608 / 2,687 | 174:49 | 1:59 |
| 14 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:09 | 4,215 | 2,246 / 1,969 | 165:25 | 2:21 |
| 15 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:35 | 2,094 | 995 / 1,099 | 162:36 | 4:40 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:54 | 5,923 | 3,344 / 2,579 | 152:36 | 1:33 |
| 17 | 135 St (B,C) ↔ 135 St (2,3) | 9:43 | 1,871 | 831 / 1,040 | 137:57 | 4:25 |
| 18 | 116 St (6) ↔ 116 St (2,3) | 10:56 | 2,510 | 923 / 1,587 | 134:54 | 3:14 |
| 19 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:02 | 1,357 | 526 / 831 | 119:22 | 5:17 |
| 20 | Rector St (1) ↔ Wall St (4,5) | 3:13 | 4,021 | 2,038 / 1,983 | 117:01 | 1:45 |
| 21 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:40 | 1,003 | 549 / 453 | 116:21 | 6:58 |
| 22 | 86 St (4,5,6) ↔ 86 St (Q) | 7:23 | 1,999 | 1,474 / 525 | 110:50 | 3:20 |
| 23 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:18 | 4,602 | 2,425 / 2,177 | 99:47 | 1:18 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:12 | 1,133 | 500 / 633 | 93:29 | 4:57 |
| 25 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:57 | 1,845 | 881 / 964 | 88:13 | 2:52 |
| 26 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:49 | 796 | 74 / 722 | 84:31 | 6:22 |
| 27 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:57 | 1,213 | 829 / 385 | 80:15 | 3:58 |
| 28 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:48 | 741 | 492 / 249 | 78:35 | 6:22 |
| 29 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:30 | 5,833 | 3,571 / 2,262 | 78:19 | 0:48 |
| 30 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:23 | 742 | 286 / 456 | 76:12 | 6:10 |
| 31 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:23 | 1,759 | 1,131 / 628 | 75:15 | 2:34 |
| 32 | Canal St (A,C,E) ↔ Canal St (1) | 3:21 | 2,260 | 1,341 / 919 | 73:21 | 1:57 |
| 33 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:50 | 308 | 219 / 89 | 69:33 | 13:32 |
| 34 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:34 | 4,302 | 2,021 / 2,281 | 64:31 | 0:54 |
| 35 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:38 | 1,503 | 689 / 813 | 63:26 | 2:32 |
| 36 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 10:26 | 1,082 | 451 / 631 | 61:49 | 3:26 |
| 37 | Rector St (R,W) ↔ Wall St (4,5) | 2:29 | 1,617 | 894 / 723 | 55:44 | 2:04 |
| 38 | 49 St (N,R,W) ↔ 50 St (1) | 2:44 | 6,639 | 2,951 / 3,688 | 51:19 | 0:28 |
| 39 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:15 | 1,258 | 546 / 711 | 50:42 | 2:25 |
| 40 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:33 | 454 | 290 / 165 | 49:59 | 6:36 |
| 41 | 96 St (6) ↔ 96 St (Q) | 6:39 | 1,073 | 962 / 111 | 47:13 | 2:38 |
| 42 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 4,058 | 2,047 / 2,011 | 46:33 | 0:41 |
| 43 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:43 | 726 | 384 / 342 | 44:36 | 3:41 |
| 44 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:11 | 2,288 | 1,427 / 861 | 42:02 | 1:06 |
| 45 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:54 | 1,044 | 441 / 604 | 41:43 | 2:24 |
| 46 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:05 | 779 | 482 / 296 | 40:53 | 3:09 |
| 47 | Dyckman St (A) ↔ Dyckman St (1) | 7:47 | 527 | 236 / 291 | 39:49 | 4:32 |
| 48 | 23 St (C,E) ↔ 23 St (1) | 4:27 | 1,692 | 733 / 959 | 38:33 | 1:22 |
| 49 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:34 | 1,099 | 538 / 562 | 38:31 | 2:06 |
| 50 | 103 St (B,C) ↔ 103 St (1) | 10:23 | 617 | 249 / 369 | 37:30 | 3:39 |

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 269,583 | 213,439 | -56,143 |
| 2 | 50 St (1) | 12 | 23,071 | +23,059 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,916 | 32,290 | +21,373 |
| 4 | Fulton St (G) | 0 | 14,754 | +14,754 |
| 5 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 209,729 | 195,449 | -14,280 |
| 6 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 12,292 | 26,331 | +14,039 |
| 7 | 50 St (C,E) | 7,989 | 20,859 | +12,869 |
| 8 | Hoyt St (2,3) | 0 | 12,832 | +12,832 |
| 9 | Broadway (G) | 0 | 12,117 | +12,117 |
| 10 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 47,730 | 36,587 | -11,143 |
| 11 | 14 St/6 Av (1,2,3,F,L,M) | 72,933 | 61,908 | -11,025 |
| 12 | Hoyt-Schermerhorn Sts (A,C,G) | 31,042 | 41,673 | +10,631 |
| 13 | 49 St (N,R,W) | 86 | 10,362 | +10,276 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 22,023 | 13,432 | -8,591 |
| 15 | 149 St-Hostos (2,4,5) | 32,426 | 24,014 | -8,412 |
| 16 | 7 Av (B,D,E) | 45,136 | 53,028 | +7,892 |
| 17 | Jay St-MetroTech (A,C,F,R) | 66,353 | 58,476 | -7,877 |
| 18 | Lorimer St (J,M) | 83 | 7,521 | +7,438 |
| 19 | Lexington Av/63 St (M,Q) | 64,305 | 57,224 | -7,081 |
| 20 | 125 St (4,5,6) | 58,583 | 51,646 | -6,937 |
| 21 | Lafayette Av (C) | 0 | 6,643 | +6,643 |
| 22 | Wall St (4,5) | 0 | 6,400 | +6,400 |
| 23 | 4 Av-9 St (F,G,R) | 17,934 | 11,697 | -6,238 |
| 24 | Lexington Av/59 St (4,5,6,N,R,W) | 102,213 | 96,094 | -6,119 |
| 25 | Hewes St (J,M) | 54 | 6,128 | +6,074 |
| 26 | Christopher St-Stonewall (1) | 0 | 5,811 | +5,811 |
| 27 | Canal St (A,C,E) | 2,458 | 8,199 | +5,741 |
| 28 | Grand Central-42 St (4,5,6,7,S) | 99,755 | 94,082 | -5,673 |
| 29 | DeKalb Av (B,Q,R) | 27,077 | 32,519 | +5,442 |
| 30 | Rector St (1) | 0 | 5,243 | +5,243 |
| 31 | Queens Plaza (E,F,R) | 15,339 | 20,571 | +5,232 |
| 32 | 168 St-Washington Hts (1,A,C) | 18,937 | 13,779 | -5,158 |
| 33 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 12,868 | 17,995 | +5,126 |
| 34 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 105,770 | 110,605 | +4,835 |
| 35 | 34 St-Penn Station (1,2,3) | 4,299 | 9,116 | +4,817 |
| 36 | 23 St (1) | 0 | 4,637 | +4,637 |
| 37 | Nevins St (2,3,4,5) | 9,838 | 14,465 | +4,627 |
| 38 | Queensboro Plaza (7,N,W) | 56,690 | 61,283 | +4,593 |
| 39 | Prince St (R,W) | 6 | 4,518 | +4,512 |
| 40 | 116 St (2,3) | 29 | 4,454 | +4,425 |
| 41 | City Hall (R,W) | 0 | 4,303 | +4,303 |
| 42 | 145 St (1) | 0 | 4,215 | +4,215 |
| 43 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 139,378 | 135,424 | -3,954 |
| 44 | Fulton St (2,3,4,5,A,C,J,Z) | 57,485 | 53,670 | -3,815 |
| 45 | Court Sq-23 St (7,E,F,G) | 51,788 | 55,545 | +3,756 |
| 46 | Myrtle-Wyckoff Avs (L,M) | 15,402 | 11,680 | -3,722 |
| 47 | 57 St (M) | 206 | 3,915 | +3,709 |
| 48 | W 4 St-Wash Sq (A,B,C,D,E,F,M) | 81,487 | 85,116 | +3,629 |
| 49 | Delancey St-Essex St (F,J,M,Z) | 17,278 | 13,797 | -3,481 |
| 50 | 34 St-Herald Sq (B,D,F,M,N,Q,R,W) | 70,203 | 66,781 | -3,422 |
