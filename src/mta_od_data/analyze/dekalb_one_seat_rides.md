# One-Seat Ride Analysis for Deinterlining 6 Av Express/Broadway Express at Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg))

Scenario: average weekday ridership (60 distinct days in the data, 2025-01 to 2025-12) on trains originating at stations served by ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg), south of Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)), with destinations north of it (that is, trips that cross the junction). A one-seat ride is a trip without a transfer.

Produced by `mta-od-data analyze one-seat-rides --routes B,D,N,Q,R --primary-routes B,D,N,Q --trunk-b N,Q,R --all-corridor-scenarios --csv-out data/dekalb_weekday_pairs.csv --markdown-out src/mta_od_data/analyze/dekalb_one_seat_rides.md`.

---

## Scenario Comparison

Every scenario below has the same average weekday ridership, 163,203/weekday. Only the number of those riders who get a one-seat ride changes. A close one-seat ride needs no train change, only a short walk at the end. The "Close 1-Seat" percentage is of the riders without a direct one-seat ride. The other percentages are of all riders.

<details open>
<summary>Table</summary>

| Scenario | Total Riders | Direct 1-Seat | Close 1-Seat | Effective 1-Seat |
| --- | --- | --- | --- | --- |
| ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) on 4 Av express, ![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) on Brighton | 163,203 | 67,134 (41.1%) | 16,718 (17.4%) | 83,852 (51.4%) |
| ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) on 4 Av express, ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) on Brighton | 163,203 | 57,173 (35.0%) | 22,836 (21.5%) | 80,009 (49.0%) |
| ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) on 4 Av express, ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) on Brighton | 163,203 | 53,002 (32.5%) | 22,415 (20.3%) | 75,417 (46.2%) |

</details>

---

## ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) on 4 Av Express, ![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) on Brighton

### Top 25 Origin/Destination Pairs

<details open>
<summary>Table</summary>

| # | Riders | % Total | % 1-Seat | Type | Close? | Dist | Origin→Destination | 1-Seat Destination |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 727 | 0.45% | 1.08% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 2 | 621 | 0.38% | 0.92% | 1-seat | close | 0m | 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg))→Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg)) | |
| 3 | 583 | 0.36% | 0.87% | 1-seat | close | 0m | 7 Av (![Q](/src/mta_od_data/bullets/Q.svg))→14 St-Union Sq (![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 4 | 471 | 0.29% | 0.70% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 5 | 455 | 0.28% | 0.68% | 1-seat | close | 0m | 8 Av (![N](/src/mta_od_data/bullets/N.svg))→Canal St (![N](/src/mta_od_data/bullets/N.svg)) | |
| 6 | 449 | 0.28% | 0.67% | 1-seat | close | 0m | 59 St (![N](/src/mta_od_data/bullets/N.svg))→Atlantic Av (![N](/src/mta_od_data/bullets/N.svg)) | |
| 7 | 416 | 0.25% | 0.62% | 1-seat | close | 0m | Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 8 | 403 | 0.25% | 0.60% | 1-seat | close | 0m | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 9 | 396 | 0.24% | 0.59% | 1-seat | close | 0m | Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 10 | 396 | 0.24% | 0.59% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg))→47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg)) | |
| 11 | 363 | 0.22% | 0.54% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 12 | 356 | 0.22% | 0.53% | 1-seat | close | 0m | Church Av (![Q](/src/mta_od_data/bullets/Q.svg))→14 St-Union Sq (![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 13 | 346 | 0.21% | 0.52% | 1-seat | close | 0m | 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg))→34 St-Herald Sq (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg)) | |
| 14 | 343 | 0.21% | 0.51% | 1-seat | close | 0m | 59 St (![N](/src/mta_od_data/bullets/N.svg))→34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg)) | |
| 15 | 338 | 0.21% | 0.50% | 1-seat | close | 0m | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg))→Times Sq-42 St/PABT (![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 16 | 338 | 0.21% | 0.50% | 1-seat | close | 0m | Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 17 | 334 | 0.20% | 0.50% | 1-seat | close | 0m | Prospect Park (![Q](/src/mta_od_data/bullets/Q.svg))→14 St-Union Sq (![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 18 | 330 | 0.20% | 0.49% | 1-seat | close | 0m | Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 19 | 329 | 0.20% | | xfer | close | 0m | 86 St (![R](/src/mta_od_data/bullets/R.svg))→Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg)) | Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 328 | 0.20% | 0.49% | 1-seat | close | 0m | 8 Av (![N](/src/mta_od_data/bullets/N.svg))→Atlantic Av (![N](/src/mta_od_data/bullets/N.svg)) | |
| 21 | 325 | 0.20% | 0.48% | 1-seat | close | 0m | Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 22 | 321 | 0.20% | 0.48% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg))→42 St-Bryant Pk/5 Av (![B](/src/mta_od_data/bullets/B.svg)) | |
| 23 | 321 | 0.20% | 0.48% | 1-seat | close | 0m | 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 24 | 320 | 0.20% | 0.48% | 1-seat | close | 0m | Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg))→14 St-Union Sq (![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 25 | 309 | 0.19% | 0.46% | 1-seat | close | 0m | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |

</details>

### Top 25 Destination Stations, Summed across All Origins

Sorted by the number of one-seat riders going to each destination, out of 67,134/weekday one-seat riders in total.

<details open>
<summary>Table</summary>

| Riders | 1-Seat % | % All 1-Seat | Close? | Dist | Destination |
| --- | --- | --- | --- | --- | --- |
| 9,882 | 83.0% | 12.22% | 100% | 0m | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 9,334 | 78.3% | 10.88% | 100% | 0m | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 6,795 | 73.2% | 7.41% | 76% | 211m | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 5,881 | 84.3% | 7.38% | 0% | 816m | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6,365 | 72.2% | 6.85% | 100% | 51m | Times Sq-42 St/PABT (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 5,982 | 75.8% | 6.75% | 67% | 170m | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 5,402 | 62.4% | 5.02% | 0% | 609m | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4,413 | 64.0% | 4.21% | 68% | 391m | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 3,583 | 66.8% | 3.57% | 100% | 191m | 42 St-Bryant Pk/5 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,340 | 81.2% | 2.83% | 100% | 34m | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 3,941 | 45.5% | 2.67% | 0% | 943m | Chambers St/WTC/Park Pl/Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2,636 | 64.0% | 2.51% | 57% | 457m | Broadway-Lafayette St/Bleecker St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 3,441 | 48.4% | 2.48% | 0% | 764m | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 2,685 | 57.6% | 2.30% | 0% | 782m | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,268 | 62.1% | 2.10% | 0% | 413m | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,271 | 60.9% | 2.06% | 0% | 1236m | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 2,603 | 41.0% | 1.59% | 0% | 982m | Borough Hall/Court St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2,032 | 46.6% | 1.41% | 0% | 2065m | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 1,069 | 70.6% | 1.12% | 66% | 607m | Lexington Av/63 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 1,235 | 56.7% | 1.04% | 0% | 2270m | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 1,107 | 62.3% | 1.03% | 0% | 2943m | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 927 | 71.6% | 0.99% | 100% | 217m | 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 1,576 | 39.5% | 0.93% | 81% | 211m | 49 St (![N](/src/mta_od_data/bullets/N.svg)) |
| 1,201 | 43.3% | 0.77% | 0% | 663m | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 1,509 | 34.1% | 0.77% | 83% | 301m | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg)) |

</details>

_Full row-level detail (every origin/destination pair, not just the top 25): `data/dekalb_weekday_pairs_actual.csv`._

---

## ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) on 4 Av Express, ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) on Brighton

Deinterlining scenario: 4 Av express served by ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg); Brighton served by ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg). To decide which trips are one-seat rides, each origin's current primary routes (the ones that cross the junction) are replaced by these assigned routes. Any non-primary routes it has, which never cross the junction, are unaffected, and a station on both corridors keeps access to both.

### Top 25 Origin/Destination Pairs

<details open>
<summary>Table</summary>

| # | Riders | % Total | % 1-Seat | Type | Close? | Dist | Origin→Destination | 1-Seat Destination |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 727 | 0.45% | 1.27% | 1-seat | close | 0m | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 2 | 621 | 0.38% | 1.09% | 1-seat | close | 0m | 36 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 3 | 583 | 0.36% | 1.02% | 1-seat | close | 0m | 7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 4 | 471 | 0.29% | 0.82% | 1-seat | close | 0m | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg))→DeKalb Av (![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 5 | 455 | 0.28% | | xfer | far | 518m | 8 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 6 | 449 | 0.28% | 0.79% | 1-seat | close | 0m | 59 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 7 | 416 | 0.25% | 0.73% | 1-seat | close | 0m | Church Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 8 | 403 | 0.25% | 0.71% | 1-seat | close | 0m | Sheepshead Bay (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 9 | 396 | 0.24% | 0.69% | 1-seat | close | 0m | Church Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→Atlantic Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 10 | 396 | 0.24% | | xfer | close | 274m | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11 | 363 | 0.22% | 0.63% | 1-seat | close | 0m | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→Atlantic Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 12 | 356 | 0.22% | 0.62% | 1-seat | close | 0m | Church Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 13 | 346 | 0.21% | 0.61% | 1-seat | close | 0m | 36 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 14 | 343 | 0.21% | 0.60% | 1-seat | close | 0m | 59 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 15 | 338 | 0.21% | 0.59% | 1-seat | close | 0m | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→Times Sq-42 St/PABT (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 16 | 338 | 0.21% | 0.59% | 1-seat | close | 0m | Prospect Park (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 17 | 334 | 0.20% | 0.58% | 1-seat | close | 0m | Prospect Park (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 18 | 330 | 0.20% | 0.58% | 1-seat | close | 0m | Newkirk Plaza (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 19 | 329 | 0.20% | | xfer | close | 0m | 86 St (![R](/src/mta_od_data/bullets/R.svg))→Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg)) | Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 328 | 0.20% | 0.57% | 1-seat | close | 0m | 8 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 21 | 325 | 0.20% | 0.57% | 1-seat | close | 0m | Church Av (![Q](/src/mta_od_data/bullets/Q.svg))→DeKalb Av (![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 22 | 321 | 0.20% | | xfer | close | 191m | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→42 St-Bryant Pk/5 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 321 | 0.20% | 0.56% | 1-seat | close | 0m | 7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 24 | 320 | 0.20% | 0.56% | 1-seat | close | 0m | Parkside Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 25 | 309 | 0.19% | 0.54% | 1-seat | close | 0m | Sheepshead Bay (![Q](/src/mta_od_data/bullets/Q.svg))→DeKalb Av (![Q](/src/mta_od_data/bullets/Q.svg)) | |

</details>

### Top 25 Destination Stations, Summed across All Origins

Sorted by the number of one-seat riders going to each destination, out of 57,173/weekday one-seat riders in total.

<details open>
<summary>Table</summary>

| Riders | 1-Seat % | % All 1-Seat | Close? | Dist | Destination |
| --- | --- | --- | --- | --- | --- |
| 9,882 | 83.0% | 14.34% | 100% | 0m | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 9,334 | 78.3% | 12.78% | 100% | 0m | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 5,881 | 100.0% | 10.29% | | | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6,795 | 52.1% | 6.20% | 60% | 349m | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 5,402 | 62.2% | 5.88% | 0% | 608m | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 6,365 | 48.3% | 5.37% | 100% | 83m | Times Sq-42 St/PABT (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 5,982 | 38.8% | 4.06% | 38% | 322m | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 3,941 | 45.5% | 3.14% | 0% | 1044m | Chambers St/WTC/Park Pl/Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 3,441 | 48.4% | 2.91% | 0% | 387m | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 4,413 | 34.4% | 2.66% | 100% | 274m | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 3,583 | 39.8% | 2.49% | 100% | 191m | 42 St-Bryant Pk/5 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,340 | 60.9% | 2.49% | 100% | 94m | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 2,271 | 60.9% | 2.42% | 0% | 1353m | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 2,603 | 41.0% | 1.87% | 0% | 729m | Borough Hall/Court St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2,685 | 37.3% | 1.75% | 0% | 837m | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,636 | 36.1% | 1.67% | 29% | 653m | Broadway-Lafayette St/Bleecker St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,032 | 46.6% | 1.66% | 0% | 2140m | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 2,268 | 37.6% | 1.49% | 0% | 413m | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 1,069 | 70.6% | 1.32% | 47% | 814m | Lexington Av/63 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 1,235 | 56.7% | 1.22% | 0% | 1854m | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 1,107 | 62.3% | 1.21% | 0% | 2156m | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 1,201 | 43.3% | 0.91% | 0% | 744m | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 949 | 52.2% | 0.87% | 0% | 1012m | City Hall (![R](/src/mta_od_data/bullets/R.svg)) |
| 1,576 | 30.5% | 0.84% | 100% | 120m | 49 St (![N](/src/mta_od_data/bullets/N.svg)) |
| 1,509 | 30.9% | 0.82% | 51% | 559m | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg)) |

</details>

_Full row-level detail (every origin/destination pair, not just the top 25): `data/dekalb_weekday_pairs_a.csv`._

---

## ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) on 4 Av Express, ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) on Brighton

Deinterlining scenario: 4 Av express served by ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg); Brighton served by ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg). To decide which trips are one-seat rides, each origin's current primary routes (the ones that cross the junction) are replaced by these assigned routes. Any non-primary routes it has, which never cross the junction, are unaffected, and a station on both corridors keeps access to both.

### Top 25 Origin/Destination Pairs

<details open>
<summary>Table</summary>

| # | Riders | % Total | % 1-Seat | Type | Close? | Dist | Origin→Destination | 1-Seat Destination |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 727 | 0.45% | 1.37% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 2 | 621 | 0.38% | 1.17% | 1-seat | close | 0m | 36 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→Atlantic Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 3 | 583 | 0.36% | | xfer | far | 867m | 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 471 | 0.29% | 0.89% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg))→DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)) | |
| 5 | 455 | 0.28% | 0.86% | 1-seat | close | 0m | 8 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 6 | 449 | 0.28% | 0.85% | 1-seat | close | 0m | 59 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→Atlantic Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 7 | 416 | 0.25% | 0.78% | 1-seat | close | 0m | Church Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 8 | 403 | 0.25% | 0.76% | 1-seat | close | 0m | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 9 | 396 | 0.24% | 0.75% | 1-seat | close | 0m | Church Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 10 | 396 | 0.24% | 0.75% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 11 | 363 | 0.22% | 0.68% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 12 | 356 | 0.22% | | xfer | far | 867m | Church Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 13 | 346 | 0.21% | 0.65% | 1-seat | close | 0m | 36 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 14 | 343 | 0.21% | 0.65% | 1-seat | close | 0m | 59 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 15 | 338 | 0.21% | | xfer | close | 191m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→Times Sq-42 St/PABT (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 16 | 338 | 0.21% | 0.64% | 1-seat | close | 0m | Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 17 | 334 | 0.20% | | xfer | far | 867m | Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18 | 330 | 0.20% | 0.62% | 1-seat | close | 0m | Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 19 | 329 | 0.20% | | xfer | close | 0m | 86 St (![R](/src/mta_od_data/bullets/R.svg))→Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg)) | Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 328 | 0.20% | 0.62% | 1-seat | close | 0m | 8 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg))→Atlantic Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | |
| 21 | 325 | 0.20% | 0.61% | 1-seat | close | 0m | Church Av (![B](/src/mta_od_data/bullets/B.svg))→DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)) | |
| 22 | 321 | 0.20% | 0.61% | 1-seat | close | 0m | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→42 St-Bryant Pk/5 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 23 | 321 | 0.20% | 0.61% | 1-seat | close | 0m | 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | |
| 24 | 320 | 0.20% | | xfer | far | 867m | Parkside Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg))→14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 25 | 309 | 0.19% | 0.58% | 1-seat | close | 0m | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg))→DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)) | |

</details>

### Top 25 Destination Stations, Summed across All Origins

Sorted by the number of one-seat riders going to each destination, out of 53,002/weekday one-seat riders in total.

<details open>
<summary>Table</summary>

| Riders | 1-Seat % | % All 1-Seat | Close? | Dist | Destination |
| --- | --- | --- | --- | --- | --- |
| 9,882 | 83.0% | 15.47% | 100% | 0m | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 9,334 | 78.3% | 13.79% | 100% | 0m | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 5,881 | 100.0% | 11.10% | | | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 5,982 | 46.9% | 5.29% | 31% | 359m | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 4,413 | 49.9% | 4.15% | 100% | 274m | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 6,365 | 34.5% | 4.15% | 100% | 131m | Times Sq-42 St/PABT (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 6,795 | 29.5% | 3.79% | 29% | 617m | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 3,941 | 45.5% | 3.39% | 0% | 1103m | Chambers St/WTC/Park Pl/Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 3,441 | 48.4% | 3.14% | 0% | 387m | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 3,583 | 44.0% | 2.97% | 100% | 191m | 42 St-Bryant Pk/5 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 5,402 | 26.6% | 2.71% | 0% | 588m | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,636 | 47.3% | 2.35% | 49% | 511m | Broadway-Lafayette St/Bleecker St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,685 | 41.2% | 2.09% | 0% | 800m | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,603 | 41.0% | 2.01% | 0% | 729m | Borough Hall/Court St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2,268 | 45.3% | 1.94% | 0% | 413m | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 2,032 | 46.6% | 1.79% | 0% | 2188m | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 1,576 | 44.7% | 1.33% | 100% | 137m | 49 St (![N](/src/mta_od_data/bullets/N.svg)) |
| 1,509 | 45.5% | 1.30% | 48% | 594m | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg)) |
| 2,271 | 26.4% | 1.13% | 0% | 1555m | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 2,340 | 25.3% | 1.12% | 100% | 171m | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 1,201 | 43.3% | 0.98% | 0% | 819m | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 949 | 52.2% | 0.93% | 0% | 1009m | City Hall (![R](/src/mta_od_data/bullets/R.svg)) |
| 927 | 46.8% | 0.82% | 100% | 217m | 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 821 | 52.4% | 0.81% | 0% | 631m | 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg)) |
| 1,235 | 30.0% | 0.70% | 0% | 1793m | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |

</details>

_Full row-level detail (every origin/destination pair, not just the top 25): `data/dekalb_weekday_pairs_b.csv`._

---

## Notes on Reading These Tables

- For `xfer` rows (riders without a direct one-seat ride), "Dist" is the distance from the destination to the nearest station on the origin's own effective corridor. The effective corridor uses the real routes in the baseline and the scenario's assigned routes otherwise. "Close?" says whether that distance is within 300m. A close `xfer` row is a *close one-seat ride*: no train change, only a short walk to the actual destination. `1-seat` rows are always `close` and `0m`. The source data records each destination as a station complex (a Complex ID), not a specific platform, so there's no way to tell which platform a rider used. The effective route already stops somewhere in that complex, which is where the rider really went.
- In the per-pair table (and CSV), "1-Seat Destination" names the station that `dist_m` was measured to for an `xfer` row. This is the nearest station on the origin's own effective corridor, where the rider would have to be going for the trip to be a `1-seat` ride. It's empty for `1-seat` rows, since their actual destination already qualifies. The per-destination table leaves it out, because each of its rows averages many pairs.
- In the per-destination table, "Close?" is the percentage of the destination's `xfer` riders who are close, and "Dist" is their average distance, weighted by ridership.
