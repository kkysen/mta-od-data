# Deinterlining Scenario Comparison: DeKalb

Average weekday ridership (55 distinct days in the data, 2026-01 to 2026-11), over every origin/destination pair with both ends served by B,D,N,Q,R under any scenario compared here. Pairs with only one end on those routes are reported alongside as context, but can't be a one-seat ride under any of them.

Produced by `mta-od-data analyze deinterlining --category DeKalb --year 2026 --markdown-out src/mta_od_data/analyze/2026/dekalb_deinterlining.md`.

---

## Scenario Comparison

Two cuts of the same classification. Neither is the whole answer: the first says what a scenario does to the riders it can reach, the second how much of the system it reaches at all. In both, only how many riders get a one-seat ride changes between scenarios, never the total. Each `Δ` is against Current. Close one-seat counts a transfer trip whose destination is within 300m of a station on that scenario's effective origin corridor.

### Both Ends on the Comparison's Routes

The 871,459 riders whose origin *and* destination are served by B,D,N,Q,R: the trips these routes could carry end to end, including the many that keep a one-seat ride whatever the scenario. Every table below is scoped to these.

<details open>
<summary>The table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 871,459 | 638,456 (73.3%) | | 89,876 (10.3%) | | 728,331 (83.6%) | |
| B/D 4 Av Express | 871,459 | 614,031 (70.5%) | -24,425 (-2.8%) | 99,828 (11.5%) | +9,952 (+1.1%) | 713,859 (81.9%) | -14,472 (-1.7%) |
| N/Q 4 Av Express | 871,459 | 603,189 (69.2%) | -35,267 (-4.0%) | 100,219 (11.5%) | +10,343 (+1.2%) | 703,408 (80.7%) | -24,923 (-2.9%) |

</details>

### Through DeKalb Av

The 214,570 riders of those above with one end at DeKalb Av or beyond it in Brooklyn and the other not, whose trips go through the junction. `Kept` is each scenario's effective one-seat riders over Current's: net, so riders gaining a one-seat ride make up for ones losing it.

<details open>
<summary>The table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ | Kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 214,570 | 158,959 (74.1%) | | 9,451 (4.4%) | | 168,410 (78.5%) | | |
| B/D 4 Av Express | 214,570 | 134,534 (62.7%) | -24,425 (-11.4%) | 19,403 (9.0%) | +9,952 (+4.6%) | 153,937 (71.7%) | -14,472 (-6.7%) | 91.4% |
| N/Q 4 Av Express | 214,570 | 123,692 (57.6%) | -35,267 (-16.4%) | 19,794 (9.2%) | +10,343 (+4.8%) | 143,486 (66.9%) | -24,923 (-11.6%) | 85.2% |

</details>

The OD data is of paid riders. Counting fare evaders too, at the 10.6% the MTA's rates average over these months, the effective one-seat changes are: B/D 4 Av Express, -16,185; N/Q 4 Av Express, -27,873.

### Either End on the Comparison's Routes

The wider 2,419,744 riders with *either* end served by B,D,N,Q,R, the above among them. The difference is transfer trips with one end off these routes entirely, which no scenario here can change: they can only dilute the rate, which is why a junction's effect washes out against this total.

<details open>
<summary>The table</summary>

| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | Effective 1-Seat | Δ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current | 2,419,744 | 638,456 (26.4%) | | 209,303 (8.6%) | | 847,758 (35.0%) | |
| B/D 4 Av Express | 2,419,744 | 614,031 (25.4%) | -24,425 (-1.0%) | 217,718 (9.0%) | +8,415 (+0.3%) | 831,749 (34.4%) | -16,010 (-0.7%) |
| N/Q 4 Av Express | 2,419,744 | 603,189 (24.9%) | -35,267 (-1.5%) | 218,645 (9.0%) | +9,342 (+0.4%) | 821,834 (34.0%) | -25,925 (-1.1%) |

</details>

---

## Current

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 rows</summary>

Both ends on the comparison's routes, per that section of the comparison above. Each row is both directions of one station pair, their riders summed, oriented so the arrow points the way more of them travel. Every column but the riders is symmetric, so one value covers both directions; `Walk` names the station the shorter walk reaches, and the end it is at.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 6,083 | 0.70% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ Cortlandt St (R) |
| 2 | 5,522 | 0.63% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ 14 St-Union Sq (N,Q,R) |
| 3 | 5,469 | 0.63% | xfer | close | 191m | origin: 42 St-Bryant Pk (B,D) | Times Sq-42 St (N,Q,R) ↔ 59 St-Columbus Circle (B,D) |
| 4 | 5,309 | 0.61% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ 47-50 Sts-Rockefeller Ctr (B,D) |
| 5 | 4,850 | 0.56% | 1-seat | | | | 72 St (Q) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 6 | 4,825 | 0.55% | 1-seat | | | | 72 St (Q) ↔ Times Sq-42 St (N,Q,R) |
| 7 | 4,289 | 0.49% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ 14 St-Union Sq (N,Q,R) |
| 8 | 4,001 | 0.46% | xfer | close | 191m | origin: 42 St-Bryant Pk (B,D) | Times Sq-42 St (N,Q,R) ↔ W 4 St-Wash Sq (B,D) |
| 9 | 3,765 | 0.43% | 1-seat | | | | 86 St (Q) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 10 | 3,730 | 0.43% | 1-seat | | | | 86 St (Q) ↔ Times Sq-42 St (N,Q,R) |
| 11 | 3,456 | 0.40% | 1-seat | | | | Jackson Hts-Roosevelt Av (R) ↔ Times Sq-42 St (N,Q,R) |
| 12 | 3,194 | 0.37% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ Whitehall St-South Ferry (R) |
| 13 | 2,785 | 0.32% | 1-seat | | | | 86 St (Q) ↔ 57 St-7 Av (N,Q,R) |
| 14 | 2,785 | 0.32% | 1-seat | | | | Canal St (N,Q,R) ↔ Times Sq-42 St (N,Q,R) |
| 15 | 2,700 | 0.31% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ Lexington Av/59 St (N,R) |
| 16 | 2,641 | 0.30% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 17 | 2,590 | 0.30% | 1-seat | | | | 23 St (R) ↔ Times Sq-42 St (N,Q,R) |
| 18 | 2,427 | 0.28% | 1-seat | | | | 96 St (Q) ↔ Times Sq-42 St (N,Q,R) |
| 19 | 2,384 | 0.27% | 1-seat | | | | 96 St (Q) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 20 | 2,364 | 0.27% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ 59 St-Columbus Circle (B,D) |
| 21 | 2,337 | 0.27% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ Canal St (N,Q,R) |
| 22 | 2,330 | 0.27% | 1-seat | | | | Jackson Hts-Roosevelt Av (R) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 23 | 2,305 | 0.26% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ Lexington Av/59 St (N,R) |
| 24 | 2,305 | 0.26% | 1-seat | | | | 49 St (N,R) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 25 | 2,239 | 0.26% | 1-seat | | | | 57 St-7 Av (N,Q,R) ↔ 14 St-Union Sq (N,Q,R) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 rows</summary>

Both ends on the comparison's routes, per that section of the comparison above.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 55,892 | 71.7% | 100.0% | Times Sq-42 St (N,Q,R) |
| 50,435 | 100.0% | 100.0% | 34 St-Herald Sq (B,D,N,Q,R) |
| 30,539 | 84.8% | 89.8% | 14 St-Union Sq (N,Q,R) |
| 23,266 | 67.8% | 74.6% | Cortlandt St (R) |
| 23,080 | 56.5% | 93.6% | 47-50 Sts-Rockefeller Ctr (B,D) |
| 19,802 | 61.5% | 76.9% | 59 St-Columbus Circle (B,D) |
| 19,167 | 100.0% | 100.0% | Atlantic Av (B,D,N,Q,R) |
| 18,955 | 55.3% | 100.0% | 42 St-Bryant Pk (B,D) |
| 18,681 | 87.4% | 92.6% | Canal St (N,Q,R) |
| 18,581 | 62.0% | 78.4% | Jackson Hts-Roosevelt Av (R) |
| 17,105 | 94.1% | 100.0% | 57 St-7 Av (N,Q,R) |
| 16,693 | 50.4% | 65.3% | W 4 St-Wash Sq (B,D) |
| 14,942 | 64.6% | 67.2% | 72 St (Q) |
| 14,535 | 78.9% | 90.2% | Lexington Av/59 St (N,R) |
| 14,501 | 92.5% | 92.5% | DeKalb Av (B,Q,R) |
| 14,322 | 84.1% | 93.4% | 49 St (N,R) |
| 13,475 | 55.3% | 92.5% | Broadway-Lafayette St (B,D) |
| 12,946 | 65.4% | 68.5% | 86 St (Q) |
| 12,249 | 64.2% | 71.3% | Grand St (B,D) |
| 11,088 | 71.5% | 77.0% | Whitehall St-South Ferry (R) |
| 11,029 | 84.8% | 85.8% | Kings Hwy (B,Q) |
| 10,536 | 60.9% | 69.6% | Jay St-MetroTech (R) |
| 9,884 | 68.3% | 74.0% | 23 St (R) |
| 9,803 | 71.0% | 83.3% | 125 St (B,D) |
| 9,624 | 62.2% | 82.1% | Forest Hills-71 Av (R) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 rows</summary>

Both ends on the comparison's routes, per that section of the comparison above.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 56,431 | 71.7% | 100.0% | Times Sq-42 St (N,Q,R) |
| 50,598 | 100.0% | 100.0% | 34 St-Herald Sq (B,D,N,Q,R) |
| 32,920 | 86.5% | 91.0% | 14 St-Union Sq (N,Q,R) |
| 24,283 | 56.2% | 92.9% | 47-50 Sts-Rockefeller Ctr (B,D) |
| 22,040 | 68.3% | 73.2% | Cortlandt St (R) |
| 21,726 | 57.5% | 71.9% | 59 St-Columbus Circle (B,D) |
| 19,828 | 53.9% | 100.0% | 42 St-Bryant Pk (B,D) |
| 19,692 | 87.0% | 91.7% | Canal St (N,Q,R) |
| 18,158 | 100.0% | 100.0% | Atlantic Av (B,D,N,Q,R) |
| 17,769 | 89.8% | 100.0% | 57 St-7 Av (N,Q,R) |
| 17,483 | 50.8% | 64.6% | W 4 St-Wash Sq (B,D) |
| 17,187 | 61.9% | 78.5% | Jackson Hts-Roosevelt Av (R) |
| 14,959 | 54.4% | 93.5% | Broadway-Lafayette St (B,D) |
| 14,931 | 81.0% | 92.1% | Lexington Av/59 St (N,R) |
| 14,666 | 66.6% | 68.1% | 72 St (Q) |
| 13,703 | 79.8% | 92.5% | 49 St (N,R) |
| 13,566 | 92.1% | 92.1% | DeKalb Av (B,Q,R) |
| 12,720 | 63.6% | 69.4% | Grand St (B,D) |
| 11,907 | 65.5% | 68.2% | 86 St (Q) |
| 11,133 | 84.7% | 85.6% | Kings Hwy (B,Q) |
| 10,841 | 60.8% | 68.7% | Jay St-MetroTech (R) |
| 10,156 | 74.5% | 77.1% | Whitehall St-South Ferry (R) |
| 9,848 | 69.2% | 73.7% | 23 St (R) |
| 9,665 | 63.1% | 82.9% | Forest Hills-71 Av (R) |
| 9,625 | 72.2% | 83.9% | 125 St (B,D) |

</details>

---

## B/D 4 Av Express

### What Changed, against Current

Every both-ends rider, and their share of the 871,459 of them: **was** is what Current gives them, **now** what B/D 4 Av Express would. Off-diagonal cells are the whole effect of the swap; the diagonal is everyone it leaves alone. `direct` is a one-seat ride, `close` a one-seat ride after a walk of 300m or less, `far` neither.

<details open>
<summary>The table</summary>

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

The top 25 station pairs by riders whose outcome moved, both directions combined as above. An end reads `today→B/D 4 Av Express` where its routes change, and today's alone where they don't; `Dist` and `Walk` are the walk under B/D 4 Av Express, as in the pairs table below.

<details open>
<summary>The table</summary>

| # | Riders | Was | Now | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 872 | direct | far | 565m | origin: Grand St (B,D) | Canal St (N,Q,R) ↔ 8 Av (N→B) |
| 2 | 855 | direct | close | 274m | dest: 49 St (N,R) | DeKalb Av (B→N,Q,R) ↔ 47-50 Sts-Rockefeller Ctr (B,D) |
| 3 | 795 | direct | close | 274m | dest: 49 St (N,R) | Kings Hwy (B→N,Q) ↔ 47-50 Sts-Rockefeller Ctr (B,D) |
| 4 | 695 | direct | close | 191m | dest: Times Sq-42 St (N,Q,R) | DeKalb Av (B→N,Q,R) ↔ 42 St-Bryant Pk (B,D) |
| 5 | 684 | direct | close | 191m | dest: Times Sq-42 St (N,Q,R) | Kings Hwy (B→N,Q) ↔ 42 St-Bryant Pk (B,D) |
| 6 | 657 | direct | close | 166m | dest: Prince St (R) | DeKalb Av (B→N,Q,R) ↔ Broadway-Lafayette St (B,D) |
| 7 | 648 | direct | far | 565m | dest: Canal St (N,Q,R) | DeKalb Av (B→N,Q,R) ↔ Grand St (B,D) |
| 8 | 583 | direct | close | 274m | dest: 49 St (N,R) | Sheepshead Bay (B→N,Q) ↔ 47-50 Sts-Rockefeller Ctr (B,D) |
| 9 | 561 | direct | far | 565m | dest: Canal St (N,Q,R) | Kings Hwy (B→N,Q) ↔ Grand St (B,D) |
| 10 | 559 | direct | close | 274m | dest: 49 St (N,R) | 7 Av (B→N,Q) ↔ 47-50 Sts-Rockefeller Ctr (B,D) |
| 11 | 557 | far | direct | | | Grand St (B,D) ↔ 8 Av (N→B) |
| 12 | 503 | direct | far | 565m | dest: Grand St (B,D) | Bay Pkwy (N→B) ↔ Canal St (N,Q,R) |
| 13 | 493 | direct | far | 565m | dest: Grand St (B,D) | Fort Hamilton Pkwy (N→B) ↔ Canal St (N,Q,R) |
| 14 | 491 | direct | far | 699m | origin: 8 St-NYU (R) | W 4 St-Wash Sq (B,D) ↔ DeKalb Av (B→N,Q,R) |
| 15 | 473 | direct | close | 191m | dest: Times Sq-42 St (N,Q,R) | Sheepshead Bay (B→N,Q) ↔ 42 St-Bryant Pk (B,D) |
| 16 | 453 | direct | far | 848m | dest: Canal St (N,Q,R) | 7 Av (B→N,Q) ↔ Broadway-Lafayette St (B,D) |
| 17 | 419 | direct | far | 565m | dest: Canal St (N,Q,R) | Sheepshead Bay (B→N,Q) ↔ Grand St (B,D) |
| 18 | 402 | direct | close | 191m | origin: 42 St-Bryant Pk (B,D) | Times Sq-42 St (N,Q,R) ↔ 8 Av (N→B) |
| 19 | 391 | direct | far | 565m | dest: Grand St (B,D) | Kings Hwy (N→B) ↔ Canal St (N,Q,R) |
| 20 | 371 | direct | close | 274m | dest: 49 St (N,R) | Church Av (B→N,Q) ↔ 47-50 Sts-Rockefeller Ctr (B,D) |
| 21 | 369 | direct | far | 565m | dest: Grand St (B,D) | 20 Av (N→B) ↔ Canal St (N,Q,R) |
| 22 | 358 | direct | close | 191m | dest: Times Sq-42 St (N,Q,R) | 7 Av (B→N,Q) ↔ 42 St-Bryant Pk (B,D) |
| 23 | 347 | direct | far | 848m | dest: Canal St (N,Q,R) | Church Av (B→N,Q) ↔ Broadway-Lafayette St (B,D) |
| 24 | 347 | direct | far | 414m | dest: 57 St-7 Av (N,Q,R) | Kings Hwy (B→N,Q) ↔ 59 St-Columbus Circle (B,D) |
| 25 | 327 | direct | far | 848m | dest: Canal St (N,Q,R) | Kings Hwy (B→N,Q) ↔ Broadway-Lafayette St (B,D) |

</details>

### Biggest Changes by Station, against Current

The same changed pairs as above, added up at the stations they run between: the top 25 by `Net`, which is riders gaining an effective one-seat ride here less those losing one, taken either way round. A station whose riders only move between `direct` and `close` keeps them all effective and nets nothing, however many moved. A pair is a change at both of its ends and counts at each, so `Riders` runs to twice what the matrix counts.

<details open>
<summary>The table</summary>

| # | Riders | Net | direct→close | direct→far | close→direct | close→far | far→direct | far→close | Station |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 3,468 | -3,468 | | 3,468 | | | | | Canal St (N,Q,R) |
| 2 | 4,203 | -2,069 | 1,650 | 2,194 | 177 | 29 | 154 | | Kings Hwy (B→N,Q) |
| 3 | 4,681 | -1,816 | 2,358 | 2,070 | | | 254 | | DeKalb Av (B→N,Q,R) |
| 4 | 1,758 | -1,758 | | 1,758 | | | | | 14 St-Union Sq (N,Q,R) |
| 5 | 2,800 | -1,665 | | 2,232 | | | 568 | | W 4 St-Wash Sq (B,D) |
| 6 | 3,035 | -1,659 | 657 | 1,961 | 116 | | 302 | | Broadway-Lafayette St (B,D) |
| 7 | 2,809 | -1,555 | 747 | 1,662 | 204 | 45 | 151 | | Church Av (B→N,Q) |
| 8 | 2,123 | -1,469 | | 1,796 | | | 327 | | 59 St-Columbus Circle (B,D) |
| 9 | 2,883 | -1,352 | 1,209 | 1,437 | 123 | 14 | 100 | | Sheepshead Bay (B→N,Q) |
| 10 | 2,760 | -1,300 | 1,007 | 1,406 | 167 | 36 | 143 | | 7 Av (B→N,Q) |
| 11 | 2,105 | -1,120 | 638 | 1,205 | 137 | 20 | 105 | | Newkirk Plaza (B→N,Q) |
| 12 | 2,002 | -1,101 | 547 | 1,169 | 152 | 34 | 101 | | Prospect Park (B→N,Q) |
| 13 | 1,786 | -882 | 619 | 966 | 84 | 16 | 100 | | Brighton Beach (B→N,Q) |
| 14 | 4,402 | -788 | | 2,595 | | | 1,807 | | Grand St (B,D) |
| 15 | 1,380 | +645 | | 179 | 376 | | 825 | | 59 St (N→B,R) |
| 16 | 1,216 | -638 | 71 | 638 | 507 | | | | Lexington Av/59 St (N,R) |
| 17 | 2,171 | -632 | 536 | 1,045 | 146 | 16 | 403 | 26 | Bay Pkwy (N→B) |
| 18 | 3,240 | -532 | 660 | 1,469 | 145 | 15 | 905 | 46 | 8 Av (N→B) |
| 19 | 2,186 | -496 | 522 | 1,013 | 108 | 13 | 499 | 31 | Fort Hamilton Pkwy (N→B) |
| 20 | 1,742 | -478 | 453 | 805 | 129 | 13 | 327 | 14 | Kings Hwy (N→B) |
| 21 | 679 | -408 | 206 | 431 | | 9 | 32 | | 62 St/New Utrecht Av (D,N)→62 St (B,D) |
| 22 | 1,327 | -377 | 299 | 656 | 76 | 8 | 272 | 15 | 20 Av (N→B) |
| 23 | 1,387 | -318 | 323 | 629 | 98 | 13 | 310 | 14 | 18 Av (N→B) |
| 24 | 1,069 | -300 | 254 | 512 | 69 | 11 | 216 | 7 | Avenue U (N→B) |
| 25 | 427 | -268 | | 348 | | | 80 | | 72 St (B) |

</details>

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 rows</summary>

Both ends on the comparison's routes, per that section of the comparison above. Each row is both directions of one station pair, their riders summed, oriented so the arrow points the way more of them travel. Every column but the riders is symmetric, so one value covers both directions; `Walk` names the station the shorter walk reaches, and the end it is at.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 6,083 | 0.70% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ Cortlandt St (R) |
| 2 | 5,522 | 0.63% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ 14 St-Union Sq (N,Q,R) |
| 3 | 5,469 | 0.63% | xfer | close | 191m | origin: 42 St-Bryant Pk (B,D) | Times Sq-42 St (N,Q,R) ↔ 59 St-Columbus Circle (B,D) |
| 4 | 5,309 | 0.61% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ 47-50 Sts-Rockefeller Ctr (B,D) |
| 5 | 4,850 | 0.56% | 1-seat | | | | 72 St (Q) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 6 | 4,825 | 0.55% | 1-seat | | | | 72 St (Q) ↔ Times Sq-42 St (N,Q,R) |
| 7 | 4,289 | 0.49% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ 14 St-Union Sq (N,Q,R) |
| 8 | 4,001 | 0.46% | xfer | close | 191m | origin: 42 St-Bryant Pk (B,D) | Times Sq-42 St (N,Q,R) ↔ W 4 St-Wash Sq (B,D) |
| 9 | 3,765 | 0.43% | 1-seat | | | | 86 St (Q) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 10 | 3,730 | 0.43% | 1-seat | | | | 86 St (Q) ↔ Times Sq-42 St (N,Q,R) |
| 11 | 3,456 | 0.40% | 1-seat | | | | Jackson Hts-Roosevelt Av (R) ↔ Times Sq-42 St (N,Q,R) |
| 12 | 3,194 | 0.37% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ Whitehall St-South Ferry (R) |
| 13 | 2,785 | 0.32% | 1-seat | | | | 86 St (Q) ↔ 57 St-7 Av (N,Q,R) |
| 14 | 2,785 | 0.32% | 1-seat | | | | Canal St (N,Q,R) ↔ Times Sq-42 St (N,Q,R) |
| 15 | 2,700 | 0.31% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ Lexington Av/59 St (N,R) |
| 16 | 2,641 | 0.30% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 17 | 2,590 | 0.30% | 1-seat | | | | 23 St (R) ↔ Times Sq-42 St (N,Q,R) |
| 18 | 2,427 | 0.28% | 1-seat | | | | 96 St (Q) ↔ Times Sq-42 St (N,Q,R) |
| 19 | 2,384 | 0.27% | 1-seat | | | | 96 St (Q) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 20 | 2,364 | 0.27% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ 59 St-Columbus Circle (B,D) |
| 21 | 2,337 | 0.27% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ Canal St (N,Q,R) |
| 22 | 2,330 | 0.27% | 1-seat | | | | Jackson Hts-Roosevelt Av (R) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 23 | 2,305 | 0.26% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ Lexington Av/59 St (N,R) |
| 24 | 2,305 | 0.26% | 1-seat | | | | 49 St (N,R) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 25 | 2,239 | 0.26% | 1-seat | | | | 57 St-7 Av (N,Q,R) ↔ 14 St-Union Sq (N,Q,R) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 rows</summary>

Both ends on the comparison's routes, per that section of the comparison above.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 55,892 | 70.0% | 100.0% | Times Sq-42 St (N,Q,R) |
| 50,435 | 100.0% | 100.0% | 34 St-Herald Sq (B,D,N,Q,R) |
| 30,539 | 81.9% | 87.0% | 14 St-Union Sq (N,Q,R) |
| 23,266 | 67.8% | 74.6% | Cortlandt St (R) |
| 23,080 | 49.3% | 93.6% | 47-50 Sts-Rockefeller Ctr (B,D) |
| 19,802 | 58.0% | 73.5% | 59 St-Columbus Circle (B,D) |
| 19,167 | 100.0% | 100.0% | Atlantic Av (B,D,N,Q,R) |
| 18,955 | 48.4% | 100.0% | 42 St-Bryant Pk (B,D) |
| 18,681 | 78.1% | 83.3% | Canal St (N,Q,R) |
| 18,581 | 62.0% | 78.4% | Jackson Hts-Roosevelt Av (R) |
| 17,105 | 92.2% | 100.0% | 57 St-7 Av (N,Q,R) |
| 16,693 | 45.5% | 60.4% | W 4 St-Wash Sq (B,D) |
| 14,942 | 64.6% | 67.2% | 72 St (Q) |
| 14,535 | 78.2% | 88.0% | Lexington Av/59 St (N,R) |
| 14,501 | 77.4% | 86.2% | DeKalb Av (N,Q,R) |
| 14,322 | 82.6% | 93.4% | 49 St (N,R) |
| 13,475 | 47.6% | 86.6% | Broadway-Lafayette St (B,D) |
| 12,946 | 65.4% | 68.5% | 86 St (Q) |
| 12,249 | 61.3% | 68.4% | Grand St (B,D) |
| 11,088 | 71.5% | 77.0% | Whitehall St-South Ferry (R) |
| 11,029 | 68.8% | 76.4% | Kings Hwy (N,Q) |
| 10,536 | 60.9% | 69.6% | Jay St-MetroTech (R) |
| 9,884 | 68.3% | 74.0% | 23 St (R) |
| 9,803 | 69.7% | 81.9% | 125 St (B,D) |
| 9,624 | 62.2% | 82.1% | Forest Hills-71 Av (R) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 rows</summary>

Both ends on the comparison's routes, per that section of the comparison above.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 56,431 | 70.0% | 100.0% | Times Sq-42 St (N,Q,R) |
| 50,598 | 100.0% | 100.0% | 34 St-Herald Sq (B,D,N,Q,R) |
| 32,920 | 83.8% | 88.2% | 14 St-Union Sq (N,Q,R) |
| 24,283 | 48.6% | 92.9% | 47-50 Sts-Rockefeller Ctr (B,D) |
| 22,040 | 68.3% | 73.2% | Cortlandt St (R) |
| 21,726 | 53.9% | 68.3% | 59 St-Columbus Circle (B,D) |
| 19,828 | 46.6% | 100.0% | 42 St-Bryant Pk (B,D) |
| 19,692 | 78.1% | 82.9% | Canal St (N,Q,R) |
| 18,158 | 100.0% | 100.0% | Atlantic Av (B,D,N,Q,R) |
| 17,769 | 88.0% | 100.0% | 57 St-7 Av (N,Q,R) |
| 17,483 | 45.9% | 59.8% | W 4 St-Wash Sq (B,D) |
| 17,187 | 61.9% | 78.5% | Jackson Hts-Roosevelt Av (R) |
| 14,959 | 46.6% | 87.7% | Broadway-Lafayette St (B,D) |
| 14,931 | 80.3% | 89.9% | Lexington Av/59 St (N,R) |
| 14,666 | 66.6% | 68.1% | 72 St (Q) |
| 13,703 | 78.6% | 92.5% | 49 St (N,R) |
| 13,566 | 77.4% | 85.4% | DeKalb Av (N,Q,R) |
| 12,720 | 60.2% | 66.0% | Grand St (B,D) |
| 11,907 | 65.5% | 68.2% | 86 St (Q) |
| 11,133 | 69.0% | 76.3% | Kings Hwy (N,Q) |
| 10,841 | 60.8% | 68.7% | Jay St-MetroTech (R) |
| 10,156 | 74.5% | 77.1% | Whitehall St-South Ferry (R) |
| 9,848 | 69.2% | 73.7% | 23 St (R) |
| 9,665 | 63.1% | 82.9% | Forest Hills-71 Av (R) |
| 9,625 | 70.9% | 82.6% | 125 St (B,D) |

</details>

---

## N/Q 4 Av Express

### What Changed, against Current

Every both-ends rider, and their share of the 871,459 of them: **was** is what Current gives them, **now** what N/Q 4 Av Express would. Off-diagonal cells are the whole effect of the swap; the diagonal is everyone it leaves alone. `direct` is a one-seat ride, `close` a one-seat ride after a walk of 300m or less, `far` neither.

<details open>
<summary>The table</summary>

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

The top 25 station pairs by riders whose outcome moved, both directions combined as above. An end reads `today→N/Q 4 Av Express` where its routes change, and today's alone where they don't; `Dist` and `Walk` are the walk under N/Q 4 Av Express, as in the pairs table below.

<details open>
<summary>The table</summary>

| # | Riders | Was | Now | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 1,132 | direct | far | 906m | origin: Union St (R) | 7 Av (Q→B,D) ↔ 14 St-Union Sq (N,Q,R) |
| 2 | 870 | direct | far | 918m | origin: W 4 St-Wash Sq (B,D) | 14 St-Union Sq (N,Q,R) ↔ Church Av (Q→B,D) |
| 3 | 744 | direct | far | 918m | origin: W 4 St-Wash Sq (B,D) | 14 St-Union Sq (N,Q,R) ↔ Prospect Park (Q→B,D) |
| 4 | 722 | direct | close | 191m | dest: 42 St-Bryant Pk (B,D) | Church Av (Q→B,D) ↔ Times Sq-42 St (N,Q,R) |
| 5 | 656 | direct | close | 191m | dest: 42 St-Bryant Pk (B,D) | Kings Hwy (Q→B,D) ↔ Times Sq-42 St (N,Q,R) |
| 6 | 606 | direct | far | 565m | origin: Canal St (N,Q,R) | Grand St (B,D) ↔ Bay Pkwy (D→Q) |
| 7 | 594 | direct | far | 918m | dest: W 4 St-Wash Sq (B,D) | Kings Hwy (Q→B,D) ↔ 14 St-Union Sq (N,Q,R) |
| 8 | 576 | direct | far | 565m | dest: Canal St (N,Q,R) | 79 St (D→Q) ↔ Grand St (B,D) |
| 9 | 550 | direct | far | 918m | dest: W 4 St-Wash Sq (B,D) | Parkside Av (Q→D) ↔ 14 St-Union Sq (N,Q,R) |
| 10 | 547 | direct | far | 565m | origin: Canal St (N,Q,R) | Grand St (B,D) ↔ 18 Av (D→Q) |
| 11 | 518 | direct | far | 918m | dest: W 4 St-Wash Sq (B,D) | Newkirk Plaza (Q→B,D) ↔ 14 St-Union Sq (N,Q,R) |
| 12 | 512 | direct | close | 191m | dest: 42 St-Bryant Pk (B,D) | Prospect Park (Q→B,D) ↔ Times Sq-42 St (N,Q,R) |
| 13 | 511 | direct | far | 803m | origin: Atlantic Av (B,D,N,Q,R) | DeKalb Av (Q→B,D,R) ↔ 72 St (Q) |
| 14 | 499 | direct | close | 191m | dest: 42 St-Bryant Pk (B,D) | 7 Av (Q→B,D) ↔ Times Sq-42 St (N,Q,R) |
| 15 | 478 | direct | far | 565m | dest: Grand St (B,D) | Kings Hwy (Q→B,D) ↔ Canal St (N,Q,R) |
| 16 | 463 | direct | far | 565m | dest: Grand St (B,D) | 7 Av (Q→B,D) ↔ Canal St (N,Q,R) |
| 17 | 462 | direct | far | 565m | dest: Grand St (B,D) | Church Av (Q→B,D) ↔ Canal St (N,Q,R) |
| 18 | 455 | direct | far | 565m | dest: Canal St (N,Q,R) | 71 St (D→Q) ↔ Grand St (B,D) |
| 19 | 449 | direct | far | 565m | dest: Canal St (N,Q,R) | 9 Av (D→Q) ↔ Grand St (B,D) |
| 20 | 439 | direct | far | 565m | dest: Grand St (B,D) | Avenue U (Q→D) ↔ Canal St (N,Q,R) |
| 21 | 438 | direct | far | 565m | origin: Canal St (N,Q,R) | Grand St (B,D) ↔ 36 St (D→N,Q,R) |
| 22 | 419 | direct | far | 918m | origin: W 4 St-Wash Sq (B,D) | 14 St-Union Sq (N,Q,R) ↔ Cortelyou Rd (Q→D) |
| 23 | 412 | direct | close | 191m | dest: 42 St-Bryant Pk (B,D) | Newkirk Plaza (Q→B,D) ↔ Times Sq-42 St (N,Q,R) |
| 24 | 405 | direct | close | 191m | dest: 42 St-Bryant Pk (B,D) | Parkside Av (Q→D) ↔ Times Sq-42 St (N,Q,R) |
| 25 | 396 | direct | far | 565m | dest: Canal St (N,Q,R) | 25 Av (D→Q) ↔ Grand St (B,D) |

</details>

### Biggest Changes by Station, against Current

The same changed pairs as above, added up at the stations they run between: the top 25 by `Net`, which is riders gaining an effective one-seat ride here less those losing one, taken either way round. A station whose riders only move between `direct` and `close` keeps them all effective and nets nothing, however many moved. A pair is a change at both of its ends and counts at each, so `Riders` runs to twice what the matrix counts.

<details open>
<summary>The table</summary>

| # | Riders | Net | direct→close | direct→far | close→direct | close→far | far→direct | far→close | Station |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 7,833 | -6,058 | | 6,945 | | | 888 | | 14 St-Union Sq (N,Q,R) |
| 2 | 5,376 | -3,803 | | 4,589 | | | 786 | | Grand St (B,D) |
| 3 | 5,307 | -3,515 | | 4,411 | | | 896 | | Canal St (N,Q,R) |
| 4 | 3,672 | -2,590 | | 3,131 | | | 541 | | 72 St (Q) |
| 5 | 3,186 | -2,325 | 853 | 2,249 | | 80 | 4 | | 7 Av (Q→B,D) |
| 6 | 3,286 | -2,229 | 1,049 | 2,147 | | 86 | 4 | | Church Av (Q→B,D) |
| 7 | 2,977 | -2,061 | 891 | 1,976 | | 98 | 13 | | Kings Hwy (Q→B,D) |
| 8 | 2,472 | -1,674 | 784 | 1,617 | | 64 | 7 | | Prospect Park (Q→B,D) |
| 9 | 1,885 | -1,373 | | 1,629 | | | 256 | | 96 St (Q) |
| 10 | 2,097 | -1,361 | | 1,729 | | | 368 | | 86 St (Q) |
| 11 | 1,938 | -1,334 | 594 | 1,282 | | 57 | 5 | | Newkirk Plaza (Q→B,D) |
| 12 | 1,776 | -1,261 | 508 | 1,190 | | 75 | 4 | | Sheepshead Bay (Q→B,D) |
| 13 | 1,866 | -1,226 | 193 | 1,428 | 43 | | 202 | | Lexington Av/63 St (Q) |
| 14 | 2,743 | -1,218 | 961 | 1,483 | 34 | | 265 | | 36 St (D→N,Q,R) |
| 15 | 1,353 | -1,127 | 193 | 1,144 | | | 17 | | DeKalb Av (Q→B,D,R) |
| 16 | 2,576 | -1,066 | 414 | 1,513 | 143 | 29 | 423 | 53 | Bay Pkwy (D→Q) |
| 17 | 2,057 | -1,020 | | 1,539 | | | 519 | | W 4 St-Wash Sq (B,D) |
| 18 | 2,166 | -950 | 340 | 1,311 | 105 | 24 | 350 | 35 | 79 St (D→Q) |
| 19 | 2,213 | -920 | 331 | 1,313 | 129 | 24 | 377 | 39 | 18 Av (D→Q) |
| 20 | 3,180 | -910 | 388 | 1,851 | | | 941 | | 47-50 Sts-Rockefeller Ctr (B,D) |
| 21 | 2,100 | -875 | 271 | 1,240 | 146 | 39 | 366 | 38 | 9 Av (D→Q) |
| 22 | 1,209 | -839 | 360 | 798 | | 46 | 5 | | Brighton Beach (Q→B,D) |
| 23 | 1,595 | -819 | | 1,207 | | | 388 | | 59 St-Columbus Circle (B,D) |
| 24 | 2,482 | -813 | 626 | 1,259 | 68 | 42 | 404 | 83 | Parkside Av (Q→D) |
| 25 | 1,806 | -807 | 238 | 1,107 | 105 | 27 | 288 | 40 | 71 St (D→Q) |

</details>

### Top 25 Origin/Destination Pairs

<details>
<summary>Show 25 rows</summary>

Both ends on the comparison's routes, per that section of the comparison above. Each row is both directions of one station pair, their riders summed, oriented so the arrow points the way more of them travel. Every column but the riders is symmetric, so one value covers both directions; `Walk` names the station the shorter walk reaches, and the end it is at.

| # | Riders | % Total | Type | Close? | Dist | Walk | Origin ↔ Destination |
| ---: | ---: | ---: | --- | --- | ---: | --- | --- |
| 1 | 6,083 | 0.70% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ Cortlandt St (R) |
| 2 | 5,522 | 0.63% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ 14 St-Union Sq (N,Q,R) |
| 3 | 5,469 | 0.63% | xfer | close | 191m | origin: 42 St-Bryant Pk (B,D) | Times Sq-42 St (N,Q,R) ↔ 59 St-Columbus Circle (B,D) |
| 4 | 5,309 | 0.61% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ 47-50 Sts-Rockefeller Ctr (B,D) |
| 5 | 4,850 | 0.56% | 1-seat | | | | 72 St (Q) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 6 | 4,825 | 0.55% | 1-seat | | | | 72 St (Q) ↔ Times Sq-42 St (N,Q,R) |
| 7 | 4,289 | 0.49% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ 14 St-Union Sq (N,Q,R) |
| 8 | 4,001 | 0.46% | xfer | close | 191m | origin: 42 St-Bryant Pk (B,D) | Times Sq-42 St (N,Q,R) ↔ W 4 St-Wash Sq (B,D) |
| 9 | 3,765 | 0.43% | 1-seat | | | | 86 St (Q) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 10 | 3,730 | 0.43% | 1-seat | | | | 86 St (Q) ↔ Times Sq-42 St (N,Q,R) |
| 11 | 3,456 | 0.40% | 1-seat | | | | Jackson Hts-Roosevelt Av (R) ↔ Times Sq-42 St (N,Q,R) |
| 12 | 3,194 | 0.37% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ Whitehall St-South Ferry (R) |
| 13 | 2,785 | 0.32% | 1-seat | | | | 86 St (Q) ↔ 57 St-7 Av (N,Q,R) |
| 14 | 2,785 | 0.32% | 1-seat | | | | Canal St (N,Q,R) ↔ Times Sq-42 St (N,Q,R) |
| 15 | 2,700 | 0.31% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ Lexington Av/59 St (N,R) |
| 16 | 2,641 | 0.30% | 1-seat | | | | Times Sq-42 St (N,Q,R) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 17 | 2,590 | 0.30% | 1-seat | | | | 23 St (R) ↔ Times Sq-42 St (N,Q,R) |
| 18 | 2,427 | 0.28% | 1-seat | | | | 96 St (Q) ↔ Times Sq-42 St (N,Q,R) |
| 19 | 2,384 | 0.27% | 1-seat | | | | 96 St (Q) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 20 | 2,364 | 0.27% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ 59 St-Columbus Circle (B,D) |
| 21 | 2,337 | 0.27% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ Canal St (N,Q,R) |
| 22 | 2,330 | 0.27% | 1-seat | | | | Jackson Hts-Roosevelt Av (R) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 23 | 2,305 | 0.26% | 1-seat | | | | 34 St-Herald Sq (B,D,N,Q,R) ↔ Lexington Av/59 St (N,R) |
| 24 | 2,305 | 0.26% | 1-seat | | | | 49 St (N,R) ↔ 34 St-Herald Sq (B,D,N,Q,R) |
| 25 | 2,239 | 0.26% | 1-seat | | | | 57 St-7 Av (N,Q,R) ↔ 14 St-Union Sq (N,Q,R) |

</details>

### Top 25 Origin Stations, Summed across All Destinations

<details>
<summary>Show 25 rows</summary>

Both ends on the comparison's routes, per that section of the comparison above.

| Riders | 1-Seat % | Effective % | Origin |
| ---: | ---: | ---: | --- |
| 55,892 | 67.4% | 100.0% | Times Sq-42 St (N,Q,R) |
| 50,435 | 100.0% | 100.0% | 34 St-Herald Sq (B,D,N,Q,R) |
| 30,539 | 75.0% | 80.1% | 14 St-Union Sq (N,Q,R) |
| 23,266 | 67.8% | 74.6% | Cortlandt St (R) |
| 23,080 | 53.8% | 91.7% | 47-50 Sts-Rockefeller Ctr (B,D) |
| 19,802 | 59.4% | 74.9% | 59 St-Columbus Circle (B,D) |
| 19,167 | 100.0% | 100.0% | Atlantic Av (B,D,N,Q,R) |
| 18,955 | 50.8% | 100.0% | 42 St-Bryant Pk (B,D) |
| 18,681 | 78.0% | 83.2% | Canal St (N,Q,R) |
| 18,581 | 62.0% | 78.4% | Jackson Hts-Roosevelt Av (R) |
| 17,105 | 86.6% | 100.0% | 57 St-7 Av (N,Q,R) |
| 16,693 | 47.5% | 62.4% | W 4 St-Wash Sq (B,D) |
| 14,942 | 56.3% | 58.9% | 72 St (Q) |
| 14,535 | 78.9% | 88.8% | Lexington Av/59 St (N,R) |
| 14,501 | 87.9% | 88.6% | DeKalb Av (B,D,R) |
| 14,322 | 84.1% | 94.2% | 49 St (N,R) |
| 13,475 | 51.5% | 89.8% | Broadway-Lafayette St (B,D) |
| 12,946 | 60.0% | 63.2% | 86 St (Q) |
| 12,249 | 48.7% | 55.8% | Grand St (B,D) |
| 11,088 | 71.5% | 77.0% | Whitehall St-South Ferry (R) |
| 11,029 | 71.8% | 76.4% | Kings Hwy (B,D) |
| 10,536 | 60.9% | 69.6% | Jay St-MetroTech (R) |
| 9,884 | 68.3% | 74.0% | 23 St (R) |
| 9,803 | 69.7% | 81.9% | 125 St (B,D) |
| 9,624 | 62.2% | 82.1% | Forest Hills-71 Av (R) |

</details>

### Top 25 Destination Stations, Summed across All Origins

<details>
<summary>Show 25 rows</summary>

Both ends on the comparison's routes, per that section of the comparison above.

| Riders | 1-Seat % | Effective % | Destination |
| ---: | ---: | ---: | --- |
| 56,431 | 67.4% | 100.0% | Times Sq-42 St (N,Q,R) |
| 50,598 | 100.0% | 100.0% | 34 St-Herald Sq (B,D,N,Q,R) |
| 32,920 | 77.1% | 81.6% | 14 St-Union Sq (N,Q,R) |
| 24,283 | 53.5% | 91.0% | 47-50 Sts-Rockefeller Ctr (B,D) |
| 22,040 | 68.3% | 73.2% | Cortlandt St (R) |
| 21,726 | 55.6% | 70.0% | 59 St-Columbus Circle (B,D) |
| 19,828 | 49.5% | 100.0% | 42 St-Bryant Pk (B,D) |
| 19,692 | 78.0% | 82.7% | Canal St (N,Q,R) |
| 18,158 | 100.0% | 100.0% | Atlantic Av (B,D,N,Q,R) |
| 17,769 | 82.1% | 100.0% | 57 St-7 Av (N,Q,R) |
| 17,483 | 47.7% | 61.5% | W 4 St-Wash Sq (B,D) |
| 17,187 | 61.9% | 78.5% | Jackson Hts-Roosevelt Av (R) |
| 14,959 | 50.9% | 91.0% | Broadway-Lafayette St (B,D) |
| 14,931 | 81.0% | 90.5% | Lexington Av/59 St (N,R) |
| 14,666 | 57.3% | 58.9% | 72 St (Q) |
| 13,703 | 79.8% | 93.2% | 49 St (N,R) |
| 13,566 | 87.3% | 88.0% | DeKalb Av (B,D,R) |
| 12,720 | 48.6% | 54.4% | Grand St (B,D) |
| 11,907 | 59.9% | 62.6% | 86 St (Q) |
| 11,133 | 72.0% | 76.3% | Kings Hwy (B,D) |
| 10,841 | 60.8% | 68.7% | Jay St-MetroTech (R) |
| 10,156 | 74.5% | 77.1% | Whitehall St-South Ferry (R) |
| 9,848 | 69.2% | 73.7% | 23 St (R) |
| 9,665 | 63.1% | 82.9% | Forest Hills-71 Av (R) |
| 9,625 | 70.8% | 82.6% | 125 St (B,D) |

</details>
