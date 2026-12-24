# Deinterlining Scenario Comparison: DeKalb

Average weekday ridership (55 distinct days in the data, 2026-01 to 2026-11), for every origin/destination pair with both ends served by ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) under any scenario compared here. The comparison also gives totals that include pairs with only one end on those routes.

A one-seat ride is a trip without a transfer: here, at least one of ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) serves both the origin and the destination station. A close one-seat ride is a trip that needs a transfer, but would not with a walk of 300m or less (in a straight line) at one end. The walk can be at the origin, to a station with a train to the destination, or at the destination, from a station that a train from the origin reaches. An effective one-seat ride is either a one-seat ride or a close one.

Produced by `mta-od-data analyze deinterlining --category DeKalb --year 2026 --markdown-out src/mta_od_data/analyze/2026/dekalb_deinterlining.md`.

---

## Scenario Comparison

`Both Ends on the Comparison's Routes` shows what each scenario does for the riders it could give a one-seat ride. `Either End on the Comparison's Routes` adds riders with only one end on those routes, to show the effect against every trip that uses them at either end. In each table, the total number of riders is the same under every scenario. `Direct 1-Seat` counts one-seat rides, `Close 1-Seat` counts close one-seat rides (a walk of 300m or less), and `Effective 1-Seat` counts both. Each `Δ` is the change from Current.

### Both Ends on the Comparison's Routes

This table covers the 871,459 riders whose origin *and* destination are served by ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg). These are the trips these routes could carry from start to finish, including the many that keep a one-seat ride under every scenario. Apart from the `Either End` table, every table in this report covers only these riders, or some of them.

<details open>
<summary>Table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 871,459 | 638,456 (73.3%) | | 89,876 (10.3%) | | 728,331 (83.6%) | |
| ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express | 871,459 | 614,031 (70.5%) | -24,425 (-2.8%) | 99,828 (11.5%) | +9,952 (+1.1%) | 713,859 (81.9%) | -14,472 (-1.7%) |
| ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express | 871,459 | 603,189 (69.2%) | -35,267 (-4.0%) | 100,219 (11.5%) | +10,343 (+1.2%) | 703,408 (80.7%) | -24,923 (-2.9%) |

</details>

### Through DeKalb Av

This table covers the 214,570 of those riders with one end at DeKalb Av or beyond it in Brooklyn and the other not, so their trips go through the junction. `Kept` is a scenario's effective one-seat riders as a percentage of Current's. It is a net figure: riders who gain an effective one-seat ride offset riders who lose one.

<details open>
<summary>Table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ | Kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 214,570 | 158,959 (74.1%) | | 9,451 (4.4%) | | 168,410 (78.5%) | | |
| ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express | 214,570 | 134,534 (62.7%) | -24,425 (-11.4%) | 19,403 (9.0%) | +9,952 (+4.6%) | 153,937 (71.7%) | -14,472 (-6.7%) | 91.4% |
| ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express | 214,570 | 123,692 (57.6%) | -35,267 (-16.4%) | 19,794 (9.2%) | +10,343 (+4.8%) | 143,486 (66.9%) | -24,923 (-11.6%) | 85.2% |

</details>

The OD data counts only riders who paid. Including fare evaders, at 10.6% (the average of the MTA's fare evasion rates over these months), the changes in effective one-seat riders through DeKalb Av are: ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express, -16,185; ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express, -27,873.

### Either End on the Comparison's Routes

This table covers the 2,419,744 riders with *either* end served by ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg), including everyone in the `Both Ends` table. The added riders need a transfer under every scenario, because one end of their trip has none of these routes. Some of them have a close one-seat ride, and that can differ between scenarios. These riders lower every percentage, so a junction's effect looks much smaller against this total.

<details open>
<summary>Table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 2,419,744 | 638,456 (26.4%) | | 209,303 (8.6%) | | 847,758 (35.0%) | |
| ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express | 2,419,744 | 614,031 (25.4%) | -24,425 (-1.0%) | 217,718 (9.0%) | +8,415 (+0.3%) | 831,749 (34.4%) | -16,010 (-0.7%) |
| ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express | 2,419,744 | 603,189 (24.9%) | -35,267 (-1.5%) | 218,645 (9.0%) | +9,342 (+0.4%) | 821,834 (34.0%) | -25,925 (-1.1%) |

</details>

---

## Current

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 Rows</summary>

These pairs have both ends on the comparison's routes. Each row adds up the riders in both directions between two stations, and is written in the busier direction. The other columns are the same in both directions. `% Total` is the pair's share of all riders with both ends on these routes. `Type` is `1-seat` for a one-seat ride and `xfer` for a trip that needs a transfer. For a transfer, `Close?` says whether it is a close one-seat ride (`close`) or not (`far`), `Dist` is the length of the shorter walk, and `Walk` says whether that walk is at the origin or the destination and names the station at the other end of the walk.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 6,083 | 0.70% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,522 | 0.63% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 3 | 5,469 | 0.63% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 5,309 | 0.61% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 5 | 4,850 | 0.56% | 1-seat | | | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6 | 4,825 | 0.55% | 1-seat | | | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 7 | 4,289 | 0.49% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 8 | 4,001 | 0.46% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 3,765 | 0.43% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 10 | 3,730 | 0.43% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11 | 3,456 | 0.40% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 3,194 | 0.37% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 2,785 | 0.32% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 2,785 | 0.32% | 1-seat | | | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 2,700 | 0.31% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 2,641 | 0.30% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 2,590 | 0.30% | 1-seat | | | | 23 St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 2,427 | 0.28% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 2,384 | 0.27% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 2,364 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 2,337 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 2,330 | 0.27% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 2,305 | 0.26% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 2,305 | 0.26% | 1-seat | | | | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 2,239 | 0.26% | 1-seat | | | | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 55,892 | 71.7% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 50,435 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 30,539 | 84.8% | 89.8% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23,266 | 67.8% | 74.6% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 23,080 | 56.5% | 93.6% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,802 | 61.5% | 76.9% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,167 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,955 | 55.3% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18,681 | 87.4% | 92.6% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,581 | 62.0% | 78.4% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 17,105 | 94.1% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16,693 | 50.4% | 65.3% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,942 | 64.6% | 67.2% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14,535 | 78.9% | 90.2% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,501 | 92.5% | 92.5% | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,322 | 84.1% | 93.4% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,475 | 55.3% | 92.5% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,946 | 65.4% | 68.5% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 12,249 | 64.2% | 71.3% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 11,088 | 71.5% | 77.0% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 11,029 | 84.8% | 85.8% | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10,536 | 60.9% | 69.6% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,884 | 68.3% | 74.0% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,803 | 71.0% | 83.3% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9,624 | 62.2% | 82.1% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 56,431 | 71.7% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 50,598 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 32,920 | 86.5% | 91.0% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24,283 | 56.2% | 92.9% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 22,040 | 68.3% | 73.2% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 21,726 | 57.5% | 71.9% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,828 | 53.9% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,692 | 87.0% | 91.7% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,158 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17,769 | 89.8% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17,483 | 50.8% | 64.6% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 17,187 | 61.9% | 78.5% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 14,959 | 54.4% | 93.5% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,931 | 81.0% | 92.1% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,666 | 66.6% | 68.1% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 13,703 | 79.8% | 92.5% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,566 | 92.1% | 92.1% | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12,720 | 63.6% | 69.4% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 11,907 | 65.5% | 68.2% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11,133 | 84.7% | 85.6% | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10,841 | 60.8% | 68.7% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,156 | 74.5% | 77.1% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,848 | 69.2% | 73.7% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,665 | 63.1% | 82.9% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,625 | 72.2% | 83.9% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>

---

## ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express

### What Changed, against Current

This table covers all 871,459 riders with both ends on the comparison's routes. Rows (**was**) are what Current gives them, and columns (**now**) what ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express would. Each cell is a number of riders and its share of that total. Riders on the diagonal keep the same outcome, and the other cells are the whole effect of the swap. `direct` is a one-seat ride, `close` is a close one-seat ride (a walk of 300m or less), and `far` is neither. Below the table, `Gained` counts riders who go from `far` to `direct` or `close`, `Lost` counts those who go the other way, and `Net` is the difference.

<details open>
<summary>Table</summary>

| Riders | now direct | now close | now far |
| --- | ---: | ---: | ---: |
| **was direct** | 606,532 (69.6%) | 12,333 (1.4%) | 19,591 (2.2%) |
| **was close** | 2,237 (0.3%) | 87,339 (10.0%) | 300 (0.0%) |
| **was far** | 5,263 (0.6%) | 156 (0.0%) | 137,709 (15.8%) |

</details>

- Gained: 5,418 (0.6%)
- Lost: 19,891 (2.3%)
- Net: -14,472 (-1.7%)

### Biggest Changes, against Current

These are the 25 station pairs with the most riders among those whose outcome changes, with both directions added together. Where a station's routes change, it shows the routes it loses (or all its routes, if it loses none), an arrow, and its routes under ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express. Otherwise it shows its routes today. `Dist` and `Walk` describe the walk under ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express, as in the pairs table below.

<details open>
<summary>Table</summary>

| # | Riders | Was | Now | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 872 | direct | far | 565m | origin: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 8 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 2 | 855 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 3 | 795 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 695 | direct | close | 191m | dest: Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 5 | 684 | direct | close | 191m | dest: Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 6 | 657 | direct | close | 166m | dest: Prince St (![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 7 | 648 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 8 | 583 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 561 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 10 | 559 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 7 Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 11 | 557 | far | direct | | | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 8 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 12 | 503 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 493 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 491 | direct | far | 699m | origin: 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg)) | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 473 | direct | close | 191m | dest: Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 16 | 453 | direct | far | 848m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 7 Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 17 | 419 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18 | 402 | direct | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 8 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 19 | 391 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 371 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Church Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 369 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 20 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 358 | direct | close | 191m | dest: Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 7 Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 23 | 347 | direct | far | 848m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Church Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 24 | 347 | direct | far | 414m | dest: 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 25 | 327 | direct | far | 848m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>

### Biggest Changes by Station, against Current

This table adds up all the changed pairs by station. A pair counts at both of its ends, so across all stations `Riders` comes to twice the riders who change outcome in the matrix. `Net` is the riders here who gain an effective one-seat ride minus those who lose one, counting both directions. The top 25 stations are ranked by the size of `Net`, whether it is a gain or a loss. Riders who only move between `direct` and `close` still have an effective one-seat ride, so they don't count toward `Net`.

<details open>
<summary>Table</summary>

| # | Riders | Net | direct→close | direct→far | close→direct | close→far | far→direct | far→close | Station |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 3,468 | -3,468 | | 3,468 | | | | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 4,203 | -2,069 | 1,650 | 2,194 | 177 | 29 | 154 | | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 3 | 4,681 | -1,816 | 2,358 | 2,070 | | | 254 | | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 4 | 1,758 | -1,758 | | 1,758 | | | | | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 5 | 2,800 | -1,665 | | 2,232 | | | 568 | | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 6 | 3,035 | -1,659 | 657 | 1,961 | 116 | | 302 | | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 7 | 2,809 | -1,555 | 747 | 1,662 | 204 | 45 | 151 | | Church Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 8 | 2,123 | -1,469 | | 1,796 | | | 327 | | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 2,883 | -1,352 | 1,209 | 1,437 | 123 | 14 | 100 | | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10 | 2,760 | -1,300 | 1,007 | 1,406 | 167 | 36 | 143 | | 7 Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11 | 2,105 | -1,120 | 638 | 1,205 | 137 | 20 | 105 | | Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 12 | 2,002 | -1,101 | 547 | 1,169 | 152 | 34 | 101 | | Prospect Park (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 13 | 1,786 | -882 | 619 | 966 | 84 | 16 | 100 | | Brighton Beach (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14 | 4,402 | -788 | | 2,595 | | | 1,807 | | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 15 | 1,380 | +645 | | 179 | 376 | | 825 | | 59 St (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 1,216 | -638 | 71 | 638 | 507 | | | | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 2,171 | -632 | 536 | 1,045 | 146 | 16 | 403 | 26 | Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 18 | 3,240 | -532 | 660 | 1,469 | 145 | 15 | 905 | 46 | 8 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 19 | 2,186 | -496 | 522 | 1,013 | 108 | 13 | 499 | 31 | Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 20 | 1,742 | -478 | 453 | 805 | 129 | 13 | 327 | 14 | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 21 | 679 | -408 | 206 | 431 | | 9 | 32 | | 62 St/New Utrecht Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg))→62 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 22 | 1,327 | -377 | 299 | 656 | 76 | 8 | 272 | 15 | 20 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 23 | 1,387 | -318 | 323 | 629 | 98 | 13 | 310 | 14 | 18 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 24 | 1,069 | -300 | 254 | 512 | 69 | 11 | 216 | 7 | Avenue U (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 25 | 427 | -268 | | 348 | | | 80 | | 72 St (![B](/src/mta_od_data/bullets/B.svg)) |

</details>

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 Rows</summary>

These pairs have both ends on the comparison's routes. Each row adds up the riders in both directions between two stations, and is written in the busier direction. The other columns are the same in both directions. `% Total` is the pair's share of all riders with both ends on these routes. `Type` is `1-seat` for a one-seat ride and `xfer` for a trip that needs a transfer. For a transfer, `Close?` says whether it is a close one-seat ride (`close`) or not (`far`), `Dist` is the length of the shorter walk, and `Walk` says whether that walk is at the origin or the destination and names the station at the other end of the walk.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 6,083 | 0.70% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,522 | 0.63% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 3 | 5,469 | 0.63% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 5,309 | 0.61% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 5 | 4,850 | 0.56% | 1-seat | | | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6 | 4,825 | 0.55% | 1-seat | | | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 7 | 4,289 | 0.49% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 8 | 4,001 | 0.46% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 3,765 | 0.43% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 10 | 3,730 | 0.43% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11 | 3,456 | 0.40% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 3,194 | 0.37% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 2,785 | 0.32% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 2,785 | 0.32% | 1-seat | | | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 2,700 | 0.31% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 2,641 | 0.30% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 2,590 | 0.30% | 1-seat | | | | 23 St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 2,427 | 0.28% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 2,384 | 0.27% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 2,364 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 2,337 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 2,330 | 0.27% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 2,305 | 0.26% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 2,305 | 0.26% | 1-seat | | | | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 2,239 | 0.26% | 1-seat | | | | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 55,892 | 70.0% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 50,435 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 30,539 | 81.9% | 87.0% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23,266 | 67.8% | 74.6% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 23,080 | 49.3% | 93.6% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,802 | 58.0% | 73.5% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,167 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,955 | 48.4% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18,681 | 78.1% | 83.3% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,581 | 62.0% | 78.4% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 17,105 | 92.2% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16,693 | 45.5% | 60.4% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,942 | 64.6% | 67.2% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14,535 | 78.2% | 88.0% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,501 | 77.4% | 86.2% | DeKalb Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,322 | 82.6% | 93.4% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,475 | 47.6% | 86.6% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,946 | 65.4% | 68.5% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 12,249 | 61.3% | 68.4% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 11,088 | 71.5% | 77.0% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 11,029 | 68.8% | 76.4% | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10,536 | 60.9% | 69.6% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,884 | 68.3% | 74.0% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,803 | 69.7% | 81.9% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9,624 | 62.2% | 82.1% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 56,431 | 70.0% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 50,598 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 32,920 | 83.8% | 88.2% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24,283 | 48.6% | 92.9% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 22,040 | 68.3% | 73.2% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 21,726 | 53.9% | 68.3% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,828 | 46.6% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,692 | 78.1% | 82.9% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,158 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17,769 | 88.0% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17,483 | 45.9% | 59.8% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 17,187 | 61.9% | 78.5% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 14,959 | 46.6% | 87.7% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,931 | 80.3% | 89.9% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,666 | 66.6% | 68.1% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 13,703 | 78.6% | 92.5% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,566 | 77.4% | 85.4% | DeKalb Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12,720 | 60.2% | 66.0% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 11,907 | 65.5% | 68.2% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11,133 | 69.0% | 76.3% | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10,841 | 60.8% | 68.7% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,156 | 74.5% | 77.1% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,848 | 69.2% | 73.7% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,665 | 63.1% | 82.9% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,625 | 70.9% | 82.6% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>

---

## ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express

### What Changed, against Current

This table covers all 871,459 riders with both ends on the comparison's routes. Rows (**was**) are what Current gives them, and columns (**now**) what ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express would. Each cell is a number of riders and its share of that total. Riders on the diagonal keep the same outcome, and the other cells are the whole effect of the swap. `direct` is a one-seat ride, `close` is a close one-seat ride (a walk of 300m or less), and `far` is neither. Below the table, `Gained` counts riders who go from `far` to `direct` or `close`, `Lost` counts those who go the other way, and `Net` is the difference.

<details open>
<summary>Table</summary>

| Riders | now direct | now close | now far |
| --- | ---: | ---: | ---: |
| **was direct** | 594,510 (68.2%) | 12,411 (1.4%) | 31,534 (3.6%) |
| **was close** | 1,848 (0.2%) | 87,038 (10.0%) | 990 (0.1%) |
| **was far** | 6,830 (0.8%) | 770 (0.1%) | 135,527 (15.6%) |

</details>

- Gained: 7,600 (0.9%)
- Lost: 32,524 (3.7%)
- Net: -24,923 (-2.9%)

### Biggest Changes, against Current

These are the 25 station pairs with the most riders among those whose outcome changes, with both directions added together. Where a station's routes change, it shows the routes it loses (or all its routes, if it loses none), an arrow, and its routes under ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express. Otherwise it shows its routes today. `Dist` and `Walk` describe the walk under ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express, as in the pairs table below.

<details open>
<summary>Table</summary>

| # | Riders | Was | Now | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 1,132 | direct | far | 906m | origin: Union St (![R](/src/mta_od_data/bullets/R.svg)) | 7 Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 870 | direct | far | 918m | origin: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Church Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 3 | 744 | direct | far | 918m | origin: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Prospect Park (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 722 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Church Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 5 | 656 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6 | 606 | direct | far | 565m | origin: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 7 | 594 | direct | far | 918m | dest: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 8 | 576 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 79 St (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 550 | direct | far | 918m | dest: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 10 | 547 | direct | far | 565m | origin: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 18 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11 | 518 | direct | far | 918m | dest: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Newkirk Plaza (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 512 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Prospect Park (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 511 | direct | far | 803m | origin: Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14 | 499 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 7 Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 478 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 463 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 7 Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 462 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Church Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 455 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 71 St (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19 | 449 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 9 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 20 | 439 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 21 | 438 | direct | far | 565m | origin: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 36 St (![D](/src/mta_od_data/bullets/D.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 419 | direct | far | 918m | origin: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) |
| 23 | 412 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Newkirk Plaza (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 405 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 396 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 25 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>

### Biggest Changes by Station, against Current

This table adds up all the changed pairs by station. A pair counts at both of its ends, so across all stations `Riders` comes to twice the riders who change outcome in the matrix. `Net` is the riders here who gain an effective one-seat ride minus those who lose one, counting both directions. The top 25 stations are ranked by the size of `Net`, whether it is a gain or a loss. Riders who only move between `direct` and `close` still have an effective one-seat ride, so they don't count toward `Net`.

<details open>
<summary>Table</summary>

| # | Riders | Net | direct→close | direct→far | close→direct | close→far | far→direct | far→close | Station |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 7,833 | -6,058 | | 6,945 | | | 888 | | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,376 | -3,803 | | 4,589 | | | 786 | | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 3 | 5,307 | -3,515 | | 4,411 | | | 896 | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 4 | 3,672 | -2,590 | | 3,131 | | | 541 | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 5 | 3,186 | -2,325 | 853 | 2,249 | | 80 | 4 | | 7 Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 6 | 3,286 | -2,229 | 1,049 | 2,147 | | 86 | 4 | | Church Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 7 | 2,977 | -2,061 | 891 | 1,976 | | 98 | 13 | | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 8 | 2,472 | -1,674 | 784 | 1,617 | | 64 | 7 | | Prospect Park (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 1,885 | -1,373 | | 1,629 | | | 256 | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10 | 2,097 | -1,361 | | 1,729 | | | 368 | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11 | 1,938 | -1,334 | 594 | 1,282 | | 57 | 5 | | Newkirk Plaza (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12 | 1,776 | -1,261 | 508 | 1,190 | | 75 | 4 | | Sheepshead Bay (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 13 | 1,866 | -1,226 | 193 | 1,428 | 43 | | 202 | | Lexington Av/63 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14 | 2,743 | -1,218 | 961 | 1,483 | 34 | | 265 | | 36 St (![D](/src/mta_od_data/bullets/D.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 1,353 | -1,127 | 193 | 1,144 | | | 17 | | DeKalb Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 2,576 | -1,066 | 414 | 1,513 | 143 | 29 | 423 | 53 | Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 17 | 2,057 | -1,020 | | 1,539 | | | 519 | | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18 | 2,166 | -950 | 340 | 1,311 | 105 | 24 | 350 | 35 | 79 St (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 19 | 2,213 | -920 | 331 | 1,313 | 129 | 24 | 377 | 39 | 18 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 20 | 3,180 | -910 | 388 | 1,851 | | | 941 | | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 2,100 | -875 | 271 | 1,240 | 146 | 39 | 366 | 38 | 9 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 22 | 1,209 | -839 | 360 | 798 | | 46 | 5 | | Brighton Beach (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 23 | 1,595 | -819 | | 1,207 | | | 388 | | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 24 | 2,482 | -813 | 626 | 1,259 | 68 | 42 | 404 | 83 | Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) |
| 25 | 1,806 | -807 | 238 | 1,107 | 105 | 27 | 288 | 40 | 71 St (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |

</details>

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 Rows</summary>

These pairs have both ends on the comparison's routes. Each row adds up the riders in both directions between two stations, and is written in the busier direction. The other columns are the same in both directions. `% Total` is the pair's share of all riders with both ends on these routes. `Type` is `1-seat` for a one-seat ride and `xfer` for a trip that needs a transfer. For a transfer, `Close?` says whether it is a close one-seat ride (`close`) or not (`far`), `Dist` is the length of the shorter walk, and `Walk` says whether that walk is at the origin or the destination and names the station at the other end of the walk.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 6,083 | 0.70% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,522 | 0.63% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 3 | 5,469 | 0.63% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 5,309 | 0.61% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 5 | 4,850 | 0.56% | 1-seat | | | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6 | 4,825 | 0.55% | 1-seat | | | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 7 | 4,289 | 0.49% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 8 | 4,001 | 0.46% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 3,765 | 0.43% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 10 | 3,730 | 0.43% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11 | 3,456 | 0.40% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 3,194 | 0.37% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 2,785 | 0.32% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 2,785 | 0.32% | 1-seat | | | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 2,700 | 0.31% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 2,641 | 0.30% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 2,590 | 0.30% | 1-seat | | | | 23 St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 2,427 | 0.28% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 2,384 | 0.27% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 2,364 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 2,337 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 2,330 | 0.27% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 2,305 | 0.26% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 2,305 | 0.26% | 1-seat | | | | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 2,239 | 0.26% | 1-seat | | | | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 55,892 | 67.4% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 50,435 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 30,539 | 75.0% | 80.1% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23,266 | 67.8% | 74.6% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 23,080 | 53.8% | 91.7% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,802 | 59.4% | 74.9% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,167 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,955 | 50.8% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18,681 | 78.0% | 83.2% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,581 | 62.0% | 78.4% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 17,105 | 86.6% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16,693 | 47.5% | 62.4% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,942 | 56.3% | 58.9% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14,535 | 78.9% | 88.8% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,501 | 87.9% | 88.6% | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,322 | 84.1% | 94.2% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,475 | 51.5% | 89.8% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,946 | 60.0% | 63.2% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 12,249 | 48.7% | 55.8% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 11,088 | 71.5% | 77.0% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 11,029 | 71.8% | 76.4% | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 10,536 | 60.9% | 69.6% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,884 | 68.3% | 74.0% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,803 | 69.7% | 81.9% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9,624 | 62.2% | 82.1% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 56,431 | 67.4% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 50,598 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 32,920 | 77.1% | 81.6% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24,283 | 53.5% | 91.0% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 22,040 | 68.3% | 73.2% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 21,726 | 55.6% | 70.0% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,828 | 49.5% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19,692 | 78.0% | 82.7% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,158 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17,769 | 82.1% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17,483 | 47.7% | 61.5% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 17,187 | 61.9% | 78.5% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 14,959 | 50.9% | 91.0% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,931 | 81.0% | 90.5% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,666 | 57.3% | 58.9% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 13,703 | 79.8% | 93.2% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,566 | 87.3% | 88.0% | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12,720 | 48.6% | 54.4% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 11,907 | 59.9% | 62.6% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11,133 | 72.0% | 76.3% | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 10,841 | 60.8% | 68.7% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,156 | 74.5% | 77.1% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,848 | 69.2% | 73.7% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,665 | 63.1% | 82.9% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,625 | 70.8% | 82.6% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>
