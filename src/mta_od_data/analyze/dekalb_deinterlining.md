# Deinterlining Scenario Comparison: DeKalb

Average weekday ridership (60 distinct days in the data, 2025-01 to 2025-12), for every origin/destination pair with both ends served by ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) under any scenario compared here. The comparison also gives totals that include pairs with only one end on those routes.

A one-seat ride is a trip without a transfer: here, at least one of ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) serves both the origin and the destination station. A close one-seat ride is a trip that needs a transfer, but would not with a walk of 300m or less (in a straight line) at one end. The walk can be at the origin, to a station with a train to the destination, or at the destination, from a station that a train from the origin reaches. An effective one-seat ride is either a one-seat ride or a close one.

Produced by `mta-od-data analyze deinterlining --category DeKalb --markdown-out src/mta_od_data/analyze/dekalb_deinterlining.md`.

---

## Scenario Comparison

`Both Ends on the Comparison's Routes` shows what each scenario does for the riders it could give a one-seat ride. `Either End on the Comparison's Routes` adds riders with only one end on those routes, to show the effect against every trip that uses them at either end. In each table, the total number of riders is the same under every scenario. `Direct 1-Seat` counts one-seat rides, `Close 1-Seat` counts close one-seat rides (a walk of 300m or less), and `Effective 1-Seat` counts both. Each `Δ` is the change from Current.

### Both Ends on the Comparison's Routes

This table covers the 837,408 riders whose origin *and* destination are served by ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg). These are the trips these routes could carry from start to finish, including the many that keep a one-seat ride under every scenario. Apart from the `Either End` table, every table in this report covers only these riders, or some of them.

<details open>
<summary>Table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 837,408 | 612,795 (73.2%) | | 86,527 (10.3%) | | 699,321 (83.5%) | |
| ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express | 837,408 | 590,180 (70.5%) | -22,615 (-2.7%) | 95,655 (11.4%) | +9,129 (+1.1%) | 685,835 (81.9%) | -13,486 (-1.6%) |
| ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express | 837,408 | 579,146 (69.2%) | -33,649 (-4.0%) | 96,421 (11.5%) | +9,895 (+1.2%) | 675,567 (80.7%) | -23,754 (-2.8%) |

</details>

### Through DeKalb Av

This table covers the 203,925 of those riders with one end at DeKalb Av or beyond it in Brooklyn and the other not, so their trips go through the junction. `Kept` is a scenario's effective one-seat riders as a percentage of Current's. It is a net figure: riders who gain an effective one-seat ride offset riders who lose one.

<details open>
<summary>Table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ | Kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 203,925 | 150,041 (73.6%) | | 9,073 (4.4%) | | 159,115 (78.0%) | | |
| ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express | 203,925 | 127,427 (62.5%) | -22,615 (-11.1%) | 18,202 (8.9%) | +9,129 (+4.5%) | 145,629 (71.4%) | -13,486 (-6.6%) | 91.5% |
| ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express | 203,925 | 116,393 (57.1%) | -33,649 (-16.5%) | 18,968 (9.3%) | +9,895 (+4.9%) | 135,361 (66.4%) | -23,754 (-11.6%) | 85.1% |

</details>

The OD data counts only riders who paid. Including fare evaders, at 10.2% (the average of the MTA's fare evasion rates over these months), the changes in effective one-seat riders through DeKalb Av are: ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express, -15,018; ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express, -26,452.

### Either End on the Comparison's Routes

This table covers the 2,332,194 riders with *either* end served by ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg), including everyone in the `Both Ends` table. The added riders need a transfer under every scenario, because one end of their trip has none of these routes. Some of them have a close one-seat ride, and that can differ between scenarios. These riders lower every percentage, so a junction's effect looks much smaller against this total.

<details open>
<summary>Table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 2,332,194 | 612,795 (26.3%) | | 205,453 (8.8%) | | 818,248 (35.1%) | |
| ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express | 2,332,194 | 590,180 (25.3%) | -22,615 (-1.0%) | 213,129 (9.1%) | +7,676 (+0.3%) | 803,309 (34.4%) | -14,938 (-0.6%) |
| ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express | 2,332,194 | 579,146 (24.8%) | -33,649 (-1.4%) | 214,339 (9.2%) | +8,886 (+0.4%) | 793,485 (34.0%) | -24,763 (-1.1%) |

</details>

---

## Current

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 Rows</summary>

These pairs have both ends on the comparison's routes. Each row adds up the riders in both directions between two stations, and is written in the busier direction. The other columns are the same in both directions. `% Total` is the pair's share of all riders with both ends on these routes. `Type` is `1-seat` for a one-seat ride and `xfer` for a trip that needs a transfer. For a transfer, `Close?` says whether it is a close one-seat ride (`close`) or not (`far`), `Dist` is the length of the shorter walk, and `Walk` says whether that walk is at the origin or the destination and names the station at the other end of the walk.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 5,828 | 0.70% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,414 | 0.65% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 3 | 5,330 | 0.64% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 5,074 | 0.61% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 5 | 4,620 | 0.55% | 1-seat | | | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6 | 4,597 | 0.55% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 7 | 4,337 | 0.52% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 8 | 3,658 | 0.44% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 3,522 | 0.42% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 10 | 3,356 | 0.40% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11 | 3,293 | 0.39% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 3,166 | 0.38% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 2,822 | 0.34% | 1-seat | | | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 2,779 | 0.33% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 2,755 | 0.33% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 2,622 | 0.31% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 2,378 | 0.28% | 1-seat | | | | 23 St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 2,365 | 0.28% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 2,362 | 0.28% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 2,273 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 2,257 | 0.27% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 2,251 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 2,189 | 0.26% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 2,128 | 0.25% | 1-seat | | | | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 2,072 | 0.25% | 1-seat | | | | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 54,350 | 71.7% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 48,290 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 29,069 | 84.4% | 89.6% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22,108 | 56.1% | 93.2% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 22,015 | 67.1% | 74.2% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 19,234 | 61.8% | 77.3% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18,461 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,143 | 61.2% | 78.1% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 18,101 | 87.3% | 92.5% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17,855 | 55.5% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 16,103 | 94.2% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15,212 | 50.3% | 65.1% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,511 | 64.0% | 66.7% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14,205 | 78.4% | 89.8% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,206 | 84.4% | 93.6% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,162 | 91.9% | 91.9% | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12,565 | 54.9% | 92.0% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,290 | 64.7% | 68.1% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11,900 | 64.4% | 71.4% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 10,959 | 85.1% | 86.1% | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10,676 | 70.7% | 76.5% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,159 | 59.7% | 68.5% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,284 | 70.7% | 82.9% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9,225 | 67.9% | 73.7% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,209 | 59.5% | 81.1% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 54,675 | 71.6% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 48,360 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 31,416 | 86.4% | 90.8% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23,378 | 55.9% | 92.4% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21,158 | 57.6% | 72.0% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 20,826 | 67.7% | 72.7% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 19,376 | 87.1% | 91.8% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,786 | 53.9% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 17,432 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16,993 | 61.0% | 78.2% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 16,838 | 89.8% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15,995 | 50.6% | 64.2% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,601 | 80.5% | 92.0% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,250 | 66.2% | 67.8% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14,100 | 54.1% | 92.9% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,855 | 79.7% | 92.6% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12,413 | 63.6% | 69.2% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,331 | 91.4% | 91.4% | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11,243 | 64.9% | 67.8% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11,048 | 85.1% | 85.9% | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10,457 | 59.5% | 67.6% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,785 | 73.8% | 76.5% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,281 | 68.7% | 73.3% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,136 | 60.2% | 81.8% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,112 | 71.8% | 83.6% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>

---

## ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express

### What Changed, against Current

This table covers all 837,408 riders with both ends on the comparison's routes. Rows (**was**) are what Current gives them, and columns (**now**) what ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express would. Each cell is a number of riders and its share of that total. Riders on the diagonal keep the same outcome, and the other cells are the whole effect of the swap. `direct` is a one-seat ride, `close` is a close one-seat ride (a walk of 300m or less), and `far` is neither. Below the table, `Gained` counts riders who go from `far` to `direct` or `close`, `Lost` counts those who go the other way, and `Net` is the difference.

<details open>
<summary>Table</summary>

| Riders | now direct | now close | now far |
| --- | ---: | ---: | ---: |
| **was direct** | 582,843 (69.6%) | 11,390 (1.4%) | 18,562 (2.2%) |
| **was close** | 2,130 (0.3%) | 84,124 (10.0%) | 272 (0.0%) |
| **was far** | 5,207 (0.6%) | 142 (0.0%) | 132,738 (15.9%) |

</details>

- Gained: 5,349 (0.6%)
- Lost: 18,835 (2.2%)
- Net: -13,486 (-1.6%)

### Biggest Changes, against Current

These are the 25 station pairs with the most riders among those whose outcome changes, with both directions added together. Where a station's routes change, it shows the routes it loses (or all its routes, if it loses none), an arrow, and its routes under ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express. Otherwise it shows its routes today. `Dist` and `Walk` describe the walk under ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) 4 Av Express, as in the pairs table below.

<details open>
<summary>Table</summary>

| # | Riders | Was | Now | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 919 | direct | far | 565m | origin: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 8 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 2 | 774 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 3 | 707 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 633 | direct | close | 191m | dest: Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 5 | 599 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 6 | 584 | far | direct | | | 8 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 7 | 582 | direct | close | 191m | dest: Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 8 | 575 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 557 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 10 | 534 | direct | close | 166m | dest: Prince St (![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 11 | 534 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 509 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 505 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 7 Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14 | 436 | direct | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 8 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 15 | 435 | direct | close | 191m | dest: Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 16 | 423 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 17 | 408 | direct | far | 848m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 7 Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18 | 393 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 381 | direct | far | 699m | origin: 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg)) | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 349 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 20 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 21 | 340 | direct | far | 414m | dest: 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 22 | 332 | direct | close | 191m | dest: Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 7 Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 23 | 318 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 24 | 314 | direct | far | 872m | origin: 59 St (![B](/src/mta_od_data/bullets/B.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 8 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 312 | direct | close | 274m | dest: 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Church Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>

### Biggest Changes by Station, against Current

This table adds up all the changed pairs by station. A pair counts at both of its ends, so across all stations `Riders` comes to twice the riders who change outcome in the matrix. `Net` is the riders here who gain an effective one-seat ride minus those who lose one, counting both directions. The top 25 stations are ranked by the size of `Net`, whether it is a gain or a loss. Riders who only move between `direct` and `close` still have an effective one-seat ride, so they don't count toward `Net`.

<details open>
<summary>Table</summary>

| # | Riders | Net | direct→close | direct→far | close→direct | close→far | far→direct | far→close | Station |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 3,559 | -3,559 | | 3,559 | | | | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 4,057 | -1,943 | 1,581 | 2,093 | 185 | 24 | 174 | | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 3 | 1,692 | -1,692 | | 1,692 | | | | | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 4 | 4,042 | -1,570 | 1,957 | 1,828 | | | 257 | | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 5 | 2,732 | -1,502 | 534 | 1,790 | 119 | | 289 | | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 6 | 2,415 | -1,420 | | 1,917 | | | 497 | | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 7 | 1,983 | -1,316 | | 1,649 | | | 334 | | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 8 | 2,299 | -1,287 | 602 | 1,375 | 171 | 32 | 120 | | Church Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 9 | 2,763 | -1,278 | 1,149 | 1,367 | 130 | 14 | 103 | | Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10 | 2,517 | -1,186 | 922 | 1,286 | 149 | 31 | 130 | | 7 Av (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11 | 1,866 | -1,028 | 503 | 1,098 | 137 | 29 | 99 | | Prospect Park (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 12 | 1,957 | -1,015 | 603 | 1,104 | 127 | 16 | 105 | | Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 13 | 1,631 | -799 | 552 | 883 | 82 | 15 | 99 | | Brighton Beach (![B](/src/mta_od_data/bullets/B.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14 | 2,154 | -639 | 524 | 1,045 | 139 | 20 | 403 | 23 | Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 15 | 1,216 | -638 | 78 | 638 | 500 | | | | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 1,378 | +629 | | 192 | 365 | | 821 | | 59 St (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 3,357 | -579 | 704 | 1,529 | 150 | 13 | 919 | 43 | 8 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 18 | 4,310 | -574 | | 2,442 | | | 1,868 | | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 19 | 2,222 | -557 | 539 | 1,055 | 106 | 11 | 483 | 27 | Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 20 | 1,724 | -486 | 431 | 814 | 120 | 15 | 331 | 13 | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 21 | 662 | -412 | 181 | 433 | | 14 | 34 | | 62 St/New Utrecht Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg))→62 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 22 | 1,270 | -348 | 291 | 616 | 74 | 10 | 264 | 15 | 20 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 23 | 1,373 | -328 | 313 | 633 | 92 | 14 | 308 | 12 | 18 Av (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 24 | 1,021 | -290 | 233 | 497 | 64 | 10 | 210 | 7 | Avenue U (![N](/src/mta_od_data/bullets/N.svg)→![B](/src/mta_od_data/bullets/B.svg)) |
| 25 | 438 | -236 | | 337 | | | 101 | | Queensboro Plaza (![N](/src/mta_od_data/bullets/N.svg)) |

</details>

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 Rows</summary>

These pairs have both ends on the comparison's routes. Each row adds up the riders in both directions between two stations, and is written in the busier direction. The other columns are the same in both directions. `% Total` is the pair's share of all riders with both ends on these routes. `Type` is `1-seat` for a one-seat ride and `xfer` for a trip that needs a transfer. For a transfer, `Close?` says whether it is a close one-seat ride (`close`) or not (`far`), `Dist` is the length of the shorter walk, and `Walk` says whether that walk is at the origin or the destination and names the station at the other end of the walk.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 5,828 | 0.70% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,414 | 0.65% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 3 | 5,330 | 0.64% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 5,074 | 0.61% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 5 | 4,620 | 0.55% | 1-seat | | | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6 | 4,597 | 0.55% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 7 | 4,337 | 0.52% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 8 | 3,658 | 0.44% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 3,522 | 0.42% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 10 | 3,356 | 0.40% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11 | 3,293 | 0.39% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 3,166 | 0.38% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 2,822 | 0.34% | 1-seat | | | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 2,779 | 0.33% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 2,755 | 0.33% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 2,622 | 0.31% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 2,378 | 0.28% | 1-seat | | | | 23 St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 2,365 | 0.28% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 2,362 | 0.28% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 2,273 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 2,257 | 0.27% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 2,251 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 2,189 | 0.26% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 2,128 | 0.25% | 1-seat | | | | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 2,072 | 0.25% | 1-seat | | | | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 54,350 | 69.9% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 48,290 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 29,069 | 81.6% | 86.7% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22,108 | 49.3% | 93.2% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 22,015 | 67.1% | 74.2% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 19,234 | 58.6% | 74.1% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18,461 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,143 | 61.2% | 78.1% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 18,101 | 77.6% | 82.9% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17,855 | 49.1% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 16,103 | 92.3% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15,212 | 45.7% | 60.5% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,511 | 64.0% | 66.7% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14,205 | 77.7% | 87.6% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,206 | 82.6% | 93.6% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,162 | 77.8% | 85.9% | DeKalb Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12,565 | 47.7% | 86.4% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,290 | 64.7% | 68.1% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11,900 | 62.3% | 69.3% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 10,959 | 69.8% | 77.2% | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10,676 | 70.7% | 76.5% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,159 | 59.7% | 68.5% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,284 | 69.5% | 81.7% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9,225 | 67.9% | 73.7% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,209 | 59.5% | 81.1% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 54,675 | 69.8% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 48,360 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 31,416 | 83.6% | 88.1% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23,378 | 48.6% | 92.4% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21,158 | 54.3% | 68.7% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 20,826 | 67.7% | 72.7% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 19,376 | 77.7% | 82.5% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,786 | 47.1% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 17,432 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16,993 | 61.0% | 78.2% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 16,838 | 87.8% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15,995 | 46.1% | 59.7% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,601 | 79.8% | 89.8% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,250 | 66.2% | 67.8% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14,100 | 46.9% | 87.2% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,855 | 78.2% | 92.6% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12,413 | 61.0% | 66.6% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,331 | 77.8% | 85.0% | DeKalb Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11,243 | 64.9% | 67.8% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11,048 | 70.2% | 77.2% | Kings Hwy (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10,457 | 59.5% | 67.6% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,785 | 73.8% | 76.5% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,281 | 68.7% | 73.3% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,136 | 60.2% | 81.8% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,112 | 70.6% | 82.4% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>

---

## ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express

### What Changed, against Current

This table covers all 837,408 riders with both ends on the comparison's routes. Rows (**was**) are what Current gives them, and columns (**now**) what ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express would. Each cell is a number of riders and its share of that total. Riders on the diagonal keep the same outcome, and the other cells are the whole effect of the swap. `direct` is a one-seat ride, `close` is a close one-seat ride (a walk of 300m or less), and `far` is neither. Below the table, `Gained` counts riders who go from `far` to `direct` or `close`, `Lost` counts those who go the other way, and `Net` is the difference.

<details open>
<summary>Table</summary>

| Riders | now direct | now close | now far |
| --- | ---: | ---: | ---: |
| **was direct** | 570,266 (68.1%) | 11,968 (1.4%) | 30,561 (3.6%) |
| **was close** | 1,848 (0.2%) | 83,675 (10.0%) | 1,004 (0.1%) |
| **was far** | 7,032 (0.8%) | 778 (0.1%) | 130,277 (15.6%) |

</details>

- Gained: 7,810 (0.9%)
- Lost: 31,564 (3.8%)
- Net: -23,754 (-2.8%)

### Biggest Changes, against Current

These are the 25 station pairs with the most riders among those whose outcome changes, with both directions added together. Where a station's routes change, it shows the routes it loses (or all its routes, if it loses none), an arrow, and its routes under ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express. Otherwise it shows its routes today. `Dist` and `Walk` describe the walk under ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) 4 Av Express, as in the pairs table below.

<details open>
<summary>Table</summary>

| # | Riders | Was | Now | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 1,058 | direct | far | 906m | origin: Union St (![R](/src/mta_od_data/bullets/R.svg)) | 7 Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 715 | direct | far | 918m | origin: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Church Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 3 | 682 | direct | far | 918m | origin: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Prospect Park (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 668 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 5 | 628 | direct | far | 918m | dest: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6 | 600 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 79 St (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 7 | 595 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 8 | 590 | direct | far | 918m | dest: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 9 | 579 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Church Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 10 | 560 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 18 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 11 | 488 | direct | far | 918m | dest: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Newkirk Plaza (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 485 | direct | far | 803m | origin: Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | DeKalb Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 13 | 485 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 476 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Prospect Park (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 467 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 7 Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 461 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 71 St (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 17 | 460 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 9 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18 | 459 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 450 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 437 | direct | far | 565m | dest: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 25 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 422 | direct | far | 565m | origin: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 36 St (![D](/src/mta_od_data/bullets/D.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 418 | direct | far | 565m | dest: Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 7 Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 418 | direct | far | 918m | dest: W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 391 | direct | close | 191m | dest: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Newkirk Plaza (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 389 | direct | far | 565m | origin: Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) ↔ 20 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |

</details>

### Biggest Changes by Station, against Current

This table adds up all the changed pairs by station. A pair counts at both of its ends, so across all stations `Riders` comes to twice the riders who change outcome in the matrix. `Net` is the riders here who gain an effective one-seat ride minus those who lose one, counting both directions. The top 25 stations are ranked by the size of `Net`, whether it is a gain or a loss. Riders who only move between `direct` and `close` still have an effective one-seat ride, so they don't count toward `Net`.

<details open>
<summary>Table</summary>

| # | Riders | Net | direct→close | direct→far | close→direct | close→far | far→direct | far→close | Station |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 7,542 | -5,773 | | 6,658 | | | 885 | | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,446 | -3,860 | | 4,653 | | | 793 | | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 3 | 5,206 | -3,389 | | 4,297 | | | 908 | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 4 | 3,590 | -2,503 | | 3,046 | | | 543 | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 5 | 2,944 | -2,154 | 783 | 2,085 | | 72 | 4 | | 7 Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 6 | 2,999 | -2,062 | 912 | 1,970 | | 104 | 12 | | Kings Hwy (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 7 | 2,691 | -1,839 | 842 | 1,769 | | 75 | 5 | | Church Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 8 | 2,323 | -1,583 | 727 | 1,524 | | 66 | 6 | | Prospect Park (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 1,815 | -1,314 | | 1,565 | | | 251 | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 10 | 2,007 | -1,302 | | 1,655 | | | 352 | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11 | 1,780 | -1,265 | 508 | 1,187 | | 81 | 3 | | Sheepshead Bay (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12 | 1,825 | -1,261 | 557 | 1,208 | | 56 | 4 | | Newkirk Plaza (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 13 | 1,841 | -1,220 | 164 | 1,427 | 43 | | 207 | | Lexington Av/63 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14 | 2,572 | -1,108 | 914 | 1,369 | 29 | | 261 | | 36 St (![D](/src/mta_od_data/bullets/D.svg)→![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 1,247 | -1,047 | 164 | 1,065 | | | 18 | | DeKalb Av (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 2,516 | -1,038 | 387 | 1,484 | 140 | 30 | 420 | 55 | Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 17 | 2,192 | -925 | 345 | 1,307 | 111 | 24 | 364 | 42 | 79 St (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 18 | 2,197 | -913 | 317 | 1,311 | 124 | 24 | 384 | 37 | 18 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 19 | 1,962 | -848 | | 1,405 | | | 557 | | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 20 | 3,202 | -843 | 369 | 1,838 | | | 995 | | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 2,052 | -831 | 253 | 1,210 | 142 | 34 | 372 | 41 | 9 Av (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 22 | 2,914 | -816 | 679 | 1,417 | 102 | 58 | 566 | 92 | Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)→![D](/src/mta_od_data/bullets/D.svg)) |
| 23 | 1,188 | -813 | 368 | 770 | | 46 | 4 | | Brighton Beach (![Q](/src/mta_od_data/bullets/Q.svg)→![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 24 | 1,768 | -811 | 228 | 1,094 | 107 | 28 | 275 | 36 | 71 St (![D](/src/mta_od_data/bullets/D.svg)→![Q](/src/mta_od_data/bullets/Q.svg)) |
| 25 | 1,595 | -756 | | 1,176 | | | 420 | | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 Rows</summary>

These pairs have both ends on the comparison's routes. Each row adds up the riders in both directions between two stations, and is written in the busier direction. The other columns are the same in both directions. `% Total` is the pair's share of all riders with both ends on these routes. `Type` is `1-seat` for a one-seat ride and `xfer` for a trip that needs a transfer. For a transfer, `Close?` says whether it is a close one-seat ride (`close`) or not (`far`), `Dist` is the length of the shorter walk, and `Walk` says whether that walk is at the origin or the destination and names the station at the other end of the walk.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 5,828 | 0.70% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,414 | 0.65% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 3 | 5,330 | 0.64% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 4 | 5,074 | 0.61% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 5 | 4,620 | 0.55% | 1-seat | | | | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 6 | 4,597 | 0.55% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 7 | 4,337 | 0.52% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 8 | 3,658 | 0.44% | xfer | close | 191m | origin: 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9 | 3,522 | 0.42% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 10 | 3,356 | 0.40% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11 | 3,293 | 0.39% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 3,166 | 0.38% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 2,822 | 0.34% | 1-seat | | | | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 2,779 | 0.33% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 2,755 | 0.33% | 1-seat | | | | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16 | 2,622 | 0.31% | 1-seat | | | | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 2,378 | 0.28% | 1-seat | | | | 23 St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 2,365 | 0.28% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 2,362 | 0.28% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 2,273 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21 | 2,257 | 0.27% | 1-seat | | | | 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 2,251 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 2,189 | 0.26% | 1-seat | | | | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 2,128 | 0.25% | 1-seat | | | | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 2,072 | 0.25% | 1-seat | | | | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 54,350 | 67.4% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 48,290 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 29,069 | 74.8% | 79.9% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 22,108 | 53.4% | 91.3% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 22,015 | 67.1% | 74.2% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 19,234 | 59.8% | 75.3% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 18,461 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,143 | 61.2% | 78.1% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 18,101 | 78.1% | 83.4% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17,855 | 50.9% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 16,103 | 86.7% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15,212 | 47.6% | 62.4% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,511 | 55.8% | 58.5% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14,205 | 78.4% | 88.4% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,206 | 84.4% | 94.3% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,162 | 87.1% | 87.8% | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12,565 | 51.5% | 89.8% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,290 | 59.4% | 62.7% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11,900 | 48.2% | 55.2% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 10,959 | 71.9% | 76.7% | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 10,676 | 70.7% | 76.5% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,159 | 59.7% | 68.5% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,284 | 69.6% | 81.8% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 9,225 | 67.9% | 73.7% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,209 | 59.5% | 81.1% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 54,675 | 67.2% | 100.0% | Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 48,360 | 100.0% | 100.0% | 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 31,416 | 76.9% | 81.4% | 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23,378 | 53.2% | 90.5% | 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 21,158 | 55.8% | 70.2% | 59 St-Columbus Circle (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 20,826 | 67.7% | 72.7% | Cortlandt St (![R](/src/mta_od_data/bullets/R.svg)) |
| 19,376 | 78.1% | 82.8% | Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18,786 | 49.6% | 100.0% | 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 17,432 | 100.0% | 100.0% | Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 16,993 | 61.0% | 78.2% | Jackson Hts-Roosevelt Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 16,838 | 82.0% | 100.0% | 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 15,995 | 47.9% | 61.5% | W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 14,601 | 80.5% | 90.3% | Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,250 | 56.9% | 58.5% | 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 14,100 | 51.0% | 90.8% | Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,855 | 79.7% | 93.3% | 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12,413 | 48.1% | 53.6% | Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 12,331 | 86.6% | 87.2% | DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11,243 | 59.1% | 62.0% | 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) |
| 11,048 | 72.2% | 76.7% | Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |
| 10,457 | 59.5% | 67.6% | Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,785 | 73.8% | 76.5% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,281 | 68.7% | 73.3% | 23 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,136 | 60.2% | 81.8% | Forest Hills-71 Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 9,112 | 70.7% | 82.5% | 125 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) |

</details>
