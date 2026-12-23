# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (22 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/free_transfers.md`.

## Summary

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,181,290 |
| Riders making a free transfer out of the system | (6.5%) 270,201 |
| Rider time saved a day (h:mm) | 11,284:41 |
| By riders making a free transfer | 7,738:32 |
| By the rest, splitting differently (not attributed) | 3,546:10 |
| Time saved per rider making one | 1:43 |

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:58 | 12,748 | 5,738 / 7,010 | 784:00 | 3:41 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:38 | 6,821 | 3,198 / 3,623 | 654:26 | 5:45 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:36 | 5,193 | 1,317 / 3,876 | 580:40 | 6:42 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:00 | 3,489 | 1,469 / 2,019 | 480:24 | 8:16 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:54 | 8,120 | 4,775 / 3,345 | 391:41 | 2:54 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:31 | 1,487 | 857 / 631 | 353:51 | 14:16 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:49 | 11,377 | 5,673 / 5,704 | 328:45 | 1:44 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:10 | 11,965 | 7,456 / 4,508 | 256:26 | 1:17 |
| 9 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:34 | 10,227 | 5,528 / 4,699 | 223:47 | 1:19 |
| 10 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:10 | 9,514 | 4,314 / 5,199 | 219:32 | 1:23 |
| 11 | 116 St (B,C) ↔ 116 St (2,3) | 7:44 | 2,080 | 924 / 1,156 | 206:24 | 5:57 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:16 | 6,690 | 4,920 / 1,770 | 187:36 | 1:41 |
| 13 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:35 | 2,336 | 1,109 / 1,227 | 181:08 | 4:39 |
| 14 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:08 | 4,439 | 2,377 / 2,062 | 177:57 | 2:24 |
| 15 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:02 | 5,536 | 2,715 / 2,821 | 174:11 | 1:53 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:54 | 5,868 | 3,406 / 2,462 | 161:41 | 1:39 |
| 17 | 116 St (6) ↔ 116 St (2,3) | 10:54 | 2,478 | 949 / 1,529 | 138:35 | 3:21 |
| 18 | 135 St (B,C) ↔ 135 St (2,3) | 9:41 | 1,876 | 808 / 1,067 | 137:03 | 4:23 |
| 19 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:38 | 1,054 | 597 / 457 | 131:39 | 7:29 |
| 20 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:17 | 5,597 | 2,454 / 3,143 | 129:44 | 1:23 |
| 21 | Rector St (1) ↔ Wall St (4,5) | 3:11 | 4,132 | 2,036 / 2,096 | 124:00 | 1:48 |
| 22 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:02 | 1,385 | 547 / 838 | 121:00 | 5:14 |
| 23 | 86 St (4,5,6) ↔ 86 St (Q) | 7:22 | 2,165 | 1,603 / 563 | 117:59 | 3:16 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:12 | 1,141 | 463 / 679 | 94:53 | 4:59 |
| 25 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:30 | 6,162 | 3,700 / 2,462 | 92:16 | 0:54 |
| 26 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:55 | 1,838 | 886 / 952 | 91:16 | 2:59 |
| 27 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:49 | 848 | 76 / 772 | 89:13 | 6:19 |
| 28 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:21 | 1,866 | 1,193 / 673 | 88:02 | 2:50 |
| 29 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:57 | 1,262 | 860 / 403 | 84:25 | 4:01 |
| 30 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:23 | 794 | 304 / 490 | 82:07 | 6:12 |
| 31 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:46 | 738 | 501 / 237 | 74:56 | 6:06 |
| 32 | Canal St (A,C,E) ↔ Canal St (1) | 3:20 | 2,311 | 1,400 / 911 | 72:54 | 1:54 |
| 33 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 9:58 | 1,223 | 546 / 678 | 70:42 | 3:28 |
| 34 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:50 | 313 | 222 / 91 | 70:26 | 13:29 |
| 35 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:37 | 1,535 | 694 / 841 | 63:39 | 2:29 |
| 36 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:33 | 4,221 | 1,964 / 2,257 | 62:56 | 0:54 |
| 37 | Rector St (R,W) ↔ Wall St (4,5) | 2:27 | 1,623 | 861 / 762 | 56:13 | 2:05 |
| 38 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:32 | 492 | 318 / 174 | 55:44 | 6:48 |
| 39 | 57 St (M) ↔ 59 St-Columbus Circle (1,A,B,C,D) | 8:48 | 2,937 | 1,936 / 1,000 | 54:53 | 1:07 |
| 40 | 49 St (N,R,W) ↔ 50 St (1) | 2:42 | 6,718 | 3,019 / 3,699 | 53:47 | 0:29 |
| 41 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:43 | 770 | 414 / 357 | 53:21 | 4:09 |
| 42 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:15 | 1,295 | 538 / 757 | 51:58 | 2:24 |
| 43 | 96 St (6) ↔ 96 St (Q) | 6:38 | 1,099 | 989 / 109 | 51:09 | 2:48 |
| 44 | Dyckman St (A) ↔ Dyckman St (1) | 7:52 | 610 | 263 / 348 | 49:08 | 4:50 |
| 45 | Canal St (A,C,E) ↔ Franklin St (1) | 4:00 | 1,339 | 987 / 352 | 48:38 | 2:11 |
| 46 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:34 | 1,255 | 626 / 629 | 48:16 | 2:18 |
| 47 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 4,061 | 2,062 / 1,999 | 48:09 | 0:43 |
| 48 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:05 | 818 | 522 / 296 | 44:47 | 3:17 |
| 49 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:52 | 1,078 | 394 / 684 | 42:27 | 2:22 |
| 50 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:10 | 2,267 | 1,451 / 817 | 42:25 | 1:07 |

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 273,899 | 215,537 | -58,362 |
| 2 | 50 St (1) | 0 | 23,752 | +23,752 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,746 | 32,335 | +21,588 |
| 4 | Fulton St (G) | 0 | 15,530 | +15,530 |
| 5 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 215,592 | 201,070 | -14,523 |
| 6 | Hoyt St (2,3) | 0 | 14,258 | +14,258 |
| 7 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 11,893 | 25,789 | +13,897 |
| 8 | 50 St (C,E) | 7,744 | 20,997 | +13,253 |
| 9 | Broadway (G) | 0 | 12,568 | +12,568 |
| 10 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 44,879 | 33,881 | -10,998 |
| 11 | 14 St/6 Av (1,2,3,F,L,M) | 73,774 | 62,822 | -10,952 |
| 12 | Hoyt-Schermerhorn Sts (A,C,G) | 32,162 | 42,957 | +10,795 |
| 13 | 49 St (N,R,W) | 82 | 10,465 | +10,384 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 23,122 | 14,180 | -8,942 |
| 15 | 149 St-Hostos (2,4,5) | 34,022 | 25,270 | -8,752 |
| 16 | Lorimer St (J,M) | 107 | 7,877 | +7,770 |
| 17 | 125 St (4,5,6) | 61,235 | 53,545 | -7,690 |
| 18 | Jay St-MetroTech (A,C,F,R) | 70,611 | 62,925 | -7,685 |
| 19 | 7 Av (B,D,E) | 45,494 | 53,011 | +7,517 |
| 20 | Lexington Av/63 St (M,Q) | 71,505 | 64,280 | -7,225 |
| 21 | Lafayette Av (C) | 0 | 7,171 | +7,171 |
| 22 | Wall St (4,5) | 0 | 6,558 | +6,558 |
| 23 | Hewes St (J,M) | 25 | 6,452 | +6,427 |
| 24 | Lexington Av/59 St (4,5,6,N,R,W) | 105,674 | 99,259 | -6,415 |
| 25 | 4 Av-9 St (F,G,R) | 18,433 | 12,049 | -6,384 |
| 26 | Canal St (A,C,E) | 2,714 | 8,903 | +6,189 |
| 27 | Grand Central-42 St (4,5,6,7,S) | 107,784 | 101,659 | -6,126 |
| 28 | Christopher St-Stonewall (1) | 0 | 5,714 | +5,714 |
| 29 | 168 St-Washington Hts (1,A,C) | 19,960 | 14,448 | -5,512 |
| 30 | DeKalb Av (B,Q,R) | 28,266 | 33,750 | +5,483 |
| 31 | Rector St (1) | 0 | 5,375 | +5,375 |
| 32 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 12,237 | 17,440 | +5,203 |
| 33 | Queens Plaza (E,F,R) | 14,518 | 19,574 | +5,056 |
| 34 | 34 St-Penn Station (1,2,3) | 2,804 | 7,715 | +4,912 |
| 35 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 109,616 | 114,398 | +4,781 |
| 36 | Nevins St (2,3,4,5) | 10,357 | 15,098 | +4,741 |
| 37 | Queensboro Plaza (7,N,W) | 59,256 | 63,921 | +4,665 |
| 38 | 116 St (2,3) | 59 | 4,591 | +4,532 |
| 39 | 23 St (1) | 0 | 4,531 | +4,531 |
| 40 | Fulton St (2,3,4,5,A,C,J,Z) | 59,639 | 55,130 | -4,510 |
| 41 | 145 St (1) | 0 | 4,439 | +4,439 |
| 42 | Prince St (R,W) | 6 | 4,433 | +4,427 |
| 43 | 57 St (M) | 296 | 4,606 | +4,309 |
| 44 | City Hall (R,W) | 0 | 4,287 | +4,287 |
| 45 | Court Sq-23 St (7,E,F,G) | 54,756 | 58,615 | +3,859 |
| 46 | Myrtle-Wyckoff Avs (L,M) | 15,989 | 12,139 | -3,850 |
| 47 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 144,844 | 141,044 | -3,800 |
| 48 | Franklin Av-Medgar Evers College/Botanic Garden (2,3,4,5,S) | 23,676 | 19,971 | -3,705 |
| 49 | Hunts Point Av (6) | 1,985 | 5,672 | +3,687 |
| 50 | Broadway Junction (A,C,J,L,Z) | 64,151 | 60,559 | -3,592 |
