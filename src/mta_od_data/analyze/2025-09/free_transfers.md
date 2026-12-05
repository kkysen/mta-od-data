# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (22 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/free_transfers.md`.

## Summary

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,181,290 |
| Riders making a free transfer out of the system | (6.3%) 264,367 |
| Rider time saved a day (h:mm) | 10,816:30 |
| By riders making a free transfer | 7,297:42 |
| By the rest, splitting differently (not attributed) | 3,518:48 |
| Time saved per rider making one | 1:39 |

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:58 | 12,774 | 5,746 / 7,027 | 783:06 | 3:41 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:38 | 6,740 | 3,163 / 3,577 | 648:52 | 5:47 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:36 | 5,152 | 1,362 / 3,790 | 574:44 | 6:42 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:01 | 3,101 | 1,416 / 1,685 | 424:00 | 8:12 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:55 | 8,105 | 4,779 / 3,326 | 385:09 | 2:51 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:32 | 1,537 | 857 / 680 | 353:11 | 13:47 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:50 | 11,082 | 5,543 / 5,538 | 298:16 | 1:37 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:12 | 11,725 | 7,272 / 4,454 | 227:51 | 1:10 |
| 9 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:11 | 9,561 | 4,332 / 5,229 | 217:42 | 1:22 |
| 10 | 116 St (B,C) ↔ 116 St (2,3) | 7:46 | 2,052 | 906 / 1,147 | 203:03 | 5:56 |
| 11 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:34 | 9,936 | 5,336 / 4,600 | 201:18 | 1:13 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:16 | 6,866 | 4,974 / 1,892 | 186:38 | 1:38 |
| 13 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:09 | 4,415 | 2,368 / 2,047 | 175:37 | 2:23 |
| 14 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:35 | 2,269 | 1,059 / 1,210 | 174:07 | 4:36 |
| 15 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:02 | 5,533 | 2,709 / 2,824 | 170:54 | 1:51 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:54 | 5,846 | 3,366 / 2,479 | 152:24 | 1:34 |
| 17 | 135 St (B,C) ↔ 135 St (2,3) | 9:43 | 1,887 | 808 / 1,079 | 137:43 | 4:23 |
| 18 | 116 St (6) ↔ 116 St (2,3) | 10:56 | 2,520 | 951 / 1,568 | 136:31 | 3:15 |
| 19 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:40 | 1,058 | 590 / 468 | 123:56 | 7:02 |
| 20 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:02 | 1,391 | 547 / 845 | 121:31 | 5:14 |
| 21 | Rector St (1) ↔ Wall St (4,5) | 3:13 | 4,049 | 2,018 / 2,031 | 117:05 | 1:44 |
| 22 | 86 St (4,5,6) ↔ 86 St (Q) | 7:23 | 2,132 | 1,583 / 550 | 116:10 | 3:16 |
| 23 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:18 | 4,679 | 2,430 / 2,249 | 97:24 | 1:15 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:12 | 1,140 | 462 / 678 | 94:31 | 4:59 |
| 25 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:49 | 822 | 75 / 747 | 87:31 | 6:23 |
| 26 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:57 | 1,840 | 867 / 973 | 87:02 | 2:50 |
| 27 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:57 | 1,265 | 862 / 403 | 83:10 | 3:57 |
| 28 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:23 | 797 | 304 / 493 | 81:47 | 6:09 |
| 29 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:23 | 1,873 | 1,195 / 678 | 78:56 | 2:32 |
| 30 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:30 | 6,009 | 3,599 / 2,410 | 78:35 | 0:47 |
| 31 | Canal St (A,C,E) ↔ Canal St (1) | 3:21 | 2,423 | 1,516 / 908 | 74:26 | 1:51 |
| 32 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:48 | 728 | 494 / 234 | 73:46 | 6:05 |
| 33 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:50 | 308 | 218 / 90 | 65:57 | 12:50 |
| 34 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:34 | 4,289 | 1,994 / 2,295 | 65:34 | 0:55 |
| 35 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 10:26 | 1,131 | 461 / 670 | 63:17 | 3:21 |
| 36 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:38 | 1,503 | 674 / 829 | 61:16 | 2:27 |
| 37 | Rector St (R,W) ↔ Wall St (4,5) | 2:29 | 1,619 | 862 / 757 | 54:53 | 2:02 |
| 38 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:33 | 483 | 311 / 172 | 53:13 | 6:36 |
| 39 | 49 St (N,R,W) ↔ 50 St (1) | 2:44 | 6,677 | 2,996 / 3,681 | 50:38 | 0:27 |
| 40 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:15 | 1,293 | 539 / 755 | 50:31 | 2:21 |
| 41 | Dyckman St (A) ↔ Dyckman St (1) | 7:47 | 610 | 262 / 348 | 49:05 | 4:50 |
| 42 | 96 St (6) ↔ 96 St (Q) | 6:39 | 1,101 | 993 / 108 | 49:03 | 2:40 |
| 43 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 4,161 | 2,053 / 2,108 | 48:27 | 0:42 |
| 44 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:43 | 752 | 402 / 349 | 46:05 | 3:41 |
| 45 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:05 | 817 | 517 / 300 | 44:07 | 3:14 |
| 46 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:11 | 2,273 | 1,456 / 817 | 42:42 | 1:08 |
| 47 | 57 St (M) ↔ 59 St-Columbus Circle (1,A,B,C,D) | 8:49 | 2,719 | 1,781 / 938 | 40:49 | 0:54 |
| 48 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:54 | 1,102 | 428 / 674 | 39:59 | 2:11 |
| 49 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:34 | 1,177 | 584 / 593 | 38:09 | 1:57 |
| 50 | 103 St (B,C) ↔ 103 St (1) | 10:23 | 649 | 258 / 390 | 37:48 | 3:30 |

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 270,201 | 213,678 | -56,523 |
| 2 | 50 St (1) | 11 | 23,216 | +23,205 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,972 | 31,966 | +20,994 |
| 4 | Fulton St (G) | 0 | 15,308 | +15,308 |
| 5 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 214,465 | 200,186 | -14,279 |
| 6 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 11,938 | 26,154 | +14,216 |
| 7 | Hoyt St (2,3) | 0 | 13,322 | +13,322 |
| 8 | 50 St (C,E) | 9,025 | 21,999 | +12,974 |
| 9 | Broadway (G) | 0 | 12,510 | +12,510 |
| 10 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 46,408 | 35,425 | -10,984 |
| 11 | Hoyt-Schermerhorn Sts (A,C,G) | 32,980 | 43,867 | +10,888 |
| 12 | 14 St/6 Av (1,2,3,F,L,M) | 73,347 | 62,508 | -10,839 |
| 13 | 49 St (N,R,W) | 89 | 10,361 | +10,272 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 22,974 | 14,123 | -8,852 |
| 15 | 149 St-Hostos (2,4,5) | 33,923 | 25,217 | -8,706 |
| 16 | Jay St-MetroTech (A,C,F,R) | 68,621 | 60,444 | -8,177 |
| 17 | Lorimer St (J,M) | 88 | 7,750 | +7,662 |
| 18 | 125 St (4,5,6) | 60,567 | 53,334 | -7,233 |
| 19 | Lexington Av/63 St (M,Q) | 71,123 | 63,911 | -7,212 |
| 20 | 7 Av (B,D,E) | 47,485 | 54,426 | +6,941 |
| 21 | Lafayette Av (C) | 0 | 6,919 | +6,919 |
| 22 | Wall St (4,5) | 0 | 6,463 | +6,463 |
| 23 | Lexington Av/59 St (4,5,6,N,R,W) | 107,042 | 100,716 | -6,326 |
| 24 | 4 Av-9 St (F,G,R) | 18,318 | 11,997 | -6,321 |
| 25 | Hewes St (J,M) | 60 | 6,351 | +6,292 |
| 26 | Grand Central-42 St (4,5,6,7,S) | 105,401 | 99,592 | -5,809 |
| 27 | Canal St (A,C,E) | 2,684 | 8,484 | +5,800 |
| 28 | Christopher St-Stonewall (1) | 0 | 5,624 | +5,624 |
| 29 | 168 St-Washington Hts (1,A,C) | 20,034 | 14,530 | -5,505 |
| 30 | DeKalb Av (B,Q,R) | 28,501 | 33,871 | +5,370 |
| 31 | Rector St (1) | 0 | 5,235 | +5,235 |
| 32 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 13,387 | 18,576 | +5,188 |
| 33 | Queens Plaza (E,F,R) | 14,345 | 19,479 | +5,134 |
| 34 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 109,135 | 114,251 | +5,116 |
| 35 | 34 St-Penn Station (1,2,3) | 4,349 | 9,168 | +4,819 |
| 36 | Nevins St (2,3,4,5) | 10,339 | 15,055 | +4,716 |
| 37 | Queensboro Plaza (7,N,W) | 59,468 | 64,043 | +4,576 |
| 38 | 116 St (2,3) | 32 | 4,605 | +4,574 |
| 39 | Prince St (R,W) | 6 | 4,496 | +4,490 |
| 40 | 23 St (1) | 0 | 4,487 | +4,487 |
| 41 | 145 St (1) | 0 | 4,415 | +4,415 |
| 42 | Fulton St (2,3,4,5,A,C,J,Z) | 59,525 | 55,194 | -4,330 |
| 43 | City Hall (R,W) | 0 | 4,278 | +4,278 |
| 44 | 57 St (M) | 244 | 4,318 | +4,074 |
| 45 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 145,545 | 141,564 | -3,981 |
| 46 | Court Sq-23 St (7,E,F,G) | 54,833 | 58,664 | +3,831 |
| 47 | Myrtle-Wyckoff Avs (L,M) | 15,865 | 12,035 | -3,829 |
| 48 | Broadway Junction (A,C,J,L,Z) | 64,118 | 60,547 | -3,571 |
| 49 | W 4 St-Wash Sq (A,B,C,D,E,F,M) | 82,099 | 85,643 | +3,544 |
| 50 | Delancey St-Essex St (F,J,M,Z) | 17,854 | 14,399 | -3,455 |
