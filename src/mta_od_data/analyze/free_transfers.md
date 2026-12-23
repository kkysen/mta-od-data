# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (103 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --markdown-out src/mta_od_data/analyze/free_transfers.md`.

## Summary

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,054,989 |
| Riders making a free transfer out of the system | (6.5%) 263,633 |
| Rider time saved a day (h:mm) | 10,943:56 |
| By riders making a free transfer | 7,463:46 |
| By the rest, splitting differently (not attributed) | 3,480:10 |
| Time saved per rider making one | 1:42 |

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:59 | 12,538 | 5,799 / 6,739 | 761:35 | 3:39 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:40 | 6,615 | 3,044 / 3,571 | 634:48 | 5:45 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:38 | 5,033 | 1,269 / 3,764 | 563:42 | 6:43 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:02 | 2,993 | 1,419 / 1,574 | 431:40 | 8:39 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:56 | 7,834 | 4,690 / 3,144 | 386:11 | 2:57 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:33 | 1,466 | 813 / 653 | 339:47 | 13:54 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:50 | 11,105 | 5,579 / 5,526 | 318:45 | 1:43 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:12 | 11,787 | 7,289 / 4,497 | 252:17 | 1:17 |
| 9 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:49 | 10,879 | 5,810 / 5,070 | 233:53 | 1:17 |
| 10 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:11 | 9,566 | 4,278 / 5,288 | 220:02 | 1:23 |
| 11 | 116 St (B,C) ↔ 116 St (2,3) | 7:46 | 1,940 | 848 / 1,092 | 197:26 | 6:06 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:18 | 6,739 | 4,801 / 1,938 | 191:30 | 1:42 |
| 13 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:03 | 5,385 | 2,693 / 2,691 | 175:39 | 1:57 |
| 14 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:37 | 2,150 | 1,031 / 1,119 | 169:22 | 4:44 |
| 15 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:09 | 4,268 | 2,260 / 2,009 | 168:59 | 2:23 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:55 | 5,951 | 3,379 / 2,572 | 161:33 | 1:38 |
| 17 | 116 St (6) ↔ 116 St (2,3) | 10:56 | 2,520 | 924 / 1,595 | 140:45 | 3:21 |
| 18 | 135 St (B,C) ↔ 135 St (2,3) | 9:43 | 1,875 | 832 / 1,043 | 138:45 | 4:26 |
| 19 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:40 | 1,019 | 561 / 458 | 125:00 | 7:22 |
| 20 | Rector St (1) ↔ Wall St (4,5) | 3:13 | 4,100 | 2,052 / 2,048 | 124:04 | 1:49 |
| 21 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:03 | 1,351 | 526 / 825 | 118:53 | 5:17 |
| 22 | 86 St (4,5,6) ↔ 86 St (Q) | 7:23 | 2,025 | 1,491 / 533 | 112:36 | 3:20 |
| 23 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:18 | 4,655 | 2,458 / 2,197 | 104:31 | 1:21 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:13 | 1,130 | 498 / 632 | 93:28 | 4:58 |
| 25 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:57 | 1,852 | 901 / 951 | 92:34 | 3:00 |
| 26 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:51 | 820 | 75 / 745 | 86:06 | 6:18 |
| 27 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:24 | 1,778 | 1,140 / 638 | 85:26 | 2:53 |
| 28 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:59 | 1,234 | 848 / 386 | 83:22 | 4:03 |
| 29 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:48 | 754 | 499 / 255 | 79:46 | 6:21 |
| 30 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:25 | 740 | 285 / 455 | 76:27 | 6:12 |
| 31 | Canal St (A,C,E) ↔ Canal St (1) | 3:22 | 2,239 | 1,315 / 924 | 74:19 | 1:59 |
| 32 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:51 | 314 | 224 / 90 | 73:28 | 14:03 |
| 33 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:31 | 5,268 | 2,953 / 2,315 | 72:57 | 0:50 |
| 34 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 9:59 | 1,168 | 531 / 637 | 68:42 | 3:32 |
| 35 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:52 | 1,536 | 710 / 826 | 66:04 | 2:35 |
| 36 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:34 | 4,334 | 2,046 / 2,288 | 64:03 | 0:53 |
| 37 | Rector St (R,W) ↔ Wall St (4,5) | 2:29 | 1,621 | 895 / 726 | 57:12 | 2:07 |
| 38 | 49 St (N,R,W) ↔ 50 St (1) | 2:44 | 6,691 | 2,976 / 3,715 | 54:24 | 0:29 |
| 39 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:17 | 1,282 | 565 / 717 | 53:00 | 2:29 |
| 40 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:33 | 470 | 296 / 174 | 52:23 | 6:41 |
| 41 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:44 | 743 | 394 / 349 | 51:34 | 4:10 |
| 42 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 4,102 | 2,068 / 2,034 | 51:00 | 0:45 |
| 43 | 96 St (6) ↔ 96 St (Q) | 6:39 | 1,072 | 959 / 113 | 49:16 | 2:45 |
| 44 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:35 | 1,173 | 576 / 596 | 48:13 | 2:28 |
| 45 | 57 St (M) ↔ 59 St-Columbus Circle (1,A,B,C,D) | 8:49 | 2,748 | 1,662 / 1,086 | 45:47 | 1:00 |
| 46 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:55 | 1,046 | 435 / 611 | 45:32 | 2:37 |
| 47 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:11 | 2,284 | 1,425 / 858 | 41:53 | 1:06 |
| 48 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:07 | 779 | 485 / 294 | 41:20 | 3:11 |
| 49 | 23 St (C,E) ↔ 23 St (1) | 4:27 | 1,687 | 733 / 954 | 38:38 | 1:22 |
| 50 | 103 St (B,C) ↔ 103 St (1) | 10:25 | 639 | 252 / 386 | 38:31 | 3:37 |

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 274,562 | 216,980 | -57,582 |
| 2 | 50 St (1) | 0 | 22,964 | +22,964 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,682 | 32,628 | +21,946 |
| 4 | Fulton St (G) | 0 | 15,287 | +15,287 |
| 5 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 210,060 | 195,625 | -14,435 |
| 6 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 12,249 | 26,219 | +13,970 |
| 7 | 50 St (C,E) | 6,839 | 20,070 | +13,231 |
| 8 | Hoyt St (2,3) | 0 | 13,005 | +13,005 |
| 9 | Broadway (G) | 0 | 12,186 | +12,186 |
| 10 | 14 St/6 Av (1,2,3,F,L,M) | 73,568 | 62,207 | -11,361 |
| 11 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 47,031 | 36,035 | -10,996 |
| 12 | 49 St (N,R,W) | 79 | 10,392 | +10,313 |
| 13 | Hoyt-Schermerhorn Sts (A,C,G) | 30,280 | 40,255 | +9,975 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 22,229 | 13,534 | -8,695 |
| 15 | 149 St-Hostos (2,4,5) | 32,512 | 24,066 | -8,446 |
| 16 | 7 Av (B,D,E) | 43,062 | 51,227 | +8,165 |
| 17 | Jay St-MetroTech (A,C,F,R) | 68,100 | 60,176 | -7,923 |
| 18 | Lorimer St (J,M) | 101 | 7,641 | +7,540 |
| 19 | Lexington Av/63 St (M,Q) | 65,264 | 58,104 | -7,160 |
| 20 | 125 St (4,5,6) | 59,248 | 52,199 | -7,050 |
| 21 | Lafayette Av (C) | 0 | 7,025 | +7,025 |
| 22 | Wall St (4,5) | 0 | 6,389 | +6,389 |
| 23 | 4 Av-9 St (F,G,R) | 18,047 | 11,790 | -6,257 |
| 24 | Hewes St (J,M) | 23 | 6,233 | +6,210 |
| 25 | Lexington Av/59 St (4,5,6,N,R,W) | 101,037 | 94,859 | -6,179 |
| 26 | Christopher St-Stonewall (1) | 0 | 5,967 | +5,966 |
| 27 | Grand Central-42 St (4,5,6,7,S) | 102,243 | 96,307 | -5,936 |
| 28 | Canal St (A,C,E) | 2,473 | 8,243 | +5,770 |
| 29 | Rector St (1) | 0 | 5,381 | +5,381 |
| 30 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 107,341 | 112,495 | +5,154 |
| 31 | 168 St-Washington Hts (1,A,C) | 18,894 | 13,759 | -5,135 |
| 32 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 12,167 | 17,238 | +5,071 |
| 33 | Queens Plaza (E,F,R) | 15,641 | 20,693 | +5,052 |
| 34 | 34 St-Penn Station (1,2,3) | 2,791 | 7,757 | +4,967 |
| 35 | DeKalb Av (B,Q,R) | 26,867 | 31,702 | +4,834 |
| 36 | 23 St (1) | 0 | 4,790 | +4,790 |
| 37 | Nevins St (2,3,4,5) | 8,655 | 13,394 | +4,739 |
| 38 | Queensboro Plaza (7,N,W) | 56,504 | 61,211 | +4,707 |
| 39 | Prince St (R,W) | 6 | 4,553 | +4,547 |
| 40 | 116 St (2,3) | 56 | 4,481 | +4,424 |
| 41 | City Hall (R,W) | 0 | 4,312 | +4,312 |
| 42 | 145 St (1) | 0 | 4,268 | +4,268 |
| 43 | 57 St (M) | 247 | 4,312 | +4,065 |
| 44 | W 4 St-Wash Sq (A,B,C,D,E,F,M) | 73,621 | 77,477 | +3,856 |
| 45 | Court Sq-23 St (7,E,F,G) | 51,750 | 55,536 | +3,786 |
| 46 | Myrtle-Wyckoff Avs (L,M) | 15,465 | 11,724 | -3,741 |
| 47 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 138,572 | 134,858 | -3,714 |
| 48 | Fulton St (2,3,4,5,A,C,J,Z) | 57,527 | 53,915 | -3,612 |
| 49 | Franklin Av-Medgar Evers College/Botanic Garden (2,3,4,5,S) | 23,117 | 19,602 | -3,515 |
| 50 | Delancey St-Essex St (F,J,M,Z) | 17,368 | 13,897 | -3,471 |
