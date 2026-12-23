# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (22 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/free_transfers.md`.

## Summary

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,181,290 |
| Riders making a free transfer out of the system | (6.5%) 270,046 |
| Rider time saved a day (h:mm) | 11,280:48 |
| By riders making a free transfer | 7,735:25 |
| By the rest, splitting differently (not attributed) | 3,545:22 |
| Time saved per rider making one | 1:43 |

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:58 | 12,788 | 5,741 / 7,047 | 787:25 | 3:42 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:38 | 6,822 | 3,198 / 3,623 | 654:27 | 5:45 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:36 | 5,193 | 1,317 / 3,876 | 580:40 | 6:43 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:00 | 3,489 | 1,469 / 2,019 | 480:24 | 8:16 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:54 | 8,139 | 4,791 / 3,348 | 392:49 | 2:54 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:31 | 1,487 | 857 / 631 | 353:51 | 14:16 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:49 | 11,359 | 5,673 / 5,686 | 325:43 | 1:43 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:10 | 11,953 | 7,456 / 4,497 | 255:38 | 1:17 |
| 9 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:34 | 10,239 | 5,524 / 4,715 | 220:58 | 1:18 |
| 10 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:10 | 9,568 | 4,359 / 5,209 | 220:38 | 1:23 |
| 11 | 116 St (B,C) ↔ 116 St (2,3) | 7:44 | 2,080 | 924 / 1,156 | 206:24 | 5:57 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:16 | 6,684 | 4,914 / 1,770 | 187:11 | 1:41 |
| 13 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:35 | 2,336 | 1,109 / 1,227 | 181:06 | 4:39 |
| 14 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:08 | 4,439 | 2,377 / 2,062 | 177:57 | 2:24 |
| 15 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:02 | 5,540 | 2,717 / 2,823 | 174:16 | 1:53 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:54 | 5,868 | 3,406 / 2,462 | 161:05 | 1:39 |
| 17 | 116 St (6) ↔ 116 St (2,3) | 10:54 | 2,478 | 949 / 1,529 | 138:35 | 3:21 |
| 18 | 135 St (B,C) ↔ 135 St (2,3) | 9:41 | 1,876 | 809 / 1,067 | 137:02 | 4:23 |
| 19 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:38 | 1,054 | 597 / 457 | 131:39 | 7:29 |
| 20 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:17 | 5,559 | 2,459 / 3,099 | 131:33 | 1:25 |
| 21 | Rector St (1) ↔ Wall St (4,5) | 3:11 | 4,129 | 2,033 / 2,096 | 123:57 | 1:48 |
| 22 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:02 | 1,386 | 547 / 839 | 121:00 | 5:14 |
| 23 | 86 St (4,5,6) ↔ 86 St (Q) | 7:22 | 2,162 | 1,603 / 560 | 118:09 | 3:17 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:12 | 1,141 | 463 / 679 | 94:53 | 4:59 |
| 25 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:30 | 6,162 | 3,701 / 2,461 | 92:18 | 0:54 |
| 26 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:55 | 1,838 | 886 / 952 | 91:16 | 2:59 |
| 27 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:49 | 848 | 76 / 772 | 89:14 | 6:19 |
| 28 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:21 | 1,866 | 1,193 / 673 | 88:02 | 2:50 |
| 29 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:57 | 1,263 | 860 / 403 | 84:34 | 4:01 |
| 30 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:23 | 794 | 304 / 490 | 82:07 | 6:12 |
| 31 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:46 | 738 | 501 / 237 | 74:56 | 6:06 |
| 32 | Canal St (A,C,E) ↔ Canal St (1) | 3:20 | 2,311 | 1,400 / 911 | 72:50 | 1:53 |
| 33 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 9:58 | 1,223 | 546 / 678 | 70:42 | 3:28 |
| 34 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:50 | 313 | 222 / 91 | 70:26 | 13:29 |
| 35 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:33 | 4,315 | 2,021 / 2,295 | 64:41 | 0:54 |
| 36 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:37 | 1,535 | 694 / 841 | 63:39 | 2:29 |
| 37 | Rector St (R,W) ↔ Wall St (4,5) | 2:27 | 1,626 | 864 / 762 | 56:19 | 2:05 |
| 38 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:32 | 492 | 318 / 174 | 55:44 | 6:48 |
| 39 | 57 St (M) ↔ 59 St-Columbus Circle (1,A,B,C,D) | 8:48 | 2,934 | 1,934 / 1,000 | 54:46 | 1:07 |
| 40 | 49 St (N,R,W) ↔ 50 St (1) | 2:42 | 6,718 | 3,019 / 3,699 | 53:49 | 0:29 |
| 41 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:43 | 771 | 414 / 357 | 53:23 | 4:09 |
| 42 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:15 | 1,298 | 540 / 758 | 52:03 | 2:24 |
| 43 | 96 St (6) ↔ 96 St (Q) | 6:38 | 1,099 | 989 / 109 | 51:09 | 2:48 |
| 44 | Dyckman St (A) ↔ Dyckman St (1) | 7:52 | 610 | 262 / 348 | 49:08 | 4:50 |
| 45 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 4,065 | 2,065 / 2,000 | 48:36 | 0:43 |
| 46 | Canal St (A,C,E) ↔ Franklin St (1) | 4:00 | 1,338 | 987 / 351 | 48:32 | 2:11 |
| 47 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:34 | 1,258 | 626 / 632 | 48:14 | 2:18 |
| 48 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:05 | 818 | 522 / 296 | 44:47 | 3:17 |
| 49 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:10 | 2,265 | 1,453 / 813 | 42:30 | 1:08 |
| 50 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:52 | 1,079 | 394 / 685 | 42:29 | 2:22 |

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 275,266 | 216,768 | -58,498 |
| 2 | 50 St (1) | 0 | 23,617 | +23,617 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,758 | 32,343 | +21,585 |
| 4 | Fulton St (G) | 0 | 15,571 | +15,571 |
| 5 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 215,051 | 200,591 | -14,461 |
| 6 | Hoyt St (2,3) | 0 | 14,227 | +14,227 |
| 7 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 11,902 | 25,840 | +13,938 |
| 8 | 50 St (C,E) | 7,742 | 20,938 | +13,196 |
| 9 | Broadway (G) | 0 | 12,569 | +12,569 |
| 10 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 45,691 | 34,562 | -11,129 |
| 11 | 14 St/6 Av (1,2,3,F,L,M) | 73,921 | 63,016 | -10,905 |
| 12 | Hoyt-Schermerhorn Sts (A,C,G) | 32,191 | 42,983 | +10,792 |
| 13 | 49 St (N,R,W) | 82 | 10,428 | +10,346 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 23,166 | 14,217 | -8,949 |
| 15 | 149 St-Hostos (2,4,5) | 34,022 | 25,270 | -8,752 |
| 16 | Lorimer St (J,M) | 107 | 7,877 | +7,770 |
| 17 | Jay St-MetroTech (A,C,F,R) | 70,680 | 62,927 | -7,753 |
| 18 | 125 St (4,5,6) | 61,237 | 53,547 | -7,690 |
| 19 | 7 Av (B,D,E) | 45,481 | 52,879 | +7,399 |
| 20 | Lexington Av/63 St (M,Q) | 72,208 | 64,934 | -7,274 |
| 21 | Lafayette Av (C) | 0 | 7,175 | +7,175 |
| 22 | Wall St (4,5) | 0 | 6,557 | +6,557 |
| 23 | Hewes St (J,M) | 25 | 6,452 | +6,426 |
| 24 | Lexington Av/59 St (4,5,6,N,R,W) | 105,732 | 99,314 | -6,418 |
| 25 | 4 Av-9 St (F,G,R) | 18,420 | 12,054 | -6,366 |
| 26 | Canal St (A,C,E) | 2,717 | 8,892 | +6,176 |
| 27 | Grand Central-42 St (4,5,6,7,S) | 107,941 | 101,800 | -6,141 |
| 28 | Christopher St-Stonewall (1) | 0 | 5,708 | +5,708 |
| 29 | 168 St-Washington Hts (1,A,C) | 19,962 | 14,450 | -5,512 |
| 30 | DeKalb Av (B,Q,R) | 28,297 | 33,711 | +5,413 |
| 31 | Rector St (1) | 0 | 5,373 | +5,373 |
| 32 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 12,241 | 17,440 | +5,199 |
| 33 | Queens Plaza (E,F,R) | 14,559 | 19,592 | +5,032 |
| 34 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 110,754 | 115,693 | +4,939 |
| 35 | 34 St-Penn Station (1,2,3) | 2,801 | 7,654 | +4,853 |
| 36 | Nevins St (2,3,4,5) | 9,104 | 13,915 | +4,811 |
| 37 | Queensboro Plaza (7,N,W) | 59,256 | 63,937 | +4,681 |
| 38 | 116 St (2,3) | 59 | 4,591 | +4,532 |
| 39 | Prince St (R,W) | 6 | 4,526 | +4,520 |
| 40 | 23 St (1) | 0 | 4,509 | +4,509 |
| 41 | Fulton St (2,3,4,5,A,C,J,Z) | 59,617 | 55,132 | -4,485 |
| 42 | 145 St (1) | 0 | 4,439 | +4,439 |
| 43 | 57 St (M) | 296 | 4,605 | +4,309 |
| 44 | City Hall (R,W) | 0 | 4,285 | +4,285 |
| 45 | Court Sq-23 St (7,E,F,G) | 54,780 | 58,679 | +3,899 |
| 46 | Myrtle-Wyckoff Avs (L,M) | 15,943 | 12,091 | -3,852 |
| 47 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 144,788 | 140,995 | -3,793 |
| 48 | Hunts Point Av (6) | 1,985 | 5,672 | +3,687 |
| 49 | Franklin Av-Medgar Evers College/Botanic Garden (2,3,4,5,S) | 23,743 | 20,072 | -3,671 |
| 50 | Broadway Junction (A,C,J,L,Z) | 64,175 | 60,568 | -3,608 |
