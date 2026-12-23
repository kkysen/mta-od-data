# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (103 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --markdown-out src/mta_od_data/analyze/free_transfers.md`.

## Summary

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,054,989 |
| Riders making a free transfer out of the system | (6.6%) 266,330 |
| Rider time saved a day (h:mm) | 11,055:58 |
| By riders making a free transfer | 7,546:09 |
| By the rest, splitting differently (not attributed) | 3,509:48 |
| Time saved per rider making one | 1:42 |

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:58 | 12,291 | 5,596 / 6,695 | 751:04 | 3:40 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:38 | 6,609 | 3,037 / 3,572 | 634:10 | 5:45 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:36 | 5,029 | 1,269 / 3,759 | 563:26 | 6:43 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:00 | 3,298 | 1,412 / 1,886 | 465:17 | 8:28 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:54 | 7,745 | 4,605 / 3,140 | 382:50 | 2:58 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:31 | 1,411 | 812 / 599 | 326:25 | 13:53 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:49 | 11,111 | 5,563 / 5,548 | 321:02 | 1:44 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:10 | 11,763 | 7,285 / 4,477 | 253:10 | 1:17 |
| 9 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:34 | 10,870 | 5,810 / 5,059 | 236:53 | 1:18 |
| 10 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:10 | 9,454 | 4,211 / 5,243 | 218:21 | 1:23 |
| 11 | 116 St (B,C) ↔ 116 St (2,3) | 7:44 | 1,933 | 848 / 1,086 | 197:16 | 6:07 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:16 | 6,581 | 4,788 / 1,793 | 186:18 | 1:42 |
| 13 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:02 | 5,271 | 2,583 / 2,688 | 174:19 | 1:59 |
| 14 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:35 | 2,146 | 1,031 / 1,115 | 169:21 | 4:44 |
| 15 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:08 | 4,234 | 2,254 / 1,980 | 167:32 | 2:22 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:54 | 5,951 | 3,379 / 2,572 | 162:04 | 1:38 |
| 17 | 135 St (B,C) ↔ 135 St (2,3) | 9:41 | 1,872 | 838 / 1,035 | 138:49 | 4:27 |
| 18 | 116 St (6) ↔ 116 St (2,3) | 10:54 | 2,475 | 923 / 1,552 | 138:07 | 3:21 |
| 19 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:17 | 5,440 | 2,447 / 2,993 | 129:11 | 1:25 |
| 20 | Rector St (1) ↔ Wall St (4,5) | 3:11 | 4,098 | 2,054 / 2,044 | 124:02 | 1:49 |
| 21 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:38 | 996 | 556 / 441 | 123:12 | 7:25 |
| 22 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:02 | 1,351 | 526 / 824 | 118:53 | 5:17 |
| 23 | 86 St (4,5,6) ↔ 86 St (Q) | 7:22 | 2,028 | 1,491 / 537 | 112:25 | 3:20 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:12 | 1,130 | 498 / 632 | 93:30 | 4:58 |
| 25 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:55 | 1,838 | 901 / 937 | 91:59 | 3:00 |
| 26 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:30 | 5,992 | 3,677 / 2,315 | 91:44 | 0:55 |
| 27 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:49 | 820 | 75 / 746 | 86:04 | 6:18 |
| 28 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:21 | 1,755 | 1,131 / 624 | 84:13 | 2:53 |
| 29 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:57 | 1,212 | 826 / 386 | 81:14 | 4:01 |
| 30 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:46 | 751 | 499 / 253 | 79:43 | 6:22 |
| 31 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:23 | 740 | 285 / 455 | 76:28 | 6:12 |
| 32 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:50 | 314 | 224 / 90 | 73:27 | 14:03 |
| 33 | Canal St (A,C,E) ↔ Canal St (1) | 3:20 | 2,126 | 1,207 / 918 | 71:03 | 2:00 |
| 34 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 9:58 | 1,168 | 532 / 637 | 68:41 | 3:32 |
| 35 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:37 | 1,535 | 712 / 823 | 66:05 | 2:35 |
| 36 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:33 | 4,237 | 1,993 / 2,245 | 61:59 | 0:53 |
| 37 | Rector St (R,W) ↔ Wall St (4,5) | 2:27 | 1,619 | 892 / 726 | 57:09 | 2:07 |
| 38 | 49 St (N,R,W) ↔ 50 St (1) | 2:42 | 6,676 | 2,972 / 3,704 | 54:35 | 0:29 |
| 39 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:15 | 1,264 | 548 / 715 | 52:36 | 2:30 |
| 40 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:32 | 462 | 296 / 166 | 52:21 | 6:48 |
| 41 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:43 | 743 | 393 / 349 | 51:32 | 4:10 |
| 42 | Canal St (A,C,E) ↔ Franklin St (1) | 4:00 | 1,395 | 1,030 / 365 | 50:47 | 2:11 |
| 43 | 96 St (6) ↔ 96 St (Q) | 6:38 | 1,073 | 960 / 113 | 49:16 | 2:45 |
| 44 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:34 | 1,171 | 576 / 595 | 48:15 | 2:28 |
| 45 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 3,970 | 2,064 / 1,906 | 47:10 | 0:43 |
| 46 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:52 | 1,025 | 415 / 610 | 45:02 | 2:38 |
| 47 | 57 St (M) ↔ 59 St-Columbus Circle (1,A,B,C,D) | 8:48 | 2,601 | 1,664 / 936 | 42:29 | 0:59 |
| 48 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:10 | 2,280 | 1,424 / 856 | 41:45 | 1:06 |
| 49 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:05 | 779 | 485 / 294 | 41:19 | 3:11 |
| 50 | Dyckman St (A) ↔ Dyckman St (1) | 7:52 | 528 | 237 / 291 | 39:51 | 4:32 |

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 273,126 | 215,131 | -57,995 |
| 2 | 50 St (1) | 0 | 23,671 | +23,671 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,670 | 32,603 | +21,933 |
| 4 | Fulton St (G) | 0 | 15,008 | +15,008 |
| 5 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 210,667 | 196,143 | -14,525 |
| 6 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 12,233 | 25,987 | +13,754 |
| 7 | Hoyt St (2,3) | 0 | 13,701 | +13,701 |
| 8 | 50 St (C,E) | 6,839 | 20,076 | +13,237 |
| 9 | Broadway (G) | 0 | 12,173 | +12,173 |
| 10 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 46,168 | 34,954 | -11,214 |
| 11 | 14 St/6 Av (1,2,3,F,L,M) | 73,405 | 62,214 | -11,191 |
| 12 | Hoyt-Schermerhorn Sts (A,C,G) | 30,255 | 40,819 | +10,564 |
| 13 | 49 St (N,R,W) | 79 | 10,458 | +10,379 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 22,180 | 13,497 | -8,682 |
| 15 | 7 Av (B,D,E) | 43,090 | 51,589 | +8,499 |
| 16 | 149 St-Hostos (2,4,5) | 32,512 | 24,056 | -8,456 |
| 17 | Lorimer St (J,M) | 101 | 7,635 | +7,534 |
| 18 | Jay St-MetroTech (A,C,F,R) | 68,038 | 60,568 | -7,470 |
| 19 | 125 St (4,5,6) | 59,247 | 51,838 | -7,410 |
| 20 | Lexington Av/63 St (M,Q) | 64,666 | 57,543 | -7,124 |
| 21 | Lafayette Av (C) | 0 | 6,892 | +6,892 |
| 22 | Wall St (4,5) | 0 | 6,485 | +6,485 |
| 23 | 4 Av-9 St (F,G,R) | 18,061 | 11,753 | -6,308 |
| 24 | Hewes St (J,M) | 23 | 6,230 | +6,207 |
| 25 | Lexington Av/59 St (4,5,6,N,R,W) | 100,987 | 94,791 | -6,196 |
| 26 | Canal St (A,C,E) | 2,471 | 8,606 | +6,135 |
| 27 | Grand Central-42 St (4,5,6,7,S) | 102,072 | 96,078 | -5,994 |
| 28 | Christopher St-Stonewall (1) | 0 | 5,909 | +5,909 |
| 29 | DeKalb Av (B,Q,R) | 26,835 | 32,371 | +5,537 |
| 30 | Rector St (1) | 0 | 5,375 | +5,375 |
| 31 | 168 St-Washington Hts (1,A,C) | 18,892 | 13,721 | -5,172 |
| 32 | Queens Plaza (E,F,R) | 15,608 | 20,762 | +5,154 |
| 33 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 12,162 | 17,314 | +5,151 |
| 34 | 34 St-Penn Station (1,2,3) | 2,793 | 7,732 | +4,940 |
| 35 | 23 St (1) | 0 | 4,701 | +4,701 |
| 36 | Queensboro Plaza (7,N,W) | 56,500 | 61,179 | +4,679 |
| 37 | Nevins St (2,3,4,5) | 9,851 | 14,506 | +4,656 |
| 38 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 106,265 | 110,788 | +4,523 |
| 39 | Prince St (R,W) | 6 | 4,457 | +4,451 |
| 40 | 116 St (2,3) | 56 | 4,444 | +4,387 |
| 41 | City Hall (R,W) | 0 | 4,307 | +4,307 |
| 42 | 145 St (1) | 0 | 4,234 | +4,234 |
| 43 | Fulton St (2,3,4,5,A,C,J,Z) | 57,534 | 53,541 | -3,993 |
| 44 | 57 St (M) | 247 | 4,158 | +3,911 |
| 45 | Court Sq-23 St (7,E,F,G) | 51,721 | 55,488 | +3,768 |
| 46 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 138,647 | 134,896 | -3,752 |
| 47 | Myrtle-Wyckoff Avs (L,M) | 15,505 | 11,763 | -3,743 |
| 48 | W 4 St-Wash Sq (A,B,C,D,E,F,M) | 73,739 | 77,420 | +3,680 |
| 49 | 34 St-Herald Sq (B,D,F,M,N,Q,R,W) | 71,810 | 68,137 | -3,673 |
| 50 | Franklin Av-Medgar Evers College/Botanic Garden (2,3,4,5,S) | 23,067 | 19,476 | -3,592 |
