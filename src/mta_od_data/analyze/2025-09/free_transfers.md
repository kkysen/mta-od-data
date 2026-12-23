# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (22 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/free_transfers.md`.

## Summary

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,181,290 |
| Riders making a free transfer out of the system | (6.4%) 267,396 |
| Rider time saved a day (h:mm) | 11,165:58 |
| By riders making a free transfer | 7,654:29 |
| By the rest, splitting differently (not attributed) | 3,511:29 |
| Time saved per rider making one | 1:43 |

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:59 | 13,015 | 5,966 / 7,049 | 795:04 | 3:40 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:40 | 6,824 | 3,203 / 3,621 | 655:00 | 5:46 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:38 | 5,199 | 1,316 / 3,883 | 580:57 | 6:42 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:02 | 3,178 | 1,477 / 1,702 | 446:33 | 8:26 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:56 | 8,213 | 4,863 / 3,350 | 395:12 | 2:53 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:33 | 1,543 | 858 / 685 | 368:08 | 14:19 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:50 | 11,382 | 5,694 / 5,688 | 325:20 | 1:43 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:12 | 11,987 | 7,461 / 4,526 | 255:35 | 1:17 |
| 9 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:11 | 9,626 | 4,385 / 5,241 | 220:48 | 1:23 |
| 10 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:49 | 10,244 | 5,527 / 4,717 | 220:45 | 1:18 |
| 11 | 116 St (B,C) ↔ 116 St (2,3) | 7:46 | 2,086 | 924 / 1,162 | 206:32 | 5:56 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:18 | 6,851 | 4,934 / 1,917 | 193:25 | 1:42 |
| 13 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:37 | 2,341 | 1,109 / 1,232 | 181:09 | 4:39 |
| 14 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:09 | 4,474 | 2,386 / 2,088 | 179:15 | 2:24 |
| 15 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:03 | 5,667 | 2,841 / 2,826 | 177:15 | 1:53 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:55 | 5,869 | 3,406 / 2,462 | 161:05 | 1:39 |
| 17 | 116 St (6) ↔ 116 St (2,3) | 10:56 | 2,518 | 950 / 1,568 | 140:58 | 3:22 |
| 18 | 135 St (B,C) ↔ 135 St (2,3) | 9:43 | 1,877 | 804 / 1,073 | 136:57 | 4:23 |
| 19 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:40 | 1,074 | 600 / 473 | 133:23 | 7:27 |
| 20 | Rector St (1) ↔ Wall St (4,5) | 3:13 | 4,133 | 2,033 / 2,100 | 124:00 | 1:48 |
| 21 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:03 | 1,386 | 547 / 839 | 121:00 | 5:14 |
| 22 | 86 St (4,5,6) ↔ 86 St (Q) | 7:23 | 2,163 | 1,603 / 560 | 118:11 | 3:17 |
| 23 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:18 | 4,725 | 2,461 / 2,264 | 102:18 | 1:18 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:13 | 1,141 | 463 / 679 | 94:52 | 4:59 |
| 25 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:57 | 1,851 | 887 / 964 | 91:47 | 2:59 |
| 26 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:51 | 848 | 76 / 772 | 89:14 | 6:19 |
| 27 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:24 | 1,889 | 1,201 / 688 | 89:14 | 2:50 |
| 28 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:59 | 1,288 | 884 / 403 | 86:57 | 4:03 |
| 29 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:25 | 795 | 304 / 490 | 82:02 | 6:12 |
| 30 | Canal St (A,C,E) ↔ Canal St (1) | 3:22 | 2,416 | 1,499 / 917 | 75:55 | 1:53 |
| 31 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:48 | 740 | 501 / 239 | 74:57 | 6:05 |
| 32 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 9:59 | 1,223 | 545 / 678 | 70:43 | 3:28 |
| 33 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:51 | 313 | 223 / 91 | 70:26 | 13:29 |
| 34 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:31 | 5,389 | 2,928 / 2,461 | 69:54 | 0:47 |
| 35 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:34 | 4,317 | 2,021 / 2,296 | 64:41 | 0:54 |
| 36 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:52 | 1,538 | 692 / 846 | 63:42 | 2:29 |
| 37 | 57 St (M) ↔ 59 St-Columbus Circle (1,A,B,C,D) | 8:49 | 3,076 | 1,934 / 1,142 | 58:47 | 1:09 |
| 38 | Rector St (R,W) ↔ Wall St (4,5) | 2:29 | 1,626 | 864 / 762 | 56:19 | 2:05 |
| 39 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:33 | 499 | 318 / 181 | 55:42 | 6:41 |
| 40 | 49 St (N,R,W) ↔ 50 St (1) | 2:44 | 6,736 | 3,023 / 3,713 | 53:33 | 0:29 |
| 41 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:44 | 771 | 414 / 357 | 53:23 | 4:09 |
| 42 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 4,197 | 2,066 / 2,132 | 52:26 | 0:45 |
| 43 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:17 | 1,311 | 552 / 759 | 52:13 | 2:23 |
| 44 | 96 St (6) ↔ 96 St (Q) | 6:39 | 1,098 | 989 / 109 | 51:08 | 2:48 |
| 45 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:35 | 1,258 | 626 / 632 | 48:15 | 2:18 |
| 46 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:07 | 818 | 522 / 296 | 44:47 | 3:17 |
| 47 | Dyckman St (A) ↔ Dyckman St (1) | 7:53 | 593 | 262 / 330 | 44:38 | 4:31 |
| 48 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:55 | 1,097 | 412 / 685 | 42:47 | 2:20 |
| 49 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:11 | 2,273 | 1,456 / 816 | 42:26 | 1:07 |
| 50 | 103 St (B,C) ↔ 103 St (1) | 10:25 | 672 | 262 / 410 | 38:54 | 3:28 |

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 275,266 | 217,280 | -57,985 |
| 2 | 50 St (1) | 0 | 23,063 | +23,063 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,758 | 32,373 | +21,615 |
| 4 | Fulton St (G) | 0 | 15,831 | +15,831 |
| 5 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 215,051 | 200,639 | -14,413 |
| 6 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 11,902 | 26,026 | +14,124 |
| 7 | Hoyt St (2,3) | 0 | 13,473 | +13,473 |
| 8 | 50 St (C,E) | 7,742 | 20,985 | +13,243 |
| 9 | Broadway (G) | 0 | 12,581 | +12,581 |
| 10 | 14 St/6 Av (1,2,3,F,L,M) | 73,921 | 62,753 | -11,167 |
| 11 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 45,691 | 34,888 | -10,803 |
| 12 | 49 St (N,R,W) | 82 | 10,392 | +10,310 |
| 13 | Hoyt-Schermerhorn Sts (A,C,G) | 32,191 | 42,352 | +10,161 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 23,166 | 14,215 | -8,951 |
| 15 | 149 St-Hostos (2,4,5) | 34,022 | 25,280 | -8,742 |
| 16 | Jay St-MetroTech (A,C,F,R) | 70,680 | 62,458 | -8,223 |
| 17 | Lorimer St (J,M) | 107 | 7,880 | +7,773 |
| 18 | Lafayette Av (C) | 0 | 7,320 | +7,320 |
| 19 | 125 St (4,5,6) | 61,237 | 53,924 | -7,312 |
| 20 | Lexington Av/63 St (M,Q) | 72,208 | 64,953 | -7,256 |
| 21 | 7 Av (B,D,E) | 45,481 | 52,683 | +7,202 |
| 22 | Wall St (4,5) | 0 | 6,454 | +6,454 |
| 23 | Hewes St (J,M) | 25 | 6,457 | +6,432 |
| 24 | Lexington Av/59 St (4,5,6,N,R,W) | 105,732 | 99,340 | -6,392 |
| 25 | 4 Av-9 St (F,G,R) | 18,420 | 12,091 | -6,329 |
| 26 | Grand Central-42 St (4,5,6,7,S) | 107,941 | 101,876 | -6,065 |
| 27 | Canal St (A,C,E) | 2,717 | 8,561 | +5,844 |
| 28 | Christopher St-Stonewall (1) | 0 | 5,770 | +5,770 |
| 29 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 110,754 | 116,240 | +5,487 |
| 30 | 168 St-Washington Hts (1,A,C) | 19,962 | 14,492 | -5,470 |
| 31 | Rector St (1) | 0 | 5,383 | +5,383 |
| 32 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 12,241 | 17,346 | +5,105 |
| 33 | 34 St-Penn Station (1,2,3) | 2,801 | 7,759 | +4,958 |
| 34 | Queens Plaza (E,F,R) | 14,559 | 19,505 | +4,945 |
| 35 | Nevins St (2,3,4,5) | 9,104 | 13,939 | +4,835 |
| 36 | DeKalb Av (B,Q,R) | 28,297 | 33,035 | +4,738 |
| 37 | Queensboro Plaza (7,N,W) | 59,256 | 63,955 | +4,699 |
| 38 | 23 St (1) | 0 | 4,628 | +4,628 |
| 39 | 116 St (2,3) | 59 | 4,625 | +4,566 |
| 40 | Prince St (R,W) | 6 | 4,528 | +4,523 |
| 41 | 145 St (1) | 0 | 4,474 | +4,474 |
| 42 | 57 St (M) | 296 | 4,751 | +4,455 |
| 43 | City Hall (R,W) | 0 | 4,293 | +4,293 |
| 44 | Fulton St (2,3,4,5,A,C,J,Z) | 59,617 | 55,506 | -4,111 |
| 45 | Court Sq-23 St (7,E,F,G) | 54,780 | 58,651 | +3,871 |
| 46 | Myrtle-Wyckoff Avs (L,M) | 15,943 | 12,097 | -3,846 |
| 47 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 144,788 | 141,025 | -3,763 |
| 48 | W 4 St-Wash Sq (A,B,C,D,E,F,M) | 73,693 | 77,444 | +3,751 |
| 49 | Franklin Av-Medgar Evers College/Botanic Garden (2,3,4,5,S) | 23,743 | 20,114 | -3,629 |
| 50 | Broadway Junction (A,C,J,L,Z) | 64,175 | 60,576 | -3,599 |
