# Free transfers out of the system

Which transfers out of the system would save riders the most time if they were free, on an average weekday (22 weekdays, as `assign-range` routes them): routed as today, where the only free ones are Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, and with every walk between complexes on the streets free, out one entrance and in another, all at once.

A path's time saved is its OD row's mean journey as today less its own, from entering to leaving the train, split evenly between the transfers out of the system it makes. Two transfers serving the same riders split them, so either alone would save more than its share here. Changes between a complex's stations take `transfers.txt`'s flat times, mostly 180s, until the MTA publishes pathways. See `free_transfers_compute.py` for the rest.

Produced by `mta-od-data analyze free-transfers --month 2025-09 --markdown-out src/mta_od_data/analyze/2025-09/free_transfers.md`.

## Summary

<details open>
<summary>The table</summary>

| Measure | Value |
| --- | ---: |
| Riders on an average weekday | 4,181,290 |
| Riders making a free transfer out of the system | (6.3%) 264,143 |
| Rider time saved a day (h:mm) | 10,980:41 |
| By riders making a free transfer | 7,487:45 |
| By the rest, splitting differently (not attributed) | 3,492:56 |
| Time saved per rider making one | 1:42 |

</details>

## The 50 transfers saving the most

Each way's riders are in the order the transfer names its complexes.

<details open>
<summary>The table</summary>

| # | Transfer | Walk | Riders a day | Each way | Rider time saved a day (h:mm) | Time saved per rider |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Fulton St (G) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 5:59 | 12,411 | 5,839 / 6,572 | 745:44 | 3:36 |
| 2 | Broadway (G) ↔ Lorimer St (J,M) | 4:40 | 6,833 | 3,205 / 3,628 | 655:18 | 5:45 |
| 3 | Hewes St (J,M) ↔ Broadway (G) | 4:38 | 5,204 | 1,315 / 3,890 | 580:58 | 6:42 |
| 4 | Hunts Point Av (6) ↔ Simpson St (2,5) | 8:02 | 3,167 | 1,470 / 1,698 | 445:32 | 8:26 |
| 5 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Hoyt St (2,3) | 3:56 | 8,137 | 4,830 / 3,307 | 387:23 | 2:51 |
| 6 | Whitlock Av (6) ↔ Freeman St (2,5) | 9:33 | 1,530 | 845 / 685 | 368:02 | 14:26 |
| 7 | 59 St-Columbus Circle (1,A,B,C,D) ↔ 57 St-7 Av (N,Q,R,W) | 5:50 | 11,174 | 5,554 / 5,620 | 314:51 | 1:41 |
| 8 | 50 St (C,E) ↔ 50 St (1) | 3:12 | 11,853 | 7,392 / 4,461 | 246:06 | 1:15 |
| 9 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) ↔ Fulton St (2,3,4,5,A,C,J,Z) | 2:11 | 9,588 | 4,373 / 5,216 | 218:59 | 1:22 |
| 10 | 7 Av (B,D,E) ↔ 57 St-7 Av (N,Q,R,W) | 3:49 | 10,130 | 5,459 / 4,671 | 215:08 | 1:16 |
| 11 | 116 St (B,C) ↔ 116 St (2,3) | 7:46 | 2,073 | 920 / 1,153 | 206:09 | 5:58 |
| 12 | Chambers St (1,2,3) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:18 | 6,847 | 4,932 / 1,916 | 193:06 | 1:42 |
| 13 | 36 St (M,R) ↔ 39 Av-Dutch Kills (N,W) | 5:37 | 2,340 | 1,109 / 1,231 | 181:13 | 4:39 |
| 14 | 145 St (A,B,C,D) ↔ 145 St (1) | 8:09 | 4,460 | 2,378 / 2,082 | 178:05 | 2:24 |
| 15 | Lafayette Av (C) ↔ Atlantic Av (2,3,4,5,B,D,N,Q,R) | 6:03 | 5,662 | 2,840 / 2,822 | 175:30 | 1:52 |
| 16 | Queens Plaza (E,F,R) ↔ Queensboro Plaza (7,N,W) | 4:55 | 5,832 | 3,385 / 2,446 | 160:19 | 1:39 |
| 17 | 135 St (B,C) ↔ 135 St (2,3) | 9:43 | 1,877 | 804 / 1,073 | 136:53 | 4:23 |
| 18 | Longwood Av (6) ↔ Prospect Av (2,5) | 8:40 | 1,058 | 594 / 464 | 132:53 | 7:32 |
| 19 | 116 St (6) ↔ 116 St (2,3) | 10:56 | 2,396 | 910 / 1,486 | 126:43 | 3:10 |
| 20 | Bedford Park Blvd (B,D) ↔ Bedford Park Blvd-Lehman College (4) | 5:03 | 1,373 | 545 / 828 | 120:30 | 5:16 |
| 21 | Rector St (1) ↔ Wall St (4,5) | 3:13 | 4,102 | 2,018 / 2,084 | 119:32 | 1:45 |
| 22 | 86 St (4,5,6) ↔ 86 St (Q) | 7:23 | 2,167 | 1,607 / 559 | 117:24 | 3:15 |
| 23 | Hoyt St (2,3) ↔ Jay St-MetroTech (A,C,F,R) | 3:18 | 4,692 | 2,445 / 2,248 | 100:06 | 1:17 |
| 24 | Fordham Rd (B,D) ↔ Fordham Rd (4) | 5:13 | 1,125 | 455 / 670 | 94:16 | 5:02 |
| 25 | Flushing Av (G) ↔ Lorimer St (J,M) | 8:51 | 847 | 76 / 772 | 89:09 | 6:19 |
| 26 | 125 St (4,5,6) ↔ 125 St (2,3) | 11:24 | 1,831 | 1,155 / 676 | 83:15 | 2:44 |
| 27 | Fulton St (G) ↔ Nevins St (2,3,4,5) | 6:59 | 1,245 | 851 / 393 | 82:39 | 3:59 |
| 28 | Kingsbridge Rd (B,D) ↔ Kingsbridge Rd (4) | 5:25 | 788 | 303 / 485 | 81:54 | 6:14 |
| 29 | 110 St (6) ↔ 110 St-Malcolm X Plaza (2,3) | 11:57 | 1,773 | 857 / 916 | 80:47 | 2:44 |
| 30 | Canal St (A,C,E) ↔ Canal St (1) | 3:22 | 2,415 | 1,499 / 916 | 75:51 | 1:53 |
| 31 | Cathedral Pkwy (110 St) (B,C) ↔ 110 St-Malcolm X Plaza (2,3) | 8:48 | 734 | 496 / 238 | 74:39 | 6:06 |
| 32 | Hewes St (J,M) ↔ Metropolitan Av/Lorimer St (G,L) | 9:59 | 1,223 | 545 / 678 | 70:43 | 3:28 |
| 33 | Hunts Point Av (6) ↔ Intervale Av (2,5) | 9:51 | 313 | 223 / 91 | 70:26 | 13:29 |
| 34 | Hoyt-Schermerhorn Sts (A,C,G) ↔ DeKalb Av (B,Q,R) | 6:31 | 5,345 | 2,897 / 2,448 | 66:37 | 0:45 |
| 35 | Prince St (R,W) ↔ Broadway-Lafayette St/Bleecker St (6,B,D,F,M) | 3:34 | 4,304 | 2,013 / 2,291 | 64:15 | 0:54 |
| 36 | 125 St (A,B,C,D) ↔ 125 St (2,3) | 9:52 | 1,534 | 691 / 843 | 63:46 | 2:30 |
| 37 | 57 St (M) ↔ 59 St-Columbus Circle (1,A,B,C,D) | 8:49 | 3,075 | 1,934 / 1,142 | 58:44 | 1:09 |
| 38 | Rector St (R,W) ↔ Wall St (4,5) | 2:29 | 1,634 | 876 / 758 | 56:07 | 2:04 |
| 39 | 145 St (A,B,C,D) ↔ 145 St (3) | 11:33 | 499 | 318 / 181 | 55:42 | 6:41 |
| 40 | Parsons Blvd (F) ↔ Jamaica Center-Parsons/Archer (E,J,Z) | 9:44 | 771 | 414 / 357 | 53:23 | 4:09 |
| 41 | Hoyt-Schermerhorn Sts (A,C,G) ↔ Nevins St (2,3,4,5) | 7:17 | 1,297 | 549 / 748 | 51:03 | 2:22 |
| 42 | 96 St (6) ↔ 96 St (Q) | 6:39 | 1,095 | 986 / 109 | 50:56 | 2:47 |
| 43 | Borough Hall/Court St (2,3,4,5,R) ↔ Jay St-MetroTech (A,C,F,R) | 5:25 | 4,173 | 2,055 / 2,118 | 50:40 | 0:44 |
| 44 | 49 St (N,R,W) ↔ 50 St (1) | 2:44 | 6,589 | 2,939 / 3,650 | 48:55 | 0:27 |
| 45 | Sutphin Blvd (F) ↔ Sutphin Blvd-Archer Av-JFK Airport (E,J,Z) | 8:35 | 1,258 | 626 / 632 | 48:14 | 2:18 |
| 46 | Dyckman St (A) ↔ Dyckman St (1) | 7:53 | 592 | 262 / 330 | 44:39 | 4:31 |
| 47 | Tremont Av (B,D) ↔ Burnside Av (4) | 7:07 | 800 | 508 / 292 | 43:38 | 3:16 |
| 48 | Nostrand Av (A,C) ↔ Franklin Av (C,S) | 6:55 | 1,097 | 412 / 685 | 42:46 | 2:20 |
| 49 | City Hall (R,W) ↔ Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 3:11 | 2,269 | 1,453 / 816 | 42:17 | 1:07 |
| 50 | 103 St (B,C) ↔ 103 St (1) | 10:25 | 633 | 246 / 387 | 37:38 | 3:34 |

</details>

## The 50 complexes whose transfers change the most

Riders changing trains at each complex, today and with free walks: each change from one ride to the next counted once at each complex it gets off or on at (once if both), as `mta-od-data ridership`'s Riders Transferring counts them, but of the riders above, as routed, without fare evaders, and by the MTA's complexes alone, not combined ones like Times Sq's.

<details open>
<summary>The table</summary>

| # | Complex | Riders transferring today | With free walks | Change |
| ---: | --- | ---: | ---: | ---: |
| 1 | Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W) | 275,937 | 218,078 | -57,859 |
| 2 | 50 St (1) | 0 | 22,714 | +22,714 |
| 3 | 57 St-7 Av (N,Q,R,W) | 10,625 | 31,948 | +21,323 |
| 4 | Fulton St (G) | 0 | 15,180 | +15,180 |
| 5 | Chambers St/WTC/Park Pl/Cortlandt St (2,3,A,C,E,R,W) | 11,880 | 25,917 | +14,037 |
| 6 | 14 St-Union Sq (4,5,6,L,N,Q,R,W) | 213,469 | 199,872 | -13,597 |
| 7 | Hoyt St (2,3) | 0 | 13,363 | +13,363 |
| 8 | 50 St (C,E) | 7,624 | 20,774 | +13,149 |
| 9 | Broadway (G) | 0 | 12,594 | +12,594 |
| 10 | 42 St-Bryant Pk/5 Av (7,B,D,F,M) | 46,526 | 35,375 | -11,150 |
| 11 | 14 St/6 Av (1,2,3,F,L,M) | 73,008 | 62,211 | -10,798 |
| 12 | Hoyt-Schermerhorn Sts (A,C,G) | 31,939 | 42,087 | +10,148 |
| 13 | 49 St (N,R,W) | 81 | 10,220 | +10,139 |
| 14 | 161 St-Yankee Stadium (4,B,D) | 22,889 | 14,075 | -8,814 |
| 15 | 149 St-Hostos (2,4,5) | 33,551 | 25,115 | -8,436 |
| 16 | Jay St-MetroTech (A,C,F,R) | 69,986 | 61,978 | -8,008 |
| 17 | Lorimer St (J,M) | 107 | 7,888 | +7,781 |
| 18 | 7 Av (B,D,E) | 44,791 | 52,233 | +7,442 |
| 19 | Grand Central-42 St (4,5,6,7,S) | 128,483 | 121,168 | -7,314 |
| 20 | Lafayette Av (C) | 0 | 7,312 | +7,312 |
| 21 | 125 St (4,5,6) | 61,477 | 54,244 | -7,234 |
| 22 | Lexington Av/63 St (M,Q) | 70,892 | 63,822 | -7,070 |
| 23 | Hewes St (J,M) | 25 | 6,462 | +6,437 |
| 24 | Wall St (4,5) | 0 | 6,421 | +6,421 |
| 25 | 4 Av-9 St (F,G,R) | 19,692 | 13,305 | -6,387 |
| 26 | Lexington Av/59 St (4,5,6,N,R,W) | 99,779 | 93,474 | -6,305 |
| 27 | Canal St (A,C,E) | 2,707 | 8,542 | +5,835 |
| 28 | Christopher St-Stonewall (1) | 0 | 5,763 | +5,763 |
| 29 | 168 St-Washington Hts (1,A,C) | 19,910 | 14,476 | -5,433 |
| 30 | Rector St (1) | 0 | 5,346 | +5,346 |
| 31 | Brooklyn Bridge-City Hall/Chambers St (4,5,6,J,Z) | 12,309 | 17,293 | +4,984 |
| 32 | Atlantic Av (2,3,4,5,B,D,N,Q,R) | 110,859 | 115,812 | +4,953 |
| 33 | Queens Plaza (E,F,R) | 14,516 | 19,430 | +4,914 |
| 34 | 34 St-Penn Station (1,2,3) | 2,787 | 7,685 | +4,897 |
| 35 | Queensboro Plaza (7,N,W) | 55,463 | 60,288 | +4,825 |
| 36 | DeKalb Av (B,Q,R) | 28,185 | 32,948 | +4,763 |
| 37 | Nevins St (2,3,4,5) | 9,155 | 13,885 | +4,730 |
| 38 | 23 St (1) | 0 | 4,600 | +4,600 |
| 39 | Prince St (R,W) | 6 | 4,515 | +4,509 |
| 40 | 145 St (1) | 0 | 4,460 | +4,460 |
| 41 | 57 St (M) | 293 | 4,744 | +4,451 |
| 42 | 116 St (2,3) | 58 | 4,489 | +4,431 |
| 43 | City Hall (R,W) | 0 | 4,281 | +4,281 |
| 44 | Fulton St (2,3,4,5,A,C,J,Z) | 59,432 | 55,460 | -3,972 |
| 45 | Myrtle-Wyckoff Avs (L,M) | 15,950 | 12,106 | -3,844 |
| 46 | W 4 St-Wash Sq (A,B,C,D,E,F,M) | 73,549 | 77,297 | +3,748 |
| 47 | Franklin Av-Medgar Evers College/Botanic Garden (2,3,4,5,S) | 23,812 | 20,179 | -3,633 |
| 48 | Broadway Junction (A,C,J,L,Z) | 64,157 | 60,568 | -3,588 |
| 49 | Jackson Hts-Roosevelt Av/74 St-Broadway (7,E,F,M,R) | 141,816 | 138,262 | -3,555 |
| 50 | Court Sq-23 St (7,E,F,G) | 54,498 | 57,973 | +3,475 |

</details>
