# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (103 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --markdown-out src/mta_od_data/analyze/free_transfers.md`.

## Summary

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,054,989 |
| Riders making a free transfer out of the system | (6.6%) 266,193 |
| Rider time saved a day (h:mm) | 11,055:24 |
| By riders making a free transfer | 7,543:16 |
| By the rest, splitting differently (not attributed) | 3,512:08 |
| Time saved per rider making one | 1:42 |

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:58 | 12,337 | 5,598 / 6,738 | 755:06 | 3:40 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:38 | 6,610 | 3,037 / 3,573 | 634:12 | 5:45 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:36 | 5,028 | 1,269 / 3,759 | 563:26 | 6:43 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:00 | 3,298 | 1,412 / 1,886 | 465:17 | 8:28 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:54 | 7,762 | 4,619 / 3,143 | 383:53 | 2:58 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:31 | 1,411 | 812 / 599 | 326:25 | 13:53 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:49 | 11,089 | 5,563 / 5,525 | 319:01 | 1:44 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:10 | 11,749 | 7,285 / 4,464 | 252:21 | 1:17 |
| 9 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:34 | 10,875 | 5,807 / 5,067 | 234:01 | 1:17 |
| 10 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:10 | 9,506 | 4,252 / 5,254 | 219:43 | 1:23 |
| 11 | 116 St (B,C) ↔ 116 St (2,3) | 7:44 | 1,933 | 847 / 1,086 | 197:16 | 6:07 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:16 | 6,575 | 4,782 / 1,793 | 185:57 | 1:42 |
| 13 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:02 | 5,274 | 2,585 / 2,689 | 174:25 | 1:59 |
| 14 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:35 | 2,146 | 1,031 / 1,115 | 169:20 | 4:44 |
| 15 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:08 | 4,234 | 2,253 / 1,980 | 167:32 | 2:22 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:54 | 5,951 | 3,379 / 2,572 | 161:33 | 1:38 |
| 17 | 135 St (B,C) ↔ 135 St (2,3) | 9:41 | 1,872 | 838 / 1,035 | 138:49 | 4:27 |
| 18 | 116 St (6) ↔ 116 St (2,3) | 10:54 | 2,475 | 923 / 1,552 | 138:07 | 3:21 |
| 19 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:17 | 5,423 | 2,457 / 2,966 | 130:30 | 1:27 |
| 20 | Rector St (1) ↔ Wall St (4,5) | 3:11 | 4,095 | 2,051 / 2,044 | 123:59 | 1:49 |
| 21 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:38 | 996 | 556 / 441 | 123:13 | 7:25 |
| 22 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:02 | 1,351 | 526 / 825 | 118:53 | 5:17 |
| 23 | 86 St (4,5,6) ↔ 86 St (Q) | 7:22 | 2,024 | 1,491 / 533 | 112:35 | 3:20 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:12 | 1,130 | 498 / 633 | 93:29 | 4:58 |
| 25 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:55 | 1,838 | 901 / 937 | 91:59 | 3:00 |
| 26 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:30 | 5,993 | 3,678 / 2,315 | 91:47 | 0:55 |
| 27 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:49 | 820 | 75 / 746 | 86:05 | 6:18 |
| 28 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:21 | 1,755 | 1,131 / 624 | 84:13 | 2:53 |
| 29 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:57 | 1,213 | 827 / 386 | 81:24 | 4:02 |
| 30 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:46 | 751 | 499 / 253 | 79:43 | 6:22 |
| 31 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:23 | 740 | 285 / 455 | 76:30 | 6:12 |
| 32 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:50 | 314 | 224 / 90 | 73:27 | 14:03 |
| 33 | Canal St (A,C,E) ↔ Canal St (1) | 3:20 | 2,125 | 1,207 / 917 | 70:59 | 2:00 |
| 34 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 9:58 | 1,168 | 532 / 637 | 68:41 | 3:32 |
| 35 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:37 | 1,535 | 712 / 823 | 66:05 | 2:35 |
| 36 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:33 | 4,335 | 2,046 / 2,289 | 64:04 | 0:53 |
| 37 | Rector St (R,W) ↔ Wall St (4,5) | 2:27 | 1,621 | 894 / 726 | 57:12 | 2:07 |
| 38 | 49 St (N,R,W) ↔ 50 St (1) | 2:42 | 6,675 | 2,972 / 3,703 | 54:34 | 0:29 |
| 39 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:15 | 1,267 | 550 / 717 | 52:41 | 2:30 |
| 40 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:32 | 462 | 296 / 166 | 52:22 | 6:48 |
| 41 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:43 | 743 | 393 / 349 | 51:34 | 4:10 |
| 42 | Canal St (A,C,E) ↔ Franklin St (1) | 4:00 | 1,393 | 1,030 / 363 | 50:42 | 2:11 |
| 43 | 96 St (6) ↔ 96 St (Q) | 6:38 | 1,073 | 960 / 113 | 49:16 | 2:45 |
| 44 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:34 | 1,172 | 576 / 596 | 48:14 | 2:28 |
| 45 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 3,977 | 2,068 / 1,909 | 47:31 | 0:43 |
| 46 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:52 | 1,026 | 415 / 611 | 45:04 | 2:38 |
| 47 | 57 St (M) ↔ 59 St-Columbus Circle (1,A,B,C,D) | 8:48 | 2,598 | 1,662 / 936 | 42:22 | 0:59 |
| 48 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:10 | 2,275 | 1,423 / 852 | 41:56 | 1:06 |
| 49 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:05 | 779 | 485 / 294 | 41:19 | 3:11 |
| 50 | Dyckman St (A) ↔ Dyckman St (1) | 7:52 | 528 | 237 / 291 | 39:51 | 4:32 |

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 274,562 | 216,478 | -58,084 |
| 2 | 50 St (1) | 0 | 23,547 | +23,547 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,682 | 32,604 | +21,922 |
| 4 | Fulton St (G) | 0 | 15,055 | +15,055 |
| 5 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 210,060 | 195,580 | -14,480 |
| 6 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 12,249 | 26,036 | +13,787 |
| 7 | Hoyt St (2,3) | 0 | 13,695 | +13,695 |
| 8 | 50 St (C,E) | 6,839 | 20,021 | +13,182 |
| 9 | Broadway (G) | 0 | 12,174 | +12,174 |
| 10 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 47,031 | 35,703 | -11,328 |
| 11 | 14 St/6 Av (1,2,3,F,L,M) | 73,568 | 62,429 | -11,139 |
| 12 | Hoyt-Schermerhorn Sts (A,C,G) | 30,280 | 40,845 | +10,564 |
| 13 | 49 St (N,R,W) | 79 | 10,429 | +10,350 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 22,229 | 13,540 | -8,689 |
| 15 | 149 St-Hostos (2,4,5) | 32,512 | 24,056 | -8,456 |
| 16 | 7 Av (B,D,E) | 43,062 | 51,453 | +8,391 |
| 17 | Lorimer St (J,M) | 101 | 7,635 | +7,534 |
| 18 | Jay St-MetroTech (A,C,F,R) | 68,100 | 60,593 | -7,506 |
| 19 | 125 St (4,5,6) | 59,248 | 51,839 | -7,410 |
| 20 | Lexington Av/63 St (M,Q) | 65,264 | 58,086 | -7,178 |
| 21 | Lafayette Av (C) | 0 | 6,896 | +6,896 |
| 22 | Wall St (4,5) | 0 | 6,484 | +6,484 |
| 23 | 4 Av-9 St (F,G,R) | 18,047 | 11,754 | -6,294 |
| 24 | Hewes St (J,M) | 23 | 6,230 | +6,206 |
| 25 | Lexington Av/59 St (4,5,6,N,R,W) | 101,037 | 94,835 | -6,202 |
| 26 | Canal St (A,C,E) | 2,473 | 8,600 | +6,127 |
| 27 | Grand Central-42 St (4,5,6,7,S) | 102,243 | 96,231 | -6,012 |
| 28 | Christopher St-Stonewall (1) | 0 | 5,898 | +5,898 |
| 29 | DeKalb Av (B,Q,R) | 26,867 | 32,336 | +5,469 |
| 30 | Rector St (1) | 0 | 5,372 | +5,372 |
| 31 | 168 St-Washington Hts (1,A,C) | 18,894 | 13,722 | -5,172 |
| 32 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 12,167 | 17,313 | +5,146 |
| 33 | Queens Plaza (E,F,R) | 15,641 | 20,771 | +5,130 |
| 34 | 34 St-Penn Station (1,2,3) | 2,791 | 7,665 | +4,875 |
| 35 | Nevins St (2,3,4,5) | 8,655 | 13,367 | +4,713 |
| 36 | Queensboro Plaza (7,N,W) | 56,504 | 61,193 | +4,689 |
| 37 | 23 St (1) | 0 | 4,677 | +4,677 |
| 38 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 107,341 | 112,009 | +4,669 |
| 39 | Prince St (R,W) | 6 | 4,553 | +4,547 |
| 40 | 116 St (2,3) | 56 | 4,444 | +4,387 |
| 41 | City Hall (R,W) | 0 | 4,303 | +4,303 |
| 42 | 145 St (1) | 0 | 4,234 | +4,234 |
| 43 | Fulton St (2,3,4,5,A,C,J,Z) | 57,527 | 53,553 | -3,974 |
| 44 | 57 St (M) | 247 | 4,158 | +3,911 |
| 45 | Court Sq-23 St (7,E,F,G) | 51,750 | 55,561 | +3,811 |
| 46 | Myrtle-Wyckoff Avs (L,M) | 15,465 | 11,721 | -3,744 |
| 47 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 138,572 | 134,833 | -3,739 |
| 48 | W 4 St-Wash Sq (A,B,C,D,E,F,M) | 73,621 | 77,334 | +3,713 |
| 49 | Franklin Av-Medgar Evers College/Botanic Garden (2,3,4,5,S) | 23,117 | 19,560 | -3,556 |
| 50 | Delancey St-Essex St (F,J,M,Z) | 17,368 | 13,824 | -3,544 |
