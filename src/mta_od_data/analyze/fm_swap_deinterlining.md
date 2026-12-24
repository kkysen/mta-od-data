# Deinterlining Scenario Comparison: ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) Swap

Average weekday ridership (60 distinct days in the data, 2025-01 to 2025-12), for every origin/destination pair with both ends served by ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg) under any scenario compared here. The comparison also gives totals that include pairs with only one end on those routes.

A one-seat ride is a trip without a transfer: here, at least one of ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg) serves both the origin and the destination station. A close one-seat ride is a trip that needs a transfer, but would not with a walk of 300m or less (in a straight line) at one end. The walk can be at the origin, to a station with a train to the destination, or at the destination, from a station that a train from the origin reaches. An effective one-seat ride is either a one-seat ride or a close one.

Produced by `mta-od-data analyze deinterlining --category 'F/M Swap' --markdown-out src/mta_od_data/analyze/fm_swap_deinterlining.md`.

---

## Scenario Comparison

`Both Ends on the Comparison's Routes` shows what each scenario does for the riders it could give a one-seat ride. `Either End on the Comparison's Routes` adds riders with only one end on those routes, to show the effect against every trip that uses them at either end. In each table, the total number of riders is the same under every scenario. `Direct 1-Seat` counts one-seat rides, `Close 1-Seat` counts close one-seat rides (a walk of 300m or less), and `Effective 1-Seat` counts both. Each `Δ` is the change from Current.

### Both Ends on the Comparison's Routes

This table covers the 872,173 riders whose origin *and* destination are served by ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg). These are the trips these routes could carry from start to finish, including the many that keep a one-seat ride under every scenario. Apart from the `Either End` table, every table in this report covers only these riders, or some of them.

<details open>
<summary>Table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 872,173 | 636,938 (73.0%) | | 58,282 (6.7%) | | 695,220 (79.7%) | |
| ![F](/src/mta_od_data/bullets/F.svg) 63 St | 872,173 | 647,889 (74.3%) | +10,951 (+1.3%) | 61,698 (7.1%) | +3,416 (+0.4%) | 709,587 (81.4%) | +14,367 (+1.6%) |

</details>

### Either End on the Comparison's Routes

This table covers the 2,487,892 riders with *either* end served by ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg), including everyone in the `Both Ends` table. The added riders need a transfer under every scenario, because one end of their trip has none of these routes. Some of them have a close one-seat ride, and that can differ between scenarios. These riders lower every percentage, so a junction's effect looks much smaller against this total.

<details open>
<summary>Table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 2,487,892 | 636,938 (25.6%) | | 185,886 (7.5%) | | 822,824 (33.1%) | |
| ![F](/src/mta_od_data/bullets/F.svg) 63 St | 2,487,892 | 647,889 (26.0%) | +10,951 (+0.4%) | 189,658 (7.6%) | +3,772 (+0.2%) | 837,547 (33.7%) | +14,723 (+0.6%) |

</details>

---

## Current

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 Rows</summary>

These pairs have both ends on the comparison's routes. Each row adds up the riders in both directions between two stations, and is written in the busier direction. The other columns are the same in both directions. `% Total` is the pair's share of all riders with both ends on these routes. `Type` is `1-seat` for a one-seat ride and `xfer` for a trip that needs a transfer. For a transfer, `Close?` says whether it is a close one-seat ride (`close`) or not (`far`), `Dist` is the length of the shorter walk, and `Walk` says whether that walk is at the origin or the destination and names the station at the other end of the walk.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 5,828 | 0.67% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Chambers St/WTC/Park Pl/Cortlandt St (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,414 | 0.62% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![R](/src/mta_od_data/bullets/R.svg)) |
| 3 | 5,074 | 0.58% | 1-seat | | | | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 4 | 4,761 | 0.55% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 5 | 4,715 | 0.54% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 6 | 4,337 | 0.50% | 1-seat | | | | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![R](/src/mta_od_data/bullets/R.svg)) |
| 7 | 3,990 | 0.46% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 8 | 3,907 | 0.45% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 9 | 3,745 | 0.43% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 10 | 3,739 | 0.43% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ 14 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 11 | 3,658 | 0.42% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ W 4 St-Wash Sq (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 12 | 3,293 | 0.38% | 1-seat | | | | Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 3,242 | 0.37% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ Chambers St/WTC/Park Pl/Cortlandt St (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 3,166 | 0.36% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 3,144 | 0.36% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 16 | 2,846 | 0.33% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ W 4 St-Wash Sq (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 17 | 2,822 | 0.32% | 1-seat | | | | Canal St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 2,779 | 0.32% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 2,755 | 0.32% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 2,679 | 0.31% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ 50 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 21 | 2,397 | 0.27% | 1-seat | | | | 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 22 | 2,378 | 0.27% | 1-seat | | | | 23 St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 2,365 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 2,322 | 0.27% | 1-seat | | | | 23 St (![E](/src/mta_od_data/bullets/E.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 2,294 | 0.26% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![E](/src/mta_od_data/bullets/E.svg)) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 53,938 | 82.7% | 100.0% | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 39,449 | 94.5% | 95.6% | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 31,546 | 62.9% | 64.3% | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) |
| 27,183 | 100.0% | 100.0% | Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 26,617 | 83.8% | 89.0% | Chambers St/WTC/Park Pl/Cortlandt St (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25,347 | 64.0% | 71.5% | 14 St-Union Sq (![R](/src/mta_od_data/bullets/R.svg)) |
| 23,989 | 75.3% | 93.2% | 47-50 Sts-Rockefeller Ctr (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 21,066 | 72.6% | 74.1% | Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 20,467 | 75.5% | 92.7% | 42 St-Bryant Pk (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 18,411 | 85.2% | 88.6% | W 4 St-Wash Sq (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 16,501 | 54.8% | 56.0% | 14 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 15,359 | 64.6% | 72.3% | Canal St (![R](/src/mta_od_data/bullets/R.svg)) |
| 14,624 | 62.5% | 90.1% | Broadway-Lafayette St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 14,553 | 80.8% | 81.9% | Jay St-MetroTech (![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,965 | 100.0% | 100.0% | Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,652 | 83.4% | 89.4% | 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 12,363 | 63.8% | 75.3% | 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 12,223 | 69.2% | 78.3% | Atlantic Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 12,014 | 71.0% | 77.8% | Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 11,931 | 54.5% | 55.5% | Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg)) |
| 11,925 | 68.7% | 83.4% | Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 11,214 | 72.0% | 72.7% | Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 11,029 | 56.2% | 56.6% | Jamaica Center (![E](/src/mta_od_data/bullets/E.svg)) |
| 10,826 | 79.1% | 95.3% | 49 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,714 | 70.4% | 76.8% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 53,466 | 82.5% | 100.0% | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 39,257 | 93.6% | 94.7% | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 29,014 | 62.7% | 63.4% | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) |
| 27,805 | 66.1% | 72.5% | 14 St-Union Sq (![R](/src/mta_od_data/bullets/R.svg)) |
| 25,851 | 100.0% | 100.0% | Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24,901 | 75.3% | 92.9% | 47-50 Sts-Rockefeller Ctr (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 24,863 | 84.8% | 88.3% | Chambers St/WTC/Park Pl/Cortlandt St (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 21,689 | 74.7% | 75.7% | Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 20,654 | 74.0% | 93.1% | 42 St-Bryant Pk (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 19,269 | 86.8% | 89.3% | W 4 St-Wash Sq (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 16,959 | 59.3% | 59.9% | 14 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 16,555 | 64.7% | 71.4% | Canal St (![R](/src/mta_od_data/bullets/R.svg)) |
| 16,476 | 60.9% | 89.6% | Broadway-Lafayette St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 14,228 | 81.1% | 82.2% | Jay St-MetroTech (![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,124 | 100.0% | 100.0% | Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,791 | 63.9% | 80.4% | Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 13,353 | 74.7% | 80.5% | Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 13,237 | 80.2% | 86.7% | 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 13,139 | 62.3% | 74.6% | 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 12,257 | 67.0% | 76.0% | Atlantic Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 11,378 | 73.3% | 73.8% | Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 11,237 | 71.4% | 96.6% | 57 St-7 Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,909 | 84.7% | 85.2% | 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 10,817 | 80.3% | 81.9% | Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 10,633 | 73.2% | 91.0% | 49 St (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

---

## ![F](/src/mta_od_data/bullets/F.svg) 63 St

### What Changed, against Current

This table covers all 872,173 riders with both ends on the comparison's routes. Rows (**was**) are what Current gives them, and columns (**now**) what ![F](/src/mta_od_data/bullets/F.svg) 63 St would. Each cell is a number of riders and its share of that total. Riders on the diagonal keep the same outcome, and the other cells are the whole effect of the swap. `direct` is a one-seat ride, `close` is a close one-seat ride (a walk of 300m or less), and `far` is neither. Below the table, `Gained` counts riders who go from `far` to `direct` or `close`, `Lost` counts those who go the other way, and `Net` is the difference.

<details open>
<summary>Table</summary>

| Riders | now direct | now close | now far |
| --- | ---: | ---: | ---: |
| **was direct** | 627,081 (71.9%) | 2,446 (0.3%) | 7,411 (0.8%) |
| **was close** | 402 (0.0%) | 56,772 (6.5%) | 1,108 (0.1%) |
| **was far** | 20,406 (2.3%) | 2,480 (0.3%) | 154,067 (17.7%) |

</details>

- Gained: 22,886 (2.6%)
- Lost: 8,519 (1.0%)
- Net: +14,367 (1.6%)

### Biggest Changes, against Current

These are the 25 station pairs with the most riders among those whose outcome changes, with both directions added together. Where a station's routes change, it shows the routes it loses (or all its routes, if it loses none), an arrow, and its routes under ![F](/src/mta_od_data/bullets/F.svg) 63 St. Otherwise it shows its routes today. `Dist` and `Walk` describe the walk under ![F](/src/mta_od_data/bullets/F.svg) 63 St, as in the pairs table below.

<details open>
<summary>Table</summary>

| # | Riders | Was | Now | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 962 | far | direct | | | Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) ↔ Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) |
| 2 | 810 | far | direct | | | Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) ↔ Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 3 | 684 | far | direct | | | Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) ↔ 57 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) |
| 4 | 642 | far | direct | | | Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 5 | 568 | far | direct | | | Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 6 | 541 | far | direct | | | 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 7 | 495 | direct | far | 825m | dest: Lexington Av/63 St (![F](/src/mta_od_data/bullets/F.svg)) | Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) ↔ Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 8 | 476 | far | direct | | | Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) ↔ 57 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) |
| 9 | 453 | far | direct | | | Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) ↔ 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) |
| 10 | 402 | far | direct | | | 57 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) ↔ 2 Av (![F](/src/mta_od_data/bullets/F.svg)) |
| 11 | 401 | far | direct | | | Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 12 | 392 | far | direct | | | 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) ↔ Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 13 | 389 | far | direct | | | Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 14 | 330 | far | direct | | | Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) ↔ Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) |
| 15 | 324 | direct | close | 239m | dest: Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) | Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) |
| 16 | 316 | far | direct | | | 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 17 | 313 | direct | far | 748m | dest: 21 St-Queensbridge (![F](/src/mta_od_data/bullets/F.svg)) | Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) ↔ Queens Plaza (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 307 | direct | close | 239m | origin: Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) | Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) ↔ Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 301 | far | direct | | | Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) ↔ 169 St (![F](/src/mta_od_data/bullets/F.svg)) |
| 20 | 300 | far | direct | | | Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) ↔ 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) |
| 21 | 292 | far | close | 239m | dest: Lexington Av/63 St (![F](/src/mta_od_data/bullets/F.svg)) | Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) ↔ Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 22 | 289 | far | close | 239m | dest: Lexington Av/63 St (![F](/src/mta_od_data/bullets/F.svg)) | Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) ↔ Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 286 | far | direct | | | 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 24 | 274 | far | direct | | | Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)) ↔ Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 25 | 272 | close | far | 588m | dest: Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)) ↔ Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Biggest Changes by Station, against Current

This table adds up all the changed pairs by station. A pair counts at both of its ends, so across all stations `Riders` comes to twice the riders who change outcome in the matrix. `Net` is the riders here who gain an effective one-seat ride minus those who lose one, counting both directions. The top 25 stations are ranked by the size of `Net`, whether it is a gain or a loss. Riders who only move between `direct` and `close` still have an effective one-seat ride, so they don't count toward `Net`.

<details open>
<summary>Table</summary>

| # | Riders | Net | direct→close | direct→far | close→direct | close→far | far→direct | far→close | Station |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 6,066 | +4,010 | 1,339 | 281 | 156 | | 4,291 | | Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) |
| 2 | 5,682 | +3,537 | 1,108 | 396 | 246 | | 3,933 | | 57 St (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) |
| 3 | 7,220 | +2,222 | | 2,499 | | | 4,721 | | Lexington Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 4 | 2,060 | +2,060 | | | | | 1,768 | 292 | Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 5 | 3,241 | +1,476 | | 883 | | | 2,359 | | 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)→![F](/src/mta_od_data/bullets/F.svg)) |
| 6 | 2,841 | +1,450 | | 696 | | | 2,146 | | 5 Av/53 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 7 | 3,708 | +1,361 | | 1,174 | | | 2,179 | 356 | Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) |
| 8 | 2,396 | +1,161 | | | | 618 | | 1,779 | Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 9 | 1,966 | +924 | 582 | 230 | | | 1,154 | | Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 10 | 917 | +795 | 78 | 22 | | | 817 | | Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 11 | 1,479 | +761 | 379 | 170 | | | 931 | | 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 12 | 1,925 | +743 | 537 | 323 | | | 1,066 | | Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 959 | -681 | | 820 | | | 139 | | Queens Plaza (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 1,338 | +681 | | 328 | | | 877 | 132 | Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) |
| 15 | 3,557 | +678 | | 1,440 | | | 2,117 | | Court Sq-23 St (![F](/src/mta_od_data/bullets/F.svg)→![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 16 | 715 | +573 | 74 | 34 | | | 607 | | 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 17 | 1,299 | +571 | | 364 | | | 706 | 230 | 2 Av (![F](/src/mta_od_data/bullets/F.svg)) |
| 18 | 1,286 | +549 | 364 | 186 | | | 735 | | Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 540 | +540 | | | | | 468 | 72 | Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 20 | 890 | +519 | 253 | 59 | | | 578 | | 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 21 | 1,223 | +484 | | 369 | | | 712 | 142 | 169 St (![F](/src/mta_od_data/bullets/F.svg)) |
| 22 | 579 | +434 | 96 | 25 | | | 459 | | Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 394 | +394 | | | | | 345 | 49 | 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 24 | 757 | +377 | | 190 | | | 500 | 67 | Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)) |
| 25 | 1,099 | +365 | | 367 | | | 522 | 210 | York St (![F](/src/mta_od_data/bullets/F.svg)) |

</details>

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 Rows</summary>

These pairs have both ends on the comparison's routes. Each row adds up the riders in both directions between two stations, and is written in the busier direction. The other columns are the same in both directions. `% Total` is the pair's share of all riders with both ends on these routes. `Type` is `1-seat` for a one-seat ride and `xfer` for a trip that needs a transfer. For a transfer, `Close?` says whether it is a close one-seat ride (`close`) or not (`far`), `Dist` is the length of the shorter walk, and `Walk` says whether that walk is at the origin or the destination and names the station at the other end of the walk.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 5,828 | 0.67% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Chambers St/WTC/Park Pl/Cortlandt St (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 2 | 5,414 | 0.62% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![R](/src/mta_od_data/bullets/R.svg)) |
| 3 | 5,074 | 0.58% | 1-seat | | | | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 4 | 4,761 | 0.55% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 5 | 4,715 | 0.54% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 6 | 4,337 | 0.50% | 1-seat | | | | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 14 St-Union Sq (![R](/src/mta_od_data/bullets/R.svg)) |
| 7 | 3,990 | 0.46% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 8 | 3,907 | 0.45% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 9 | 3,745 | 0.43% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 10 | 3,739 | 0.43% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ 14 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 11 | 3,658 | 0.42% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ W 4 St-Wash Sq (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 12 | 3,293 | 0.38% | 1-seat | | | | Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13 | 3,242 | 0.37% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ Chambers St/WTC/Park Pl/Cortlandt St (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14 | 3,166 | 0.36% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |
| 15 | 3,144 | 0.36% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 16 | 2,846 | 0.33% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ W 4 St-Wash Sq (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 17 | 2,822 | 0.32% | 1-seat | | | | Canal St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 18 | 2,779 | 0.32% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 19 | 2,755 | 0.32% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 20 | 2,679 | 0.31% | 1-seat | | | | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) ↔ 50 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 21 | 2,397 | 0.27% | 1-seat | | | | 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) ↔ 47-50 Sts-Rockefeller Ctr (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 22 | 2,378 | 0.27% | 1-seat | | | | 23 St (![R](/src/mta_od_data/bullets/R.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 23 | 2,365 | 0.27% | 1-seat | | | | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![R](/src/mta_od_data/bullets/R.svg)) |
| 24 | 2,322 | 0.27% | 1-seat | | | | 23 St (![E](/src/mta_od_data/bullets/E.svg)) ↔ Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25 | 2,294 | 0.26% | 1-seat | | | | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) ↔ Canal St (![E](/src/mta_od_data/bullets/E.svg)) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 53,938 | 82.7% | 100.0% | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 39,449 | 94.5% | 95.6% | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 31,546 | 62.9% | 64.3% | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) |
| 27,183 | 100.0% | 100.0% | Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 26,617 | 83.8% | 89.0% | Chambers St/WTC/Park Pl/Cortlandt St (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 25,347 | 64.0% | 71.5% | 14 St-Union Sq (![R](/src/mta_od_data/bullets/R.svg)) |
| 23,989 | 75.3% | 93.2% | 47-50 Sts-Rockefeller Ctr (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 21,066 | 77.7% | 79.2% | Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 20,467 | 75.5% | 92.7% | 42 St-Bryant Pk (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 18,411 | 85.2% | 88.6% | W 4 St-Wash Sq (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 16,501 | 54.8% | 56.0% | 14 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 15,359 | 64.6% | 72.3% | Canal St (![R](/src/mta_od_data/bullets/R.svg)) |
| 14,624 | 62.5% | 90.1% | Broadway-Lafayette St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 14,553 | 81.4% | 81.6% | Jay St-MetroTech (![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,965 | 100.0% | 100.0% | Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,652 | 83.4% | 89.4% | 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 12,363 | 63.8% | 75.3% | 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 12,223 | 69.2% | 78.3% | Atlantic Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 12,014 | 71.0% | 77.8% | Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 11,931 | 54.5% | 55.5% | Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg)) |
| 11,925 | 68.7% | 86.1% | Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 11,214 | 79.8% | 82.2% | Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 11,029 | 56.2% | 56.6% | Jamaica Center (![E](/src/mta_od_data/bullets/E.svg)) |
| 10,826 | 79.1% | 95.3% | 49 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,714 | 70.4% | 76.8% | Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg)) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 Rows</summary>

These are riders with both ends on the comparison's routes. `1-Seat %` is the share of them with a one-seat ride, and `Effective %` the share with an effective one-seat ride.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 53,466 | 82.5% | 100.0% | Times Sq-42 St/PABT (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 39,257 | 93.6% | 94.7% | 34 St-Herald Sq (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 29,014 | 62.7% | 63.4% | 34 St-Penn Station (![E](/src/mta_od_data/bullets/E.svg)) |
| 27,805 | 66.1% | 72.5% | 14 St-Union Sq (![R](/src/mta_od_data/bullets/R.svg)) |
| 25,851 | 100.0% | 100.0% | Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 24,901 | 75.3% | 92.9% | 47-50 Sts-Rockefeller Ctr (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 24,863 | 84.8% | 88.3% | Chambers St/WTC/Park Pl/Cortlandt St (![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 21,689 | 80.0% | 81.0% | Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 20,654 | 74.0% | 93.1% | 42 St-Bryant Pk (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 19,269 | 86.8% | 89.3% | W 4 St-Wash Sq (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 16,959 | 59.3% | 59.9% | 14 St (![E](/src/mta_od_data/bullets/E.svg)) |
| 16,555 | 64.7% | 71.4% | Canal St (![R](/src/mta_od_data/bullets/R.svg)) |
| 16,476 | 60.9% | 89.6% | Broadway-Lafayette St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 14,228 | 81.7% | 81.9% | Jay St-MetroTech (![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 14,124 | 100.0% | 100.0% | Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) |
| 13,791 | 63.9% | 86.5% | Lexington Av/59 St (![R](/src/mta_od_data/bullets/R.svg)) |
| 13,353 | 74.7% | 80.5% | Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 13,237 | 80.2% | 86.7% | 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 13,139 | 62.3% | 74.6% | 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 12,257 | 67.0% | 76.0% | Atlantic Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 11,378 | 81.2% | 82.6% | Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) |
| 11,237 | 71.4% | 97.7% | 57 St-7 Av (![R](/src/mta_od_data/bullets/R.svg)) |
| 10,909 | 91.3% | 91.8% | 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 10,817 | 82.8% | 84.3% | Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg)) |
| 10,633 | 73.2% | 91.0% | 49 St (![R](/src/mta_od_data/bullets/R.svg)) |

</details>
