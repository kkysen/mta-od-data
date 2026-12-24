# Peak Loads

Riders, including fare evaders, are averaged over 22 weekdays, 4 Saturdays, and 4 Sundays from 2025-09-16 to 2025-09-22, as `raptor assign-range` routes them. For each load, the highest of its weekday, Saturday, and Sunday averages is shown.

The main number here is a **load**:
how many riders are on the trains leaving one stop for the next,
in one direction, in one hour.
The hour is the 60 minutes with the most riders,
and it can start on any quarter hour.
Each load is compared with **capacity**: how many riders those same trains hold.

Each row of a load table is one place in one direction:

- In the route and track tables, the place is the **peak load point**:
  where that route or track has the most riders in an hour.
- An **interstation** is the stretch between two neighboring stations on a track.
  On an express track, it passes the local stations in between.
  Each interstation has a row for each direction, in its own busiest hour.
- In the tables of loads into and out of Manhattan, its core, and Midtown,
  each track crossing the edge of the area has a row,
  and the last row is all of them together.

In each row:

- **From** and **To** are the stops the trains go between.
- **Day**, where there is one, is which day's average the row comes from.
- **Peak Hour** is the hour counted.
- **Routes** shows how many of each route's trains run there in that hour:
  `15 [1]` is 15 trains of the 1.
  A track's trains include every route's trains that go over it.
- **Trains** is the total number of trains.
  Train counts are averages over many days, so they aren't always whole numbers.
- **Riders per Hour** is the load.
- **Guideline**, **AW2**, and **AW3** are how many riders those trains hold,
  by three measures of capacity (explained below).
  **% of** each one is how full the trains are by that measure.

Some sections also have a **Table by % of Capacity**.
Its rows show where and when the trains are fullest compared with AW2,
which can be another place, hour, or day, with fewer riders on fewer trains.
It only considers hours with at least 3 trains, if there are any.
Sometimes an hour with fewer than 3 trains is fuller,
such as when the first express of the morning runs.
That hour then gets its own row too,
unless it averages less than 1 train, meaning the train only runs on some days.

The **Average Load** tables show how full each whole route or line is,
not just its fullest point.
They count every train leaving a stop during that route's or line's **peak hour**,
and each train counts for the minutes it takes to reach its next stop.
The peak hour is the 60 minutes, starting on any quarter hour,
in which riders spend the most time on its trains, in one direction.

- **Average Train** is how full the trains are, with every train counted equally.
- **Average Rider** is how full a rider's train is, with every rider counted equally,
  so a packed train counts for more than an empty one.
- Both are for the **peak direction**, the direction of the peak hour.
  The **Both Ways** columns count both directions in that same hour.
- A line's express and local tracks are listed separately,
  each with every route's trains on them.
  Its **other tracks** are where it doesn't have both express and local tracks.
  The routes listed for a line are those
  with at least 5% of its trains' minutes in the hour, the most first.
- The ridership data only gives an average day
  for each month and day of the week.
  So neither average shows days that are busier than others,
  or the crowding from trains that are late or bunched.

The three measures of capacity:

- **Guideline** is NYCT's loading guideline,
  as in its [Rail Fleet Asset Management Plan](https://bqrail.substack.com/p/nyc-transit-rail-fleet-asset-management)
  and [July 2025's tables](https://www.mta.info/document/179601).
  At peak times, it's as many riders as AW2
  if a route's trains come every 4 minutes or less,
  and fewer the less often they come.
  At other times, it's 50 riders in an A Division car, 55 in a 60-foot car,
  and 90 in a 75-foot car.
  That's about 125% of the seats, except on the R211, which has fewer seats.
  Peak times are 7:00 to 9:30 AM and 4:00 to 6:30 PM on weekdays.
  An hour that is mostly outside them, such as one starting at 3:15 PM,
  is compared with the off-peak guideline,
  and so is every hour on a weekend.
- **AW2** is every seat taken, plus standing riders with 3 square feet each.
  **AW3**, a crush load, gives each standing rider 2 square feet.
  The specifications of NYCT's newest cars define them this way,
  such as the [R211's](https://web.archive.org/web/20230604084254/https://transitinnovation.org/wp-content/uploads/2019/12/R211%20Tech%20Spec.pdf).
  The guideline is never more than AW2,
  because at its highest, for frequent trains,
  it also allows 3 square feet per standing rider.
  The fleet plan's own volume/capacity ratios are also relative to AW2.
  AW3 is calculated from AW2 and the number of seats.
  The older [R142](https://web.archive.org/web/20200405195752/https://transitinnovation.org/wp-content/uploads/2019/12/R142%20Contract%20Specification.pdf)
  and [R142A](https://web.archive.org/web/20200208062944/https://transitinnovation.org/wp-content/uploads/2019/12/R142A-Contract-Specifications.pdf)
  specifications define both differently:
  their AW2 has as many riders standing as sitting, 68 or 80 riders a car,
  and their AW3 is 182, about 1.5 square feet per standing rider.
  Every car here uses the newer definitions, so the cars can be compared.
  With the R142's definition, the A Division's % of AW3 would be a fifth lower.
- Each route's trains are mostly from NYCT's November 2025 car assignments.
  The ![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) are updated for the R211s they run,
  and later changes are included
  if they were made by the dates of this report (`peak_loads.json5`).
  A car holds:

<details open>
<summary>What Each Car Holds</summary>

| Car | Seats | AW2 | AW3 |
| --- | ---: | ---: | ---: |
| A Division | 40 | 110 | 145 |
| R143, R160, or R179 | 42 | 145 | 196 |
| R211 | 30 | 145 | 202 |
| R46, R68, or R68A | 72 | 175 | 226 |

</details>

(0.0%) 0 of the 207,508 daily train runs between two stops are on no track in `lines.json5`, for example because of reroutes. The track, interstation, and line numbers leave them out.

Produced by `mta-od-data peak-loads --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/peak_loads.md`.

<details>
<summary><h2>By Route</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Route | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 18,466 | 80% | 23,200 | 80% | 23,200 | 59% | 31,440 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 16,871 | 86% | 19,720 | 86% | 19,720 | 63% | 26,724 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,206 | 75% | 21,750 | 75% | 21,750 | 55% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 14,829 | 68% | 21,750 | 68% | 21,750 | 50% | 29,475 |
| ![7](/src/mta_od_data/bullets/7.svg) | 46 St-Bliss St | 40 St-Lowery St | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 15,510 | 44% | 35,090 | 44% | 35,090 | 34% | 46,255 |
| ![7](/src/mta_od_data/bullets/7.svg) | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/63 St | Roosevelt Island | Weekday | 5:15 PM to 6:15 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,236 | 67% | 19,900 | 65% | 20,300 | 48% | 27,510 |
| ![F](/src/mta_od_data/bullets/F.svg) | Roosevelt Island | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,813 | 59% | 21,750 | 59% | 21,750 | 43% | 29,475 |
| ![A](/src/mta_od_data/bullets/A.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 7:45 AM to 8:45 AM | 17 ![A](/src/mta_od_data/bullets/A.svg) | 17.0 | 11,761 | 48% | 24,650 | 48% | 24,650 | 34% | 34,425 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:30 PM to 6:30 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 9,938 | 50% | 19,900 | 49% | 20,300 | 35% | 28,350 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,676 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,329 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 9,332 | 67% | 13,900 | 65% | 14,300 | 50% | 18,850 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 9,035 | 80% | 11,300 | 75% | 12,100 | 57% | 15,950 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,074 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,824 | 47% | 18,700 | 47% | 18,700 | 36% | 24,650 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 8,718 | 70% | 12,400 | 62% | 14,000 | 48% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 14 St-Union Sq | Canal St | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,857 | 63% | 12,400 | 56% | 14,000 | 43% | 18,120 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 8,604 | 62% | 13,900 | 60% | 14,300 | 46% | 18,850 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 8,173 | 59% | 13,900 | 57% | 14,300 | 43% | 18,850 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 8,426 | 67% | 12,600 | 64% | 13,200 | 48% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 7,735 | 68% | 11,300 | 64% | 12,100 | 48% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 7,589 | 67% | 11,300 | 63% | 12,100 | 48% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 6,011 | 68% | 8,800 | 61% | 9,900 | 46% | 13,050 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,300 | 58% | 12,500 | 50% | 14,500 | 36% | 20,250 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,637 | 61% | 10,850 | 51% | 13,050 | 36% | 18,225 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,819 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,768 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,620 | 53% | 12,400 | 47% | 14,000 | 37% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,130 | 49% | 12,400 | 44% | 14,000 | 34% | 18,120 |
| ![N](/src/mta_od_data/bullets/N.svg) | 59 St | 36 St | Weekday | 7:15 AM to 8:15 AM | 11 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,578 | 47% | 14,120 | 43% | 15,400 | 33% | 19,932 |
| ![N](/src/mta_od_data/bullets/N.svg) | Canal St | Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,195 | 57% | 10,840 | 49% | 12,600 | 38% | 16,308 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 6,271 | 68% | 9,280 | 56% | 11,200 | 43% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | Weekday | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 4,406 | 55% | 8,000 | 45% | 9,800 | 35% | 12,684 |
| ![M](/src/mta_od_data/bullets/M.svg) | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,892 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,476 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| ![C](/src/mta_od_data/bullets/C.svg) | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,874 | 67% | 7,287 | 53% | 9,188 | 38% | 12,673 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,687 | 188% | 2,489 | 71% | 6,563 | 52% | 9,052 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,186 | 35% | 11,880 | 35% | 11,880 | 27% | 15,660 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | Weekday | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,725 | 22% | 12,540 | 22% | 12,540 | 16% | 16,530 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,769 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Clinton-Washington Avs | Classon Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,576 | 78% | 4,600 | 62% | 5,800 | 44% | 8,100 |
| ![J](/src/mta_od_data/bullets/J.svg) | Myrtle Av | Marcy Av | Weekday | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,677 | 50% | 7,360 | 40% | 9,280 | 29% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | Weekday | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,452 | 47% | 7,360 | 37% | 9,280 | 27% | 12,576 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | Weekday | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,622 | 47% | 5,520 | 38% | 6,960 | 28% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | Weekday | 5:00 PM to 6:00 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,014 | 36% | 5,520 | 29% | 6,960 | 21% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | Weekday | 3:30 PM to 4:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 543 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | Weekday | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 199 | 24% | 825 | 9% | 2,175 | 7% | 2,948 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | Sunday | 12:15 PM to 1:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 158 | 19% | 825 | 7% | 2,175 | 5% | 2,948 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Each Route's Peak Load Point, Each Way](peak_loads-routes.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Each Route's Peak Load Point, Each Way, by Capacity](peak_loads-routes-capacity.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Route | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![7](/src/mta_od_data/bullets/7.svg) | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 8,270 | 116% | 7,150 | 98% | 8,470 | 74% | 11,165 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 11,629 | 76% | 15,290 | 74% | 15,730 | 56% | 20,735 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 16,871 | 86% | 19,720 | 86% | 19,720 | 63% | 26,724 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 17,758 | 81% | 22,040 | 81% | 22,040 | 59% | 29,868 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 8,021 | 91% | 8,800 | 81% | 9,900 | 61% | 13,050 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 8,389 | 84% | 10,000 | 76% | 11,000 | 58% | 14,500 |
| ![F](/src/mta_od_data/bullets/F.svg) | 2 Av | Broadway-Lafayette St | Saturday | 2:15 PM to 3:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,616 | 204% | 2,750 | 77% | 7,250 | 57% | 9,825 |
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | 2 Av | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,423 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 5,902 | 91% | 6,500 | 77% | 7,700 | 58% | 10,150 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 7:45 AM to 8:45 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 7,554 | 86% | 8,800 | 76% | 9,900 | 58% | 13,050 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 13,072 | 81% | 16,200 | 75% | 17,400 | 55% | 23,580 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 12,054 | 74% | 16,200 | 69% | 17,400 | 51% | 23,580 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,687 | 188% | 2,489 | 71% | 6,563 | 52% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 59 St-Columbus Circle | Saturday | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,731 | 150% | 2,489 | 57% | 6,563 | 41% | 9,052 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,427 | 85% | 4,025 | 68% | 5,075 | 48% | 7,088 |
| ![G](/src/mta_od_data/bullets/G.svg) | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,281 | 82% | 4,025 | 65% | 5,075 | 46% | 7,088 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 7,302 | 73% | 10,000 | 66% | 11,000 | 50% | 14,500 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | Weekday | 8:30 AM to 9:30 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 7,754 | 69% | 11,300 | 64% | 12,100 | 49% | 15,950 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 7,289 | 79% | 9,280 | 65% | 11,200 | 50% | 14,496 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 14 St-Union Sq | Canal St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 7,256 | 67% | 10,840 | 58% | 12,600 | 44% | 16,308 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | Weekday | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 6,221 | 71% | 8,800 | 63% | 9,900 | 48% | 13,050 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | Weekday | 3:30 PM to 4:30 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,256 | 52% | 13,900 | 51% | 14,300 | 38% | 18,850 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 7,589 | 67% | 11,300 | 63% | 12,100 | 48% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 6,011 | 68% | 8,800 | 61% | 9,900 | 46% | 13,050 |
| ![A](/src/mta_od_data/bullets/A.svg) | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,854 | 74% | 9,200 | 59% | 11,600 | 42% | 16,200 |
| ![A](/src/mta_od_data/bullets/A.svg) | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:00 AM to 8:00 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 9,517 | 59% | 16,200 | 55% | 17,400 | 39% | 24,300 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 3:30 PM to 4:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,033 | 112% | 3,600 | 58% | 7,000 | 45% | 9,060 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,620 | 53% | 12,400 | 47% | 14,000 | 37% | 18,120 |
| ![N](/src/mta_od_data/bullets/N.svg) | 36 St | Atlantic Av | Weekday | 8:30 AM to 9:30 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 5,526 | 69% | 8,000 | 56% | 9,800 | 44% | 12,684 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | 28 St | Saturday | 4:00 PM to 5:00 PM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 3,050 | 106% | 2,880 | 54% | 5,600 | 42% | 7,248 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 6,271 | 68% | 9,280 | 56% | 11,200 | 43% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Atlantic Av | DeKalb Av | Weekday | 6:45 AM to 7:45 AM | 1 ![W](/src/mta_od_data/bullets/W.svg) | 1.0 | 658 | 59% | 1,120 | 47% | 1,400 | 36% | 1,812 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | Weekday | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 4,406 | 55% | 8,000 | 45% | 9,800 | 35% | 12,684 |
| ![R](/src/mta_od_data/bullets/R.svg) | Lexington Av/63 St | 72 St | Weekday | 7:00 AM to 8:00 AM | 1 ![R](/src/mta_od_data/bullets/R.svg) | 1.0 | 783 | 68% | 1,150 | 54% | 1,450 | 40% | 1,965 |
| ![R](/src/mta_od_data/bullets/R.svg) | 34 St-Herald Sq | Times Sq-42 St | Saturday | 6:45 PM to 7:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 3,573 | 130% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| ![R](/src/mta_od_data/bullets/R.svg) | Queens Plaza | Lexington Av/59 St | Weekday | 4:45 AM to 5:45 AM | 1 ![R](/src/mta_od_data/bullets/R.svg) | 1.0 | 553 | 100% | 550 | 38% | 1,450 | 28% | 1,965 |
| ![R](/src/mta_od_data/bullets/R.svg) | Elmhurst Av | Jackson Hts-Roosevelt Av | Saturday | 8:15 AM to 9:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,717 | 99% | 2,750 | 37% | 7,250 | 28% | 9,825 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 6,240 | 68% | 9,200 | 54% | 11,600 | 39% | 16,200 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,637 | 61% | 10,850 | 51% | 13,050 | 36% | 18,225 |
| ![M](/src/mta_od_data/bullets/M.svg) | Queens Plaza | Court Sq-23 St | Weekday | 4:45 AM to 5:45 AM | 1 ![M](/src/mta_od_data/bullets/M.svg) | 1.0 | 621 | 141% | 440 | 54% | 1,160 | 39% | 1,572 |
| ![M](/src/mta_od_data/bullets/M.svg) | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,892 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,131 | 56% | 7,360 | 45% | 9,280 | 33% | 12,576 |
| ![6](/src/mta_od_data/bullets/6.svg) | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,234 | 59% | 8,800 | 53% | 9,900 | 40% | 13,050 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,676 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| ![J](/src/mta_od_data/bullets/J.svg) | Gates Av | Kosciuszko St | Weekday | 8:00 AM to 9:00 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 1,042 | 57% | 1,840 | 45% | 2,320 | 33% | 3,144 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | Weekday | 8:45 AM to 9:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,505 | 54% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | Saturday | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,845 | 105% | 1,760 | 40% | 4,640 | 29% | 6,288 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Van Siclen Av | Alabama Av | Weekday | 7:00 AM to 8:00 AM | 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 2.0 | 1,013 | 55% | 1,840 | 44% | 2,320 | 32% | 3,144 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | Weekday | 7:30 AM to 8:30 AM | 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 4.0 | 1,859 | 51% | 3,680 | 40% | 4,640 | 30% | 6,288 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Alabama Av | Van Siclen Av | Weekday | 4:30 PM to 5:30 PM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 433 | 47% | 920 | 37% | 1,160 | 28% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | Weekday | 5:30 PM to 6:30 PM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,185 | 43% | 2,760 | 34% | 3,480 | 25% | 4,716 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,186 | 35% | 11,880 | 35% | 11,880 | 27% | 15,660 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | Weekday | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,668 | 22% | 11,880 | 22% | 11,880 | 17% | 15,660 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | Weekday | 3:30 PM to 4:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 543 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | Weekday | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 199 | 24% | 825 | 9% | 2,175 | 7% | 2,948 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | Sunday | 12:15 PM to 1:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 158 | 19% | 825 | 7% | 2,175 | 5% | 2,948 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Each Route's Peak Load Point, Each Way, by % of Capacity](peak_loads-routes-full.svg)

</details>

</details>

<details>
<summary><h2>By Track</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Canarsie | 3 Av | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 18,466 | 80% | 23,200 | 80% | 23,200 | 59% | 31,440 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 16,871 | 86% | 19,720 | 86% | 19,720 | 63% | 26,724 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 17,835 | 64% | 27,800 | 62% | 28,600 | 47% | 37,700 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 16,802 | 58% | 29,100 | 57% | 29,700 | 43% | 39,150 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,206 | 75% | 21,750 | 75% | 21,750 | 55% | 29,475 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 13,985 | 32% | 43,500 | 32% | 43,500 | 24% | 58,950 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 15,510 | 44% | 35,090 | 44% | 35,090 | 34% | 46,255 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 15,258 | 50% | 30,487 | 47% | 32,388 | 34% | 45,073 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,546 | 47% | 29,037 | 44% | 30,938 | 31% | 43,048 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,268 | 46% | 29,037 | 43% | 30,938 | 31% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,786 | 60% | 24,800 | 53% | 28,000 | 41% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,421 | 67% | 20,100 | 61% | 22,000 | 46% | 29,000 |
| Broadway express | 14 St-Union Sq | Canal St | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 13,468 | 58% | 23,240 | 51% | 26,600 | 39% | 34,428 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,806 | 52% | 24,800 | 46% | 28,000 | 35% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,382 | 57% | 23,340 | 49% | 27,100 | 37% | 36,558 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 12,432 | 53% | 23,250 | 46% | 27,050 | 34% | 36,345 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Weekday | 5:15 PM to 6:15 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,236 | 67% | 19,900 | 65% | 20,300 | 48% | 27,510 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,813 | 59% | 21,750 | 59% | 21,750 | 43% | 29,475 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,740 | 58% | 21,780 | 50% | 25,700 | 37% | 34,746 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 12,659 | 42% | 30,400 | 41% | 30,800 | 31% | 40,600 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,387 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 12,596 | 53% | 23,900 | 50% | 25,300 | 38% | 33,350 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 8:15 AM to 9:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 11,141 | 40% | 27,800 | 39% | 28,600 | 30% | 37,700 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 12,584 | 54% | 23,240 | 47% | 26,600 | 37% | 34,428 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,713 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,115 | 56% | 21,750 | 56% | 21,750 | 41% | 29,475 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Weekday | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,266 | 52% | 21,750 | 52% | 21,750 | 38% | 29,475 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,012 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,971 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 11,846 | 52% | 22,640 | 46% | 25,520 | 34% | 34,584 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Weekday | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 9,813 | 34% | 29,110 | 32% | 31,030 | 23% | 42,051 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 11,702 | 50% | 23,200 | 50% | 23,200 | 36% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,808 | 45% | 21,750 | 45% | 21,750 | 32% | 30,375 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 11,629 | 76% | 15,290 | 74% | 15,730 | 56% | 20,735 |
| Flushing local | 61 St-Woodside | 69 St | Weekday | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) 11 ![7](/src/mta_od_data/bullets/7.svg) | 23.0 | 10,222 | 37% | 27,830 | 37% | 27,830 | 28% | 36,685 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 10,699 | 66% | 16,200 | 61% | 17,400 | 45% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,324 | 58% | 16,200 | 54% | 17,400 | 40% | 23,580 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,676 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| Lexington Av local | Grand Central-42 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,329 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 25.0 | 10,377 | 39% | 26,500 | 38% | 27,500 | 29% | 36,250 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 22.0 | 7,992 | 35% | 22,700 | 33% | 24,200 | 25% | 31,900 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 10,085 | 41% | 24,900 | 35% | 28,500 | 26% | 38,370 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,207 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,734 | 31% | 31,850 | 29% | 34,050 | 22% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,535 | 25% | 30,130 | 23% | 32,650 | 18% | 43,053 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,696 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,032 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| Eastern Pkwy express | Nevins St | Borough Hall | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,442 | 40% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 6,991 | 29% | 23,900 | 28% | 25,300 | 21% | 33,350 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,403 | 40% | 23,340 | 35% | 27,100 | 26% | 36,558 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,387 | 43% | 21,690 | 37% | 25,650 | 27% | 34,533 |
| 8 Av local | 42 St-PABT | 50 St | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,265 | 33% | 27,996 | 31% | 29,626 | 23% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | Weekday | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 8,164 | 38% | 21,405 | 34% | 23,963 | 25% | 32,632 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 9,204 | 51% | 18,050 | 49% | 18,850 | 36% | 25,545 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Weekday | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,119 | 42% | 21,750 | 42% | 21,750 | 31% | 29,475 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,095 | 45% | 20,160 | 39% | 23,200 | 29% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,457 | 42% | 17,920 | 36% | 20,880 | 26% | 28,296 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,074 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,874 | 48% | 16,500 | 48% | 16,500 | 36% | 21,750 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,993 | 43% | 21,000 | 43% | 21,000 | 33% | 27,180 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,393 | 38% | 19,280 | 38% | 19,600 | 29% | 25,368 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,824 | 47% | 18,700 | 47% | 18,700 | 36% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,666 | 53% | 16,500 | 53% | 16,500 | 40% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,716 | 50% | 17,330 | 41% | 21,350 | 30% | 28,671 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,659 | 49% | 17,740 | 41% | 21,300 | 30% | 28,458 |
| Flushing express | 74 St-Broadway | Junction Blvd | Weekday | 5:15 PM to 6:15 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 8,653 | 57% | 15,290 | 55% | 15,730 | 42% | 20,735 |
| Flushing express | Junction Blvd | 61 St-Woodside | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 5,649 | 31% | 18,150 | 31% | 18,150 | 24% | 23,925 |
| Culver local | Carroll St | Bergen St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 8,543 | 43% | 19,775 | 38% | 22,475 | 28% | 30,728 |
| Culver local | Bergen St | Carroll St | Weekday | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,369 | 35% | 18,375 | 30% | 21,025 | 22% | 28,702 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,409 | 40% | 21,180 | 34% | 24,940 | 25% | 33,798 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 6,815 | 39% | 17,290 | 32% | 21,170 | 24% | 28,689 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 8:15 AM to 9:15 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 8,397 | 35% | 23,900 | 33% | 25,300 | 25% | 33,350 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,021 | 49% | 16,500 | 43% | 18,700 | 33% | 24,650 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,067 | 60% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,061 | 59% | 11,960 | 50% | 14,000 | 39% | 18,120 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,993 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,997 | 52% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,942 | 45% | 17,800 | 40% | 19,800 | 30% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 7,766 | 51% | 15,200 | 50% | 15,400 | 38% | 20,300 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 7,672 | 61% | 12,600 | 58% | 13,200 | 44% | 17,400 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 7:45 AM to 8:45 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 7,663 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,909 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,291 | 44% | 16,500 | 39% | 18,700 | 30% | 24,650 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,170 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,819 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,171 | 38% | 10,850 | 32% | 13,050 | 24% | 17,685 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 16.0 | 6,586 | 43% | 15,300 | 37% | 17,600 | 28% | 23,200 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,620 | 34% | 16,500 | 30% | 18,700 | 23% | 24,650 |
| Nostrand Av | Sterling St | President St | Weekday | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 16.0 | 6,319 | 41% | 15,300 | 36% | 17,600 | 27% | 23,200 |
| Nostrand Av | President St | Sterling St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,037 | 31% | 16,500 | 27% | 18,700 | 20% | 24,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,260 | 27% | 23,200 | 27% | 23,200 | 19% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,631 | 23% | 19,900 | 23% | 20,300 | 16% | 28,350 |
| 4 Av local | Union St | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,253 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| 4 Av local | Atlantic Av | Union St | Weekday | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,675 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,251 | 58% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| Brighton express | Prospect Park | Church Av | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,172 | 48% | 10,850 | 40% | 13,050 | 28% | 18,225 |
| White Plains Rd local | Jackson Av | Prospect Av | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,129 | 43% | 14,100 | 37% | 16,500 | 28% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,538 | 34% | 13,300 | 29% | 15,400 | 22% | 20,300 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,993 | 25% | 24,200 | 25% | 24,200 | 19% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,907 | 24% | 24,200 | 24% | 24,200 | 19% | 31,900 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,798 | 46% | 12,500 | 40% | 14,500 | 30% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,768 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,715 | 46% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,209 | 42% | 12,400 | 37% | 14,000 | 29% | 18,120 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,638 | 35% | 16,200 | 32% | 17,400 | 24% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,114 | 28% | 18,050 | 27% | 18,850 | 20% | 25,545 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,489 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,904 | 39% | 10,000 | 35% | 11,000 | 27% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,335 | 49% | 10,840 | 42% | 12,600 | 33% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:00 PM to 6:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,649 | 37% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,272 | 33% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,696 | 29% | 16,200 | 27% | 17,400 | 20% | 23,580 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,159 | 46% | 11,300 | 43% | 12,100 | 32% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,039 | 36% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| Sea Beach | 8 Av | 59 St | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,124 | 41% | 12,400 | 37% | 14,000 | 28% | 18,120 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,354 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 7:00 AM to 8:00 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,098 | 34% | 15,200 | 33% | 15,400 | 25% | 20,300 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,073 | 29% | 13,900 | 28% | 14,300 | 22% | 18,850 |
| Jamaica local | Kosciuszko St | Myrtle Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,893 | 38% | 12,960 | 35% | 13,920 | 26% | 18,864 |
| Jamaica local | Myrtle Av | Kosciuszko St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,743 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,673 | 41% | 11,480 | 37% | 12,760 | 27% | 17,292 |
| Nassau St | Bowery | Delancey St-Essex St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,437 | 27% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,545 | 40% | 11,480 | 36% | 12,760 | 26% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,737 | 37% | 10,000 | 32% | 11,600 | 24% | 15,720 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,502 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,935 | 20% | 19,800 | 20% | 19,800 | 15% | 26,100 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 7:45 AM to 8:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,488 | 41% | 10,850 | 34% | 13,050 | 25% | 18,225 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,966 | 37% | 10,850 | 30% | 13,050 | 22% | 18,225 |
| Concourse local | 145 St | 155 St | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,478 | 57% | 7,790 | 26% | 17,050 | 20% | 22,809 |
| Concourse local | 155 St | 145 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,963 | 49% | 8,050 | 39% | 10,150 | 28% | 14,175 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,476 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,852 | 52% | 7,360 | 42% | 9,280 | 31% | 12,576 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,186 | 35% | 11,880 | 35% | 11,880 | 27% | 15,660 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,725 | 22% | 12,540 | 22% | 12,540 | 16% | 16,530 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,151 | 42% | 10,000 | 36% | 11,600 | 26% | 15,720 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,711 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,073 | 56% | 7,287 | 44% | 9,188 | 32% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,008 | 109% | 2,750 | 41% | 7,250 | 30% | 10,125 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 7:45 AM to 8:45 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,862 | 44% | 8,800 | 39% | 9,900 | 30% | 13,050 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,013 | 40% | 7,600 | 34% | 8,800 | 26% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,854 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,251 | 26% | 12,500 | 22% | 14,500 | 17% | 19,650 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,769 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| Crosstown | Clinton-Washington Avs | Classon Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,576 | 78% | 4,600 | 62% | 5,800 | 44% | 8,100 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,818 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,416 | 39% | 8,680 | 33% | 10,440 | 24% | 14,148 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 6:15 PM to 7:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,958 | 84% | 3,520 | 32% | 9,280 | 24% | 12,576 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,293 | 36% | 9,200 | 30% | 11,000 | 23% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 5:00 PM to 6:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,365 | 32% | 7,400 | 27% | 8,800 | 20% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,211 | 28% | 11,300 | 27% | 12,100 | 20% | 15,950 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,287 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,698 | 31% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,254 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Dyre Av | Morris Park | E 180 St | Weekday | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,601 | 34% | 7,600 | 30% | 8,800 | 22% | 11,600 |
| Dyre Av | E 180 St | Morris Park | Weekday | 4:30 PM to 5:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,717 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,331 | 65% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,236 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,213 | 10% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 1,923 | 9% | 21,690 | 7% | 25,650 | 6% | 34,533 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,179 | 40% | 5,425 | 33% | 6,525 | 24% | 9,112 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,877 | 47% | 4,025 | 37% | 5,075 | 26% | 7,088 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 4:15 PM to 5:15 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,083 | 24% | 8,680 | 20% | 10,440 | 15% | 14,148 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,062 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 6:45 AM to 7:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,987 | 18% | 10,850 | 15% | 13,050 | 11% | 18,225 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 4:45 PM to 5:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,559 | 17% | 9,200 | 13% | 11,600 | 10% | 16,200 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,936 | 12% | 16,700 | 10% | 18,700 | 8% | 24,650 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,370 | 9% | 14,500 | 8% | 16,500 | 6% | 21,750 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,553 | 8% | 19,900 | 8% | 20,300 | 6% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:00 AM to 9:00 AM | 16 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 1,481 | 6% | 23,200 | 6% | 23,200 | 5% | 31,440 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,523 | 66% | 2,300 | 53% | 2,900 | 39% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 998 | 43% | 2,300 | 34% | 2,900 | 25% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,163 | 7% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 793 | 10% | 8,050 | 8% | 10,150 | 6% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 909 | 8% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 894 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 836 | 10% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 625 | 7% | 9,280 | 6% | 11,200 | 4% | 14,496 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 3:30 PM to 4:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 543 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 499 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 3:00 PM to 4:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 276 | 6% | 4,400 | 2% | 11,600 | 2% | 15,720 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Weekday | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 241 | 4% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Weekday | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 229 | 4% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 10:00 AM to 11:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 146 | 6% | 2,500 | 3% | 5,500 | 2% | 7,250 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Each Track's Peak Load Point, Each Way](peak_loads-tracks.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Each Track's Peak Load Point, Each Way, by Capacity](peak_loads-tracks-capacity.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 8,270 | 116% | 7,150 | 98% | 8,470 | 74% | 11,165 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 11,629 | 76% | 15,290 | 74% | 15,730 | 56% | 20,735 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 16,871 | 86% | 19,720 | 86% | 19,720 | 63% | 26,724 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 17,758 | 81% | 22,040 | 81% | 22,040 | 59% | 29,868 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 13,748 | 90% | 15,300 | 78% | 17,600 | 59% | 23,200 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 7:45 AM to 8:45 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 16,116 | 75% | 21,400 | 70% | 23,100 | 53% | 30,450 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Saturday | 2:15 PM to 3:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,616 | 204% | 2,750 | 77% | 7,250 | 57% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,423 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 13,072 | 81% | 16,200 | 75% | 17,400 | 55% | 23,580 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 4:30 PM to 5:30 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 12,816 | 64% | 19,900 | 63% | 20,300 | 47% | 27,510 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | Saturday | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,413 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,391 | 196% | 2,750 | 74% | 7,250 | 55% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 10:00 AM to 11:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,407 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,306 | 193% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,427 | 85% | 4,025 | 68% | 5,075 | 48% | 7,088 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,281 | 82% | 4,025 | 65% | 5,075 | 46% | 7,088 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Saturday | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,808 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,743 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 18,977 | 71% | 26,730 | 65% | 29,290 | 48% | 39,693 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,233 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 5:00 PM to 6:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 7,065 | 71% | 10,000 | 64% | 11,000 | 49% | 14,500 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Saturday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,920 | 123% | 4,000 | 56% | 8,800 | 42% | 11,600 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,164 | 167% | 2,489 | 63% | 6,563 | 46% | 9,052 |
| 8 Av local | 50 St | 59 St-Columbus Circle | Saturday | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,731 | 150% | 2,489 | 57% | 6,563 | 41% | 9,052 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | Weekday | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 6,221 | 71% | 8,800 | 63% | 9,900 | 48% | 13,050 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Weekday | 3:30 PM to 4:30 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,256 | 52% | 13,900 | 51% | 14,300 | 38% | 18,850 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 11,575 | 71% | 16,400 | 62% | 18,700 | 47% | 24,650 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,249 | 155% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Saturday | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,239 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Flushing express | 74 St-Broadway | Junction Blvd | Weekday | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 11.0 | 7,751 | 62% | 12,430 | 58% | 13,310 | 44% | 17,545 |
| Flushing express | Junction Blvd | 61 St-Woodside | Weekday | 7:45 AM to 8:45 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 5,545 | 33% | 16,720 | 33% | 16,940 | 25% | 22,330 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 3:30 PM to 4:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,033 | 112% | 3,600 | 58% | 7,000 | 45% | 9,060 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,971 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,852 | 126% | 3,850 | 57% | 8,470 | 43% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,587 | 119% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 822 | 72% | 1,150 | 57% | 1,450 | 42% | 1,965 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 501 | 44% | 1,150 | 35% | 1,450 | 26% | 1,965 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,539 | 71% | 9,200 | 56% | 11,600 | 40% | 16,200 |
| 8 Av express | Canal St | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,387 | 59% | 9,200 | 46% | 11,600 | 33% | 16,200 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 7,094 | 65% | 10,840 | 56% | 12,600 | 44% | 16,308 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 6:45 AM to 7:45 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,993 | 62% | 8,000 | 51% | 9,800 | 39% | 12,684 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,296 | 66% | 20,120 | 56% | 23,800 | 43% | 30,804 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Saturday | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,908 | 109% | 3,600 | 56% | 7,000 | 43% | 9,060 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,124 | 87% | 3,600 | 45% | 7,000 | 34% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,027 | 63% | 17,600 | 56% | 19,800 | 42% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 6:45 AM to 7:45 AM | 9 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 8,151 | 61% | 13,300 | 53% | 15,400 | 40% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 3:15 PM to 4:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,652 | 121% | 5,500 | 55% | 12,100 | 42% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,277 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 12,532 | 68% | 18,480 | 55% | 22,800 | 41% | 30,696 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,963 | 57% | 17,330 | 47% | 21,350 | 35% | 28,671 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,959 | 64% | 12,500 | 55% | 14,500 | 39% | 20,250 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:00 AM to 8:00 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 9,517 | 59% | 16,200 | 55% | 17,400 | 39% | 24,300 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 6,034 | 65% | 9,280 | 54% | 11,200 | 42% | 14,496 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,226 | 61% | 21,680 | 52% | 25,200 | 41% | 32,616 |
| 4 Av express | 59 St | 36 St | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 5,234 | 65% | 8,000 | 53% | 9,800 | 41% | 12,684 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,713 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 7:30 AM to 8:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,944 | 64% | 9,280 | 53% | 11,200 | 41% | 14,496 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,318 | 61% | 10,400 | 50% | 12,600 | 39% | 16,308 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,234 | 59% | 8,800 | 53% | 9,900 | 40% | 13,050 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,676 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 11,493 | 61% | 18,746 | 51% | 22,376 | 37% | 31,113 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 15.0 | 10,126 | 57% | 17,705 | 48% | 21,063 | 35% | 29,302 |
| Concourse local | 155 St | 145 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,541 | 98% | 3,600 | 51% | 7,000 | 39% | 9,060 |
| Concourse local | 145 St | 155 St | Weekday | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,069 | 44% | 6,900 | 35% | 8,700 | 25% | 12,150 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 551 | 110% | 500 | 50% | 1,100 | 38% | 1,450 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 3,623 | 56% | 6,500 | 47% | 7,700 | 36% | 10,150 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,648 | 48% | 7,600 | 41% | 8,800 | 31% | 11,600 |
| Culver local | Bergen St | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,804 | 54% | 14,350 | 49% | 15,950 | 36% | 21,615 |
| Culver local | Jay St-MetroTech | Bergen St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,203 | 43% | 14,350 | 39% | 15,950 | 29% | 21,615 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 10,710 | 54% | 20,000 | 49% | 22,000 | 37% | 29,000 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 6:30 AM to 7:30 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 10,605 | 47% | 22,600 | 44% | 24,200 | 33% | 31,900 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:30 PM to 6:30 PM | 13 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,898 | 51% | 23,255 | 47% | 25,413 | 34% | 35,377 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 530 | 106% | 500 | 48% | 1,100 | 37% | 1,450 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 9,252 | 43% | 21,400 | 40% | 23,100 | 30% | 30,450 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 6:30 PM to 7:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 6,036 | 75% | 8,000 | 34% | 17,600 | 26% | 23,200 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,251 | 58% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| Brighton express | Prospect Park | Church Av | Weekday | 4:45 PM to 5:45 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,872 | 56% | 6,900 | 45% | 8,700 | 32% | 12,150 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,739 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,921 | 93% | 6,350 | 42% | 14,250 | 31% | 18,885 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,819 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 4:15 PM to 5:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,761 | 41% | 9,200 | 32% | 11,600 | 24% | 15,720 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,696 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,032 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Weekday | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 631 | 88% | 720 | 45% | 1,400 | 35% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,331 | 65% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,236 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 4,394 | 55% | 8,000 | 45% | 9,800 | 35% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,164 | 45% | 9,280 | 37% | 11,200 | 29% | 14,496 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,643 | 52% | 10,840 | 45% | 12,600 | 35% | 16,308 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,854 | 52% | 9,280 | 43% | 11,200 | 33% | 14,496 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,073 | 56% | 7,287 | 44% | 9,188 | 32% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,008 | 109% | 2,750 | 41% | 7,250 | 30% | 10,125 |
| 4 Av local | Union St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,780 | 53% | 10,850 | 44% | 13,050 | 33% | 17,685 |
| 4 Av local | Atlantic Av | Union St | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,470 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 3:15 PM to 4:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 3,383 | 97% | 3,500 | 44% | 7,700 | 33% | 10,150 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 6:45 AM to 7:45 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 5,694 | 45% | 12,600 | 43% | 13,200 | 33% | 17,400 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 7:00 AM to 8:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,804 | 50% | 7,600 | 43% | 8,800 | 33% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,013 | 40% | 7,600 | 34% | 8,800 | 26% | 11,600 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,800 | 50% | 7,600 | 43% | 8,800 | 33% | 11,600 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,489 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,497 | 54% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,476 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,021 | 49% | 16,500 | 43% | 18,700 | 33% | 24,650 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 6,469 | 42% | 15,300 | 37% | 17,600 | 28% | 23,200 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,993 | 43% | 21,000 | 43% | 21,000 | 33% | 27,180 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,393 | 38% | 19,280 | 38% | 19,600 | 29% | 25,368 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,446 | 50% | 10,850 | 42% | 13,050 | 31% | 17,685 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,768 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,630 | 50% | 17,360 | 41% | 20,880 | 30% | 28,296 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,826 | 104% | 1,760 | 39% | 4,640 | 29% | 6,288 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,087 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,813 | 52% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| Jamaica local | Marcy Av | Hewes St | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,190 | 50% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) | 13.0 | 5,862 | 49% | 11,900 | 41% | 14,300 | 31% | 18,850 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,876 | 75% | 2,500 | 34% | 5,500 | 26% | 7,250 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 3,963 | 47% | 8,500 | 40% | 9,900 | 30% | 13,050 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,340 | 38% | 11,300 | 36% | 12,100 | 27% | 15,950 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,677 | 50% | 7,360 | 40% | 9,280 | 29% | 12,576 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,757 | 90% | 3,080 | 34% | 8,120 | 25% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | Weekday | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,203 | 50% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,095 | 42% | 7,360 | 33% | 9,280 | 25% | 12,576 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 9:00 AM to 10:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,198 | 50% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Nassau St | Canal St | Bowery | Saturday | 6:30 PM to 7:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,097 | 79% | 2,640 | 30% | 6,960 | 22% | 9,432 |
| Sea Beach | 8 Av | 59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,397 | 47% | 9,280 | 39% | 11,200 | 30% | 14,496 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,923 | 42% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,455 | 47% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,772 | 44% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,291 | 44% | 16,500 | 39% | 18,700 | 30% | 24,650 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,966 | 36% | 16,500 | 32% | 18,700 | 24% | 24,650 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,294 | 46% | 20,130 | 38% | 24,250 | 28% | 32,721 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,296 | 43% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| Concourse express | Tremont Av | 145 St | Weekday | 5:30 AM to 6:30 AM | 1 ![D](/src/mta_od_data/bullets/D.svg) | 1.0 | 535 | 74% | 720 | 38% | 1,400 | 30% | 1,812 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,721 | 34% | 8,000 | 28% | 9,800 | 21% | 12,684 |
| Nostrand Av | Sterling St | President St | Weekday | 7:00 AM to 8:00 AM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,804 | 45% | 13,000 | 38% | 15,400 | 29% | 20,300 |
| Nostrand Av | President St | Sterling St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,712 | 68% | 2,500 | 31% | 5,500 | 24% | 7,250 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Saturday | 8:15 AM to 9:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,717 | 99% | 2,750 | 37% | 7,250 | 28% | 9,825 |
| Queens Blvd local | 36 St | Steinway St | Saturday | 10:45 PM to 11:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,868 | 98% | 4,950 | 37% | 13,050 | 28% | 17,685 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,877 | 47% | 4,025 | 37% | 5,075 | 26% | 7,088 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,179 | 40% | 5,425 | 33% | 6,525 | 24% | 9,112 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,273 | 46% | 9,200 | 37% | 11,600 | 26% | 16,200 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:45 PM to 6:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,642 | 40% | 9,200 | 31% | 11,600 | 22% | 16,200 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 402 | 45% | 900 | 37% | 1,100 | 28% | 1,450 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 6:30 AM to 7:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,623 | 37% | 12,600 | 35% | 13,200 | 27% | 17,400 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 4:15 PM to 5:15 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,645 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,814 | 43% | 6,500 | 37% | 7,700 | 28% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 4:30 PM to 5:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,067 | 38% | 5,400 | 31% | 6,600 | 24% | 8,700 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:15 AM to 6:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 530 | 96% | 550 | 37% | 1,450 | 27% | 1,965 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,496 | 91% | 1,650 | 34% | 4,350 | 25% | 5,895 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,187 | 33% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,322 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 6:00 PM to 7:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,617 | 41% | 6,440 | 32% | 8,120 | 24% | 11,004 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,186 | 35% | 11,880 | 35% | 11,880 | 27% | 15,660 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,668 | 22% | 11,880 | 22% | 11,880 | 17% | 15,660 |
| Dyre Av | Morris Park | E 180 St | Weekday | 6:45 AM to 7:45 AM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,795 | 40% | 4,500 | 33% | 5,500 | 25% | 7,250 |
| Dyre Av | E 180 St | Morris Park | Weekday | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,672 | 26% | 6,500 | 22% | 7,700 | 16% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 6:45 AM to 7:45 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 5,508 | 34% | 16,200 | 32% | 17,400 | 23% | 24,300 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,564 | 39% | 9,200 | 31% | 11,600 | 22% | 16,200 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,909 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 7:45 AM to 8:45 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 7,663 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,272 | 33% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,963 | 32% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,436 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,219 | 34% | 6,440 | 27% | 8,120 | 20% | 11,004 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,854 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 4:15 PM to 5:15 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,596 | 32% | 8,050 | 26% | 10,150 | 19% | 13,755 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,019 | 77% | 1,320 | 29% | 3,480 | 22% | 4,716 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,621 | 29% | 5,520 | 23% | 6,960 | 17% | 9,432 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,502 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 7:45 AM to 8:45 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 3,175 | 21% | 15,200 | 21% | 15,400 | 16% | 20,300 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,211 | 28% | 11,300 | 27% | 12,100 | 20% | 15,950 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,287 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Sunday | 1:15 PM to 2:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,530 | 57% | 4,400 | 26% | 9,680 | 20% | 12,760 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 4:00 PM to 5:00 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 5,205 | 25% | 20,570 | 25% | 20,570 | 19% | 27,115 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 3:30 PM to 4:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 543 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,200 | 55% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,178 | 26% | 4,600 | 20% | 5,800 | 15% | 8,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,352 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,191 | 14% | 8,800 | 12% | 9,900 | 9% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,092 | 14% | 8,000 | 11% | 9,800 | 9% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,352 | 12% | 10,840 | 11% | 12,600 | 8% | 16,308 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 883 | 13% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 767 | 11% | 6,900 | 9% | 8,700 | 7% | 11,790 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 199 | 24% | 825 | 9% | 2,175 | 7% | 2,948 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Sunday | 12:15 PM to 1:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 158 | 19% | 825 | 7% | 2,175 | 5% | 2,948 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 836 | 10% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:45 PM to 5:45 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 568 | 7% | 8,000 | 6% | 9,800 | 4% | 12,684 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:15 PM to 6:15 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 1,453 | 8% | 18,050 | 8% | 18,850 | 6% | 25,545 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,453 | 7% | 19,900 | 7% | 20,300 | 5% | 27,510 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 745 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 838 | 9% | 9,280 | 7% | 11,200 | 6% | 14,496 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Saturday | 3:00 PM to 4:00 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 301 | 14% | 2,200 | 5% | 5,800 | 4% | 7,860 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 255 | 4% | 6,900 | 3% | 8,700 | 2% | 11,790 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 8:00 PM to 9:00 PM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 38 | 8% | 500 | 3% | 1,100 | 3% | 1,450 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 10:30 AM to 11:30 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 102 | 7% | 1,500 | 3% | 3,300 | 2% | 4,350 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Each Track's Peak Load Point, Each Way, by % of Capacity](peak_loads-tracks-full.svg)

</details>

</details>

<details>
<summary><h2>By Interstation</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| Canarsie | 3 Av | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 18,466 | 80% | 23,200 | 80% | 23,200 | 59% | 31,440 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 17,927 | 77% | 23,200 | 77% | 23,200 | 57% | 31,440 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 17,835 | 64% | 27,800 | 62% | 28,600 | 47% | 37,700 |
| 53 St | Queens Plaza | Court Sq-23 St | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 24.0 | 17,452 | 57% | 30,430 | 54% | 32,190 | 40% | 43,623 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 17,276 | 74% | 23,200 | 74% | 23,200 | 55% | 31,440 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 16,871 | 86% | 19,720 | 86% | 19,720 | 63% | 26,724 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 16,802 | 58% | 29,100 | 57% | 29,700 | 43% | 39,150 |
| Canarsie | 14 St-Union Sq | 3 Av | Weekday | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 16,790 | 80% | 20,880 | 80% | 20,880 | 59% | 28,296 |
| 53 St | Court Sq-23 St | Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 16,570 | 57% | 29,110 | 53% | 31,030 | 39% | 42,051 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,206 | 75% | 21,750 | 75% | 21,750 | 55% | 29,475 |
| Lexington Av express | 125 St | 86 St | Weekday | 7:15 AM to 8:15 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 15,741 | 54% | 29,100 | 53% | 29,700 | 40% | 39,150 |
| Lexington Av express | Grand Central-42 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 15,602 | 56% | 27,800 | 55% | 28,600 | 41% | 37,700 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 15,510 | 44% | 35,090 | 44% | 35,090 | 34% | 46,255 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,462 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 15,364 | 47% | 32,670 | 47% | 32,670 | 36% | 43,065 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 15,258 | 50% | 30,487 | 47% | 32,388 | 34% | 45,073 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | Weekday | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 15,090 | 35% | 43,500 | 35% | 43,500 | 26% | 58,950 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 15,034 | 49% | 30,400 | 49% | 30,800 | 37% | 40,600 |
| Lexington Av express | 59 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 15,023 | 54% | 27,800 | 53% | 28,600 | 40% | 37,700 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,786 | 60% | 24,800 | 53% | 28,000 | 41% | 36,240 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 14,665 | 51% | 29,037 | 47% | 30,938 | 34% | 43,048 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | Weekday | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 14,403 | 44% | 32,670 | 44% | 32,670 | 33% | 43,065 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,367 | 52% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Canarsie | Lorimer St | Bedford Av | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 14,323 | 62% | 23,200 | 62% | 23,200 | 46% | 31,440 |
| Lexington Av express | 59 St | Grand Central-42 St | Weekday | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,180 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,072 | 43% | 32,670 | 43% | 32,670 | 33% | 43,065 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,072 | 43% | 32,670 | 43% | 32,670 | 33% | 43,065 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 14,056 | 49% | 28,580 | 46% | 30,740 | 34% | 41,658 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 13,985 | 32% | 43,500 | 32% | 43,500 | 24% | 58,950 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 13,843 | 61% | 22,600 | 57% | 24,200 | 43% | 31,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,817 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | Weekday | 4:45 PM to 5:45 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 13,762 | 47% | 29,110 | 44% | 31,030 | 33% | 42,051 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 13,657 | 57% | 23,900 | 54% | 25,300 | 41% | 33,350 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,546 | 47% | 29,037 | 44% | 30,938 | 31% | 43,048 |
| Broadway express | 14 St-Union Sq | Canal St | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 13,468 | 58% | 23,240 | 51% | 26,600 | 39% | 34,428 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 13,427 | 62% | 21,750 | 62% | 21,750 | 46% | 29,475 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,421 | 67% | 20,100 | 61% | 22,000 | 46% | 29,000 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,382 | 57% | 23,340 | 49% | 27,100 | 37% | 36,558 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,378 | 48% | 27,800 | 47% | 28,600 | 35% | 37,700 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,268 | 46% | 29,037 | 43% | 30,938 | 31% | 43,048 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Weekday | 5:15 PM to 6:15 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,236 | 67% | 19,900 | 65% | 20,300 | 48% | 27,510 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,226 | 61% | 21,680 | 52% | 25,200 | 41% | 32,616 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 13,009 | 60% | 21,750 | 60% | 21,750 | 44% | 29,475 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | Weekday | 5:00 PM to 6:00 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 12,830 | 44% | 29,446 | 41% | 31,076 | 30% | 43,263 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,813 | 59% | 21,750 | 59% | 21,750 | 43% | 29,475 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,806 | 52% | 24,800 | 46% | 28,000 | 35% | 36,240 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,740 | 58% | 21,780 | 50% | 25,700 | 37% | 34,746 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,690 | 59% | 21,690 | 49% | 25,650 | 37% | 34,533 |
| Lexington Av express | 86 St | 125 St | Weekday | 4:45 PM to 5:45 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 10 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 12,678 | 50% | 25,200 | 48% | 26,400 | 36% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | Weekday | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 12,669 | 42% | 30,250 | 42% | 30,250 | 32% | 39,875 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 12,659 | 42% | 30,400 | 41% | 30,800 | 31% | 40,600 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 12,632 | 67% | 18,800 | 60% | 20,900 | 46% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 12,596 | 53% | 23,900 | 50% | 25,300 | 38% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,587 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 12,584 | 54% | 23,240 | 47% | 26,600 | 37% | 34,428 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | Weekday | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 12,576 | 63% | 19,900 | 62% | 20,300 | 46% | 27,510 |
| Canarsie | Bedford Av | Lorimer St | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 12,471 | 63% | 19,720 | 63% | 19,720 | 47% | 26,724 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 12,432 | 53% | 23,250 | 46% | 27,050 | 34% | 36,345 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,417 | 50% | 24,800 | 44% | 28,000 | 34% | 36,240 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 12,294 | 42% | 29,040 | 42% | 29,040 | 32% | 38,280 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 12,252 | 36% | 33,880 | 36% | 33,880 | 27% | 44,660 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 12,238 | 61% | 20,040 | 51% | 24,200 | 38% | 32,508 |
| Canarsie | Graham Av | Lorimer St | Weekday | 8:00 AM to 9:00 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 12,138 | 55% | 22,040 | 55% | 22,040 | 41% | 29,868 |
| Broadway-7 Av express | 14 St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 12,121 | 54% | 22,600 | 50% | 24,200 | 38% | 31,900 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,115 | 56% | 21,750 | 56% | 21,750 | 41% | 29,475 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,012 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,971 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,954 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,912 | 55% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,860 | 38% | 31,460 | 38% | 31,460 | 29% | 41,470 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 11,846 | 52% | 22,640 | 46% | 25,520 | 34% | 34,584 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,711 | 58% | 20,100 | 53% | 22,000 | 40% | 29,000 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 11,702 | 50% | 23,200 | 50% | 23,200 | 36% | 32,400 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 11,629 | 76% | 15,290 | 74% | 15,730 | 56% | 20,735 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 11,596 | 34% | 33,880 | 34% | 33,880 | 26% | 44,660 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 11,584 | 34% | 33,880 | 34% | 33,880 | 26% | 44,660 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | Weekday | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,574 | 50% | 23,340 | 43% | 27,100 | 32% | 36,558 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,538 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Broadway-7 Av express | 96 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 11,521 | 51% | 22,600 | 48% | 24,200 | 36% | 31,900 |
| Canarsie | Grand St | Graham Av | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 11,495 | 50% | 23,200 | 50% | 23,200 | 37% | 31,440 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 11,457 | 39% | 29,040 | 39% | 29,040 | 30% | 38,280 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,387 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Weekday | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,266 | 52% | 21,750 | 52% | 21,750 | 38% | 29,475 |
| Broadway-7 Av express | Chambers St | 14 St | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,264 | 56% | 20,100 | 51% | 22,000 | 39% | 29,000 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 11,206 | 37% | 30,487 | 35% | 32,388 | 25% | 45,073 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,205 | 36% | 31,460 | 36% | 31,460 | 27% | 41,470 |
| Canarsie | Montrose Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 11,148 | 48% | 23,200 | 48% | 23,200 | 35% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 8:15 AM to 9:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 11,141 | 40% | 27,800 | 39% | 28,600 | 30% | 37,700 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,134 | 35% | 31,460 | 35% | 31,460 | 27% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 23.0 | 11,131 | 40% | 27,830 | 40% | 27,830 | 30% | 36,685 |
| 53 St | 7 Av | 5 Av/53 St | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 10,995 | 51% | 21,750 | 51% | 21,750 | 37% | 29,475 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 10,910 | 32% | 33,880 | 32% | 33,880 | 24% | 44,660 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,877 | 50% | 21,710 | 43% | 25,230 | 32% | 34,191 |
| 6 Av local | 34 St-Herald Sq | 23 St | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,743 | 47% | 22,640 | 42% | 25,520 | 31% | 34,584 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 10,721 | 38% | 27,996 | 36% | 29,626 | 26% | 41,238 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,713 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 10,699 | 66% | 16,200 | 61% | 17,400 | 45% | 23,580 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 10,688 | 70% | 15,290 | 68% | 15,730 | 52% | 20,735 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,676 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| Lexington Av local | 77 St | 68 St-Hunter College | Weekday | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 10,659 | 48% | 22,000 | 48% | 22,000 | 37% | 29,000 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,625 | 49% | 21,690 | 41% | 25,650 | 31% | 34,533 |
| 6 Av local | 23 St | 14 St | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,562 | 47% | 22,640 | 41% | 25,520 | 31% | 34,584 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 10,552 | 49% | 21,690 | 41% | 25,650 | 31% | 34,533 |
| Canarsie | Lorimer St | Graham Av | Weekday | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 10,524 | 57% | 18,560 | 57% | 18,560 | 42% | 25,152 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 25.0 | 10,377 | 39% | 26,500 | 38% | 27,500 | 29% | 36,250 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,303 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| Flushing local | 61 St-Woodside | 69 St | Weekday | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) 11 ![7](/src/mta_od_data/bullets/7.svg) | 23.0 | 10,222 | 37% | 27,830 | 37% | 27,830 | 28% | 36,685 |
| Canarsie | Morgan Av | Montrose Av | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 10,208 | 44% | 23,200 | 44% | 23,200 | 32% | 31,440 |
| Flushing local | 69 St | 74 St-Broadway | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 23.0 | 10,208 | 37% | 27,830 | 37% | 27,830 | 28% | 36,685 |
| Fulton St express | Utica Av | Nostrand Av | Weekday | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,187 | 44% | 23,200 | 44% | 23,200 | 31% | 32,400 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Weekday | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 10,161 | 51% | 19,900 | 50% | 20,300 | 37% | 27,510 |
| 6 Av local | 14 St | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,150 | 45% | 22,640 | 40% | 25,520 | 29% | 34,584 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 10,085 | 41% | 24,900 | 35% | 28,500 | 26% | 38,370 |
| Canarsie | Jefferson St | Morgan Av | Weekday | 7:45 AM to 8:45 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 9,991 | 43% | 23,200 | 43% | 23,200 | 32% | 31,440 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 9,848 | 31% | 31,460 | 31% | 31,460 | 24% | 41,470 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Weekday | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 9,813 | 34% | 29,110 | 32% | 31,030 | 23% | 42,051 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,808 | 45% | 21,750 | 45% | 21,750 | 32% | 30,375 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,774 | 45% | 21,690 | 38% | 25,650 | 28% | 34,533 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | Weekday | 5:00 PM to 6:00 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,748 | 42% | 23,340 | 36% | 27,100 | 27% | 36,558 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,734 | 31% | 31,850 | 29% | 34,050 | 22% | 44,865 |
| 53 St | 5 Av/53 St | 7 Av | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 9,702 | 45% | 21,750 | 45% | 21,750 | 33% | 29,475 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,696 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,682 | 45% | 21,750 | 45% | 21,750 | 33% | 29,475 |
| Lexington Av local | 86 St | 77 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 9,643 | 44% | 22,000 | 44% | 22,000 | 33% | 29,000 |
| Canarsie | Graham Av | Grand St | Weekday | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,631 | 49% | 19,720 | 49% | 19,720 | 36% | 26,724 |
| Broadway-7 Av express | 72 St | 96 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 9,601 | 48% | 20,100 | 44% | 22,000 | 33% | 29,000 |
| Lexington Av local | 59 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 18.0 | 9,572 | 48% | 19,800 | 48% | 19,800 | 37% | 26,100 |
| Eastern Pkwy express | Nevins St | Borough Hall | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,442 | 40% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,403 | 40% | 23,340 | 35% | 27,100 | 26% | 36,558 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,387 | 43% | 21,690 | 37% | 25,650 | 27% | 34,533 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Weekday | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 9,375 | 33% | 28,580 | 30% | 30,740 | 23% | 41,658 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,324 | 58% | 16,200 | 54% | 17,400 | 40% | 23,580 |
| Canarsie | Grand St | Montrose Av | Weekday | 5:00 PM to 6:00 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 9,271 | 50% | 18,560 | 50% | 18,560 | 37% | 25,152 |
| 8 Av local | 42 St-PABT | 50 St | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,265 | 33% | 27,996 | 31% | 29,626 | 23% | 40,338 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 9,252 | 43% | 21,400 | 40% | 23,100 | 30% | 30,450 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,207 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 9,204 | 51% | 18,050 | 49% | 18,850 | 36% | 25,545 |
| Canarsie | DeKalb Av | Jefferson St | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 9,183 | 40% | 23,200 | 40% | 23,200 | 29% | 31,440 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | Weekday | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 9,180 | 37% | 24,880 | 33% | 27,840 | 24% | 37,728 |
| Lexington Av local | Grand Central-42 St | 33 St | Weekday | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,135 | 44% | 20,900 | 44% | 20,900 | 33% | 27,550 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Weekday | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,119 | 42% | 21,750 | 42% | 21,750 | 31% | 29,475 |
| Eastern Pkwy express | Atlantic Av | Nevins St | Weekday | 8:15 AM to 9:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 9,117 | 40% | 22,600 | 38% | 24,200 | 29% | 31,900 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | Weekday | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,114 | 36% | 25,200 | 35% | 26,400 | 26% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,095 | 45% | 20,160 | 39% | 23,200 | 29% | 31,440 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,074 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:15 PM to 4:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 9,050 | 206% | 4,400 | 93% | 9,680 | 71% | 12,760 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 9,005 | 36% | 24,880 | 32% | 27,840 | 24% | 37,728 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,993 | 43% | 21,000 | 43% | 21,000 | 33% | 27,180 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,948 | 41% | 21,780 | 35% | 25,700 | 26% | 34,746 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,877 | 41% | 21,750 | 41% | 21,750 | 29% | 30,375 |
| Fulton St express | Nostrand Av | Utica Av | Weekday | 5:30 PM to 6:30 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,849 | 41% | 21,750 | 41% | 21,750 | 29% | 30,375 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,824 | 47% | 18,700 | 47% | 18,700 | 36% | 24,650 |
| Canarsie | Montrose Av | Morgan Av | Weekday | 5:00 PM to 6:00 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 8,758 | 47% | 18,560 | 47% | 18,560 | 35% | 25,152 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 8,722 | 61% | 14,350 | 55% | 15,950 | 40% | 21,615 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,718 | 29% | 30,130 | 27% | 32,650 | 20% | 43,053 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,716 | 50% | 17,330 | 41% | 21,350 | 30% | 28,671 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | Weekday | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,712 | 46% | 18,890 | 38% | 22,750 | 29% | 30,483 |
| 6 Av local | 14 St | 23 St | Weekday | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,711 | 37% | 23,560 | 33% | 26,680 | 24% | 36,156 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,681 | 27% | 31,850 | 25% | 34,050 | 19% | 44,865 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 8,673 | 57% | 15,290 | 55% | 15,730 | 42% | 20,735 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,666 | 53% | 16,500 | 53% | 16,500 | 40% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,659 | 49% | 17,740 | 41% | 21,300 | 30% | 28,458 |
| Flushing express | 74 St-Broadway | Junction Blvd | Weekday | 5:15 PM to 6:15 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 8,653 | 57% | 15,290 | 55% | 15,730 | 42% | 20,735 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 8,616 | 25% | 35,090 | 25% | 35,090 | 19% | 46,255 |
| Culver local | Carroll St | Bergen St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 8,543 | 43% | 19,775 | 38% | 22,475 | 28% | 30,728 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,505 | 52% | 16,500 | 52% | 16,500 | 39% | 21,750 |
| 6 Av local | W 4 St-Wash Sq | 14 St | Weekday | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,494 | 36% | 23,560 | 32% | 26,680 | 23% | 36,156 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | Weekday | 4:00 PM to 5:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 8,463 | 87% | 9,680 | 78% | 10,890 | 59% | 14,355 |
| 6 Av local | 23 St | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,451 | 37% | 23,030 | 32% | 26,390 | 24% | 35,763 |
| Fulton St express | Broadway Junction | Utica Av | Weekday | 7:15 AM to 8:15 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 8,442 | 42% | 19,900 | 42% | 20,300 | 30% | 28,350 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,409 | 40% | 21,180 | 34% | 24,940 | 25% | 33,798 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 8:15 AM to 9:15 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 8,397 | 35% | 23,900 | 33% | 25,300 | 25% | 33,350 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | Weekday | 6:00 PM to 7:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 8,337 | 35% | 23,487 | 31% | 26,588 | 23% | 36,253 |
| Lexington Av local | Grand Central-42 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,329 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Astoria | 36 Av | 39 Av-Dutch Kills | Weekday | 8:15 AM to 9:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 8,317 | 37% | 22,400 | 37% | 22,400 | 29% | 28,992 |
| Lexington Av local | 33 St | 28 St | Weekday | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,309 | 38% | 22,000 | 38% | 22,000 | 29% | 29,000 |
| 8 Av local | 23 St | 34 St-Penn Station | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 8,243 | 33% | 25,337 | 29% | 28,038 | 22% | 38,218 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,242 | 36% | 22,600 | 34% | 24,200 | 26% | 31,900 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,222 | 57% | 14,350 | 52% | 15,950 | 38% | 21,615 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,174 | 50% | 16,200 | 47% | 17,400 | 35% | 23,580 |
| 8 Av local | 50 St | 42 St-PABT | Weekday | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 8,164 | 38% | 21,405 | 34% | 23,963 | 25% | 32,632 |
| Canarsie | 6 Av | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,126 | 41% | 19,720 | 41% | 19,720 | 30% | 26,724 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | Weekday | 7:30 AM to 8:30 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 8,114 | 37% | 22,040 | 37% | 22,040 | 27% | 29,868 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | Weekday | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 8,104 | 31% | 26,500 | 29% | 27,500 | 22% | 36,250 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,087 | 37% | 21,750 | 37% | 21,750 | 27% | 30,375 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,067 | 60% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,021 | 49% | 16,500 | 43% | 18,700 | 33% | 24,650 |
| Canarsie | Morgan Av | Jefferson St | Weekday | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,994 | 41% | 19,720 | 41% | 19,720 | 30% | 26,724 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,993 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,993 | 56% | 14,350 | 50% | 15,950 | 37% | 21,615 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 22.0 | 7,992 | 35% | 22,700 | 33% | 24,200 | 25% | 31,900 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,972 | 48% | 16,500 | 48% | 16,500 | 37% | 21,750 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,942 | 45% | 17,800 | 40% | 19,800 | 30% | 26,100 |
| Broadway local | 57 St-7 Av | 49 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 7,933 | 25% | 31,850 | 23% | 34,050 | 18% | 44,865 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | Weekday | 8:30 AM to 9:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,928 | 45% | 17,600 | 40% | 19,800 | 30% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| Astoria | Broadway | 36 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,895 | 38% | 21,000 | 38% | 21,000 | 29% | 27,180 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,874 | 48% | 16,500 | 48% | 16,500 | 36% | 21,750 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | Weekday | 4:45 PM to 5:45 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,860 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,842 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,832 | 47% | 16,500 | 47% | 16,500 | 36% | 21,750 |
| Culver local | Bergen St | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,804 | 54% | 14,350 | 49% | 15,950 | 36% | 21,615 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | Weekday | 5:15 PM to 6:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 7,790 | 48% | 16,180 | 39% | 19,900 | 29% | 26,646 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | Weekday | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 7,786 | 36% | 21,750 | 36% | 21,750 | 26% | 29,475 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | Saturday | 7:00 PM to 8:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,767 | 109% | 7,150 | 49% | 15,730 | 37% | 20,735 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 7,766 | 51% | 15,200 | 50% | 15,400 | 38% | 20,300 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | Weekday | 8:30 AM to 9:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,707 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 7,672 | 61% | 12,600 | 58% | 13,200 | 44% | 17,400 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,669 | 47% | 16,200 | 44% | 17,400 | 33% | 23,580 |
| Broadway-7 Av local | 72 St | 79 St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,667 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 7:45 AM to 8:45 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 7,663 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Lexington Av local | 28 St | 23 St-Baruch College | Weekday | 4:45 PM to 5:45 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,619 | 38% | 19,800 | 38% | 19,800 | 29% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | Weekday | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,610 | 38% | 19,800 | 38% | 19,800 | 29% | 26,100 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,601 | 47% | 16,200 | 44% | 17,400 | 32% | 23,580 |
| Lexington Av local | 51 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,594 | 36% | 20,900 | 36% | 20,900 | 28% | 27,550 |
| 8 Av express | 14 St | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,588 | 35% | 21,750 | 35% | 21,750 | 25% | 30,375 |
| Flushing local | 111 St | 103 St-Corona Plaza | Saturday | 7:00 PM to 8:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,587 | 106% | 7,150 | 48% | 15,730 | 37% | 20,735 |
| 8 Av local | 14 St | 23 St | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 7,574 | 31% | 24,296 | 28% | 26,726 | 21% | 36,408 |
| Lexington Av local | 33 St | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,563 | 36% | 20,900 | 36% | 20,900 | 27% | 27,550 |
| Canarsie | 14 St-Union Sq | 6 Av | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 7,560 | 33% | 23,200 | 33% | 23,200 | 24% | 31,440 |
| Flushing local | 74 St-Broadway | 69 St | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,548 | 49% | 15,290 | 48% | 15,730 | 36% | 20,735 |
| Flushing local | 69 St | 61 St-Woodside | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,548 | 49% | 15,290 | 48% | 15,730 | 36% | 20,735 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,535 | 25% | 30,130 | 23% | 32,650 | 18% | 43,053 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | Weekday | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 7,525 | 37% | 20,200 | 34% | 22,000 | 26% | 29,000 |
| Fulton St express | Utica Av | Broadway Junction | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,525 | 35% | 21,750 | 35% | 21,750 | 25% | 30,375 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | Weekday | 8:15 AM to 9:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,515 | 60% | 12,500 | 52% | 14,500 | 37% | 20,250 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 7,464 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,457 | 42% | 17,920 | 36% | 20,880 | 26% | 28,296 |
| Canarsie | Jefferson St | DeKalb Av | Weekday | 4:45 PM to 5:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,424 | 43% | 17,400 | 43% | 17,400 | 31% | 23,580 |
| 53 St | 50 St | 7 Av | Weekday | 4:45 PM to 5:45 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 7,419 | 34% | 21,750 | 34% | 21,750 | 25% | 29,475 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,406 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,393 | 38% | 19,280 | 38% | 19,600 | 29% | 25,368 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | Saturday | 3:00 PM to 4:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,392 | 103% | 7,150 | 47% | 15,730 | 36% | 20,735 |
| Flushing express | Junction Blvd | Mets-Willets Point | Weekday | 5:45 PM to 6:45 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 7,379 | 48% | 15,290 | 47% | 15,730 | 36% | 20,735 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 7,361 | 65% | 11,300 | 61% | 12,100 | 46% | 15,950 |
| Flushing local | Mets-Willets Point | 111 St | Saturday | 7:00 PM to 8:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,334 | 103% | 7,150 | 47% | 15,730 | 35% | 20,735 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,297 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Broadway local | 49 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 24.0 | 7,296 | 23% | 31,850 | 21% | 34,050 | 16% | 44,865 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,291 | 44% | 16,500 | 39% | 18,700 | 30% | 24,650 |
| Culver local | Smith-9 Sts | Carroll St | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 7,284 | 36% | 20,225 | 32% | 22,475 | 24% | 30,668 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,270 | 45% | 16,200 | 42% | 17,400 | 31% | 23,580 |
| Broadway-7 Av local | 79 St | 72 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,264 | 37% | 19,800 | 37% | 19,800 | 28% | 26,100 |
| 8 Av express | W 4 St-Wash Sq | Canal St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,225 | 33% | 21,750 | 33% | 21,750 | 24% | 30,375 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,213 | 36% | 19,800 | 36% | 19,800 | 28% | 26,100 |
| 8 Av express | Chambers St | Canal St | Weekday | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,193 | 31% | 23,200 | 31% | 23,200 | 22% | 32,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 7,175 | 38% | 18,700 | 38% | 18,700 | 29% | 24,650 |
| 8 Av express | Canal St | Chambers St | Weekday | 5:15 PM to 6:15 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 7,143 | 36% | 19,900 | 35% | 20,300 | 25% | 28,350 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,114 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | Weekday | 8:00 AM to 9:00 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 7,107 | 30% | 23,900 | 28% | 25,300 | 21% | 33,350 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,070 | 59% | 11,960 | 51% | 14,000 | 39% | 18,120 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,061 | 59% | 11,960 | 50% | 14,000 | 39% | 18,120 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,044 | 23% | 30,130 | 22% | 32,650 | 16% | 43,053 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 7,043 | 24% | 29,037 | 23% | 30,938 | 17% | 42,148 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,032 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,997 | 52% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | Weekday | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,995 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| Fulton St express | Euclid Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,995 | 32% | 21,750 | 32% | 21,750 | 23% | 30,375 |
| Culver local | 4 Av-9 St | Smith-9 Sts | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,993 | 37% | 18,950 | 32% | 21,750 | 24% | 29,715 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 6,991 | 29% | 23,900 | 28% | 25,300 | 21% | 33,350 |
| Astoria | 39 Av-Dutch Kills | 36 Av | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,972 | 36% | 19,280 | 36% | 19,600 | 27% | 25,368 |
| Lexington Av local | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,946 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 6,904 | 37% | 18,700 | 37% | 18,700 | 28% | 24,650 |
| Lexington Av local | 68 St-Hunter College | 77 St | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,891 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | Weekday | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 6,884 | 29% | 23,900 | 27% | 25,300 | 21% | 33,350 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,869 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| 53 St | 7 Av | 50 St | Weekday | 5:00 PM to 6:00 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 6,842 | 38% | 18,050 | 36% | 18,850 | 27% | 25,545 |
| Lexington Av local | 103 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 6,830 | 31% | 22,000 | 31% | 22,000 | 24% | 29,000 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | Weekday | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,827 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | Weekday | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,821 | 34% | 20,100 | 31% | 22,000 | 24% | 29,000 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,819 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,816 | 50% | 13,520 | 44% | 15,400 | 34% | 19,932 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 6,815 | 39% | 17,290 | 32% | 21,170 | 24% | 28,689 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 6,785 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Eastern Pkwy local | Hoyt St | Borough Hall | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,744 | 41% | 16,500 | 36% | 18,700 | 27% | 24,650 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,739 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,725 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Broadway-7 Av local | 86 St | 79 St | Weekday | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,724 | 34% | 19,800 | 34% | 19,800 | 26% | 26,100 |
| 8 Av local | 34 St-Penn Station | 23 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,684 | 25% | 27,187 | 23% | 29,488 | 17% | 40,183 |
| Broadway-7 Av local | 79 St | 86 St | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,665 | 44% | 15,200 | 43% | 15,400 | 33% | 20,300 |
| Culver local | 7 Av | 4 Av-9 St | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 6,652 | 32% | 20,800 | 29% | 23,200 | 21% | 31,680 |
| Eastern Pkwy local | Atlantic Av | Nevins St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,625 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 16.0 | 6,586 | 43% | 15,300 | 37% | 17,600 | 28% | 23,200 |
| 4 Av express | 59 St | 36 St | Weekday | 7:15 AM to 8:15 AM | 11 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,578 | 47% | 14,120 | 43% | 15,400 | 33% | 19,932 |
| Broadway local | 23 St | 28 St | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,561 | 103% | 6,350 | 46% | 14,250 | 35% | 18,885 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | Weekday | 7:00 AM to 8:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 6,547 | 34% | 19,530 | 28% | 23,490 | 21% | 31,833 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,533 | 40% | 16,500 | 40% | 16,500 | 30% | 21,750 |
| Eastern Pkwy express | Nevins St | Atlantic Av | Weekday | 6:00 PM to 7:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,515 | 34% | 18,900 | 31% | 20,900 | 24% | 27,550 |
| Eastern Pkwy express | Borough Hall | Nevins St | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,503 | 34% | 18,900 | 31% | 20,900 | 24% | 27,550 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,488 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,475 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,462 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,462 | 21% | 30,130 | 20% | 32,650 | 15% | 43,053 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | Saturday | 3:30 PM to 4:30 PM | 14 ![7](/src/mta_od_data/bullets/7.svg) | 14.0 | 6,462 | 84% | 7,700 | 38% | 16,940 | 29% | 22,330 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,458 | 32% | 20,100 | 29% | 22,000 | 22% | 29,000 |
| Lexington Av local | 28 St | 33 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,444 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| Queens Blvd local | 36 St | Steinway St | Weekday | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 6,425 | 73% | 8,800 | 28% | 23,200 | 20% | 31,440 |
| 8 Av express | Canal St | W 4 St-Wash Sq | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,413 | 28% | 23,200 | 28% | 23,200 | 20% | 32,400 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,380 | 59% | 10,840 | 51% | 12,600 | 39% | 16,308 |
| Culver local | Bergen St | Carroll St | Weekday | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,369 | 35% | 18,375 | 30% | 21,025 | 22% | 28,702 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,361 | 59% | 10,840 | 50% | 12,600 | 39% | 16,308 |
| Astoria | 36 Av | Broadway | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,356 | 33% | 19,280 | 32% | 19,600 | 25% | 25,368 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,342 | 32% | 19,800 | 32% | 19,800 | 24% | 26,100 |
| Lexington Av local | 110 St | 103 St | Weekday | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,336 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Nostrand Av | Sterling St | President St | Weekday | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 16.0 | 6,319 | 41% | 15,300 | 36% | 17,600 | 27% | 23,200 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,291 | 29% | 21,750 | 29% | 21,750 | 21% | 29,475 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | Weekday | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 6,285 | 32% | 19,720 | 32% | 19,720 | 24% | 26,724 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | Weekday | 8:30 AM to 9:30 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,268 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,260 | 27% | 23,200 | 27% | 23,200 | 19% | 32,400 |
| 4 Av local | Union St | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,253 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,251 | 58% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | Weekday | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,235 | 35% | 17,600 | 35% | 17,600 | 27% | 23,200 |
| Jerome Av local | 170 St | 167 St | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 6,229 | 41% | 15,200 | 40% | 15,400 | 31% | 20,300 |
| Broadway local | 23 St | 14 St-Union Sq | Saturday | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,219 | 88% | 7,070 | 40% | 15,650 | 30% | 20,697 |
| 8 Av local | W 4 St-Wash Sq | 14 St | Weekday | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 6,212 | 26% | 23,487 | 23% | 26,588 | 17% | 36,253 |
| Culver local | Jay St-MetroTech | Bergen St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,203 | 43% | 14,350 | 39% | 15,950 | 29% | 21,615 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | Weekday | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,201 | 38% | 16,500 | 38% | 16,500 | 29% | 21,750 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,175 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,170 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Weekday | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,129 | 43% | 14,296 | 34% | 18,026 | 24% | 25,038 |
| White Plains Rd local | Jackson Av | Prospect Av | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,129 | 43% | 14,100 | 37% | 16,500 | 28% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,121 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Lexington Av local | 86 St | 96 St | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,111 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,111 | 40% | 15,200 | 40% | 15,400 | 30% | 20,300 |
| Eastern Pkwy local | Bergen St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,086 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Eastern Pkwy local | Borough Hall | Hoyt St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,068 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Astoria | 30 Av | Broadway | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,046 | 29% | 21,000 | 29% | 21,000 | 22% | 27,180 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,024 | 28% | 21,300 | 26% | 23,100 | 20% | 30,450 |
| Broadway local | 14 St-Union Sq | 23 St | Saturday | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,021 | 95% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Lexington Av local | 23 St-Baruch College | 28 St | Weekday | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 6,004 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| 8 Av express | 145 St | 125 St | Weekday | 7:45 AM to 8:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,995 | 55% | 10,850 | 46% | 13,050 | 33% | 18,225 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,993 | 25% | 24,200 | 25% | 24,200 | 19% | 31,900 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | Weekday | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,977 | 46% | 13,000 | 39% | 15,400 | 29% | 20,300 |
| Nostrand Av | Winthrop St | Sterling St | Weekday | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,969 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| 8 Av express | 125 St | 145 St | Weekday | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,965 | 55% | 10,850 | 46% | 13,050 | 33% | 18,225 |
| Broadway-7 Av local | 86 St | 96 St | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,955 | 39% | 15,200 | 39% | 15,400 | 29% | 20,300 |
| Jerome Av local | Mt Eden Av | 170 St | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 5,949 | 36% | 16,500 | 36% | 16,500 | 27% | 21,750 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,921 | 93% | 6,350 | 42% | 14,250 | 31% | 18,885 |
| Lexington Av local | 125 St | 116 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,919 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| SAS Phase 1 | 86 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,916 | 44% | 13,520 | 38% | 15,400 | 30% | 19,932 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,909 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,907 | 24% | 24,200 | 24% | 24,200 | 19% | 31,900 |
| 8 Av local | 23 St | 14 St | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,891 | 21% | 27,996 | 20% | 29,626 | 15% | 40,338 |
| Lexington Av local | 77 St | 86 St | Weekday | 4:45 PM to 5:45 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,885 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,874 | 29% | 20,100 | 27% | 22,000 | 20% | 29,000 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | Weekday | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,869 | 52% | 11,300 | 49% | 12,100 | 37% | 15,950 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | Weekday | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,860 | 47% | 12,500 | 40% | 14,500 | 29% | 20,250 |
| Brighton express | Newkirk Plaza | Church Av | Weekday | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 5,848 | 47% | 12,500 | 40% | 14,500 | 29% | 20,250 |
| Queens Blvd local | Steinway St | 46 St | Weekday | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,840 | 71% | 8,250 | 27% | 21,750 | 20% | 29,475 |
| 8 Av express | 168 St | 145 St | Weekday | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,836 | 47% | 12,500 | 40% | 14,500 | 29% | 20,250 |
| Lexington Av local | 116 St | 110 St | Weekday | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,828 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,798 | 46% | 12,500 | 40% | 14,500 | 30% | 19,650 |
| Broadway local | Times Sq-42 St | 49 St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 5,795 | 19% | 30,130 | 18% | 32,650 | 13% | 43,053 |
| Flushing local | 103 St-Corona Plaza | 111 St | Saturday | 3:15 PM to 4:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 5,784 | 81% | 7,150 | 37% | 15,730 | 28% | 20,735 |
| Queens Blvd local | 36 St | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 17.0 | 5,774 | 32% | 18,210 | 26% | 22,330 | 19% | 30,261 |
| Lexington Av local | 96 St | 103 St | Weekday | 4:45 PM to 5:45 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 5,772 | 29% | 19,800 | 29% | 19,800 | 22% | 26,100 |
| Lexington Av local | 103 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,749 | 31% | 18,700 | 31% | 18,700 | 23% | 24,650 |
| Eastern Pkwy local | Nevins St | Atlantic Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,745 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,732 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,732 | 37% | 15,446 | 29% | 19,476 | 21% | 27,063 |
| Broadway-7 Av local | 96 St | 86 St | Weekday | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,723 | 29% | 19,800 | 29% | 19,800 | 22% | 26,100 |
| Broadway local | 28 St | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,716 | 90% | 6,350 | 40% | 14,250 | 30% | 18,885 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,715 | 46% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,713 | 46% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| 8 Av local | W 4 St-Wash Sq | Spring St | Weekday | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,693 | 21% | 27,187 | 19% | 29,488 | 14% | 40,183 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,680 | 45% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| Broadway-7 Av local | 23 St | 28 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,680 | 34% | 16,500 | 34% | 16,500 | 26% | 21,750 |
| Queens Blvd local | Steinway St | 36 St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 5,676 | 29% | 19,530 | 24% | 23,490 | 18% | 31,833 |
| Fulton St express | Broadway Junction | Euclid Av | Weekday | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,662 | 24% | 23,200 | 24% | 23,200 | 17% | 32,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | Weekday | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,662 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| 8 Av local | Spring St | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 5,656 | 23% | 24,296 | 21% | 26,726 | 16% | 36,408 |
| Flushing express | Junction Blvd | 61 St-Woodside | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 5,649 | 31% | 18,150 | 31% | 18,150 | 24% | 23,925 |
| White Plains Rd local | Prospect Av | Intervale Av | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 5,641 | 40% | 14,100 | 34% | 16,500 | 26% | 21,750 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,638 | 35% | 16,200 | 32% | 17,400 | 24% | 23,580 |
| Queens Blvd local | 46 St | Northern Blvd | Weekday | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,631 | 68% | 8,250 | 26% | 21,750 | 19% | 29,475 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,620 | 34% | 16,500 | 30% | 18,700 | 23% | 24,650 |
| 4 Av local | 4 Av-9 St | Union St | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,616 | 45% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| Jerome Av local | 176 St | Mt Eden Av | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 5,584 | 34% | 16,500 | 34% | 16,500 | 26% | 21,750 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | Weekday | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,562 | 24% | 23,200 | 24% | 23,200 | 17% | 32,400 |
| 8 Av express | W 4 St-Wash Sq | 14 St | Weekday | 4:45 PM to 5:45 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,562 | 44% | 12,500 | 38% | 14,500 | 27% | 20,250 |
| Culver local | Carroll St | Smith-9 Sts | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,551 | 30% | 18,375 | 26% | 21,025 | 19% | 28,702 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 5,548 | 30% | 18,700 | 30% | 18,700 | 23% | 24,650 |
| Culver local | Smith-9 Sts | 4 Av-9 St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,535 | 29% | 18,950 | 25% | 21,750 | 19% | 29,715 |
| Eastern Pkwy local | Atlantic Av | Bergen St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,512 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| White Plains Rd local | Intervale Av | Simpson St | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 5,507 | 39% | 14,100 | 33% | 16,500 | 25% | 21,750 |
| 8 Av express | 145 St | 168 St | Weekday | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,497 | 44% | 12,500 | 38% | 14,500 | 27% | 20,250 |
| Queens Blvd local | Northern Blvd | 65 St | Weekday | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,493 | 67% | 8,250 | 25% | 21,750 | 19% | 29,475 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,489 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | Weekday | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,471 | 66% | 8,250 | 25% | 21,750 | 19% | 29,475 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | Weekday | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 5,471 | 33% | 16,560 | 26% | 20,880 | 19% | 28,296 |
| 4 Av local | Prospect Av | 4 Av-9 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,470 | 50% | 10,850 | 42% | 13,050 | 31% | 17,685 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,457 | 28% | 19,800 | 28% | 19,800 | 21% | 26,100 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | Weekday | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,454 | 27% | 19,900 | 27% | 20,300 | 20% | 27,510 |
| 4 Av local | 45 St | 36 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,446 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| Broadway local | 49 St | 57 St-7 Av | Weekday | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 5,429 | 19% | 28,480 | 17% | 31,200 | 13% | 41,088 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | Weekday | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 5,418 | 25% | 21,750 | 25% | 21,750 | 18% | 29,475 |
| Broadway-7 Av local | 28 St | 23 St | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,409 | 27% | 19,800 | 27% | 19,800 | 21% | 26,100 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 5,389 | 29% | 18,560 | 29% | 18,560 | 21% | 25,152 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,359 | 32% | 16,500 | 29% | 18,700 | 22% | 24,650 |
| 8 Av local | 81 St | 72 St | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,351 | 35% | 15,446 | 27% | 19,476 | 20% | 27,063 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,335 | 49% | 10,840 | 42% | 12,600 | 33% | 16,308 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,272 | 33% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | Weekday | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,256 | 28% | 18,700 | 28% | 18,700 | 21% | 24,650 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,249 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | Saturday | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,225 | 82% | 6,350 | 37% | 14,250 | 28% | 18,885 |
| Jerome Av local | 167 St | 170 St | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,224 | 46% | 11,300 | 43% | 12,100 | 33% | 15,950 |
| Nostrand Av | Church Av | Winthrop St | Weekday | 7:00 AM to 8:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,212 | 34% | 15,200 | 30% | 17,600 | 22% | 23,200 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,209 | 42% | 12,400 | 37% | 14,000 | 29% | 18,120 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,203 | 42% | 12,400 | 37% | 14,000 | 29% | 18,120 |
| Flushing local | 111 St | Mets-Willets Point | Saturday | 2:45 PM to 3:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,200 | 79% | 6,600 | 36% | 14,520 | 27% | 19,140 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 5,184 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| 8 Av local | 72 St | 81 St | Weekday | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 5,181 | 37% | 14,187 | 29% | 17,888 | 21% | 24,823 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,181 | 28% | 18,800 | 25% | 20,900 | 19% | 27,550 |
| Brighton express | Prospect Park | Church Av | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,172 | 48% | 10,850 | 40% | 13,050 | 28% | 18,225 |
| White Plains Rd local | Simpson St | Freeman St | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 5,162 | 37% | 14,100 | 31% | 16,500 | 24% | 21,750 |
| Lexington Av local | 110 St | 116 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 5,159 | 31% | 16,500 | 31% | 16,500 | 24% | 21,750 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,159 | 46% | 11,300 | 43% | 12,100 | 32% | 15,950 |
| Broadway-7 Av local | 18 St | 23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,155 | 31% | 16,500 | 31% | 16,500 | 24% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,153 | 34% | 15,200 | 33% | 15,400 | 25% | 20,300 |
| 4 Av express | 36 St | 59 St | Weekday | 5:45 PM to 6:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,142 | 47% | 10,840 | 41% | 12,600 | 32% | 16,308 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | Weekday | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 5,138 | 24% | 21,750 | 24% | 21,750 | 17% | 29,475 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,128 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Sea Beach | 8 Av | 59 St | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,124 | 41% | 12,400 | 37% | 14,000 | 28% | 18,120 |
| 4 Av local | 25 St | Prospect Av | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 5,115 | 43% | 11,970 | 35% | 14,450 | 26% | 19,497 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,114 | 28% | 18,050 | 27% | 18,850 | 20% | 25,545 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 7:00 AM to 8:00 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,098 | 34% | 15,200 | 33% | 15,400 | 25% | 20,300 |
| Lexington Av local | 116 St | 125 St | Weekday | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,068 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,053 | 26% | 19,800 | 26% | 19,800 | 19% | 26,100 |
| Nostrand Av | President St | Sterling St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,037 | 31% | 16,500 | 27% | 18,700 | 20% | 24,650 |
| Brighton local | Church Av | Parkside Av | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,005 | 46% | 10,840 | 40% | 12,600 | 31% | 16,308 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,997 | 30% | 16,400 | 27% | 18,700 | 20% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,975 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Culver local | 15 St-Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,967 | 26% | 18,950 | 23% | 21,750 | 17% | 29,715 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,962 | 40% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | Weekday | 7:30 AM to 8:30 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,914 | 40% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | Weekday | 7:30 PM to 8:30 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 4,913 | 41% | 12,100 | 15% | 31,900 | 11% | 43,230 |
| 4 Av local | 36 St | 25 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,897 | 41% | 11,970 | 34% | 14,450 | 25% | 19,497 |
| Jamaica local | Kosciuszko St | Myrtle Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,893 | 38% | 12,960 | 35% | 13,920 | 26% | 18,864 |
| Broadway-7 Av local | 23 St | 18 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,886 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,880 | 77% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Astoria | Broadway | 30 Av | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 4,879 | 25% | 19,280 | 25% | 19,600 | 19% | 25,368 |
| 8 Av local | 14 St | W 4 St-Wash Sq | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,877 | 17% | 27,996 | 16% | 29,626 | 12% | 40,338 |
| Queens Blvd local | 46 St | Steinway St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 4,864 | 27% | 17,880 | 22% | 22,040 | 16% | 29,868 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 4,864 | 26% | 18,800 | 23% | 20,900 | 18% | 27,550 |
| Pelham express | Parkchester | Hunts Point Av | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,849 | 43% | 11,300 | 40% | 12,100 | 30% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,820 | 39% | 12,400 | 34% | 14,000 | 27% | 18,120 |
| SAS Phase 1 | 72 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,797 | 40% | 11,960 | 34% | 14,000 | 26% | 18,120 |
| Broadway-7 Av local | 14 St | 18 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,780 | 29% | 16,500 | 29% | 16,500 | 22% | 21,750 |
| 8 Av local | Canal St | Spring St | Weekday | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,774 | 20% | 23,487 | 18% | 26,588 | 13% | 36,253 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,768 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| 8 Av local | 86 St | 81 St | Weekday | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 4,764 | 31% | 15,337 | 25% | 19,338 | 18% | 26,848 |
| Jerome Av local | Burnside Av | 176 St | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 4,758 | 31% | 15,200 | 31% | 15,400 | 23% | 20,300 |
| Jerome Av local | 170 St | Mt Eden Av | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,743 | 42% | 11,300 | 39% | 12,100 | 30% | 15,950 |
| Broadway local | Prince St | 8 St-NYU | Saturday | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,726 | 67% | 7,070 | 30% | 15,650 | 23% | 20,697 |
| Brighton local | Parkside Av | Church Av | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,716 | 44% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | Weekday | 5:15 AM to 6:15 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,715 | 66% | 7,150 | 25% | 18,850 | 18% | 25,545 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | Weekday | 7:30 AM to 8:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,704 | 29% | 16,400 | 25% | 18,700 | 19% | 24,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | Weekday | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,701 | 24% | 19,900 | 23% | 20,300 | 17% | 28,350 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,696 | 29% | 16,200 | 27% | 17,400 | 20% | 23,580 |
| 4 Av local | Atlantic Av | Union St | Weekday | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,675 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,673 | 41% | 11,480 | 37% | 12,760 | 27% | 17,292 |
| Queens Blvd local | Queens Plaza | 36 St | Weekday | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 4,655 | 28% | 16,560 | 22% | 20,880 | 16% | 28,296 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:00 PM to 6:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,649 | 37% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | Weekday | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,649 | 33% | 13,900 | 33% | 14,300 | 25% | 18,850 |
| White Plains Rd local | Freeman St | 174 St | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,640 | 36% | 13,000 | 30% | 15,400 | 23% | 20,300 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,631 | 23% | 19,900 | 23% | 20,300 | 16% | 28,350 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,623 | 37% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| Flushing express | Mets-Willets Point | Junction Blvd | Weekday | 7:30 AM to 8:30 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 4,594 | 27% | 16,720 | 27% | 16,940 | 21% | 22,330 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 4,589 | 33% | 14,100 | 28% | 16,500 | 21% | 21,750 |
| Lexington Av local | Bleecker St | Astor Pl | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 4,557 | 23% | 19,800 | 23% | 19,800 | 17% | 26,100 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,545 | 40% | 11,480 | 36% | 12,760 | 26% | 17,292 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,538 | 34% | 13,300 | 29% | 15,400 | 22% | 20,300 |
| Brighton express | Kings Hwy | Newkirk Plaza | Weekday | 7:00 AM to 8:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,537 | 42% | 10,850 | 35% | 13,050 | 25% | 18,225 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 4,536 | 14% | 31,460 | 14% | 31,460 | 11% | 41,470 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | Weekday | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,516 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Brighton express | Church Av | Newkirk Plaza | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,511 | 42% | 10,850 | 35% | 13,050 | 25% | 18,225 |
| Culver local | 4 Av-9 St | 7 Av | Weekday | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,509 | 24% | 18,950 | 21% | 21,750 | 15% | 29,715 |
| Nostrand Av | Sterling St | Winthrop St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 4,508 | 27% | 16,500 | 24% | 18,700 | 18% | 24,650 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,502 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| Canarsie | Wilson Av | Halsey St | Weekday | 7:30 AM to 8:30 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,500 | 24% | 18,560 | 24% | 18,560 | 18% | 25,152 |
| 4 Av local | 53 St | 45 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,499 | 38% | 11,970 | 31% | 14,450 | 23% | 19,497 |
| Lexington Av local | Astor Pl | Bleecker St | Weekday | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 4,498 | 24% | 18,700 | 24% | 18,700 | 18% | 24,650 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 7:45 AM to 8:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,488 | 41% | 10,850 | 34% | 13,050 | 25% | 18,225 |
| Nassau St | Bowery | Canal St | Weekday | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,486 | 35% | 12,960 | 32% | 13,920 | 24% | 18,864 |
| 8 Av local | 81 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,485 | 34% | 13,146 | 27% | 16,576 | 19% | 23,013 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,485 | 25% | 17,600 | 23% | 19,800 | 17% | 26,100 |
| 8 Av express | 145 St | 125 St | Weekday | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,479 | 48% | 9,280 | 40% | 11,200 | 31% | 14,496 |
| Concourse local | 145 St | 155 St | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,478 | 57% | 7,790 | 26% | 17,050 | 20% | 22,809 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,476 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| Broadway local | 8 St-NYU | Prince St | Saturday | 3:30 PM to 4:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,467 | 63% | 7,070 | 29% | 15,650 | 22% | 20,697 |
| Canarsie | 8 Av | 6 Av | Weekday | 5:00 PM to 6:00 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,454 | 24% | 18,560 | 24% | 18,560 | 18% | 25,152 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | Weekday | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 4,443 | 22% | 19,900 | 22% | 20,300 | 16% | 27,510 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | Weekday | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 4,421 | 20% | 22,500 | 17% | 26,100 | 12% | 35,370 |
| Broadway-7 Av local | 18 St | 14 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,404 | 22% | 19,800 | 22% | 19,800 | 17% | 26,100 |
| 8 Av local | 135 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,392 | 31% | 14,296 | 24% | 18,026 | 18% | 25,038 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,388 | 56% | 7,790 | 26% | 17,050 | 19% | 22,809 |
| 8 Av local | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,367 | 31% | 14,296 | 24% | 18,026 | 17% | 25,038 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,354 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Brighton local | Beverley Rd | Church Av | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,348 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| 4 Av local | 36 St | 45 St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,335 | 35% | 12,500 | 30% | 14,500 | 22% | 19,650 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | Weekday | 8:15 AM to 9:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 4,326 | 13% | 32,670 | 13% | 32,670 | 10% | 43,065 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 4,319 | 31% | 14,100 | 26% | 16,500 | 20% | 21,750 |
| White Plains Rd local | Prospect Av | Jackson Av | Weekday | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,312 | 32% | 13,300 | 28% | 15,400 | 21% | 20,300 |
| Jamaica local | Gates Av | Kosciuszko St | Weekday | 7:45 AM to 8:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,294 | 33% | 12,960 | 31% | 13,920 | 23% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,287 | 24% | 17,600 | 24% | 17,600 | 18% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,284 | 28% | 15,200 | 28% | 15,400 | 21% | 20,300 |
| White Plains Rd local | Intervale Av | Prospect Av | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,273 | 28% | 15,300 | 24% | 17,600 | 18% | 23,200 |
| Jerome Av local | Mt Eden Av | 176 St | Weekday | 5:00 PM to 6:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,265 | 38% | 11,300 | 35% | 12,100 | 27% | 15,950 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 5:30 PM to 6:30 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,265 | 28% | 15,200 | 28% | 15,400 | 21% | 20,300 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | Weekday | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,257 | 21% | 19,900 | 21% | 20,300 | 15% | 28,350 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | Weekday | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,247 | 21% | 19,900 | 21% | 20,300 | 15% | 28,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,241 | 34% | 12,600 | 32% | 13,200 | 24% | 17,400 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | Weekday | 7:30 AM to 8:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 4,223 | 28% | 15,300 | 24% | 17,600 | 18% | 23,200 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | Weekday | 7:00 AM to 8:00 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,202 | 21% | 19,720 | 21% | 19,720 | 16% | 26,724 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,186 | 35% | 11,880 | 35% | 11,880 | 27% | 15,660 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,171 | 38% | 10,850 | 32% | 13,050 | 24% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | Weekday | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,169 | 34% | 12,400 | 30% | 14,000 | 23% | 18,120 |
| Jerome Av local | 183 St | Burnside Av | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 4,169 | 25% | 16,500 | 25% | 16,500 | 19% | 21,750 |
| White Plains Rd local | Simpson St | Intervale Av | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,158 | 27% | 15,300 | 24% | 17,600 | 18% | 23,200 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,151 | 42% | 10,000 | 36% | 11,600 | 26% | 15,720 |
| 8 Av local | Spring St | Canal St | Weekday | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,141 | 15% | 27,187 | 14% | 29,488 | 10% | 40,183 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,141 | 41% | 10,000 | 36% | 11,600 | 26% | 15,720 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,138 | 24% | 17,600 | 21% | 19,800 | 16% | 26,100 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,136 | 22% | 18,950 | 19% | 21,750 | 14% | 29,715 |
| Jerome Av local | 176 St | Burnside Av | Weekday | 4:15 PM to 5:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,130 | 37% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| Canarsie | 6 Av | 8 Av | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 4,124 | 18% | 23,200 | 18% | 23,200 | 13% | 31,440 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | Weekday | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,122 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| White Plains Rd local | Bronx Park East | E 180 St | Weekday | 7:15 AM to 8:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 4,118 | 23% | 18,000 | 21% | 19,800 | 16% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,095 | 33% | 12,400 | 29% | 14,000 | 23% | 18,120 |
| 4 Av local | Union St | 4 Av-9 St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,091 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,073 | 29% | 13,900 | 28% | 14,300 | 22% | 18,850 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,073 | 56% | 7,287 | 44% | 9,188 | 32% | 12,673 |
| Nostrand Av | Beverly Rd | Church Av | Weekday | 7:15 AM to 8:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 4,065 | 23% | 17,600 | 21% | 19,800 | 16% | 26,100 |
| Queens Blvd local | Northern Blvd | 46 St | Weekday | 7:15 AM to 8:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 4,060 | 21% | 19,530 | 17% | 23,490 | 13% | 31,833 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,050 | 31% | 12,960 | 29% | 13,920 | 21% | 18,864 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,039 | 36% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,037 | 33% | 12,400 | 29% | 14,000 | 22% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,034 | 27% | 15,200 | 26% | 15,400 | 20% | 20,300 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,014 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| Jamaica local | Lorimer St | Hewes St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,013 | 46% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| Brighton local | Church Av | Beverley Rd | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,006 | 32% | 12,400 | 29% | 14,000 | 22% | 18,120 |
| 4 Av local | 4 Av-9 St | Prospect Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,000 | 32% | 12,500 | 28% | 14,500 | 20% | 19,650 |
| Astoria | Astoria Blvd | 30 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,991 | 19% | 21,000 | 19% | 21,000 | 15% | 27,180 |
| 8 Av local | 103 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,988 | 28% | 14,296 | 22% | 18,026 | 16% | 25,038 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,976 | 37% | 10,840 | 32% | 12,600 | 24% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,966 | 37% | 10,850 | 30% | 13,050 | 22% | 18,225 |
| Concourse local | 155 St | 145 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,963 | 49% | 8,050 | 39% | 10,150 | 28% | 14,175 |
| Brighton local | Cortelyou Rd | Beverley Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,960 | 37% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Sea Beach | 18 Av | New Utrecht Av | Weekday | 7:15 AM to 8:15 AM | 11 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 3,958 | 28% | 14,120 | 26% | 15,400 | 20% | 19,932 |
| 8 Av local | 86 St | 96 St | Weekday | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,954 | 30% | 13,146 | 24% | 16,576 | 17% | 23,013 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | Weekday | 7:00 AM to 8:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 3,950 | 28% | 14,120 | 26% | 15,400 | 20% | 19,932 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,935 | 20% | 19,800 | 20% | 19,800 | 15% | 26,100 |
| Jamaica local | Myrtle Av | Flushing Av | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,929 | 45% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,920 | 32% | 12,400 | 28% | 14,000 | 22% | 18,120 |
| 4 Av local | Prospect Av | 25 St | Weekday | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,914 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,904 | 39% | 10,000 | 35% | 11,000 | 27% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,897 | 31% | 12,400 | 28% | 14,000 | 22% | 18,120 |
| Nostrand Av | Winthrop St | Church Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,893 | 24% | 16,500 | 21% | 18,700 | 16% | 24,650 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,892 | 34% | 11,480 | 31% | 12,760 | 23% | 17,292 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 7:45 AM to 8:45 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,862 | 44% | 8,800 | 39% | 9,900 | 30% | 13,050 |
| Jamaica local | Flushing Av | Lorimer St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,859 | 44% | 8,680 | 37% | 10,440 | 27% | 14,148 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,854 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,852 | 52% | 7,360 | 42% | 9,280 | 31% | 12,576 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,845 | 44% | 8,680 | 37% | 10,440 | 27% | 14,148 |
| 8 Av local | 96 St | 103 St | Weekday | 5:15 PM to 6:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,829 | 27% | 14,187 | 21% | 17,888 | 15% | 24,823 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | Weekday | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 3,826 | 23% | 16,560 | 18% | 20,880 | 14% | 28,296 |
| Pelham express | Hunts Point Av | Parkchester | Weekday | 4:45 PM to 5:45 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 3,816 | 43% | 8,800 | 39% | 9,900 | 29% | 13,050 |
| Queens Blvd local | Briarwood | Sutphin Blvd | Weekday | 4:30 PM to 5:30 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,802 | 21% | 18,050 | 20% | 18,850 | 15% | 25,545 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,799 | 26% | 14,800 | 25% | 15,400 | 19% | 20,300 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,780 | 17% | 21,750 | 17% | 21,750 | 12% | 30,375 |
| 4 Av local | 59 St | 53 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,778 | 32% | 11,970 | 26% | 14,450 | 19% | 19,497 |
| Brighton express | Newkirk Plaza | Kings Hwy | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 3,778 | 35% | 10,850 | 29% | 13,050 | 21% | 18,225 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,776 | 35% | 10,840 | 30% | 12,600 | 23% | 16,308 |
| Queens Blvd local | 65 St | Northern Blvd | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 3,771 | 18% | 21,180 | 15% | 24,940 | 11% | 33,798 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,769 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,755 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Jamaica local | Myrtle Av | Kosciuszko St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,743 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,737 | 37% | 10,000 | 32% | 11,600 | 24% | 15,720 |
| 8 Av local | 50 St | 59 St-Columbus Circle | Saturday | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,731 | 150% | 2,489 | 57% | 6,563 | 41% | 9,052 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,717 | 21% | 17,600 | 21% | 17,600 | 16% | 23,200 |
| Canarsie | Atlantic Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,713 | 20% | 18,560 | 20% | 18,560 | 15% | 25,152 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,711 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Concourse local | 161 St-Yankee Stadium | 167 St | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,711 | 48% | 7,790 | 22% | 17,050 | 16% | 22,809 |
| Jerome Av local | Fordham Rd | 183 St | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 3,708 | 22% | 16,500 | 22% | 16,500 | 17% | 21,750 |
| 8 Av local | 110 St | 103 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,706 | 26% | 14,296 | 21% | 18,026 | 15% | 25,038 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | Weekday | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,692 | 22% | 17,100 | 20% | 18,700 | 15% | 24,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| 4 Av local | 25 St | 36 St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,673 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,668 | 50% | 7,287 | 40% | 9,188 | 29% | 12,673 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,629 | 17% | 21,750 | 17% | 21,750 | 12% | 30,375 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,627 | 32% | 11,480 | 28% | 12,760 | 21% | 17,292 |
| Jamaica local | Halsey St | Gates Av | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,624 | 32% | 11,480 | 28% | 12,760 | 21% | 17,292 |
| Canarsie | Halsey St | Wilson Av | Weekday | 5:00 PM to 6:00 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,618 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Queens Blvd local | Sutphin Blvd | Briarwood | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,615 | 20% | 18,050 | 19% | 18,850 | 14% | 25,545 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,607 | 29% | 12,500 | 25% | 14,500 | 18% | 20,250 |
| 8 Av express | 125 St | 145 St | Weekday | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,598 | 39% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| Culver local | Church Av | Fort Hamilton Pkwy | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,592 | 17% | 20,800 | 15% | 23,200 | 11% | 31,680 |
| Culver local | 7 Av | 15 St-Prospect Park | Weekday | 4:30 PM to 5:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,588 | 20% | 18,375 | 17% | 21,025 | 12% | 28,702 |
| Crosstown | Clinton-Washington Avs | Classon Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,576 | 78% | 4,600 | 62% | 5,800 | 44% | 8,100 |
| Brighton local | Beverley Rd | Cortelyou Rd | Weekday | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,574 | 29% | 12,400 | 26% | 14,000 | 20% | 18,120 |
| Broadway-7 Av local | Canal St | Houston St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,541 | 21% | 16,500 | 21% | 16,500 | 16% | 21,750 |
| Crosstown | Greenpoint Av | Nassau Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,540 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,521 | 28% | 12,400 | 25% | 14,000 | 19% | 18,120 |
| Pelham local | Cypress Av | Brook Av | Weekday | 7:45 AM to 8:45 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,521 | 40% | 8,800 | 36% | 9,900 | 27% | 13,050 |
| Crosstown | Greenpoint Av | 21 St | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,519 | 77% | 4,600 | 61% | 5,800 | 43% | 8,100 |
| White Plains Rd local | Freeman St | Simpson St | Weekday | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,519 | 26% | 13,300 | 23% | 15,400 | 17% | 20,300 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,510 | 98% | 3,600 | 50% | 7,000 | 39% | 9,060 |
| Crosstown | Fulton St | Clinton-Washington Avs | Weekday | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,506 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Canarsie | Sutter Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,496 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Crosstown | Clinton-Washington Avs | Fulton St | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,496 | 64% | 5,425 | 54% | 6,525 | 38% | 9,112 |
| 4 Av local | 45 St | 53 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,475 | 32% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| 8 Av local | 103 St | 110 St | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,470 | 24% | 14,296 | 19% | 18,026 | 14% | 25,038 |
| Crosstown | Broadway | Metropolitan Av | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,468 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Crosstown | 21 St | Court Sq | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,438 | 75% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Nassau St | Bowery | Delancey St-Essex St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,437 | 27% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Jerome Av local | Burnside Av | 183 St | Weekday | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,424 | 30% | 11,300 | 28% | 12,100 | 21% | 15,950 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,423 | 21% | 16,400 | 18% | 18,700 | 14% | 24,650 |
| White Plains Rd local | 174 St | Freeman St | Weekday | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,417 | 22% | 15,200 | 19% | 17,600 | 15% | 23,200 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,416 | 39% | 8,680 | 33% | 10,440 | 24% | 14,148 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,412 | 19% | 17,600 | 17% | 19,800 | 13% | 26,100 |
| Crosstown | Court Sq | 21 St | Weekday | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,407 | 74% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| 8 Av local | 59 St-Columbus Circle | 50 St | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,405 | 137% | 2,489 | 52% | 6,563 | 38% | 9,052 |
| Nassau St | Canal St | Bowery | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,401 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Crosstown | Metropolitan Av | Nassau Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,401 | 74% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 3,400 | 22% | 15,200 | 22% | 15,400 | 17% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | Weekday | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,383 | 27% | 12,400 | 24% | 14,000 | 19% | 18,120 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,374 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,370 | 29% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| Crosstown | Nassau Av | Metropolitan Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,361 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| Jamaica local | Chauncey St | Halsey St | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,346 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | Weekday | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,332 | 18% | 18,050 | 18% | 18,850 | 13% | 25,545 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,331 | 31% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Crosstown | Classon Av | Clinton-Washington Avs | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,328 | 61% | 5,425 | 51% | 6,525 | 37% | 9,112 |
| Pelham local | Longwood Av | E 149 St | Weekday | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,322 | 74% | 4,500 | 34% | 9,900 | 25% | 13,050 |
| Concourse local | 167 St | 170 St | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,320 | 43% | 7,790 | 19% | 17,050 | 15% | 22,809 |
| Canarsie | Livonia Av | Sutter Av | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,318 | 17% | 19,720 | 17% | 19,720 | 12% | 26,724 |
| 8 Av local | 145 St | 135 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,314 | 41% | 8,050 | 33% | 10,150 | 23% | 14,175 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 18.0 | 3,306 | 17% | 19,860 | 14% | 23,780 | 10% | 32,226 |
| Sea Beach | New Utrecht Av | 18 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,306 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Nassau St | Canal St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,293 | 29% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,293 | 36% | 9,200 | 30% | 11,000 | 23% | 14,500 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,281 | 82% | 4,025 | 65% | 5,075 | 46% | 7,088 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,280 | 19% | 17,600 | 19% | 17,600 | 14% | 23,200 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | Weekday | 6:45 AM to 7:45 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 3,275 | 15% | 21,750 | 15% | 21,750 | 11% | 29,475 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,271 | 71% | 4,600 | 56% | 5,800 | 40% | 8,100 |
| Astoria | 30 Av | Astoria Blvd | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 3,267 | 17% | 19,280 | 17% | 19,600 | 13% | 25,368 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,263 | 82% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,251 | 26% | 12,500 | 22% | 14,500 | 17% | 19,650 |
| Crosstown | Nassau Av | Greenpoint Av | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,245 | 71% | 4,600 | 56% | 5,800 | 40% | 8,100 |
| Sea Beach | 20 Av | 18 Av | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,232 | 26% | 12,400 | 23% | 14,000 | 18% | 18,120 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | Weekday | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,227 | 19% | 17,400 | 19% | 17,400 | 14% | 23,580 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,218 | 20% | 16,400 | 17% | 18,700 | 13% | 24,650 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | Weekday | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,217 | 35% | 9,280 | 29% | 11,200 | 22% | 14,496 |
| Jamaica local | Broadway Junction | Chauncey St | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,213 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,211 | 28% | 11,300 | 27% | 12,100 | 20% | 15,950 |
| Pelham local | E 149 St | E 143 St-St Mary's St | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,208 | 80% | 4,000 | 36% | 8,800 | 28% | 11,600 |
| Crosstown | Flushing Av | Broadway | Weekday | 8:30 AM to 9:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,198 | 59% | 5,425 | 49% | 6,525 | 35% | 9,112 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,192 | 28% | 11,480 | 25% | 12,760 | 18% | 17,292 |
| Jamaica local | Marcy Av | Hewes St | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,190 | 50% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,187 | 19% | 16,700 | 17% | 18,700 | 13% | 24,650 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,178 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| 8 Av local | 125 St | 135 St | Weekday | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,176 | 22% | 14,296 | 18% | 18,026 | 13% | 25,038 |
| Crosstown | Metropolitan Av | Broadway | Weekday | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,145 | 68% | 4,600 | 54% | 5,800 | 39% | 8,100 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | Weekday | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,133 | 38% | 8,250 | 14% | 21,750 | 11% | 29,475 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,130 | 78% | 4,025 | 62% | 5,075 | 44% | 7,088 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | Weekday | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,124 | 43% | 7,287 | 34% | 9,188 | 25% | 12,673 |
| Jamaica local | Kosciuszko St | Gates Av | Weekday | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,117 | 31% | 10,000 | 27% | 11,600 | 20% | 15,720 |
| 8 Av local | 116 St | 110 St | Weekday | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,116 | 22% | 14,187 | 17% | 17,888 | 13% | 24,823 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,095 | 67% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| 8 Av local | 110 St | 116 St | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,094 | 22% | 14,296 | 17% | 18,026 | 12% | 25,038 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | Weekday | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 3,090 | 35% | 8,800 | 13% | 23,200 | 10% | 31,440 |
| Brighton local | Avenue H | Newkirk Plaza | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,087 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,084 | 25% | 12,500 | 21% | 14,500 | 16% | 19,650 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,083 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Crosstown | Broadway | Flushing Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,078 | 67% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| Jamaica local | Lorimer St | Flushing Av | Weekday | 8:00 PM to 9:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 3,078 | 58% | 5,280 | 22% | 13,920 | 16% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,076 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| Jamaica local | Hewes St | Lorimer St | Weekday | 6:15 PM to 7:15 PM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 3,073 | 70% | 4,400 | 26% | 11,600 | 20% | 15,720 |
| Culver local | Ditmas Av | Church Av | Weekday | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 3,067 | 19% | 16,200 | 18% | 17,400 | 13% | 23,580 |
| Brighton local | Newkirk Plaza | Avenue H | Weekday | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,066 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Jerome Av local | 183 St | Fordham Rd | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,059 | 27% | 11,300 | 25% | 12,100 | 19% | 15,950 |
| Pelham local | Hunts Point Av | Longwood Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,051 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | Weekday | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,042 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | Weekday | 4:30 PM to 5:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,040 | 18% | 17,100 | 15% | 20,300 | 11% | 27,750 |
| Broadway-7 Av local | Houston St | Canal St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,027 | 15% | 19,800 | 15% | 19,800 | 12% | 26,100 |
| Lexington Av local | Spring St | Bleecker St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,027 | 61% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,013 | 40% | 7,600 | 34% | 8,800 | 26% | 11,600 |
| White Plains Rd local | E 180 St | Bronx Park East | Weekday | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,011 | 21% | 14,200 | 18% | 16,500 | 14% | 21,750 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,008 | 109% | 2,750 | 41% | 7,250 | 30% | 10,125 |
| Jamaica local | Flushing Av | Myrtle Av | Weekday | 8:00 PM to 9:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 3,000 | 57% | 5,280 | 22% | 13,920 | 16% | 18,864 |
| Nostrand Av | Church Av | Beverly Rd | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,993 | 18% | 16,500 | 16% | 18,700 | 12% | 24,650 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | Weekday | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,989 | 16% | 18,560 | 16% | 18,560 | 12% | 25,152 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,978 | 74% | 4,025 | 59% | 5,075 | 42% | 7,088 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,976 | 108% | 2,750 | 41% | 7,250 | 29% | 10,125 |
| Broadway-7 Av local | Franklin St | Canal St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,973 | 18% | 16,500 | 18% | 16,500 | 14% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,968 | 21% | 13,900 | 21% | 14,300 | 16% | 18,850 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,962 | 27% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 6:15 PM to 7:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,958 | 84% | 3,520 | 32% | 9,280 | 24% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | Weekday | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,955 | 27% | 10,850 | 23% | 13,050 | 16% | 18,225 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,936 | 29% | 10,000 | 25% | 11,600 | 19% | 15,720 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | Weekday | 7:45 AM to 8:45 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,934 | 54% | 5,425 | 45% | 6,525 | 32% | 9,112 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | Weekday | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 2,933 | 33% | 8,800 | 13% | 23,200 | 9% | 31,440 |
| 8 Av local | 125 St | 116 St | Weekday | 7:30 AM to 8:30 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,932 | 21% | 14,187 | 16% | 17,888 | 12% | 24,823 |
| 4 Av local | 53 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,928 | 27% | 10,850 | 22% | 13,050 | 17% | 17,685 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | Weekday | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,914 | 34% | 8,500 | 29% | 9,900 | 22% | 13,050 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,907 | 63% | 4,600 | 50% | 5,800 | 36% | 8,100 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,904 | 34% | 8,500 | 29% | 9,900 | 22% | 13,050 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,902 | 22% | 12,960 | 21% | 13,920 | 15% | 18,864 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,898 | 28% | 10,300 | 24% | 12,100 | 18% | 15,950 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 2,880 | 18% | 16,200 | 17% | 17,400 | 12% | 23,580 |
| Fulton St local | Nostrand Av | Franklin Av | Weekday | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,876 | 39% | 7,287 | 31% | 9,188 | 23% | 12,673 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,866 | 62% | 4,600 | 49% | 5,800 | 35% | 8,100 |
| Concourse local | 170 St | 174-175 Sts | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,865 | 40% | 7,240 | 18% | 15,600 | 14% | 20,784 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,862 | 25% | 11,480 | 22% | 12,760 | 17% | 17,292 |
| Concourse local | 167 St | 161 St-Yankee Stadium | Weekday | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,862 | 36% | 8,050 | 28% | 10,150 | 20% | 14,175 |
| Sea Beach | 18 Av | 20 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,859 | 26% | 10,840 | 23% | 12,600 | 18% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,855 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| 8 Av local | Chambers St | Canal St | Weekday | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,853 | 39% | 7,287 | 31% | 9,188 | 23% | 12,673 |
| Brighton local | Avenue H | Avenue J | Weekday | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,853 | 40% | 7,200 | 20% | 14,000 | 16% | 18,120 |
| 8 Av local | 116 St | 125 St | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,846 | 20% | 14,296 | 16% | 18,026 | 11% | 25,038 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 2,846 | 17% | 16,500 | 17% | 16,500 | 13% | 21,750 |
| Brighton local | Avenue J | Avenue H | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,827 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | Weekday | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,827 | 33% | 8,500 | 29% | 9,900 | 22% | 13,050 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,819 | 20% | 14,200 | 17% | 16,500 | 13% | 21,750 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,818 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| Sea Beach | Bay Pkwy | 20 Av | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,785 | 22% | 12,400 | 20% | 14,000 | 15% | 18,120 |
| Canarsie | Broadway Junction | Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,768 | 16% | 17,400 | 16% | 17,400 | 12% | 23,580 |
| Pelham local | Whitlock Av | Hunts Point Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,768 | 69% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| Queens Blvd local | Parsons Blvd | 169 St | Weekday | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,760 | 15% | 18,050 | 15% | 18,850 | 11% | 25,545 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,725 | 22% | 12,540 | 22% | 12,540 | 16% | 16,530 |
| White Plains Rd local | Burke Av | Allerton Av | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,719 | 16% | 16,700 | 15% | 18,700 | 11% | 24,650 |
| Pelham local | Brook Av | Cypress Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,718 | 36% | 7,600 | 31% | 8,800 | 23% | 11,600 |
| Concourse express | Fordham Rd | Tremont Av | Weekday | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,717 | 29% | 9,280 | 24% | 11,200 | 19% | 14,496 |
| Jamaica local | Gates Av | Halsey St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,714 | 24% | 11,480 | 21% | 12,760 | 16% | 17,292 |
| Canarsie | New Lots Av | Livonia Av | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,713 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | Weekday | 7:30 AM to 8:30 AM | 11 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 2,707 | 12% | 23,030 | 10% | 26,390 | 8% | 35,763 |
| Pelham local | Elder Av | Whitlock Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,700 | 67% | 4,000 | 31% | 8,800 | 23% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,698 | 31% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,697 | 21% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| 8 Av local | Canal St | Chambers St | Weekday | 6:00 PM to 7:00 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,694 | 43% | 6,246 | 34% | 7,876 | 25% | 10,863 |
| Queens Blvd local | 169 St | Parsons Blvd | Weekday | 7:00 AM to 8:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 2,683 | 12% | 21,750 | 12% | 21,750 | 9% | 29,475 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,674 | 97% | 2,750 | 37% | 7,250 | 26% | 10,125 |
| Canarsie | Atlantic Av | Sutter Av | Weekday | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,672 | 15% | 17,400 | 15% | 17,400 | 11% | 23,580 |
| Concourse local | 174-175 Sts | Tremont Av | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,671 | 37% | 7,240 | 17% | 15,600 | 13% | 20,784 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | Weekday | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,670 | 16% | 16,500 | 16% | 16,500 | 12% | 21,750 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | Weekday | 5:30 PM to 6:30 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) 5 ![J](/src/mta_od_data/bullets/J.svg) | 11.0 | 2,633 | 23% | 11,480 | 21% | 12,760 | 15% | 17,292 |
| Pelham local | E 143 St-St Mary's St | E 149 St | Weekday | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,632 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Brighton local | Avenue U | Kings Hwy | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,617 | 21% | 12,400 | 19% | 14,000 | 14% | 18,120 |
| Culver local | Fort Hamilton Pkwy | Church Av | Weekday | 4:30 PM to 5:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 2,605 | 14% | 18,375 | 12% | 21,025 | 9% | 28,702 |
| White Plains Rd local | Gun Hill Rd | Burke Av | Weekday | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,601 | 14% | 18,000 | 13% | 19,800 | 10% | 26,100 |
| Dyre Av | Morris Park | E 180 St | Weekday | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,601 | 34% | 7,600 | 30% | 8,800 | 22% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,596 | 23% | 11,480 | 20% | 12,760 | 15% | 17,292 |
| Broadway local | Whitehall St-South Ferry | Rector St | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,594 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Brighton local | Avenue J | Avenue M | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,594 | 24% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Brighton express | Sheepshead Bay | Kings Hwy | Weekday | 7:15 AM to 8:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,577 | 21% | 12,500 | 18% | 14,500 | 13% | 20,250 |
| Fulton St local | Franklin Av | Nostrand Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,569 | 93% | 2,750 | 35% | 7,250 | 25% | 10,125 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | Weekday | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,563 | 41% | 6,246 | 33% | 7,876 | 24% | 10,863 |
| Broadway local | Rector St | Cortlandt St | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,562 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,560 | 15% | 17,600 | 15% | 17,600 | 11% | 23,200 |
| Broadway-7 Av local | Chambers St | Franklin St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,558 | 16% | 16,500 | 16% | 16,500 | 12% | 21,750 |
| Culver local | 18 Av | Ditmas Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,556 | 18% | 14,350 | 16% | 15,950 | 12% | 21,615 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | Weekday | 7:00 AM to 8:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,541 | 35% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | Weekday | 5:45 PM to 6:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,519 | 15% | 16,500 | 13% | 18,700 | 10% | 24,650 |
| Pelham local | Morrison Av-Soundview | Elder Av | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,510 | 56% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | Weekday | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,506 | 33% | 7,600 | 28% | 8,800 | 22% | 11,600 |
| Broadway local | City Hall | Canal St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,501 | 12% | 20,130 | 10% | 24,250 | 8% | 32,181 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,500 | 19% | 12,960 | 18% | 13,920 | 13% | 18,864 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,499 | 15% | 16,500 | 15% | 16,500 | 11% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,497 | 16% | 15,200 | 16% | 15,400 | 12% | 20,300 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,491 | 19% | 12,960 | 18% | 13,920 | 13% | 18,864 |
| Canarsie | East 105 St | New Lots Av | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,489 | 13% | 19,720 | 13% | 19,720 | 9% | 26,724 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | Weekday | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,488 | 20% | 12,500 | 17% | 14,500 | 13% | 19,650 |
| 8 Av local | 135 St | 145 St | Weekday | 5:30 PM to 6:30 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,478 | 31% | 8,050 | 24% | 10,150 | 17% | 14,175 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | Weekday | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,463 | 32% | 7,600 | 28% | 8,800 | 21% | 11,600 |
| Sea Beach | 20 Av | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,448 | 23% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | Weekday | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,447 | 20% | 12,500 | 17% | 14,500 | 12% | 20,250 |
| Lexington Av local | Bleecker St | Spring St | Saturday | 1:45 PM to 2:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,437 | 49% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | Weekday | 7:30 AM to 8:30 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,429 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Concourse express | Tremont Av | Fordham Rd | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,427 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Canarsie | Sutter Av | Livonia Av | Weekday | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,423 | 13% | 18,560 | 13% | 18,560 | 10% | 25,152 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,423 | 21% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| Broadway local | Rector St | Whitehall St-South Ferry | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,401 | 14% | 17,570 | 11% | 21,450 | 8% | 28,557 |
| Broadway-7 Av local | Canal St | Franklin St | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,396 | 12% | 19,800 | 12% | 19,800 | 9% | 26,100 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,389 | 21% | 11,500 | 18% | 13,200 | 14% | 17,400 |
| Concourse local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,379 | 16% | 14,900 | 13% | 18,500 | 10% | 24,834 |
| Jamaica local | Halsey St | Chauncey St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,372 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | Weekday | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,370 | 31% | 7,600 | 27% | 8,800 | 20% | 11,600 |
| Brighton local | Avenue M | Avenue J | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,365 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 5:00 PM to 6:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,365 | 32% | 7,400 | 27% | 8,800 | 20% | 11,600 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | Weekday | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,362 | 21% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| Broadway local | Cortlandt St | Rector St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,350 | 13% | 17,570 | 11% | 21,450 | 8% | 28,557 |
| Pelham local | E 149 St | Longwood Av | Weekday | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,348 | 31% | 7,600 | 27% | 8,800 | 20% | 11,600 |
| Nassau St | Chambers St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,343 | 20% | 11,480 | 18% | 12,760 | 14% | 17,292 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,331 | 65% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| Concourse local | Tremont Av | 182-183 Sts | Weekday | 3:30 PM to 4:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,329 | 16% | 14,900 | 13% | 18,500 | 9% | 24,834 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | Weekday | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,316 | 22% | 10,300 | 19% | 12,100 | 15% | 15,950 |
| Jamaica local | Chauncey St | Broadway Junction | Weekday | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,309 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Nassau St | Chambers St | Canal St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,307 | 23% | 10,000 | 20% | 11,600 | 15% | 15,720 |
| Culver local | Avenue I | 18 Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,301 | 16% | 14,350 | 14% | 15,950 | 11% | 21,615 |
| Brighton local | Avenue M | Kings Hwy | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,291 | 21% | 10,840 | 18% | 12,600 | 14% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,287 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Myrtle Av | Knickerbocker Av | Central Av | Weekday | 7:30 AM to 8:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,279 | 31% | 7,360 | 25% | 9,280 | 18% | 12,576 |
| SAS Phase 1 | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,265 | 17% | 13,520 | 15% | 15,400 | 11% | 19,932 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,254 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Pelham local | Longwood Av | Hunts Point Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,249 | 30% | 7,600 | 26% | 8,800 | 19% | 11,600 |
| Culver local | Bay Pkwy | Avenue I | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,242 | 16% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,241 | 12% | 18,800 | 11% | 20,900 | 8% | 27,550 |
| Broadway local | Canal St | Prince St | Weekday | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,240 | 11% | 20,130 | 9% | 24,250 | 7% | 32,181 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,236 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Culver local | Avenue N | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,231 | 14% | 16,200 | 13% | 17,400 | 9% | 23,580 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,222 | 81% | 2,750 | 31% | 7,250 | 22% | 10,125 |
| Fulton St local | Utica Av | Kingston-Throop Avs | Weekday | 6:45 AM to 7:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,216 | 30% | 7,287 | 24% | 9,188 | 17% | 12,673 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,213 | 10% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,206 | 17% | 12,960 | 16% | 13,920 | 12% | 18,864 |
| Concourse local | 170 St | 167 St | Weekday | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,203 | 30% | 7,240 | 14% | 15,600 | 11% | 20,784 |
| Brighton local | Kings Hwy | Avenue U | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,197 | 24% | 9,280 | 20% | 11,200 | 15% | 14,496 |
| Broadway local | City Hall | Cortlandt St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,184 | 11% | 19,220 | 10% | 22,900 | 7% | 30,522 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,179 | 40% | 5,425 | 33% | 6,525 | 24% | 9,112 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | Weekday | 7:45 PM to 8:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,173 | 40% | 5,500 | 15% | 14,500 | 11% | 19,650 |
| Brighton local | Kings Hwy | Avenue M | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,164 | 17% | 12,400 | 15% | 14,000 | 12% | 18,120 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | Weekday | 7:45 AM to 8:45 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,150 | 10% | 21,000 | 10% | 21,000 | 8% | 27,180 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,145 | 17% | 12,500 | 15% | 14,500 | 11% | 19,650 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,139 | 39% | 5,500 | 15% | 14,500 | 11% | 19,650 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,132 | 19% | 11,480 | 17% | 12,760 | 12% | 17,292 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,129 | 19% | 11,300 | 18% | 12,100 | 13% | 15,950 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,125 | 77% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | Weekday | 5:45 PM to 6:45 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,122 | 15% | 14,400 | 14% | 15,400 | 10% | 20,300 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,115 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | Weekday | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,112 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Lexington Av local | Canal St | Spring St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,107 | 10% | 20,900 | 10% | 20,900 | 8% | 27,550 |
| Dyre Av | Pelham Pkwy | Morris Park | Weekday | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,103 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,098 | 18% | 11,480 | 16% | 12,760 | 12% | 17,292 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,096 | 11% | 19,800 | 11% | 19,800 | 8% | 26,100 |
| Concourse local | 174-175 Sts | 170 St | Weekday | 5:15 AM to 6:15 AM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,090 | 33% | 6,350 | 15% | 14,250 | 11% | 19,185 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | Weekday | 5:45 PM to 6:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,085 | 19% | 10,840 | 17% | 12,600 | 13% | 16,308 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 4:15 PM to 5:15 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,083 | 24% | 8,680 | 20% | 10,440 | 15% | 14,148 |
| Queens Blvd local | 169 St | Jamaica-179 St | Weekday | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,082 | 12% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Broadway local | Prince St | Canal St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,078 | 12% | 17,570 | 10% | 21,450 | 7% | 28,557 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,072 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Queens Blvd local | Jamaica-179 St | 169 St | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,063 | 11% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,062 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 2,059 | 12% | 16,500 | 12% | 16,500 | 9% | 21,750 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,057 | 46% | 4,500 | 21% | 9,900 | 16% | 13,050 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | Saturday | 10:45 PM to 11:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,055 | 37% | 5,500 | 14% | 14,500 | 10% | 19,650 |
| Culver local | Church Av | Ditmas Av | Weekday | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,046 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Broadway local | Cortlandt St | City Hall | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,037 | 10% | 20,500 | 8% | 24,300 | 6% | 32,334 |
| White Plains Rd local | Allerton Av | Burke Av | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,035 | 18% | 11,500 | 15% | 13,200 | 12% | 17,400 |
| Myrtle Av | Forest Av | Seneca Av | Weekday | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,034 | 32% | 6,440 | 25% | 8,120 | 18% | 11,004 |
| Fulton St local | Kingston-Throop Avs | Utica Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,029 | 74% | 2,750 | 28% | 7,250 | 20% | 10,125 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,021 | 16% | 12,600 | 15% | 13,200 | 12% | 17,400 |
| Fulton St local | Ralph Av | Utica Av | Weekday | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,011 | 32% | 6,246 | 26% | 7,876 | 19% | 10,863 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,000 | 16% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| Broadway local | Canal St | City Hall | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 1,993 | 10% | 19,220 | 9% | 22,900 | 7% | 30,522 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | Weekday | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,992 | 16% | 12,500 | 14% | 14,500 | 10% | 20,250 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | Weekday | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,991 | 27% | 7,360 | 21% | 9,280 | 16% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 6:45 AM to 7:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,987 | 18% | 10,850 | 15% | 13,050 | 11% | 18,225 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | Weekday | 7:30 AM to 8:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,978 | 27% | 7,360 | 21% | 9,280 | 16% | 12,576 |
| Concourse local | 182-183 Sts | Fordham Rd | Weekday | 3:30 PM to 4:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,976 | 13% | 14,900 | 11% | 18,500 | 8% | 24,834 |
| Canarsie | Livonia Av | New Lots Av | Weekday | 5:00 PM to 6:00 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 1,967 | 12% | 15,920 | 12% | 16,240 | 9% | 22,008 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,949 | 30% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| Pelham local | Hunts Point Av | Whitlock Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,945 | 26% | 7,600 | 22% | 8,800 | 17% | 11,600 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 1,942 | 10% | 19,280 | 10% | 19,600 | 8% | 25,368 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 1,941 | 16% | 12,500 | 13% | 14,500 | 10% | 19,650 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,936 | 12% | 16,700 | 10% | 18,700 | 8% | 24,650 |
| Myrtle Av | Central Av | Knickerbocker Av | Weekday | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,930 | 26% | 7,360 | 21% | 9,280 | 15% | 12,576 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 1,923 | 9% | 21,690 | 7% | 25,650 | 6% | 34,533 |
| Nassau St | Fulton St | Chambers St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 1,916 | 19% | 10,000 | 17% | 11,600 | 12% | 15,720 |
| Sea Beach | Kings Hwy | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,915 | 15% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | Weekday | 7:00 AM to 8:00 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 1,914 | 19% | 10,000 | 17% | 11,600 | 12% | 15,720 |
| Brighton express | Kings Hwy | Sheepshead Bay | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 1,912 | 18% | 10,850 | 15% | 13,050 | 10% | 18,225 |
| Concourse local | Tremont Av | 174-175 Sts | Weekday | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,908 | 24% | 7,960 | 11% | 17,000 | 8% | 22,596 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | Weekday | 7:15 AM to 8:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,892 | 17% | 10,850 | 14% | 13,050 | 10% | 18,225 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | Weekday | 7:00 AM to 8:00 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 1,888 | 15% | 12,600 | 14% | 13,200 | 11% | 17,400 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,877 | 47% | 4,025 | 37% | 5,075 | 26% | 7,088 |
| Broadway-7 Av local | Franklin St | Chambers St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 1,863 | 11% | 16,500 | 11% | 16,500 | 9% | 21,750 |
| Brighton local | Neck Rd | Avenue U | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,857 | 15% | 12,400 | 13% | 14,000 | 10% | 18,120 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | Weekday | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,850 | 15% | 12,500 | 13% | 14,500 | 9% | 19,650 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,848 | 11% | 16,500 | 10% | 18,700 | 7% | 24,650 |
| Culver local | Avenue P | Avenue N | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,844 | 13% | 14,350 | 12% | 15,950 | 9% | 21,615 |
| Fulton St local | Rockaway Av | Ralph Av | Weekday | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,833 | 68% | 2,698 | 26% | 7,113 | 18% | 9,910 |
| Pelham local | Whitlock Av | Elder Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,822 | 24% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Brighton local | Avenue U | Neck Rd | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,821 | 17% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | Weekday | 7:00 AM to 8:00 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,820 | 17% | 10,850 | 14% | 13,050 | 10% | 18,225 |
| White Plains Rd local | Burke Av | Gun Hill Rd | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,816 | 16% | 11,500 | 14% | 13,200 | 10% | 17,400 |
| Culver local | Ditmas Av | 18 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,812 | 11% | 16,200 | 10% | 17,400 | 8% | 23,580 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | Weekday | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 1,805 | 11% | 16,500 | 11% | 16,500 | 8% | 21,750 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | Weekday | 5:45 PM to 6:45 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,790 | 28% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Fulton St local | Utica Av | Ralph Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,782 | 55% | 3,248 | 21% | 8,563 | 15% | 11,935 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,777 | 15% | 11,480 | 14% | 12,760 | 10% | 17,292 |
| Concourse local | Fordham Rd | Kingsbridge Rd | Weekday | 5:15 PM to 6:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,770 | 10% | 17,330 | 8% | 21,350 | 6% | 28,671 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | Weekday | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,759 | 19% | 9,200 | 16% | 11,000 | 12% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,729 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Canarsie | New Lots Av | East 105 St | Weekday | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,725 | 9% | 18,560 | 9% | 18,560 | 7% | 25,152 |
| Fulton St local | Broadway Junction | Rockaway Av | Weekday | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,725 | 64% | 2,698 | 24% | 7,113 | 17% | 9,910 |
| Dyre Av | E 180 St | Morris Park | Weekday | 4:30 PM to 5:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,717 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | Weekday | 7:15 AM to 8:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 1,715 | 12% | 14,350 | 11% | 15,950 | 8% | 22,275 |
| Culver local | Avenue I | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,700 | 9% | 18,050 | 9% | 18,850 | 7% | 25,545 |
| Myrtle Av | Seneca Av | Forest Av | Weekday | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,685 | 23% | 7,360 | 18% | 9,280 | 13% | 12,576 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | Weekday | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,668 | 15% | 11,300 | 14% | 12,100 | 10% | 15,950 |
| Pelham local | Elder Av | Morrison Av-Soundview | Saturday | 5:15 PM to 6:15 PM | 11 ![6](/src/mta_od_data/bullets/6.svg) | 11.0 | 1,656 | 30% | 5,500 | 14% | 12,100 | 10% | 15,950 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | Weekday | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,647 | 29% | 5,750 | 23% | 7,250 | 16% | 10,125 |
| 8 Av local | 135 St | 145 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,647 | 60% | 2,750 | 23% | 7,250 | 16% | 10,125 |
| Concourse local | 182-183 Sts | Tremont Av | Weekday | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,640 | 21% | 7,960 | 10% | 17,000 | 7% | 22,596 |
| Fulton St local | Ralph Av | Rockaway Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,634 | 50% | 3,248 | 19% | 8,563 | 14% | 11,935 |
| Pelham local | Parkchester | St Lawrence Av | Weekday | 3:00 PM to 4:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 1,631 | 18% | 9,000 | 8% | 19,800 | 6% | 26,100 |
| Sea Beach | Bay Pkwy | Kings Hwy | Weekday | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,619 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Culver local | 18 Av | Avenue I | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,611 | 10% | 16,200 | 9% | 17,400 | 7% | 23,580 |
| SAS Phase 1 | 86 St | 96 St | Weekday | 5:45 PM to 6:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,606 | 13% | 11,960 | 11% | 14,000 | 9% | 18,120 |
| Culver local | Bay Pkwy | Avenue N | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,605 | 10% | 16,200 | 9% | 17,400 | 7% | 23,580 |
| Myrtle Av | Fresh Pond Rd | Forest Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,586 | 22% | 7,360 | 17% | 9,280 | 13% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | Weekday | 5:30 PM to 6:30 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,572 | 13% | 12,400 | 11% | 14,000 | 9% | 18,120 |
| Fulton St local | Liberty Av | Broadway Junction | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,571 | 71% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,559 | 10% | 14,900 | 8% | 18,500 | 6% | 24,834 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 4:45 PM to 5:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,559 | 17% | 9,200 | 13% | 11,600 | 10% | 16,200 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | Weekday | 4:45 PM to 5:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,559 | 17% | 9,200 | 13% | 11,600 | 10% | 16,200 |
| Lexington Av local | Spring St | Canal St | Saturday | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,558 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 1,555 | 12% | 12,600 | 12% | 13,200 | 9% | 17,400 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,553 | 8% | 19,900 | 8% | 20,300 | 6% | 27,510 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,545 | 9% | 16,700 | 8% | 18,700 | 6% | 24,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | Weekday | 4:45 PM to 5:45 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,541 | 24% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,532 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,523 | 66% | 2,300 | 53% | 2,900 | 39% | 3,930 |
| Fulton St local | Van Siclen Av | Liberty Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,517 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | Weekday | 7:30 AM to 8:30 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,516 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Fulton St local | Rockaway Av | Broadway Junction | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,508 | 46% | 3,248 | 18% | 8,563 | 13% | 11,935 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | Weekday | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,498 | 12% | 12,500 | 10% | 14,500 | 7% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | Weekday | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,497 | 14% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,492 | 8% | 17,600 | 8% | 17,600 | 6% | 23,200 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:00 AM to 9:00 AM | 16 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 1,481 | 6% | 23,200 | 6% | 23,200 | 5% | 31,440 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 1,472 | 7% | 19,800 | 7% | 19,800 | 6% | 26,100 |
| Culver local | Kings Hwy | Avenue P | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,461 | 10% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Fulton St local | Shepherd Av | Van Siclen Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,456 | 54% | 2,698 | 20% | 7,113 | 15% | 9,910 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,449 | 13% | 11,300 | 12% | 12,100 | 9% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | Weekday | 7:00 AM to 8:00 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,441 | 16% | 9,200 | 13% | 11,000 | 10% | 14,500 |
| Dyre Av | Morris Park | Pelham Pkwy | Weekday | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,437 | 22% | 6,500 | 19% | 7,700 | 14% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,435 | 12% | 12,400 | 10% | 14,000 | 8% | 18,120 |
| Brighton local | Neck Rd | Sheepshead Bay | Weekday | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,427 | 15% | 9,280 | 13% | 11,200 | 10% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,423 | 13% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | Weekday | 5:30 PM to 6:30 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,400 | 8% | 18,560 | 8% | 18,560 | 6% | 25,152 |
| Concourse local | Fordham Rd | 182-183 Sts | Weekday | 3:15 PM to 4:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,389 | 16% | 8,510 | 8% | 18,450 | 6% | 24,621 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | Weekday | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,387 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | Saturday | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,386 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| 8 Av local | 145 St | 155 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,379 | 50% | 2,750 | 19% | 7,250 | 14% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,370 | 9% | 14,500 | 8% | 16,500 | 6% | 21,750 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,370 | 42% | 3,248 | 16% | 8,563 | 11% | 11,935 |
| Culver local | Avenue N | Avenue P | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,366 | 8% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| 8 Av local | 155 St | 145 St | Weekday | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,351 | 19% | 7,287 | 15% | 9,188 | 11% | 12,673 |
| Fulton St local | Euclid Av | Shepherd Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,348 | 50% | 2,698 | 19% | 7,113 | 14% | 9,910 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | Weekday | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,322 | 20% | 6,500 | 17% | 7,700 | 13% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,317 | 19% | 6,900 | 15% | 8,700 | 11% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | Weekday | 6:30 AM to 7:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,299 | 19% | 6,900 | 15% | 8,700 | 11% | 12,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,297 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Pelham local | St Lawrence Av | Parkchester | Weekday | 8:00 AM to 9:00 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 1,266 | 8% | 16,500 | 8% | 16,500 | 6% | 21,750 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | Weekday | 6:45 AM to 7:45 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,242 | 7% | 18,000 | 6% | 19,800 | 5% | 26,100 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,240 | 38% | 3,248 | 14% | 8,563 | 10% | 11,935 |
| 8 Av local | 145 St | 135 St | Weekday | 4:30 PM to 5:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,236 | 13% | 9,696 | 10% | 12,226 | 7% | 16,938 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,222 | 16% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | Weekday | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,221 | 7% | 17,740 | 6% | 21,300 | 4% | 28,458 |
| Sea Beach | Avenue U | Kings Hwy | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,219 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 1,218 | 12% | 10,000 | 11% | 11,000 | 8% | 14,500 |
| Brighton local | Sheepshead Bay | Neck Rd | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,211 | 11% | 10,840 | 10% | 12,600 | 7% | 16,308 |
| Sea Beach | Kings Hwy | Avenue U | Weekday | 4:45 PM to 5:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,201 | 11% | 10,840 | 10% | 12,600 | 7% | 16,308 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,179 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Culver express | Church Av | 7 Av | Weekday | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,178 | 51% | 2,300 | 41% | 2,900 | 30% | 3,930 |
| Fulton St local | Liberty Av | Van Siclen Av | Weekday | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,175 | 31% | 3,850 | 12% | 10,150 | 8% | 14,175 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,166 | 8% | 14,200 | 7% | 16,500 | 5% | 21,750 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,163 | 7% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,153 | 9% | 12,600 | 9% | 13,200 | 7% | 17,400 |
| Myrtle Av | Forest Av | Fresh Pond Rd | Weekday | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,151 | 16% | 7,360 | 12% | 9,280 | 9% | 12,576 |
| Fulton St local | Broadway Junction | Liberty Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,149 | 35% | 3,248 | 13% | 8,563 | 10% | 11,935 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,135 | 10% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | Weekday | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,128 | 14% | 8,050 | 11% | 10,150 | 8% | 14,175 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | Weekday | 5:00 PM to 6:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,127 | 12% | 9,200 | 10% | 11,600 | 7% | 16,200 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | Weekday | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,119 | 17% | 6,500 | 15% | 7,700 | 11% | 10,150 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | Weekday | 7:15 AM to 8:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,115 | 15% | 7,287 | 12% | 9,188 | 9% | 12,673 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,112 | 9% | 12,400 | 8% | 14,000 | 6% | 18,120 |
| Culver local | Avenue P | Kings Hwy | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,096 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,096 | 16% | 6,900 | 13% | 8,700 | 9% | 12,150 |
| Nassau St | Fulton St | Broad St | Weekday | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,074 | 9% | 11,480 | 8% | 12,760 | 6% | 17,292 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,040 | 8% | 12,500 | 7% | 14,500 | 5% | 20,250 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | Weekday | 6:45 AM to 7:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,030 | 18% | 5,750 | 14% | 7,250 | 10% | 10,125 |
| Nassau St | Broad St | Fulton St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,029 | 9% | 11,480 | 8% | 12,760 | 6% | 17,292 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | Weekday | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,026 | 16% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | Weekday | 7:00 AM to 8:00 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,012 | 11% | 9,200 | 9% | 11,000 | 7% | 14,500 |
| Fulton St local | Van Siclen Av | Shepherd Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,006 | 37% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,003 | 13% | 7,600 | 11% | 8,800 | 9% | 11,600 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 998 | 43% | 2,300 | 34% | 2,900 | 25% | 3,930 |
| Fulton St local | Shepherd Av | Euclid Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 987 | 30% | 3,248 | 12% | 8,563 | 8% | 11,935 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 985 | 14% | 6,900 | 11% | 8,700 | 8% | 12,150 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 980 | 28% | 3,450 | 23% | 4,350 | 17% | 5,895 |
| Dyre Av | Baychester Av | Gun Hill Rd | Weekday | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 974 | 15% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | Weekday | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 964 | 6% | 16,200 | 6% | 17,400 | 4% | 23,580 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 7:00 AM to 8:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 957 | 10% | 10,000 | 8% | 11,600 | 6% | 15,720 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 917 | 6% | 14,200 | 6% | 16,500 | 4% | 21,750 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 909 | 8% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | Weekday | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 903 | 13% | 6,900 | 10% | 8,700 | 7% | 12,150 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 894 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | Weekday | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 887 | 8% | 10,850 | 7% | 13,050 | 5% | 18,225 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 874 | 7% | 12,400 | 6% | 14,000 | 5% | 18,120 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | Weekday | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 845 | 11% | 8,050 | 8% | 10,150 | 6% | 14,175 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 842 | 5% | 16,700 | 5% | 18,700 | 3% | 24,650 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 836 | 10% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | Saturday | 1:00 PM to 2:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 827 | 17% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | Weekday | 7:00 AM to 8:00 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 822 | 8% | 10,000 | 7% | 11,000 | 6% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 822 | 7% | 11,300 | 7% | 12,100 | 5% | 15,950 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | Weekday | 3:45 PM to 4:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 799 | 11% | 7,287 | 9% | 9,188 | 6% | 12,673 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | Weekday | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 797 | 6% | 13,900 | 6% | 14,300 | 4% | 18,850 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 794 | 12% | 6,900 | 9% | 8,700 | 7% | 12,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 793 | 10% | 8,050 | 8% | 10,150 | 6% | 13,755 |
| Sea Beach | Avenue U | 86 St | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 786 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | Weekday | 7:15 AM to 8:15 AM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 784 | 7% | 11,300 | 6% | 12,100 | 5% | 15,950 |
| Culver express | 7 Av | Church Av | Weekday | 5:15 PM to 6:15 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 781 | 34% | 2,300 | 27% | 2,900 | 20% | 3,930 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | Weekday | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 773 | 10% | 8,050 | 8% | 10,150 | 5% | 14,175 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | Saturday | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 759 | 22% | 3,500 | 10% | 7,700 | 7% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | Weekday | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 754 | 7% | 10,850 | 6% | 13,050 | 4% | 17,685 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | Weekday | 7:00 AM to 8:00 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 9.0 | 735 | 7% | 10,850 | 6% | 13,050 | 4% | 17,685 |
| Sea Beach | 86 St | Avenue U | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 721 | 8% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 698 | 20% | 3,450 | 16% | 4,350 | 12% | 5,895 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | Weekday | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 693 | 11% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Dyre Av | Gun Hill Rd | Baychester Av | Weekday | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 691 | 11% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | Weekday | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 683 | 8% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | Weekday | 6:45 AM to 7:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 680 | 7% | 10,300 | 6% | 12,100 | 4% | 15,950 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | Weekday | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 672 | 6% | 11,300 | 6% | 12,100 | 4% | 15,950 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 650 | 5% | 12,500 | 4% | 14,500 | 3% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 630 | 5% | 13,900 | 4% | 14,300 | 3% | 18,850 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 625 | 7% | 9,280 | 6% | 11,200 | 4% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | Weekday | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 623 | 9% | 6,900 | 7% | 8,700 | 5% | 11,790 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | Weekday | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 617 | 11% | 5,750 | 9% | 7,250 | 6% | 10,125 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | Weekday | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 604 | 7% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | Weekday | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 601 | 9% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | Weekday | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 599 | 5% | 12,100 | 4% | 14,300 | 3% | 18,850 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | Weekday | 5:30 PM to 6:30 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 578 | 5% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | Weekday | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 570 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | Weekday | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 560 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | Weekday | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 557 | 24% | 2,300 | 19% | 2,900 | 14% | 3,930 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | Weekday | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 548 | 7% | 8,050 | 5% | 10,150 | 4% | 14,175 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 3:30 PM to 4:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 543 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | Weekday | 7:30 AM to 8:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 536 | 6% | 8,680 | 5% | 10,440 | 4% | 14,148 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | Weekday | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 528 | 8% | 6,900 | 6% | 8,700 | 4% | 12,150 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | Weekday | 5:00 PM to 6:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 515 | 6% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 499 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Franklin Av Shuttle | Franklin Av | Park Pl | Weekday | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 493 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | Weekday | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 492 | 5% | 10,000 | 4% | 11,000 | 3% | 14,500 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | Weekday | 7:45 AM to 8:45 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 487 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | Weekday | 5:15 PM to 6:15 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 482 | 6% | 8,500 | 5% | 9,900 | 4% | 13,050 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 482 | 5% | 9,280 | 4% | 11,200 | 3% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | Weekday | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 467 | 7% | 6,900 | 5% | 8,700 | 4% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 467 | 6% | 8,000 | 5% | 9,800 | 4% | 12,684 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | Weekday | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 442 | 6% | 7,360 | 5% | 9,280 | 4% | 12,576 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | Weekday | 4:30 PM to 5:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 442 | 6% | 6,900 | 5% | 8,700 | 4% | 11,790 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | Weekday | 4:45 PM to 5:45 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 439 | 6% | 7,600 | 5% | 8,800 | 4% | 11,600 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | Weekday | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 434 | 19% | 2,300 | 15% | 2,900 | 11% | 3,930 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 405 | 5% | 8,000 | 4% | 9,800 | 3% | 12,684 |
| Franklin Av Shuttle | Park Pl | Franklin Av | Saturday | 2:30 PM to 3:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 396 | 37% | 1,080 | 19% | 2,100 | 15% | 2,718 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 387 | 5% | 8,050 | 4% | 10,150 | 3% | 13,755 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 386 | 6% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 365 | 22% | 1,680 | 17% | 2,100 | 13% | 2,718 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | Weekday | 2:45 PM to 3:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 359 | 6% | 5,760 | 3% | 11,200 | 2% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | Weekday | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 356 | 6% | 5,750 | 5% | 7,250 | 4% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | Weekday | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 333 | 4% | 7,600 | 4% | 8,800 | 3% | 11,600 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 3:00 PM to 4:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 276 | 6% | 4,400 | 2% | 11,600 | 2% | 15,720 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | Weekday | 4:45 PM to 5:45 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 266 | 3% | 8,800 | 3% | 9,900 | 2% | 13,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Weekday | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 241 | 4% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Weekday | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 229 | 4% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | Weekday | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 148 | 3% | 5,750 | 2% | 7,250 | 1% | 10,005 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 10:00 AM to 11:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 146 | 6% | 2,500 | 3% | 5,500 | 2% | 7,250 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | Weekday | 5:45 PM to 6:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 123 | 2% | 6,325 | 2% | 7,975 | 1% | 11,048 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | Weekday | 7:00 AM to 8:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 109 | 2% | 6,325 | 1% | 7,975 | 1% | 11,048 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | Weekday | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 72 | 1% | 5,175 | 1% | 6,525 | 1% | 9,022 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | Weekday | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 68 | 1% | 5,750 | 1% | 7,250 | 1% | 10,005 |
| White Plains Rd express | E 180 St | Gun Hill Rd | Weekday | 9:15 AM to 10:15 AM | 2 ![5](/src/mta_od_data/bullets/5.svg) | 2.0 | 62 | 6% | 1,000 | 3% | 2,200 | 2% | 2,900 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | Weekday | 5:45 PM to 6:45 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 50 | 1% | 5,175 | 1% | 6,525 | 1% | 9,022 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Each Interstation's Peak Load, Each Way](peak_loads-interstations.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Each Interstation's Peak Load, Each Way, by Capacity](peak_loads-interstations-capacity.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 8,270 | 116% | 7,150 | 98% | 8,470 | 74% | 11,165 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 7,605 | 106% | 7,150 | 90% | 8,470 | 68% | 11,165 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 16,871 | 86% | 19,720 | 86% | 19,720 | 63% | 26,724 |
| Canarsie | 14 St-Union Sq | 3 Av | Weekday | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 15,846 | 85% | 18,560 | 85% | 18,560 | 63% | 25,152 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 17,758 | 81% | 22,040 | 81% | 22,040 | 59% | 29,868 |
| Canarsie | 3 Av | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 18,466 | 80% | 23,200 | 80% | 23,200 | 59% | 31,440 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,462 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 13,748 | 90% | 15,300 | 78% | 17,600 | 59% | 23,200 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Saturday | 2:15 PM to 3:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,616 | 204% | 2,750 | 77% | 7,250 | 57% | 9,825 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 16,964 | 77% | 22,040 | 77% | 22,040 | 57% | 29,868 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 6,469 | 90% | 7,150 | 76% | 8,470 | 58% | 11,165 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 13,072 | 81% | 16,200 | 75% | 17,400 | 55% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,423 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | Saturday | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,413 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 10:00 AM to 11:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,407 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,391 | 196% | 2,750 | 74% | 7,250 | 55% | 9,825 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 11,629 | 76% | 15,290 | 74% | 15,730 | 56% | 20,735 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,312 | 193% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,306 | 193% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | Saturday | 2:15 PM to 3:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,287 | 192% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 23 St | Saturday | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,170 | 188% | 2,750 | 71% | 7,250 | 53% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | Saturday | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,152 | 187% | 2,750 | 71% | 7,250 | 52% | 9,825 |
| 6 Av local | 23 St | 34 St-Herald Sq | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,135 | 187% | 2,750 | 71% | 7,250 | 52% | 9,825 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 7:45 AM to 8:45 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 16,116 | 75% | 21,400 | 70% | 23,100 | 53% | 30,450 |
| 6 Av local | W 4 St-Wash Sq | 14 St | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,989 | 181% | 2,750 | 69% | 7,250 | 51% | 9,825 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | Weekday | 6:45 AM to 7:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 9,986 | 72% | 13,860 | 69% | 14,520 | 52% | 19,140 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,969 | 181% | 2,750 | 69% | 7,250 | 51% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,934 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,427 | 85% | 4,025 | 68% | 5,075 | 48% | 7,088 |
| 6 Av local | 23 St | 14 St | Saturday | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,814 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Saturday | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,808 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av local | 14 St | W 4 St-Wash Sq | Saturday | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Crosstown | Court Sq | 21 St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,323 | 83% | 4,025 | 65% | 5,075 | 47% | 7,088 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,743 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| 6 Av local | 14 St | 23 St | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,728 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | Saturday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,717 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 18,977 | 71% | 26,730 | 65% | 29,290 | 48% | 39,693 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,281 | 82% | 4,025 | 65% | 5,075 | 46% | 7,088 |
| Canarsie | Lorimer St | Bedford Av | Weekday | 8:15 AM to 9:15 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 14,246 | 65% | 22,040 | 65% | 22,040 | 48% | 29,868 |
| Crosstown | Fulton St | Clinton-Washington Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,272 | 81% | 4,025 | 64% | 5,075 | 46% | 7,088 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Saturday | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,666 | 170% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 5:00 PM to 6:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 7,065 | 71% | 10,000 | 64% | 11,000 | 49% | 14,500 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,164 | 167% | 2,489 | 63% | 6,563 | 46% | 9,052 |
| Canarsie | Bedford Av | Lorimer St | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 12,471 | 63% | 19,720 | 63% | 19,720 | 47% | 26,724 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 4:30 PM to 5:30 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 12,816 | 64% | 19,900 | 63% | 20,300 | 47% | 27,510 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 6,943 | 69% | 10,000 | 63% | 11,000 | 48% | 14,500 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | Weekday | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 6,221 | 71% | 8,800 | 63% | 9,900 | 48% | 13,050 |
| Crosstown | Greenpoint Av | 21 St | Weekday | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,186 | 79% | 4,025 | 63% | 5,075 | 45% | 7,088 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,074 | 73% | 8,360 | 63% | 9,680 | 48% | 12,760 |
| Crosstown | Broadway | Metropolitan Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,181 | 79% | 4,025 | 63% | 5,075 | 45% | 7,088 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 11,575 | 71% | 16,400 | 62% | 18,700 | 47% | 24,650 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,130 | 78% | 4,025 | 62% | 5,075 | 44% | 7,088 |
| Crosstown | Clinton-Washington Avs | Classon Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,576 | 78% | 4,600 | 62% | 5,800 | 44% | 8,100 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,462 | 162% | 2,750 | 62% | 7,250 | 45% | 9,825 |
| Crosstown | Metropolitan Av | Nassau Av | Weekday | 5:15 PM to 6:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 2,659 | 77% | 3,450 | 61% | 4,350 | 44% | 6,075 |
| Crosstown | Greenpoint Av | Nassau Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,540 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Crosstown | Flushing Av | Broadway | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,076 | 76% | 4,025 | 61% | 5,075 | 43% | 7,088 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 12,632 | 67% | 18,800 | 60% | 20,900 | 46% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | Saturday | 2:30 PM to 3:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,357 | 158% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,356 | 158% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 53 St | Queens Plaza | Court Sq-23 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 16,887 | 66% | 25,410 | 60% | 28,130 | 44% | 38,121 |
| Crosstown | 21 St | Court Sq | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,438 | 75% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Lexington Av express | Grand Central-42 St | 59 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 12,965 | 65% | 20,000 | 59% | 22,000 | 45% | 29,000 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,978 | 74% | 4,025 | 59% | 5,075 | 42% | 7,088 |
| Crosstown | Nassau Av | Metropolitan Av | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,975 | 74% | 4,025 | 59% | 5,075 | 42% | 7,088 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,249 | 155% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Saturday | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,239 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,239 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,963 | 74% | 4,025 | 58% | 5,075 | 42% | 7,088 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,233 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Flushing express | 74 St-Broadway | Junction Blvd | Weekday | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 11.0 | 7,751 | 62% | 12,430 | 58% | 13,310 | 44% | 17,545 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 3:30 PM to 4:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,033 | 112% | 3,600 | 58% | 7,000 | 45% | 9,060 |
| Crosstown | Nassau Av | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,922 | 73% | 4,025 | 58% | 5,075 | 41% | 7,088 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| Canarsie | Lorimer St | Graham Av | Weekday | 4:30 PM to 5:30 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 9,327 | 59% | 15,920 | 57% | 16,240 | 42% | 22,008 |
| Lexington Av express | 59 St | 86 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 12,616 | 63% | 20,000 | 57% | 22,000 | 44% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,852 | 126% | 3,850 | 57% | 8,470 | 43% | 11,165 |
| 53 St | Court Sq-23 St | Queens Plaza | Sunday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,150 | 151% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,846 | 126% | 3,850 | 57% | 8,470 | 43% | 11,165 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 13,843 | 61% | 22,600 | 57% | 24,200 | 43% | 31,900 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 11,299 | 64% | 17,600 | 57% | 19,800 | 43% | 26,100 |
| 8 Av local | 50 St | 59 St-Columbus Circle | Saturday | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,731 | 150% | 2,489 | 57% | 6,563 | 41% | 9,052 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 822 | 72% | 1,150 | 57% | 1,450 | 42% | 1,965 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | Weekday | 5:30 PM to 6:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,192 | 64% | 17,600 | 57% | 19,800 | 43% | 26,100 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,539 | 71% | 9,200 | 56% | 11,600 | 40% | 16,200 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 7,094 | 65% | 10,840 | 56% | 12,600 | 44% | 16,308 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | Saturday | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,436 | 124% | 4,400 | 56% | 9,680 | 43% | 12,760 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | Weekday | 6:45 AM to 7:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 8,141 | 59% | 13,860 | 56% | 14,520 | 43% | 19,140 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Saturday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,920 | 123% | 4,000 | 56% | 8,800 | 42% | 11,600 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Saturday | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,053 | 147% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 11,962 | 70% | 17,200 | 56% | 21,400 | 41% | 28,884 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,296 | 66% | 20,120 | 56% | 23,800 | 43% | 30,804 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Saturday | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,908 | 109% | 3,600 | 56% | 7,000 | 43% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,027 | 63% | 17,600 | 56% | 19,800 | 42% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | Saturday | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,381 | 122% | 4,400 | 56% | 9,680 | 42% | 12,760 |
| Canarsie | Graham Av | Lorimer St | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,959 | 56% | 19,720 | 56% | 19,720 | 41% | 26,724 |
| Crosstown | Metropolitan Av | Broadway | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,817 | 70% | 4,025 | 55% | 5,075 | 40% | 7,088 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,074 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 3:15 PM to 4:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,652 | 121% | 5,500 | 55% | 12,100 | 42% | 15,950 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 12,532 | 68% | 18,480 | 55% | 22,800 | 41% | 30,696 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,959 | 64% | 12,500 | 55% | 14,500 | 39% | 20,250 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:00 AM to 8:00 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 9,517 | 59% | 16,200 | 55% | 17,400 | 39% | 24,300 |
| Lexington Av express | 125 St | 86 St | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,404 | 57% | 25,200 | 55% | 26,400 | 41% | 34,800 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | Sunday | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,935 | 143% | 2,750 | 54% | 7,250 | 40% | 9,825 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | Weekday | 6:45 AM to 7:45 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 8,341 | 64% | 13,000 | 54% | 15,400 | 41% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,587 | 119% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| Broadway-7 Av express | Chambers St | 14 St | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 9,530 | 63% | 15,200 | 54% | 17,600 | 41% | 23,200 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 13,657 | 57% | 23,900 | 54% | 25,300 | 41% | 33,350 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 6,034 | 65% | 9,280 | 54% | 11,200 | 42% | 14,496 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,556 | 118% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| Crosstown | Clinton-Washington Avs | Fulton St | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,496 | 64% | 5,425 | 54% | 6,525 | 38% | 9,112 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | Weekday | 3:00 PM to 4:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 4,122 | 118% | 3,500 | 54% | 7,700 | 41% | 10,150 |
| Canarsie | Graham Av | Grand St | Weekday | 4:45 PM to 5:45 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 8,693 | 55% | 15,920 | 54% | 16,240 | 40% | 22,008 |
| 4 Av express | 59 St | 36 St | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 5,234 | 65% | 8,000 | 53% | 9,800 | 41% | 12,684 |
| 53 St | 7 Av | 5 Av/53 St | Sunday | 5:00 PM to 6:00 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) | 4.0 | 3,098 | 141% | 2,200 | 53% | 5,800 | 39% | 7,860 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,095 | 67% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,519 | 117% | 3,850 | 53% | 8,470 | 40% | 11,165 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | Weekday | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,147 | 117% | 4,400 | 53% | 9,680 | 40% | 12,760 |
| Crosstown | Broadway | Flushing Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,078 | 67% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 7:30 AM to 8:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,944 | 64% | 9,280 | 53% | 11,200 | 41% | 14,496 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,493 | 117% | 3,850 | 53% | 8,470 | 40% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,493 | 117% | 3,850 | 53% | 8,470 | 40% | 11,165 |
| Fulton St express | Nostrand Av | Utica Av | Weekday | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,912 | 64% | 10,850 | 53% | 13,050 | 38% | 18,225 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 6:45 AM to 7:45 AM | 9 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 8,151 | 61% | 13,300 | 53% | 15,400 | 40% | 20,300 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,234 | 59% | 8,800 | 53% | 9,900 | 40% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | Saturday | 10:30 PM to 11:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,475 | 116% | 3,850 | 53% | 8,470 | 40% | 11,165 |
| Lexington Av express | 59 St | Grand Central-42 St | Saturday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 8,092 | 116% | 7,000 | 53% | 15,400 | 40% | 20,300 |
| 8 Av local | 81 St | 72 St | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,446 | 138% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,226 | 61% | 21,680 | 52% | 25,200 | 41% | 32,616 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | Weekday | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,767 | 115% | 5,000 | 52% | 11,000 | 40% | 14,500 |
| Broadway express | 14 St-Union Sq | Canal St | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,165 | 61% | 21,680 | 52% | 25,200 | 40% | 32,616 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 13,217 | 55% | 23,900 | 52% | 25,300 | 40% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | Saturday | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,053 | 115% | 4,400 | 52% | 9,680 | 40% | 12,760 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Saturday | 3:30 PM to 4:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,650 | 101% | 3,600 | 52% | 7,000 | 40% | 9,060 |
| Lexington Av express | 86 St | 125 St | Weekday | 4:15 PM to 5:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 12,021 | 56% | 21,300 | 52% | 23,100 | 39% | 30,450 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 6:45 AM to 7:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 4,001 | 62% | 6,500 | 52% | 7,700 | 39% | 10,150 |
| 8 Av local | 59 St-Columbus Circle | 50 St | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,405 | 137% | 2,489 | 52% | 6,563 | 38% | 9,052 |
| Canarsie | Grand St | Montrose Av | Weekday | 4:30 PM to 5:30 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 8,392 | 53% | 15,920 | 52% | 16,240 | 38% | 22,008 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Saturday | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,382 | 136% | 2,489 | 52% | 6,563 | 37% | 9,052 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | Saturday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,533 | 113% | 4,000 | 52% | 8,800 | 39% | 11,600 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | Saturday | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,975 | 113% | 4,400 | 51% | 9,680 | 39% | 12,760 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 11,493 | 61% | 18,746 | 51% | 22,376 | 37% | 31,113 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,953 | 65% | 9,200 | 51% | 11,600 | 37% | 16,200 |
| Canarsie | Grand St | Graham Av | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 9,515 | 51% | 18,560 | 51% | 18,560 | 38% | 25,152 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 14.0 | 10,015 | 63% | 16,000 | 51% | 19,600 | 39% | 25,368 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,676 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| Crosstown | Classon Av | Clinton-Washington Avs | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,328 | 61% | 5,425 | 51% | 6,525 | 37% | 9,112 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 6:45 AM to 7:45 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,993 | 62% | 8,000 | 51% | 9,800 | 39% | 12,684 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Weekday | 3:30 PM to 4:30 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,256 | 52% | 13,900 | 51% | 14,300 | 38% | 18,850 |
| Concourse local | 155 St | 145 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,541 | 98% | 3,600 | 51% | 7,000 | 39% | 9,060 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 12,238 | 61% | 20,040 | 51% | 24,200 | 38% | 32,508 |
| Flushing express | Junction Blvd | Mets-Willets Point | Weekday | 5:15 PM to 6:15 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 7,334 | 53% | 13,860 | 51% | 14,520 | 38% | 19,140 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,070 | 59% | 11,960 | 51% | 14,000 | 39% | 18,120 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,361 | 59% | 10,840 | 50% | 12,600 | 39% | 16,308 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | Saturday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,654 | 133% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | Saturday | 10:00 PM to 11:00 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,258 | 111% | 3,850 | 50% | 8,470 | 38% | 11,165 |
| Flushing local | 74 St-Broadway | 69 St | Weekday | 4:45 AM to 5:45 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,643 | 110% | 3,300 | 50% | 7,260 | 38% | 9,570 |
| Flushing local | 69 St | 61 St-Woodside | Weekday | 4:45 AM to 5:45 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,643 | 110% | 3,300 | 50% | 7,260 | 38% | 9,570 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,277 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,510 | 98% | 3,600 | 50% | 7,000 | 39% | 9,060 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,318 | 61% | 10,400 | 50% | 12,600 | 39% | 16,308 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 551 | 110% | 500 | 50% | 1,100 | 38% | 1,450 |
| Fulton St express | Utica Av | Nostrand Av | Weekday | 6:15 AM to 7:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,541 | 132% | 4,950 | 50% | 13,050 | 36% | 18,225 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,907 | 63% | 4,600 | 50% | 5,800 | 36% | 8,100 |
| Broadway-7 Av express | 14 St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 12,121 | 54% | 22,600 | 50% | 24,200 | 38% | 31,900 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | Saturday | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,622 | 132% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Canarsie | Montrose Av | Grand St | Weekday | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 8,689 | 50% | 17,400 | 50% | 17,400 | 37% | 23,580 |
| 8 Av express | 145 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,777 | 63% | 9,200 | 50% | 11,600 | 36% | 16,200 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 11,827 | 59% | 20,120 | 50% | 23,800 | 38% | 30,804 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | Saturday | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,798 | 109% | 4,400 | 50% | 9,680 | 38% | 12,760 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,690 | 59% | 21,690 | 49% | 25,650 | 37% | 34,533 |
| Canarsie | Montrose Av | Morgan Av | Weekday | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 7,456 | 52% | 14,440 | 49% | 15,080 | 36% | 20,436 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,866 | 62% | 4,600 | 49% | 5,800 | 35% | 8,100 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | Saturday | 7:00 PM to 8:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,767 | 109% | 7,150 | 49% | 15,730 | 37% | 20,735 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,303 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| Lexington Av local | 77 St | 68 St-Hunter College | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,291 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | Saturday | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,764 | 108% | 4,400 | 49% | 9,680 | 37% | 12,760 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,702 | 62% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| 53 St | 5 Av/53 St | 7 Av | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 9,227 | 51% | 18,050 | 49% | 18,850 | 36% | 25,545 |
| Culver local | Bergen St | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,804 | 54% | 14,350 | 49% | 15,950 | 36% | 21,615 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 13,697 | 54% | 25,410 | 49% | 28,130 | 36% | 38,121 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 10,710 | 54% | 20,000 | 49% | 22,000 | 37% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,121 | 107% | 3,850 | 49% | 8,470 | 37% | 11,165 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| 8 Av local | 42 St-PABT | 50 St | Saturday | 3:30 PM to 4:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 6,713 | 128% | 5,239 | 49% | 13,813 | 36% | 18,877 |
| Lexington Av local | 59 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 18.0 | 9,572 | 48% | 19,800 | 48% | 19,800 | 37% | 26,100 |
| Canarsie | Morgan Av | Montrose Av | Weekday | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 8,410 | 48% | 17,400 | 48% | 17,400 | 36% | 23,580 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 11,025 | 58% | 18,850 | 48% | 22,850 | 36% | 30,909 |
| Flushing local | 111 St | 103 St-Corona Plaza | Saturday | 7:00 PM to 8:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,587 | 106% | 7,150 | 48% | 15,730 | 37% | 20,735 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 530 | 106% | 500 | 48% | 1,100 | 37% | 1,450 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 15.0 | 10,126 | 57% | 17,705 | 48% | 21,063 | 35% | 29,302 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,251 | 58% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | Saturday | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,352 | 93% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| Flushing local | 103 St-Corona Plaza | 111 St | Sunday | 12:30 PM to 1:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,625 | 105% | 4,400 | 48% | 9,680 | 36% | 12,760 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,770 | 60% | 4,600 | 48% | 5,800 | 34% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | Weekday | 3:15 PM to 4:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,778 | 105% | 5,500 | 48% | 12,100 | 36% | 15,950 |
| Broadway-7 Av local | 72 St | 79 St | Weekday | 4:15 PM to 5:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,764 | 51% | 11,300 | 48% | 12,100 | 36% | 15,950 |
| Broadway-7 Av express | 96 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 11,521 | 51% | 22,600 | 48% | 24,200 | 36% | 31,900 |
| Flushing local | 61 St-Woodside | 69 St | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,027 | 105% | 3,850 | 48% | 8,470 | 36% | 11,165 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | Weekday | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,266 | 50% | 12,600 | 47% | 13,200 | 36% | 17,400 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 14,665 | 51% | 29,037 | 47% | 30,938 | 34% | 43,048 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,739 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | Weekday | 3:30 PM to 4:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,223 | 49% | 12,600 | 47% | 13,200 | 36% | 17,400 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 3,623 | 56% | 6,500 | 47% | 7,700 | 36% | 10,150 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,819 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| Flushing local | 69 St | 74 St-Broadway | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,980 | 103% | 3,850 | 47% | 8,470 | 36% | 11,165 |
| Canarsie | Morgan Av | Jefferson St | Weekday | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 7,065 | 49% | 14,440 | 47% | 15,080 | 35% | 20,436 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:30 PM to 6:30 PM | 13 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,898 | 51% | 23,255 | 47% | 25,413 | 34% | 35,377 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,549 | 55% | 11,960 | 47% | 14,000 | 36% | 18,120 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 3:00 PM to 4:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,165 | 103% | 6,000 | 47% | 13,200 | 35% | 17,400 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,971 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,963 | 57% | 17,330 | 47% | 21,350 | 35% | 28,671 |
| Lexington Av local | 51 St | 59 St | Weekday | 6:45 AM to 7:45 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,132 | 51% | 10,000 | 47% | 11,000 | 35% | 14,500 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,956 | 57% | 17,330 | 47% | 21,350 | 35% | 28,671 |
| Flushing local | Mets-Willets Point | 111 St | Saturday | 7:00 PM to 8:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,334 | 103% | 7,150 | 47% | 15,730 | 35% | 20,735 |
| Flushing local | 111 St | Mets-Willets Point | Sunday | 12:45 PM to 1:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,510 | 102% | 4,400 | 47% | 9,680 | 35% | 12,760 |
| 8 Av express | Canal St | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,387 | 59% | 9,200 | 46% | 11,600 | 33% | 16,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,369 | 102% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,696 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Fulton St express | Utica Av | Broadway Junction | Weekday | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,050 | 56% | 10,850 | 46% | 13,050 | 33% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | Weekday | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 7,133 | 47% | 15,200 | 46% | 15,400 | 35% | 20,300 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,664 | 54% | 21,680 | 46% | 25,200 | 36% | 32,616 |
| Canarsie | Jefferson St | Morgan Av | Weekday | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 6,977 | 48% | 14,440 | 46% | 15,080 | 34% | 20,436 |
| Jerome Av local | 167 St | 170 St | Weekday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,059 | 101% | 4,000 | 46% | 8,800 | 35% | 11,600 |
| Broadway local | 23 St | 28 St | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,561 | 103% | 6,350 | 46% | 14,250 | 35% | 18,885 |
| Lexington Av local | 68 St-Hunter College | 77 St | Weekday | 6:30 AM to 7:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 4,039 | 53% | 7,600 | 46% | 8,800 | 35% | 11,600 |
| 8 Av express | 145 St | 125 St | Saturday | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,208 | 89% | 3,600 | 46% | 7,000 | 35% | 9,060 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,322 | 101% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| 8 Av express | 125 St | 145 St | Weekday | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,965 | 55% | 10,850 | 46% | 13,050 | 33% | 18,225 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,535 | 47% | 13,900 | 46% | 14,300 | 35% | 18,850 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,313 | 100% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,306 | 120% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | Weekday | 5:30 PM to 6:30 PM | 13 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 12,136 | 50% | 24,296 | 45% | 26,726 | 33% | 37,188 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,452 | 102% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| Fulton St express | Broadway Junction | Utica Av | Weekday | 6:15 AM to 7:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,894 | 119% | 4,950 | 45% | 13,050 | 32% | 18,225 |
| Lexington Av local | Grand Central-42 St | 51 St | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,464 | 51% | 8,800 | 45% | 9,900 | 34% | 13,050 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Weekday | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 631 | 88% | 720 | 45% | 1,400 | 35% | 1,812 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,713 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| Broadway-7 Av express | 72 St | 96 St | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,889 | 51% | 17,600 | 45% | 19,800 | 34% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 4,394 | 55% | 8,000 | 45% | 9,800 | 35% | 12,684 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,643 | 52% | 10,840 | 45% | 12,600 | 35% | 16,308 |
| Broadway-7 Av local | 79 St | 86 St | Weekday | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,907 | 47% | 12,600 | 45% | 13,200 | 34% | 17,400 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,124 | 87% | 3,600 | 45% | 7,000 | 34% | 9,060 |
| Culver express | Church Av | 7 Av | Weekday | 7:30 AM to 8:30 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 647 | 56% | 1,150 | 45% | 1,450 | 33% | 1,965 |
| Brighton express | Prospect Park | Church Av | Weekday | 4:45 PM to 5:45 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,872 | 56% | 6,900 | 45% | 8,700 | 32% | 12,150 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,073 | 56% | 7,287 | 44% | 9,188 | 32% | 12,673 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,457 | 55% | 17,330 | 44% | 21,350 | 33% | 28,671 |
| 4 Av local | Union St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,780 | 53% | 10,850 | 44% | 13,050 | 33% | 17,685 |
| Canarsie | DeKalb Av | Jefferson St | Weekday | 6:45 AM to 7:45 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 7,147 | 45% | 15,920 | 44% | 16,240 | 32% | 22,008 |
| Lexington Av local | 86 St | 77 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,191 | 44% | 20,900 | 44% | 20,900 | 33% | 27,550 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 3:15 PM to 4:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 3,383 | 97% | 3,500 | 44% | 7,700 | 33% | 10,150 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 6:30 AM to 7:30 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 10,605 | 47% | 22,600 | 44% | 24,200 | 33% | 31,900 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | Weekday | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,734 | 44% | 15,200 | 44% | 15,400 | 33% | 20,300 |
| Lexington Av local | Grand Central-42 St | 33 St | Weekday | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,135 | 44% | 20,900 | 44% | 20,900 | 33% | 27,550 |
| 8 Av express | 168 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,675 | 52% | 10,850 | 43% | 13,050 | 31% | 18,225 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | Weekday | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,041 | 55% | 9,200 | 43% | 11,600 | 31% | 16,200 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,149 | 115% | 2,750 | 43% | 7,250 | 31% | 10,125 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,854 | 52% | 9,280 | 43% | 11,200 | 33% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,141 | 43% | 16,500 | 43% | 16,500 | 33% | 21,750 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 7:00 AM to 8:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,804 | 50% | 7,600 | 43% | 8,800 | 33% | 11,600 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,800 | 50% | 7,600 | 43% | 8,800 | 33% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | Weekday | 3:15 PM to 4:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,222 | 95% | 5,500 | 43% | 12,100 | 33% | 15,950 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 6:45 AM to 7:45 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 5,694 | 45% | 12,600 | 43% | 13,200 | 33% | 17,400 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | Weekday | 8:30 AM to 9:30 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 9,824 | 53% | 18,480 | 43% | 22,800 | 32% | 30,696 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,497 | 54% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| Broadway-7 Av local | 86 St | 96 St | Weekday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,736 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,612 | 52% | 10,850 | 43% | 13,050 | 31% | 18,225 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,727 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Canarsie | Jefferson St | DeKalb Av | Weekday | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 6,475 | 45% | 14,440 | 43% | 15,080 | 32% | 20,436 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,021 | 49% | 16,500 | 43% | 18,700 | 33% | 24,650 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,476 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,993 | 43% | 21,000 | 43% | 21,000 | 33% | 27,180 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | Weekday | 8:30 AM to 9:30 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,371 | 54% | 6,246 | 43% | 7,876 | 31% | 10,863 |
| Brighton express | Newkirk Plaza | Church Av | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,963 | 54% | 9,200 | 43% | 11,600 | 31% | 16,200 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | Weekday | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,574 | 50% | 23,340 | 43% | 27,100 | 32% | 36,558 |
| 4 Av express | 36 St | 59 St | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,782 | 52% | 9,280 | 43% | 11,200 | 33% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,080 | 112% | 2,750 | 42% | 7,250 | 31% | 9,825 |
| 8 Av express | Chambers St | Canal St | Weekday | 5:00 PM to 6:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,919 | 53% | 9,200 | 42% | 11,600 | 30% | 16,200 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 7,461 | 49% | 15,200 | 42% | 17,600 | 32% | 23,200 |
| Jerome Av local | 170 St | Mt Eden Av | Weekday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,729 | 93% | 4,000 | 42% | 8,800 | 32% | 11,600 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| Broadway local | 14 St-Union Sq | 23 St | Saturday | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,021 | 95% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Pelham express | Parkchester | Hunts Point Av | Weekday | 5:30 AM to 6:30 AM | 2 ![6X](/src/mta_od_data/bullets/6X.svg) | 2.0 | 928 | 93% | 1,000 | 42% | 2,200 | 32% | 2,900 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,157 | 47% | 8,800 | 42% | 9,900 | 32% | 13,050 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| 4 Av local | Prospect Av | 4 Av-9 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,470 | 50% | 10,850 | 42% | 13,050 | 31% | 17,685 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,829 | 47% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,827 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | Saturday | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,771 | 110% | 5,239 | 42% | 13,813 | 31% | 18,877 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,446 | 50% | 10,850 | 42% | 13,050 | 31% | 17,685 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | Weekday | 6:30 AM to 7:30 AM | 6 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 5,498 | 51% | 10,800 | 42% | 13,200 | 32% | 17,400 |
| 53 St | 50 St | 7 Av | Saturday | 4:00 PM to 5:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,017 | 110% | 2,750 | 42% | 7,250 | 31% | 9,825 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,427 | 50% | 10,850 | 42% | 13,050 | 30% | 18,225 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,489 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| 8 Av express | Canal St | Chambers St | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,014 | 110% | 2,750 | 42% | 7,250 | 30% | 10,125 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,921 | 93% | 6,350 | 42% | 14,250 | 31% | 18,885 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Sunday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,906 | 81% | 3,600 | 42% | 7,000 | 32% | 9,060 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,008 | 109% | 2,750 | 41% | 7,250 | 30% | 10,125 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,648 | 48% | 7,600 | 41% | 8,800 | 31% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,466 | 43% | 12,600 | 41% | 13,200 | 31% | 17,400 |
| 8 Av local | 72 St | 81 St | Saturday | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,716 | 109% | 2,489 | 41% | 6,563 | 30% | 9,052 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,630 | 50% | 17,360 | 41% | 20,880 | 30% | 28,296 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | Weekday | 8:00 AM to 9:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 7,263 | 47% | 15,300 | 41% | 17,600 | 31% | 23,200 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Lexington Av local | 28 St | 23 St-Baruch College | Weekday | 5:15 PM to 6:15 PM | 16 ![6](/src/mta_od_data/bullets/6.svg) | 16.0 | 7,258 | 41% | 17,600 | 41% | 17,600 | 31% | 23,200 |
| Canarsie | 6 Av | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,126 | 41% | 19,720 | 41% | 19,720 | 30% | 26,724 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | Weekday | 7:00 AM to 8:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,878 | 42% | 13,900 | 41% | 14,300 | 31% | 18,850 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,813 | 52% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,976 | 108% | 2,750 | 41% | 7,250 | 29% | 10,125 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) | 13.0 | 5,862 | 49% | 11,900 | 41% | 14,300 | 31% | 18,850 |
| Pelham express | Parkchester | Hunts Point Av | Weekday | 5:45 AM to 6:45 AM | 3 ![6X](/src/mta_od_data/bullets/6X.svg) | 3.0 | 1,352 | 90% | 1,500 | 41% | 3,300 | 31% | 4,350 |
| Astoria | 36 Av | 39 Av-Dutch Kills | Weekday | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 8,029 | 42% | 19,280 | 41% | 19,600 | 32% | 25,368 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,493 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,621 | 46% | 16,500 | 41% | 18,700 | 31% | 24,650 |
| 8 Av local | 50 St | 42 St-PABT | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,597 | 107% | 5,239 | 41% | 13,813 | 30% | 18,877 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,964 | 50% | 8,000 | 40% | 9,800 | 31% | 12,684 |
| Jerome Av local | 170 St | 167 St | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 6,229 | 41% | 15,200 | 40% | 15,400 | 31% | 20,300 |
| 8 Av express | 14 St | W 4 St-Wash Sq | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,930 | 107% | 2,750 | 40% | 7,250 | 29% | 10,125 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | Weekday | 5:15 AM to 6:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 586 | 107% | 550 | 40% | 1,450 | 30% | 1,965 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | Weekday | 5:45 AM to 6:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,925 | 106% | 2,750 | 40% | 7,250 | 30% | 9,825 |
| Jerome Av local | Mt Eden Av | 176 St | Weekday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,540 | 88% | 4,000 | 40% | 8,800 | 31% | 11,600 |
| Brighton local | Church Av | Parkside Av | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,501 | 49% | 9,280 | 40% | 11,200 | 31% | 14,496 |
| Lexington Av local | 33 St | 28 St | Saturday | 12:15 PM to 1:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,416 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Broadway local | 28 St | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,716 | 90% | 6,350 | 40% | 14,250 | 30% | 18,885 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 9,252 | 43% | 21,400 | 40% | 23,100 | 30% | 30,450 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 3,963 | 47% | 8,500 | 40% | 9,900 | 30% | 13,050 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,032 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| 8 Av express | W 4 St-Wash Sq | 14 St | Weekday | 5:00 PM to 6:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,201 | 48% | 10,850 | 40% | 13,050 | 29% | 18,225 |
| Broadway-7 Av local | 79 St | 72 St | Weekday | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,698 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Broadway local | 23 St | 14 St-Union Sq | Saturday | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,219 | 88% | 7,070 | 40% | 15,650 | 30% | 20,697 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,677 | 50% | 7,360 | 40% | 9,280 | 29% | 12,576 |
| Jamaica local | Myrtle Av | Flushing Av | Weekday | 7:00 AM to 8:00 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,751 | 50% | 5,520 | 40% | 6,960 | 29% | 9,432 |
| Pelham express | Hunts Point Av | Parkchester | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,473 | 46% | 7,600 | 39% | 8,800 | 30% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | Weekday | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,203 | 50% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 9:00 AM to 10:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,198 | 50% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,826 | 104% | 1,760 | 39% | 4,640 | 29% | 6,288 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,856 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Pelham local | Cypress Av | Brook Av | Weekday | 7:00 AM to 8:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,463 | 46% | 7,600 | 39% | 8,800 | 30% | 11,600 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,488 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Brighton local | Parkside Av | Church Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,402 | 47% | 9,280 | 39% | 11,200 | 30% | 14,496 |
| Jamaica local | Marcy Av | Hewes St | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,190 | 50% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Sea Beach | 8 Av | 59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,397 | 47% | 9,280 | 39% | 11,200 | 30% | 14,496 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | Weekday | 9:00 AM to 10:00 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,180 | 41% | 12,600 | 39% | 13,200 | 30% | 17,400 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | Weekday | 5:30 PM to 6:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 7,259 | 49% | 14,900 | 39% | 18,500 | 29% | 24,834 |
| Lexington Av local | Bleecker St | Astor Pl | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,309 | 86% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,835 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,862 | 44% | 8,800 | 39% | 9,900 | 30% | 13,050 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,821 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,455 | 47% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,291 | 44% | 16,500 | 39% | 18,700 | 30% | 24,650 |
| 8 Av express | 145 St | 168 St | Weekday | 5:45 PM to 6:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,957 | 49% | 8,050 | 39% | 10,150 | 28% | 14,175 |
| 4 Av local | 4 Av-9 St | Union St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,084 | 47% | 10,850 | 39% | 13,050 | 29% | 17,685 |
| Culver local | Jay St-MetroTech | Bergen St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,203 | 43% | 14,350 | 39% | 15,950 | 29% | 21,615 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,810 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,149 | 49% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | Weekday | 6:30 AM to 7:30 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 5,117 | 47% | 11,000 | 39% | 13,200 | 29% | 17,400 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | Saturday | 3:45 PM to 4:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,710 | 75% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Eastern Pkwy express | Nevins St | Borough Hall | Weekday | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 8,932 | 42% | 21,400 | 39% | 23,100 | 29% | 30,450 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | Saturday | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,958 | 88% | 5,630 | 39% | 12,850 | 29% | 17,073 |
| Eastern Pkwy express | Atlantic Av | Nevins St | Weekday | 7:45 AM to 8:45 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 8,894 | 42% | 21,300 | 39% | 23,100 | 29% | 30,450 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | Weekday | 8:15 AM to 9:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 24.0 | 13,384 | 41% | 32,400 | 38% | 34,800 | 28% | 47,160 |
| Jamaica local | Kosciuszko St | Myrtle Av | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,568 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,581 | 38% | 19,720 | 38% | 19,720 | 28% | 26,724 |
| Jamaica local | Lorimer St | Hewes St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,013 | 46% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| SAS Phase 1 | 86 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,916 | 44% | 13,520 | 38% | 15,400 | 30% | 19,932 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,294 | 46% | 20,130 | 38% | 24,250 | 28% | 32,721 |
| 4 Av local | 25 St | Prospect Av | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,996 | 46% | 10,850 | 38% | 13,050 | 28% | 17,685 |
| Concourse express | Tremont Av | 145 St | Weekday | 5:30 AM to 6:30 AM | 1 ![D](/src/mta_od_data/bullets/D.svg) | 1.0 | 535 | 74% | 720 | 38% | 1,400 | 30% | 1,812 |
| Culver local | Carroll St | Bergen St | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,300 | 44% | 18,950 | 38% | 21,750 | 28% | 29,715 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,258 | 84% | 1,500 | 38% | 3,300 | 29% | 4,350 |
| Nassau St | Bowery | Canal St | Weekday | 9:00 AM to 10:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,087 | 48% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,265 | 38% | 16,500 | 38% | 16,500 | 29% | 21,750 |
| Jerome Av local | 176 St | Burnside Av | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,341 | 84% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | Saturday | 2:30 PM to 3:30 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 5,051 | 83% | 6,050 | 38% | 13,310 | 29% | 17,545 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Jamaica local | Flushing Av | Lorimer St | Weekday | 7:00 AM to 8:00 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,638 | 48% | 5,520 | 38% | 6,960 | 28% | 9,432 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,416 | 39% | 13,900 | 38% | 14,300 | 29% | 18,850 |
| Fulton St express | Broadway Junction | Euclid Av | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,387 | 48% | 9,200 | 38% | 11,600 | 27% | 16,200 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 25.0 | 10,377 | 39% | 26,500 | 38% | 27,500 | 29% | 36,250 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,393 | 38% | 19,280 | 38% | 19,600 | 29% | 25,368 |
| Nostrand Av | Sterling St | President St | Weekday | 7:00 AM to 8:00 AM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,804 | 45% | 13,000 | 38% | 15,400 | 29% | 20,300 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | Weekday | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,677 | 39% | 14,440 | 38% | 15,080 | 28% | 20,436 |
| Astoria | Broadway | 36 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,895 | 38% | 21,000 | 38% | 21,000 | 29% | 27,180 |
| 4 Av local | 45 St | 36 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,446 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| Eastern Pkwy local | Hoyt St | Borough Hall | Weekday | 8:00 AM to 9:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 6,601 | 43% | 15,300 | 38% | 17,600 | 28% | 23,200 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Saturday | 8:15 AM to 9:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,717 | 99% | 2,750 | 37% | 7,250 | 28% | 9,825 |
| 8 Av express | W 4 St-Wash Sq | Canal St | Saturday | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,255 | 99% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| White Plains Rd local | Jackson Av | Prospect Av | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 3,701 | 44% | 8,500 | 37% | 9,900 | 28% | 13,050 |
| Brighton express | Church Av | Newkirk Plaza | Weekday | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,792 | 47% | 8,050 | 37% | 10,150 | 27% | 14,175 |
| Eastern Pkwy local | Atlantic Av | Nevins St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 6,570 | 43% | 15,400 | 37% | 17,600 | 28% | 23,200 |
| Queens Blvd local | 36 St | Steinway St | Saturday | 10:45 PM to 11:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,868 | 98% | 4,950 | 37% | 13,050 | 28% | 17,685 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 6,959 | 42% | 16,500 | 37% | 18,700 | 28% | 24,650 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,164 | 45% | 9,280 | 37% | 11,200 | 29% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | Weekday | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,087 | 82% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| Astoria | 39 Av-Dutch Kills | 36 Av | Weekday | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,756 | 38% | 17,560 | 37% | 18,200 | 29% | 23,556 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,157 | 45% | 9,280 | 37% | 11,200 | 29% | 14,496 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,263 | 82% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,849 | 44% | 6,500 | 37% | 7,700 | 28% | 10,150 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 6:30 AM to 7:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,697 | 44% | 13,000 | 37% | 15,400 | 28% | 20,300 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,877 | 47% | 4,025 | 37% | 5,075 | 26% | 7,088 |
| 53 St | 7 Av | 50 St | Weekday | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 6,432 | 40% | 16,200 | 37% | 17,400 | 27% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | Weekday | 8:30 AM to 9:30 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,066 | 41% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| Fulton St express | Euclid Av | Broadway Junction | Weekday | 6:00 AM to 7:00 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,287 | 97% | 4,400 | 37% | 11,600 | 26% | 16,200 |
| Broadway-7 Av local | 86 St | 79 St | Sunday | 9:45 AM to 10:45 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,246 | 81% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,674 | 97% | 2,750 | 37% | 7,250 | 26% | 10,125 |
| 8 Av local | 23 St | 34 St-Penn Station | Saturday | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,092 | 97% | 5,239 | 37% | 13,813 | 27% | 18,877 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,273 | 46% | 9,200 | 37% | 11,600 | 26% | 16,200 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 6,469 | 42% | 15,300 | 37% | 17,600 | 28% | 23,200 |
| Broadway local | 49 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,228 | 82% | 6,350 | 37% | 14,250 | 28% | 18,885 |
| 8 Av local | 14 St | 23 St | Saturday | 7:00 PM to 8:00 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 5,549 | 97% | 5,737 | 37% | 15,126 | 27% | 20,688 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | Saturday | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,225 | 82% | 6,350 | 37% | 14,250 | 28% | 18,885 |
| Jamaica local | Hewes St | Lorimer St | Weekday | 5:15 PM to 6:15 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,549 | 46% | 5,520 | 37% | 6,960 | 27% | 9,432 |
| Canarsie | 14 St-Union Sq | 6 Av | Saturday | 11:15 PM to 12:15 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 2,548 | 96% | 2,640 | 37% | 6,960 | 27% | 9,432 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 402 | 45% | 900 | 37% | 1,100 | 28% | 1,450 |
| Jerome Av local | Mt Eden Av | 170 St | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 5,632 | 37% | 15,200 | 37% | 15,400 | 28% | 20,300 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,814 | 43% | 6,500 | 37% | 7,700 | 28% | 10,150 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:15 AM to 6:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 530 | 96% | 550 | 37% | 1,450 | 27% | 1,965 |
| 4 Av local | 36 St | 25 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,757 | 44% | 10,850 | 36% | 13,050 | 27% | 17,685 |
| Pelham local | E 149 St | E 143 St-St Mary's St | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,208 | 80% | 4,000 | 36% | 8,800 | 28% | 11,600 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | Saturday | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,032 | 96% | 5,239 | 36% | 13,813 | 27% | 18,877 |
| Lexington Av local | 33 St | Grand Central-42 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,000 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | Weekday | 6:30 AM to 7:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,525 | 46% | 5,520 | 36% | 6,960 | 27% | 9,432 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,772 | 44% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,296 | 43% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,340 | 38% | 11,300 | 36% | 12,100 | 27% | 15,950 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,322 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| Fulton St local | Nostrand Av | Franklin Av | Weekday | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,817 | 45% | 6,246 | 36% | 7,876 | 26% | 10,863 |
| Queens Blvd local | Steinway St | 46 St | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 4,661 | 94% | 4,950 | 36% | 13,050 | 26% | 17,685 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | Weekday | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,676 | 41% | 16,400 | 36% | 18,700 | 27% | 24,650 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,087 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | Weekday | 3:30 PM to 4:30 PM | 9 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,651 | 43% | 10,850 | 36% | 13,050 | 26% | 17,685 |
| Brighton express | Kings Hwy | Newkirk Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,134 | 45% | 9,200 | 36% | 11,600 | 26% | 16,200 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | Saturday | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,915 | 78% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| Jamaica local | Lorimer St | Flushing Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,650 | 94% | 1,760 | 36% | 4,640 | 26% | 6,288 |
| Pelham local | Longwood Av | E 149 St | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,129 | 78% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Fulton St local | Franklin Av | Nostrand Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,569 | 93% | 2,750 | 35% | 7,250 | 25% | 10,125 |
| Jamaica local | Flushing Av | Myrtle Av | Weekday | 5:15 PM to 6:15 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,465 | 45% | 5,520 | 35% | 6,960 | 26% | 9,432 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | Saturday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,119 | 93% | 5,500 | 35% | 14,500 | 26% | 19,650 |
| Concourse local | 145 St | 155 St | Weekday | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,069 | 44% | 6,900 | 35% | 8,700 | 25% | 12,150 |
| Lexington Av local | 28 St | 33 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,876 | 78% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,186 | 35% | 11,880 | 35% | 11,880 | 27% | 15,660 |
| Jamaica local | Gates Av | Kosciuszko St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,674 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Queens Blvd local | 46 St | Northern Blvd | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,091 | 93% | 5,500 | 35% | 14,500 | 26% | 19,650 |
| Brighton local | Church Av | Beverley Rd | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,437 | 43% | 8,000 | 35% | 9,800 | 27% | 12,684 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,923 | 42% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 6:30 AM to 7:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,623 | 37% | 12,600 | 35% | 13,200 | 27% | 17,400 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,695 | 41% | 6,500 | 35% | 7,700 | 27% | 10,150 |
| 8 Av local | Canal St | Chambers St | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,297 | 92% | 2,489 | 35% | 6,563 | 25% | 9,052 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 6,147 | 40% | 15,300 | 35% | 17,600 | 26% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,454 | 39% | 8,800 | 35% | 9,900 | 26% | 13,050 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | Saturday | 5:30 PM to 6:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,525 | 92% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,732 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | Weekday | 8:45 AM to 9:45 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,734 | 44% | 6,246 | 35% | 7,876 | 25% | 10,863 |
| Broadway-7 Av local | 23 St | 28 St | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,818 | 76% | 5,000 | 35% | 11,000 | 26% | 14,500 |
| Pelham local | Hunts Point Av | Longwood Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,051 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| Broadway-7 Av local | 96 St | 86 St | Sunday | 10:00 AM to 11:00 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,047 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 11,206 | 37% | 30,487 | 35% | 32,388 | 25% | 45,073 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 501 | 44% | 1,150 | 35% | 1,450 | 26% | 1,965 |
| Lexington Av local | 23 St-Baruch College | 28 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,800 | 76% | 5,000 | 35% | 11,000 | 26% | 14,500 |
| Brighton local | Beverley Rd | Church Av | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,348 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | Sunday | 6:30 PM to 7:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,657 | 76% | 3,500 | 35% | 7,700 | 26% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,413 | 39% | 8,800 | 34% | 9,900 | 26% | 13,050 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,857 | 42% | 9,280 | 34% | 11,200 | 27% | 14,496 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,496 | 91% | 1,650 | 34% | 4,350 | 25% | 5,895 |
| Nostrand Av | Winthrop St | Sterling St | Weekday | 6:45 AM to 7:45 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,540 | 42% | 10,800 | 34% | 13,200 | 26% | 17,400 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | Weekday | 5:45 PM to 6:45 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,368 | 42% | 8,000 | 34% | 9,800 | 27% | 12,684 |
| Queens Blvd local | Northern Blvd | 65 St | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,980 | 91% | 5,500 | 34% | 14,500 | 25% | 19,650 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 6:30 PM to 7:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 6,036 | 75% | 8,000 | 34% | 17,600 | 26% | 23,200 |
| White Plains Rd local | Prospect Av | Intervale Av | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,524 | 40% | 11,200 | 34% | 13,200 | 26% | 17,400 |
| SAS Phase 1 | 72 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,797 | 40% | 11,960 | 34% | 14,000 | 26% | 18,120 |
| 4 Av local | Atlantic Av | Union St | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,470 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,880 | 77% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,013 | 40% | 7,600 | 34% | 8,800 | 26% | 11,600 |
| 8 Av local | Chambers St | Canal St | Sunday | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,246 | 90% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,351 | 42% | 8,000 | 34% | 9,800 | 26% | 12,684 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Weekday | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,969 | 43% | 6,900 | 34% | 8,700 | 24% | 12,150 |
| Jerome Av local | 176 St | Mt Eden Av | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 5,255 | 35% | 15,200 | 34% | 15,400 | 26% | 20,300 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,876 | 75% | 2,500 | 34% | 5,500 | 26% | 7,250 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,763 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,757 | 90% | 3,080 | 34% | 8,120 | 25% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | Weekday | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,732 | 75% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 6,336 | 38% | 16,500 | 34% | 18,700 | 26% | 24,650 |
| White Plains Rd local | E 180 St | Bronx Park East | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,608 | 40% | 6,500 | 34% | 7,700 | 26% | 10,150 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,902 | 89% | 5,500 | 34% | 14,500 | 25% | 19,650 |
| Broadway local | Times Sq-42 St | 49 St | Saturday | 6:45 PM to 7:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,778 | 75% | 6,350 | 34% | 14,250 | 25% | 18,885 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,179 | 40% | 5,425 | 33% | 6,525 | 24% | 9,112 |
| White Plains Rd local | Intervale Av | Simpson St | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 5,507 | 39% | 14,100 | 33% | 16,500 | 25% | 21,750 |
| Lexington Av local | 86 St | 96 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,874 | 33% | 17,600 | 33% | 17,600 | 25% | 23,200 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,095 | 42% | 7,360 | 33% | 9,280 | 25% | 12,576 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,331 | 65% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,085 | 42% | 7,360 | 33% | 9,280 | 25% | 12,576 |
| Lexington Av local | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,946 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| White Plains Rd local | Prospect Av | Jackson Av | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,016 | 36% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,741 | 73% | 6,500 | 33% | 14,300 | 25% | 18,850 |
| Broadway-7 Av local | 28 St | 23 St | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,723 | 73% | 6,500 | 33% | 14,300 | 25% | 18,850 |
| 8 Av express | 125 St | 145 St | Weekday | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,236 | 40% | 8,000 | 33% | 9,800 | 26% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,694 | 40% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| Queens Blvd local | 36 St | Queens Plaza | Weekday | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 4.0 | 1,813 | 87% | 2,090 | 33% | 5,510 | 24% | 7,467 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,768 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| 8 Av local | 81 St | 86 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,383 | 87% | 2,750 | 33% | 7,250 | 24% | 10,125 |
| 4 Av local | 4 Av-9 St | Prospect Av | Weekday | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,806 | 41% | 9,200 | 33% | 11,600 | 24% | 15,720 |
| 8 Av local | 23 St | 14 St | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,527 | 86% | 5,239 | 33% | 13,813 | 24% | 18,877 |
| Flushing express | Junction Blvd | 61 St-Woodside | Weekday | 7:45 AM to 8:45 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 5,545 | 33% | 16,720 | 33% | 16,940 | 25% | 22,330 |
| Queens Blvd local | Queens Plaza | 36 St | Saturday | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,371 | 86% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| 8 Av local | 145 St | 135 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,314 | 41% | 8,050 | 33% | 10,150 | 23% | 14,175 |
| Lexington Av local | 77 St | 86 St | Sunday | 11:00 PM to 12:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,436 | 72% | 2,000 | 33% | 4,400 | 25% | 5,800 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,654 | 39% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| Dyre Av | Morris Park | E 180 St | Weekday | 6:45 AM to 7:45 AM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,795 | 40% | 4,500 | 33% | 5,500 | 25% | 7,250 |
| Lexington Av local | 96 St | 103 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 5,378 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | Weekday | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,563 | 41% | 6,246 | 33% | 7,876 | 24% | 10,863 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,007 | 33% | 15,200 | 33% | 15,400 | 25% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | Saturday | 2:30 PM to 3:30 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,323 | 71% | 6,050 | 32% | 13,310 | 25% | 17,545 |
| Brighton local | Beverley Rd | Cortelyou Rd | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,178 | 40% | 8,000 | 32% | 9,800 | 25% | 12,684 |
| Astoria | 36 Av | Broadway | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,356 | 33% | 19,280 | 32% | 19,600 | 25% | 25,368 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 4:15 PM to 5:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,761 | 41% | 9,200 | 32% | 11,600 | 24% | 15,720 |
| Culver local | Smith-9 Sts | Carroll St | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 7,284 | 36% | 20,225 | 32% | 22,475 | 24% | 30,668 |
| Lexington Av local | 103 St | 110 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,702 | 32% | 17,600 | 32% | 17,600 | 25% | 23,200 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,618 | 39% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| 8 Av local | 34 St-Penn Station | 23 St | Saturday | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,460 | 85% | 5,239 | 32% | 13,813 | 24% | 18,877 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | Weekday | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,615 | 39% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 6:00 PM to 7:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,617 | 41% | 6,440 | 32% | 8,120 | 24% | 11,004 |
| Culver local | 4 Av-9 St | Smith-9 Sts | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,993 | 37% | 18,950 | 32% | 21,750 | 24% | 29,715 |
| Broadway local | Prince St | 8 St-NYU | Saturday | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,579 | 72% | 6,350 | 32% | 14,250 | 24% | 18,885 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,241 | 34% | 12,600 | 32% | 13,200 | 24% | 17,400 |
| Broadway-7 Av local | 18 St | 23 St | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,528 | 71% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| Jamaica local | Myrtle Av | Kosciuszko St | Weekday | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,595 | 84% | 3,080 | 32% | 8,120 | 24% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,594 | 40% | 6,440 | 32% | 8,120 | 24% | 11,004 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,236 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,966 | 36% | 16,500 | 32% | 18,700 | 24% | 24,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,308 | 35% | 17,800 | 32% | 19,800 | 24% | 26,100 |
| Jamaica local | Halsey St | Gates Av | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,326 | 38% | 8,680 | 32% | 10,440 | 24% | 14,148 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,567 | 38% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,444 | 38% | 6,500 | 32% | 7,700 | 24% | 10,150 |
| 4 Av local | 53 St | 45 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,137 | 38% | 10,850 | 32% | 13,050 | 23% | 17,685 |
| Jerome Av local | Burnside Av | 183 St | Weekday | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 3,138 | 70% | 4,500 | 32% | 9,900 | 24% | 13,050 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 6:45 AM to 7:45 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 5,508 | 34% | 16,200 | 32% | 17,400 | 23% | 24,300 |
| Brighton express | Newkirk Plaza | Kings Hwy | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,212 | 40% | 8,050 | 32% | 10,150 | 23% | 14,175 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 5,562 | 36% | 15,300 | 32% | 17,600 | 24% | 23,200 |
| Fulton St local | Ralph Av | Utica Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,833 | 83% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,909 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Broadway local | 57 St-7 Av | 49 St | Saturday | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,499 | 71% | 6,350 | 32% | 14,250 | 24% | 18,885 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,926 | 40% | 7,360 | 32% | 9,280 | 23% | 12,576 |
| Pelham local | Whitlock Av | Hunts Point Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,768 | 69% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| Brighton local | Cortelyou Rd | Beverley Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,960 | 37% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| White Plains Rd local | Simpson St | Freeman St | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,803 | 38% | 10,100 | 31% | 12,100 | 24% | 15,950 |
| Lexington Av local | 103 St | 96 St | Weekday | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,764 | 69% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| 8 Av local | 86 St | 81 St | Saturday | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,061 | 83% | 2,489 | 31% | 6,563 | 23% | 9,052 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:45 PM to 6:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,642 | 40% | 9,200 | 31% | 11,600 | 22% | 16,200 |
| 8 Av local | 86 St | 96 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,272 | 83% | 2,750 | 31% | 7,250 | 22% | 10,125 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 4:30 PM to 5:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,067 | 38% | 5,400 | 31% | 6,600 | 24% | 8,700 |
| 4 Av local | Union St | 4 Av-9 St | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,084 | 38% | 10,850 | 31% | 13,050 | 23% | 17,685 |
| Eastern Pkwy express | Nevins St | Atlantic Av | Weekday | 6:15 PM to 7:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,507 | 69% | 8,000 | 31% | 17,600 | 24% | 23,200 |
| Lexington Av local | 110 St | 116 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 5,159 | 31% | 16,500 | 31% | 16,500 | 24% | 21,750 |
| Culver local | Bergen St | Carroll St | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,341 | 37% | 17,100 | 31% | 20,300 | 23% | 27,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | Weekday | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,430 | 69% | 5,000 | 31% | 11,000 | 24% | 14,500 |
| Nostrand Av | President St | Sterling St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,712 | 68% | 2,500 | 31% | 5,500 | 24% | 7,250 |
| Eastern Pkwy express | Borough Hall | Nevins St | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,503 | 34% | 18,900 | 31% | 20,900 | 24% | 27,550 |
| Eastern Pkwy local | Bergen St | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,812 | 35% | 16,500 | 31% | 18,700 | 24% | 24,650 |
| White Plains Rd local | Intervale Av | Prospect Av | Weekday | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,418 | 34% | 10,000 | 31% | 11,000 | 24% | 14,500 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,390 | 37% | 6,500 | 31% | 7,700 | 24% | 10,150 |
| Queens Blvd local | Steinway St | 36 St | Weekday | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 2,607 | 82% | 3,190 | 31% | 8,410 | 23% | 11,397 |
| Broadway-7 Av local | 14 St | 18 St | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,404 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Jerome Av local | Burnside Av | 176 St | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 4,758 | 31% | 15,200 | 31% | 15,400 | 23% | 20,300 |
| Pelham local | Brook Av | Cypress Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,718 | 36% | 7,600 | 31% | 8,800 | 23% | 11,600 |
| Lexington Av local | 110 St | 103 St | Weekday | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,716 | 68% | 4,000 | 31% | 8,800 | 23% | 11,600 |
| 4 Av local | 36 St | 45 St | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,026 | 37% | 10,850 | 31% | 13,050 | 23% | 17,685 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,564 | 39% | 9,200 | 31% | 11,600 | 22% | 16,200 |
| Pelham local | Elder Av | Whitlock Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,700 | 67% | 4,000 | 31% | 8,800 | 23% | 11,600 |
| Lexington Av local | Astor Pl | Bleecker St | Saturday | 1:15 PM to 2:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,372 | 67% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | Saturday | 8:15 AM to 9:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,222 | 81% | 2,750 | 31% | 7,250 | 23% | 9,825 |
| Eastern Pkwy local | Borough Hall | Hoyt St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,068 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,222 | 81% | 2,750 | 31% | 7,250 | 22% | 10,125 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,358 | 34% | 10,000 | 31% | 11,000 | 23% | 14,500 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,359 | 67% | 6,500 | 30% | 14,300 | 23% | 18,850 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | Weekday | 4:30 PM to 5:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,010 | 37% | 5,400 | 30% | 6,600 | 23% | 8,700 |
| Nostrand Av | Church Av | Winthrop St | Weekday | 6:45 AM to 7:45 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,008 | 37% | 10,800 | 30% | 13,200 | 23% | 17,400 |
| Fulton St local | Rockaway Av | Ralph Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,759 | 80% | 2,200 | 30% | 5,800 | 22% | 8,100 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,272 | 33% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 7:45 AM to 8:45 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 7,663 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Fulton St local | Utica Av | Kingston-Throop Avs | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,756 | 80% | 2,200 | 30% | 5,800 | 22% | 8,100 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | Weekday | 5:00 AM to 6:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,948 | 80% | 4,950 | 30% | 13,050 | 22% | 17,685 |
| 8 Av local | W 4 St-Wash Sq | 14 St | Saturday | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,170 | 80% | 5,239 | 30% | 13,813 | 22% | 18,877 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,450 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| White Plains Rd local | Freeman St | 174 St | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,640 | 36% | 13,000 | 30% | 15,400 | 23% | 20,300 |
| Nassau St | Canal St | Bowery | Saturday | 6:30 PM to 7:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,097 | 79% | 2,640 | 30% | 6,960 | 22% | 9,432 |
| 8 Av local | 96 St | 103 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,180 | 79% | 2,750 | 30% | 7,250 | 22% | 10,125 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 4:15 PM to 5:15 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,645 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Nassau St | Bowery | Delancey St-Essex St | Saturday | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,394 | 79% | 1,760 | 30% | 4,640 | 22% | 6,288 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | Saturday | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,277 | 67% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,436 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Broadway-7 Av local | 23 St | 18 St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,955 | 66% | 6,000 | 30% | 13,200 | 23% | 17,400 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | Weekday | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 5,270 | 35% | 15,200 | 30% | 17,600 | 23% | 23,200 |
| 4 Av local | Prospect Av | 25 St | Weekday | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,471 | 38% | 9,200 | 30% | 11,600 | 22% | 15,720 |
| Pelham local | E 143 St-St Mary's St | E 149 St | Weekday | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,632 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Lexington Av local | 116 St | 125 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 4,930 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Concourse local | 161 St-Yankee Stadium | 167 St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,079 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | Weekday | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 4,811 | 30% | 15,920 | 30% | 16,240 | 22% | 22,008 |
| Eastern Pkwy local | Nevins St | Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,532 | 34% | 16,500 | 30% | 18,700 | 22% | 24,650 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,854 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | Weekday | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,273 | 35% | 6,500 | 30% | 7,700 | 22% | 10,150 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | Weekday | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,396 | 37% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Concourse local | 167 St | 161 St-Yankee Stadium | Weekday | 7:00 AM to 8:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,565 | 37% | 6,900 | 29% | 8,700 | 21% | 12,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,270 | 35% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| White Plains Rd local | Simpson St | Intervale Av | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,296 | 65% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| Lexington Av local | 116 St | 110 St | Weekday | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,585 | 65% | 4,000 | 29% | 8,800 | 22% | 11,600 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,125 | 77% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,019 | 77% | 1,320 | 29% | 3,480 | 22% | 4,716 |
| Sea Beach | 18 Av | New Utrecht Av | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,866 | 36% | 8,000 | 29% | 9,800 | 23% | 12,684 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | Saturday | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,152 | 65% | 6,350 | 29% | 14,250 | 22% | 18,885 |
| Broadway local | 8 St-NYU | Prince St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,145 | 65% | 6,350 | 29% | 14,250 | 22% | 18,885 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,051 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,104 | 77% | 2,750 | 29% | 7,250 | 21% | 9,825 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,187 | 33% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | Weekday | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,343 | 32% | 20,000 | 29% | 22,000 | 22% | 29,000 |
| Astoria | 30 Av | Broadway | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,046 | 29% | 21,000 | 29% | 21,000 | 22% | 27,180 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | Saturday | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,101 | 65% | 6,350 | 29% | 14,250 | 22% | 18,885 |
| Fulton St local | Broadway Junction | Rockaway Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,666 | 76% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | Weekday | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,217 | 35% | 9,280 | 29% | 11,200 | 22% | 14,496 |
| Culver local | 7 Av | 4 Av-9 St | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 6,652 | 32% | 20,800 | 29% | 23,200 | 21% | 31,680 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,359 | 32% | 16,500 | 29% | 18,700 | 22% | 24,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | Weekday | 6:00 AM to 7:00 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,730 | 75% | 4,950 | 29% | 13,050 | 20% | 18,225 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,319 | 36% | 6,440 | 29% | 8,120 | 21% | 11,004 |
| 4 Av local | 25 St | 36 St | Weekday | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,308 | 36% | 9,200 | 29% | 11,600 | 21% | 15,720 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | Weekday | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 3,447 | 31% | 11,300 | 28% | 12,100 | 22% | 15,950 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 991 | 75% | 1,320 | 28% | 3,480 | 21% | 4,716 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 4,540 | 32% | 14,350 | 28% | 15,950 | 21% | 21,615 |
| 8 Av local | 103 St | 110 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,064 | 75% | 2,750 | 28% | 7,250 | 20% | 10,125 |
| Concourse express | Fordham Rd | Tremont Av | Weekday | 5:30 AM to 6:30 AM | 1 ![D](/src/mta_od_data/bullets/D.svg) | 1.0 | 398 | 55% | 720 | 28% | 1,400 | 22% | 1,812 |
| Concourse express | Fordham Rd | Tremont Av | Weekday | 7:00 AM to 8:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,386 | 36% | 6,720 | 28% | 8,400 | 22% | 10,872 |
| Queens Blvd local | 46 St | Steinway St | Weekday | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,801 | 75% | 3,740 | 28% | 9,860 | 21% | 13,362 |
| Culver express | 7 Av | Church Av | Weekday | 5:30 PM to 6:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 411 | 36% | 1,150 | 28% | 1,450 | 21% | 1,965 |
| Lexington Av local | 125 St | 116 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,919 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,179 | 34% | 6,500 | 28% | 7,700 | 21% | 10,150 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,025 | 63% | 6,350 | 28% | 14,250 | 21% | 18,885 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,292 | 36% | 6,440 | 28% | 8,120 | 21% | 11,004 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,275 | 36% | 9,200 | 28% | 11,600 | 20% | 16,200 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | Weekday | 4:00 PM to 5:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,269 | 36% | 9,200 | 28% | 11,600 | 20% | 16,200 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,752 | 34% | 8,000 | 28% | 9,800 | 22% | 12,684 |
| Flushing express | Mets-Willets Point | Junction Blvd | Weekday | 7:45 AM to 8:45 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 4,412 | 29% | 15,290 | 28% | 15,730 | 21% | 20,735 |
| Fulton St local | Kingston-Throop Avs | Utica Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,029 | 74% | 2,750 | 28% | 7,250 | 20% | 10,125 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,130 | 34% | 9,280 | 28% | 11,200 | 22% | 14,496 |
| Eastern Pkwy local | Atlantic Av | Bergen St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,221 | 32% | 16,500 | 28% | 18,700 | 21% | 24,650 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 4,589 | 33% | 14,100 | 28% | 16,500 | 21% | 21,750 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,721 | 34% | 8,000 | 28% | 9,800 | 21% | 12,684 |
| Queens Blvd local | Northern Blvd | 46 St | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 2,411 | 73% | 3,300 | 28% | 8,700 | 20% | 11,790 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | Weekday | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 4,877 | 32% | 15,200 | 28% | 17,600 | 21% | 23,200 |
| Broadway-7 Av local | 18 St | 14 St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,657 | 61% | 6,000 | 28% | 13,200 | 21% | 17,400 |
| Jerome Av local | 183 St | Fordham Rd | Weekday | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,740 | 61% | 4,500 | 28% | 9,900 | 21% | 13,050 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,245 | 35% | 6,440 | 28% | 8,120 | 20% | 11,004 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | Saturday | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,999 | 73% | 5,500 | 28% | 14,500 | 20% | 19,650 |
| Lexington Av local | Spring St | Bleecker St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,027 | 61% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| Dyre Av | Pelham Pkwy | Morris Park | Weekday | 6:45 AM to 7:45 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,813 | 34% | 5,400 | 27% | 6,600 | 21% | 8,700 |
| Nassau St | Canal St | Chambers St | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,182 | 32% | 10,000 | 27% | 11,600 | 20% | 15,720 |
| Jamaica local | Chauncey St | Halsey St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,858 | 33% | 8,680 | 27% | 10,440 | 20% | 14,148 |
| Broadway local | 49 St | 57 St-7 Av | Saturday | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,899 | 61% | 6,350 | 27% | 14,250 | 21% | 18,885 |
| Nostrand Av | Sterling St | Winthrop St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,505 | 60% | 2,500 | 27% | 5,500 | 21% | 7,250 |
| White Plains Rd local | Freeman St | Simpson St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,203 | 60% | 2,000 | 27% | 4,400 | 21% | 5,800 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,963 | 32% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,219 | 34% | 6,440 | 27% | 8,120 | 20% | 11,004 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,502 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | Weekday | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 6,884 | 29% | 23,900 | 27% | 25,300 | 21% | 33,350 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,545 | 33% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| Fulton St local | Liberty Av | Broadway Junction | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,571 | 71% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Jamaica local | Kosciuszko St | Gates Av | Weekday | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,509 | 34% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 931 | 71% | 1,320 | 27% | 3,480 | 20% | 4,716 |
| Queens Blvd local | 65 St | Northern Blvd | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 2,326 | 70% | 3,300 | 27% | 8,700 | 20% | 11,790 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,997 | 30% | 16,400 | 27% | 18,700 | 20% | 24,650 |
| Pelham local | E 149 St | Longwood Av | Weekday | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,348 | 31% | 7,600 | 27% | 8,800 | 20% | 11,600 |
| 8 Av local | 96 St | 86 St | Saturday | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,749 | 70% | 2,489 | 27% | 6,563 | 19% | 9,052 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,982 | 32% | 9,280 | 27% | 11,200 | 21% | 14,496 |
| 4 Av local | 45 St | 53 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,475 | 32% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,211 | 28% | 11,300 | 27% | 12,100 | 20% | 15,950 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,331 | 31% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | Weekday | 4:15 PM to 5:15 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 3,677 | 28% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| Culver local | Carroll St | Smith-9 Sts | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,551 | 30% | 18,375 | 26% | 21,025 | 19% | 28,702 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | Weekday | 4:30 PM to 5:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,733 | 32% | 5,400 | 26% | 6,600 | 20% | 8,700 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,886 | 29% | 10,000 | 26% | 11,000 | 20% | 14,500 |
| Sea Beach | New Utrecht Av | 18 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,306 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Jamaica local | Broadway Junction | Chauncey St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,738 | 32% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| 8 Av local | 110 St | 116 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,900 | 69% | 2,750 | 26% | 7,250 | 19% | 10,125 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 4,319 | 31% | 14,100 | 26% | 16,500 | 20% | 21,750 |
| Fulton St local | Van Siclen Av | Liberty Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,517 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,793 | 69% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| 4 Av local | 59 St | 53 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,778 | 32% | 11,970 | 26% | 14,450 | 19% | 19,497 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | Weekday | 6:30 AM to 7:30 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 3,451 | 32% | 10,800 | 26% | 13,200 | 20% | 17,400 |
| Myrtle Av | Knickerbocker Av | Central Av | Weekday | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,123 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 2,274 | 69% | 3,300 | 26% | 8,700 | 19% | 11,790 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Sunday | 1:15 PM to 2:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,530 | 57% | 4,400 | 26% | 9,680 | 20% | 12,760 |
| Jerome Av local | 183 St | Burnside Av | Weekday | 8:15 AM to 9:15 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 2,871 | 29% | 10,000 | 26% | 11,000 | 20% | 14,500 |
| 8 Av local | 14 St | W 4 St-Wash Sq | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,604 | 69% | 5,239 | 26% | 13,813 | 19% | 18,877 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,024 | 28% | 21,300 | 26% | 23,100 | 20% | 30,450 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,287 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| White Plains Rd local | 174 St | Freeman St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,142 | 57% | 2,000 | 26% | 4,400 | 20% | 5,800 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | Weekday | 5:30 AM to 6:30 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,632 | 68% | 3,850 | 26% | 10,150 | 19% | 14,175 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 3:30 PM to 4:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 543 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| 8 Av local | W 4 St-Wash Sq | Spring St | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,358 | 68% | 4,950 | 26% | 13,050 | 19% | 17,985 |
| Concourse local | 167 St | 170 St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,793 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 4,506 | 30% | 15,200 | 26% | 17,600 | 19% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | Weekday | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,816 | 28% | 10,000 | 26% | 11,000 | 19% | 14,500 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 4:15 PM to 5:15 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,596 | 32% | 8,050 | 26% | 10,150 | 19% | 13,755 |
| Sea Beach | 20 Av | 18 Av | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,505 | 31% | 8,000 | 26% | 9,800 | 20% | 12,684 |
| Pelham local | Longwood Av | Hunts Point Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,249 | 30% | 7,600 | 26% | 8,800 | 19% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,368 | 32% | 7,360 | 26% | 9,280 | 19% | 12,576 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,069 | 32% | 6,440 | 25% | 8,120 | 19% | 11,004 |
| Culver local | Smith-9 Sts | 4 Av-9 St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,535 | 29% | 18,950 | 25% | 21,750 | 19% | 29,715 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | Weekday | 4:00 PM to 5:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,951 | 32% | 9,200 | 25% | 11,600 | 18% | 16,200 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | Saturday | 4:00 PM to 5:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,842 | 67% | 2,750 | 25% | 7,250 | 19% | 9,825 |
| Pelham local | Morrison Av-Soundview | Elder Av | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,510 | 56% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,949 | 30% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 4:00 PM to 5:00 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 5,205 | 25% | 20,570 | 25% | 20,570 | 19% | 27,115 |
| Brighton local | Newkirk Plaza | Avenue H | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,475 | 31% | 8,000 | 25% | 9,800 | 20% | 12,684 |
| Myrtle Av | Forest Av | Seneca Av | Weekday | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,034 | 32% | 6,440 | 25% | 8,120 | 18% | 11,004 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,923 | 30% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| 8 Av local | 116 St | 125 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,808 | 66% | 2,750 | 25% | 7,250 | 18% | 10,125 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,313 | 31% | 7,360 | 25% | 9,280 | 18% | 12,576 |
| Astoria | Broadway | 30 Av | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 4,879 | 25% | 19,280 | 25% | 19,600 | 19% | 25,368 |
| 8 Av local | Spring St | Canal St | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,245 | 66% | 4,950 | 25% | 13,050 | 18% | 17,985 |
| 8 Av local | 135 St | 145 St | Weekday | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,157 | 31% | 6,900 | 25% | 8,700 | 18% | 12,150 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | Weekday | 5:15 AM to 6:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 2,710 | 54% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| Jamaica local | Gates Av | Halsey St | Weekday | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,278 | 31% | 7,360 | 25% | 9,280 | 18% | 12,576 |
| Canarsie | Wilson Av | Halsey St | Weekday | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,982 | 25% | 15,920 | 25% | 16,240 | 18% | 22,008 |
| Concourse local | 170 St | 167 St | Saturday | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,714 | 48% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | Weekday | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,124 | 64% | 3,300 | 24% | 8,700 | 17% | 12,150 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,982 | 31% | 6,440 | 24% | 8,120 | 18% | 11,004 |
| 8 Av local | 135 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,392 | 31% | 14,296 | 24% | 18,026 | 18% | 25,038 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 848 | 64% | 1,320 | 24% | 3,480 | 18% | 4,716 |
| White Plains Rd local | Bronx Park East | E 180 St | Weekday | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,401 | 27% | 8,800 | 24% | 9,900 | 18% | 13,050 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,062 | 53% | 2,000 | 24% | 4,400 | 18% | 5,800 |
| Canarsie | 8 Av | 6 Av | Weekday | 5:00 PM to 6:00 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,454 | 24% | 18,560 | 24% | 18,560 | 18% | 25,152 |
| Brighton local | Avenue H | Newkirk Plaza | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,687 | 29% | 9,280 | 24% | 11,200 | 19% | 14,496 |
| 8 Av local | 103 St | 96 St | Sunday | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,561 | 63% | 2,489 | 24% | 6,563 | 17% | 9,052 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | Weekday | 6:45 AM to 7:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,377 | 30% | 4,600 | 24% | 5,800 | 17% | 8,100 |
| Brighton local | Avenue H | Avenue J | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,322 | 29% | 8,000 | 24% | 9,800 | 18% | 12,684 |
| 8 Av local | Spring St | W 4 St-Wash Sq | Saturday | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,272 | 62% | 5,239 | 24% | 13,813 | 17% | 18,877 |
| Myrtle Av | Central Av | Knickerbocker Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,921 | 30% | 6,440 | 24% | 8,120 | 17% | 11,004 |
| 8 Av local | 125 St | 135 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,714 | 62% | 2,750 | 24% | 7,250 | 17% | 10,125 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,820 | 28% | 6,500 | 24% | 7,700 | 18% | 10,150 |
| Franklin Av Shuttle | Franklin Av | Park Pl | Weekday | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 493 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,627 | 29% | 5,520 | 23% | 6,960 | 17% | 9,432 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,725 | 26% | 14,350 | 23% | 15,950 | 17% | 21,615 |
| Sea Beach | 18 Av | 20 Av | Weekday | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,284 | 29% | 8,000 | 23% | 9,800 | 18% | 12,684 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,621 | 29% | 5,520 | 23% | 6,960 | 17% | 9,432 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | Weekday | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,027 | 28% | 10,850 | 23% | 13,050 | 17% | 18,225 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | Weekday | 7:45 AM to 8:45 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 487 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Nostrand Av | Beverly Rd | Church Av | Weekday | 7:00 AM to 8:00 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 3,818 | 27% | 14,100 | 23% | 16,500 | 18% | 21,750 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | Weekday | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,869 | 29% | 6,440 | 23% | 8,120 | 17% | 11,004 |
| Concourse local | 170 St | 174-175 Sts | Saturday | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,600 | 44% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Fulton St local | Utica Av | Ralph Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,656 | 60% | 2,750 | 23% | 7,250 | 16% | 10,125 |
| Culver local | 15 St-Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,967 | 26% | 18,950 | 23% | 21,750 | 17% | 29,715 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | Saturday | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,762 | 50% | 5,500 | 23% | 12,100 | 17% | 15,950 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,847 | 29% | 6,440 | 23% | 8,120 | 17% | 11,004 |
| Nostrand Av | Winthrop St | Church Av | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,250 | 50% | 2,500 | 23% | 5,500 | 17% | 7,250 |
| 8 Av local | 135 St | 145 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,647 | 60% | 2,750 | 23% | 7,250 | 16% | 10,125 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,962 | 27% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,495 | 25% | 10,000 | 23% | 11,000 | 17% | 14,500 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | Weekday | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,244 | 25% | 8,800 | 23% | 9,900 | 17% | 13,050 |
| Jerome Av local | Fordham Rd | 183 St | Weekday | 8:15 AM to 9:15 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 2,492 | 25% | 10,000 | 23% | 11,000 | 17% | 14,500 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | Weekday | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,955 | 27% | 10,850 | 23% | 13,050 | 16% | 18,225 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,196 | 23% | 18,560 | 23% | 18,560 | 17% | 25,152 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,531 | 27% | 9,280 | 23% | 11,200 | 17% | 14,496 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | Weekday | 6:45 AM to 7:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 654 | 28% | 2,300 | 23% | 2,900 | 17% | 3,930 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 980 | 28% | 3,450 | 23% | 4,350 | 17% | 5,895 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 784 | 59% | 1,320 | 23% | 3,480 | 17% | 4,716 |
| Brighton local | Avenue J | Avenue H | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,521 | 27% | 9,280 | 23% | 11,200 | 17% | 14,496 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,668 | 22% | 11,880 | 22% | 11,880 | 17% | 15,660 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | Weekday | 5:30 PM to 6:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 1,563 | 28% | 5,520 | 22% | 6,960 | 17% | 9,432 |
| 4 Av local | 53 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,928 | 27% | 10,850 | 22% | 13,050 | 17% | 17,685 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 987 | 49% | 2,000 | 22% | 4,400 | 17% | 5,800 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,241 | 59% | 5,500 | 22% | 14,500 | 16% | 19,650 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,813 | 28% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Queens Blvd local | Sutphin Blvd | Briarwood | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,292 | 59% | 2,200 | 22% | 5,800 | 16% | 7,860 |
| Sea Beach | Bay Pkwy | 20 Av | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,174 | 27% | 8,000 | 22% | 9,800 | 17% | 12,684 |
| Lexington Av local | Bleecker St | Spring St | Saturday | 1:45 PM to 2:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,437 | 49% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | Saturday | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,604 | 58% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Canarsie | Halsey St | Wilson Av | Weekday | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 3,335 | 23% | 14,440 | 22% | 15,080 | 16% | 20,436 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | Weekday | 4:00 PM to 5:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,919 | 23% | 12,600 | 22% | 13,200 | 17% | 17,400 |
| Concourse local | 174-175 Sts | 170 St | Saturday | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,548 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Pelham local | Hunts Point Av | Whitlock Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,945 | 26% | 7,600 | 22% | 8,800 | 17% | 11,600 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | Saturday | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,664 | 48% | 5,500 | 22% | 12,100 | 17% | 15,950 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,936 | 48% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Jamaica local | Halsey St | Chauncey St | Weekday | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,782 | 28% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,520 | 28% | 5,520 | 22% | 6,960 | 16% | 9,432 |
| Brighton local | Avenue J | Avenue M | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,133 | 27% | 8,000 | 22% | 9,800 | 17% | 12,684 |
| Culver local | 4 Av-9 St | 7 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 4,414 | 26% | 17,100 | 22% | 20,300 | 16% | 27,750 |
| Dyre Av | E 180 St | Morris Park | Weekday | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,672 | 26% | 6,500 | 22% | 7,700 | 16% | 10,150 |
| Jamaica local | Chauncey St | Broadway Junction | Weekday | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,758 | 27% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| White Plains Rd local | Allerton Av | Burke Av | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,666 | 26% | 6,500 | 22% | 7,700 | 16% | 10,150 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,014 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,118 | 26% | 8,000 | 22% | 9,800 | 17% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,377 | 24% | 10,000 | 22% | 11,000 | 16% | 14,500 |
| Broadway-7 Av local | Canal St | Houston St | Saturday | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,375 | 47% | 5,000 | 22% | 11,000 | 16% | 14,500 |
| Concourse express | Tremont Av | Fordham Rd | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,111 | 26% | 8,000 | 22% | 9,800 | 17% | 12,684 |
| Nassau St | Chambers St | Canal St | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 1,746 | 27% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | Weekday | 6:45 AM to 7:45 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,414 | 26% | 5,400 | 21% | 6,600 | 16% | 8,700 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,791 | 26% | 10,850 | 21% | 13,050 | 16% | 17,685 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Concourse local | 174-175 Sts | Tremont Av | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,490 | 41% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Fulton St local | Ralph Av | Rockaway Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,529 | 56% | 2,750 | 21% | 7,250 | 15% | 10,125 |
| Fulton St local | Shepherd Av | Van Siclen Av | Weekday | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,215 | 55% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| 8 Av local | Canal St | Spring St | Saturday | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,879 | 55% | 5,239 | 21% | 13,813 | 15% | 18,877 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | Weekday | 4:15 PM to 5:15 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,898 | 22% | 12,960 | 21% | 13,920 | 15% | 18,864 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,057 | 46% | 4,500 | 21% | 9,900 | 16% | 13,050 |
| Queens Blvd local | Briarwood | Sutphin Blvd | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,313 | 23% | 14,350 | 21% | 15,950 | 15% | 21,615 |
| 8 Av local | 110 St | 103 St | Sunday | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,362 | 55% | 2,489 | 21% | 6,563 | 15% | 9,052 |
| Pelham local | Whitlock Av | Elder Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,822 | 24% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,200 | 55% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 7:45 AM to 8:45 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 3,175 | 21% | 15,200 | 21% | 15,400 | 16% | 20,300 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | Weekday | 6:30 AM to 7:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 1,669 | 26% | 6,440 | 21% | 8,120 | 15% | 11,004 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | Weekday | 4:15 PM to 5:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,350 | 25% | 5,400 | 20% | 6,600 | 16% | 8,700 |
| Myrtle Av | Seneca Av | Forest Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,657 | 26% | 6,440 | 20% | 8,120 | 15% | 11,004 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,178 | 26% | 4,600 | 20% | 5,800 | 15% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | Weekday | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,178 | 26% | 4,600 | 20% | 5,800 | 15% | 8,100 |
| Concourse local | Tremont Av | 174-175 Sts | Saturday | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,413 | 39% | 3,600 | 20% | 7,000 | 16% | 9,060 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | Weekday | 4:15 PM to 5:15 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,787 | 22% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,423 | 21% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | Weekday | 6:45 AM to 7:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,161 | 25% | 4,600 | 20% | 5,800 | 14% | 8,100 |
| Canarsie | Atlantic Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,713 | 20% | 18,560 | 20% | 18,560 | 15% | 25,152 |
| Brighton local | Kings Hwy | Avenue U | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,956 | 24% | 8,000 | 20% | 9,800 | 15% | 12,684 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,888 | 53% | 5,500 | 20% | 14,500 | 15% | 19,650 |
| Brighton local | Avenue M | Avenue J | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,225 | 24% | 9,280 | 20% | 11,200 | 15% | 14,496 |
| Broadway-7 Av local | Houston St | Canal St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,621 | 44% | 6,000 | 20% | 13,200 | 15% | 17,400 |
| Broadway local | Canal St | Prince St | Saturday | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,433 | 52% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | Weekday | 4:15 PM to 5:15 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,005 | 25% | 8,050 | 20% | 10,150 | 15% | 13,755 |
| White Plains Rd local | Burke Av | Gun Hill Rd | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,517 | 23% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,143 | 52% | 2,200 | 20% | 5,800 | 15% | 7,860 |
| Fulton St local | Rockaway Av | Broadway Junction | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,424 | 52% | 2,750 | 20% | 7,250 | 14% | 10,125 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,729 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Fulton St local | Euclid Av | Shepherd Av | Weekday | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,136 | 52% | 2,200 | 20% | 5,800 | 14% | 8,100 |
| Broadway-7 Av local | Franklin St | Canal St | Saturday | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,153 | 43% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| Brighton local | Avenue M | Kings Hwy | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,918 | 24% | 8,000 | 20% | 9,800 | 15% | 12,684 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | Weekday | 4:15 PM to 5:15 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,129 | 25% | 4,600 | 19% | 5,800 | 14% | 8,100 |
| Sea Beach | 20 Av | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,448 | 23% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Nassau St | Chambers St | Fulton St | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,247 | 22% | 10,000 | 19% | 11,600 | 14% | 15,720 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | Weekday | 5:00 PM to 6:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 281 | 24% | 1,150 | 19% | 1,450 | 14% | 1,965 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,489 | 23% | 6,500 | 19% | 7,700 | 15% | 10,150 |
| Brighton local | Avenue U | Kings Hwy | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,164 | 23% | 9,280 | 19% | 11,200 | 15% | 14,496 |
| Dyre Av | Morris Park | Pelham Pkwy | Weekday | 5:00 PM to 6:00 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,274 | 24% | 5,400 | 19% | 6,600 | 15% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,119 | 51% | 2,200 | 19% | 5,800 | 14% | 8,100 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | Weekday | 7:00 AM to 8:00 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 3,183 | 23% | 14,100 | 19% | 16,500 | 15% | 21,750 |
| Canarsie | Sutter Av | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,098 | 19% | 15,920 | 19% | 16,240 | 14% | 22,008 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | Weekday | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,886 | 22% | 8,500 | 19% | 9,900 | 14% | 13,050 |
| 8 Av local | 145 St | 155 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,379 | 50% | 2,750 | 19% | 7,250 | 14% | 10,125 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,136 | 22% | 18,950 | 19% | 21,750 | 14% | 29,715 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 6:15 AM to 7:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,654 | 50% | 3,300 | 19% | 8,700 | 14% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,509 | 20% | 12,600 | 19% | 13,200 | 14% | 17,400 |
| Astoria | Astoria Blvd | 30 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,991 | 19% | 21,000 | 19% | 21,000 | 15% | 27,180 |
| Broadway local | Prince St | Canal St | Saturday | 3:30 PM to 4:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,377 | 50% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | Weekday | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,096 | 24% | 4,600 | 19% | 5,800 | 14% | 8,100 |
| Franklin Av Shuttle | Park Pl | Franklin Av | Saturday | 2:30 PM to 3:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 396 | 37% | 1,080 | 19% | 2,100 | 15% | 2,718 |
| Canarsie | 6 Av | 8 Av | Saturday | 11:15 PM to 12:15 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 1,308 | 50% | 2,640 | 19% | 6,960 | 14% | 9,432 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,175 | 24% | 9,200 | 19% | 11,600 | 13% | 16,200 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,985 | 21% | 14,350 | 19% | 15,950 | 14% | 21,615 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,456 | 19% | 12,600 | 19% | 13,200 | 14% | 17,400 |
| Lexington Av local | Canal St | Spring St | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,036 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Brighton express | Sheepshead Bay | Kings Hwy | Weekday | 7:45 AM to 8:45 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 2,379 | 22% | 10,850 | 18% | 13,050 | 13% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | Weekday | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 1,795 | 20% | 8,800 | 18% | 9,900 | 14% | 13,050 |
| 8 Av local | 116 St | 110 St | Weekday | 7:30 AM to 8:30 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,004 | 23% | 13,146 | 18% | 16,576 | 13% | 23,013 |
| Broadway-7 Av local | Chambers St | Franklin St | Saturday | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,989 | 40% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Nassau St | Fulton St | Chambers St | Weekday | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 1,667 | 23% | 7,360 | 18% | 9,280 | 13% | 12,576 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 2,342 | 47% | 4,950 | 18% | 13,050 | 13% | 17,685 |
| Culver local | Ditmas Av | Church Av | Weekday | 7:30 AM to 8:30 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 10.0 | 2,601 | 21% | 12,500 | 18% | 14,500 | 13% | 19,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | Weekday | 4:45 PM to 5:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,165 | 22% | 5,400 | 18% | 6,600 | 13% | 8,700 |
| Culver local | 7 Av | 15 St-Prospect Park | Weekday | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 16.0 | 3,197 | 21% | 14,875 | 18% | 18,125 | 13% | 24,772 |
| Brighton local | Kings Hwy | Avenue M | Saturday | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,479 | 34% | 4,320 | 18% | 8,400 | 14% | 10,872 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,129 | 19% | 11,300 | 18% | 12,100 | 13% | 15,950 |
| Concourse local | Tremont Av | 182-183 Sts | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,223 | 34% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,532 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 365 | 22% | 1,680 | 17% | 2,100 | 13% | 2,718 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | Weekday | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,942 | 21% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Canarsie | Livonia Av | Sutter Av | Weekday | 7:45 AM to 8:45 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 2,804 | 18% | 15,920 | 17% | 16,240 | 13% | 22,008 |
| Broadway local | Canal St | City Hall | Saturday | 3:45 PM to 4:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,251 | 45% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 2,846 | 17% | 16,500 | 17% | 16,500 | 13% | 21,750 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 992 | 45% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| Myrtle Av | Fresh Pond Rd | Forest Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,586 | 22% | 7,360 | 17% | 9,280 | 13% | 12,576 |
| Pelham local | Parkchester | St Lawrence Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,503 | 38% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,469 | 45% | 5,500 | 17% | 14,500 | 13% | 19,650 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | Sunday | 10:45 PM to 11:45 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) 3 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 1,728 | 45% | 3,850 | 17% | 10,150 | 13% | 13,755 |
| Canarsie | Broadway Junction | Atlantic Av | Weekday | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,560 | 18% | 14,440 | 17% | 15,080 | 13% | 20,436 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 984 | 45% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 5:30 AM to 6:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 589 | 45% | 1,320 | 17% | 3,480 | 12% | 4,716 |
| Astoria | 30 Av | Astoria Blvd | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 13.0 | 3,071 | 17% | 17,560 | 17% | 18,200 | 13% | 23,556 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | Sunday | 10:45 PM to 11:45 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) 3 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 1,707 | 44% | 3,850 | 17% | 10,150 | 12% | 13,755 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 5:15 AM to 6:15 AM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 1,703 | 44% | 3,850 | 17% | 10,150 | 12% | 13,755 |
| 8 Av local | 125 St | 116 St | Sunday | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,098 | 44% | 2,489 | 17% | 6,563 | 12% | 9,052 |
| Broadway local | City Hall | Cortlandt St | Saturday | 3:45 PM to 4:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,207 | 44% | 2,750 | 17% | 7,250 | 12% | 9,825 |
| Canarsie | Atlantic Av | Sutter Av | Weekday | 4:15 PM to 5:15 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,300 | 18% | 12,960 | 17% | 13,920 | 12% | 18,864 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | Weekday | 7:00 AM to 8:00 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 1,914 | 19% | 10,000 | 17% | 11,600 | 12% | 15,720 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | Sunday | 10:30 PM to 11:30 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 1,911 | 43% | 4,400 | 16% | 11,600 | 12% | 15,720 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | Weekday | 4:15 PM to 5:15 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 955 | 21% | 4,600 | 16% | 5,800 | 12% | 8,100 |
| Nostrand Av | Church Av | Beverly Rd | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 901 | 36% | 2,500 | 16% | 5,500 | 12% | 7,250 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | Weekday | 8:15 AM to 9:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,375 | 20% | 6,720 | 16% | 8,400 | 13% | 10,872 |
| White Plains Rd local | Burke Av | Allerton Av | Weekday | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,618 | 19% | 8,500 | 16% | 9,900 | 12% | 13,050 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | Saturday | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,180 | 43% | 2,750 | 16% | 7,250 | 12% | 10,125 |
| Concourse local | 182-183 Sts | Tremont Av | Saturday | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,135 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| Sea Beach | Kings Hwy | Bay Pkwy | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,802 | 19% | 9,280 | 16% | 11,200 | 12% | 14,496 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | Weekday | 6:45 AM to 7:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 466 | 20% | 2,300 | 16% | 2,900 | 12% | 3,930 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 698 | 20% | 3,450 | 16% | 4,350 | 12% | 5,895 |
| Culver local | 18 Av | Ditmas Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,556 | 18% | 14,350 | 16% | 15,950 | 12% | 21,615 |
| Broadway-7 Av local | Canal St | Franklin St | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,282 | 35% | 6,500 | 16% | 14,300 | 12% | 18,850 |
| Queens Blvd local | 169 St | Parsons Blvd | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 925 | 42% | 2,200 | 16% | 5,800 | 12% | 7,860 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,079 | 19% | 10,850 | 16% | 13,050 | 12% | 17,685 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | Weekday | 7:45 AM to 8:45 AM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,041 | 19% | 5,400 | 16% | 6,600 | 12% | 8,700 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | Weekday | 5:00 PM to 6:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 229 | 20% | 1,150 | 16% | 1,450 | 12% | 1,965 |
| Brighton express | Kings Hwy | Sheepshead Bay | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 1,597 | 20% | 8,050 | 16% | 10,150 | 11% | 14,175 |
| Brighton local | Avenue U | Neck Rd | Weekday | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,536 | 30% | 5,040 | 16% | 9,800 | 12% | 12,684 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,373 | 34% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Culver local | Church Av | Fort Hamilton Pkwy | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,592 | 17% | 20,800 | 15% | 23,200 | 11% | 31,680 |
| Broadway local | City Hall | Canal St | Saturday | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,121 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| 8 Av local | 155 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,217 | 19% | 6,246 | 15% | 7,876 | 11% | 10,863 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | Weekday | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 893 | 19% | 4,600 | 15% | 5,800 | 11% | 8,100 |
| Broadway local | Cortlandt St | Rector St | Saturday | 11:45 PM to 12:45 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) | 3.0 | 646 | 30% | 2,160 | 15% | 4,200 | 12% | 5,436 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,352 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| Canarsie | Sutter Av | Livonia Av | Weekday | 4:15 PM to 5:15 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,132 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,021 | 16% | 12,600 | 15% | 13,200 | 12% | 17,400 |
| Queens Blvd local | Parsons Blvd | 169 St | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,442 | 17% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| Broadway local | Rector St | Whitehall St-South Ferry | Saturday | 11:45 PM to 12:45 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) | 3.0 | 639 | 30% | 2,160 | 15% | 4,200 | 12% | 5,436 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | Weekday | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 2,862 | 19% | 15,450 | 15% | 18,850 | 11% | 25,785 |
| Concourse local | 182-183 Sts | Fordham Rd | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,062 | 30% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,499 | 15% | 16,500 | 15% | 16,500 | 11% | 21,750 |
| White Plains Rd local | Gun Hill Rd | Burke Av | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,498 | 17% | 8,800 | 15% | 9,900 | 11% | 13,050 |
| SAS Phase 1 | 96 St | 86 St | Weekday | 7:30 AM to 8:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,906 | 18% | 10,840 | 15% | 12,600 | 12% | 16,308 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,658 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | Weekday | 5:00 PM to 6:00 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 994 | 18% | 5,400 | 15% | 6,600 | 11% | 8,700 |
| Fulton St local | Broadway Junction | Liberty Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,090 | 40% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| Broadway local | Cortlandt St | City Hall | Saturday | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,082 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | Weekday | 4:15 PM to 5:15 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 1,513 | 19% | 8,050 | 15% | 10,150 | 11% | 13,755 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | Weekday | 6:00 PM to 7:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,942 | 18% | 10,850 | 15% | 13,050 | 11% | 18,225 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,783 | 16% | 11,300 | 15% | 12,100 | 11% | 15,950 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | Saturday | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,068 | 39% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| 8 Av local | 145 St | 135 St | Weekday | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,159 | 19% | 6,246 | 15% | 7,876 | 11% | 10,863 |
| Canarsie | New Lots Av | Livonia Av | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,713 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Pelham local | Elder Av | Morrison Av-Soundview | Weekday | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,121 | 17% | 6,500 | 15% | 7,700 | 11% | 10,150 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | Weekday | 7:15 AM to 8:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,892 | 17% | 10,850 | 14% | 13,050 | 10% | 18,225 |
| Sea Beach | Bay Pkwy | Kings Hwy | Weekday | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,619 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Culver local | Avenue I | 18 Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,301 | 16% | 14,350 | 14% | 15,950 | 11% | 21,615 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 4,536 | 14% | 31,460 | 14% | 31,460 | 11% | 41,470 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | Weekday | 4:45 PM to 5:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 948 | 18% | 5,400 | 14% | 6,600 | 11% | 8,700 |
| Fulton St local | Liberty Av | Van Siclen Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,039 | 38% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | Weekday | 6:45 AM to 7:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,030 | 18% | 5,750 | 14% | 7,250 | 10% | 10,125 |
| Lexington Av local | Spring St | Canal St | Saturday | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,558 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 820 | 37% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,484 | 16% | 15,400 | 14% | 17,600 | 11% | 23,200 |
| Culver local | Bay Pkwy | Avenue I | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,242 | 16% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Brighton local | Neck Rd | Avenue U | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,570 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Broadway local | Rector St | Cortlandt St | Saturday | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,013 | 37% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Concourse local | Fordham Rd | 182-183 Sts | Saturday | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 974 | 27% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,222 | 16% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| Fulton St local | Van Siclen Av | Shepherd Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,006 | 37% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | Weekday | 8:30 AM to 9:30 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 4,006 | 14% | 29,040 | 14% | 29,040 | 10% | 38,280 |
| Myrtle Av | Forest Av | Fresh Pond Rd | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,115 | 17% | 6,440 | 14% | 8,120 | 10% | 11,004 |
| Broadway local | Whitehall St-South Ferry | Rector St | Saturday | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 986 | 36% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | Weekday | 4:45 PM to 5:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 979 | 17% | 5,750 | 14% | 7,250 | 10% | 10,125 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | Weekday | 7:00 AM to 8:00 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 2,223 | 16% | 14,100 | 13% | 16,500 | 10% | 21,750 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 1,941 | 16% | 12,500 | 13% | 14,500 | 10% | 19,650 |
| Brighton local | Neck Rd | Sheepshead Bay | Weekday | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,305 | 26% | 5,040 | 13% | 9,800 | 10% | 12,684 |
| Broadway-7 Av local | Franklin St | Chambers St | Weekday | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 1,588 | 29% | 5,500 | 13% | 12,100 | 10% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | Weekday | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,460 | 16% | 9,280 | 13% | 11,200 | 10% | 14,496 |
| Dyre Av | Baychester Av | Gun Hill Rd | Weekday | 6:30 AM to 7:30 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 857 | 16% | 5,400 | 13% | 6,600 | 10% | 8,700 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,141 | 15% | 7,600 | 13% | 8,800 | 10% | 11,600 |
| Culver local | Church Av | Ditmas Av | Weekday | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,682 | 15% | 10,850 | 13% | 13,050 | 10% | 17,685 |
| Canarsie | Livonia Av | New Lots Av | Weekday | 4:30 PM to 5:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,791 | 14% | 12,960 | 13% | 13,920 | 9% | 18,864 |
| Concourse local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,379 | 16% | 14,900 | 13% | 18,500 | 10% | 24,834 |
| Fulton St local | Shepherd Av | Euclid Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 931 | 34% | 2,750 | 13% | 7,250 | 9% | 10,125 |
| Culver local | Avenue N | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,231 | 14% | 16,200 | 13% | 17,400 | 9% | 23,580 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | Sunday | 6:00 AM to 7:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 554 | 34% | 1,650 | 13% | 4,350 | 9% | 6,075 |
| Canarsie | East 105 St | New Lots Av | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,489 | 13% | 19,720 | 13% | 19,720 | 9% | 26,724 |
| SAS Phase 1 | 86 St | 96 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,589 | 15% | 10,400 | 13% | 12,600 | 10% | 16,308 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | Saturday | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,386 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 2,059 | 12% | 16,500 | 12% | 16,500 | 9% | 21,750 |
| Queens Blvd local | Jamaica-179 St | 169 St | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 723 | 33% | 2,200 | 12% | 5,800 | 9% | 7,860 |
| Culver local | Fort Hamilton Pkwy | Church Av | Weekday | 4:30 PM to 5:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 2,605 | 14% | 18,375 | 12% | 21,025 | 9% | 28,702 |
| Pelham local | St Lawrence Av | Parkchester | Weekday | 6:30 AM to 7:30 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 939 | 14% | 6,500 | 12% | 7,700 | 9% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,191 | 14% | 8,800 | 12% | 9,900 | 9% | 13,050 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,449 | 13% | 11,300 | 12% | 12,100 | 9% | 15,950 |
| Culver local | Ditmas Av | 18 Av | Weekday | 4:15 PM to 5:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,560 | 14% | 10,850 | 12% | 13,050 | 9% | 17,685 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | Weekday | 4:45 PM to 5:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 866 | 15% | 5,750 | 12% | 7,250 | 9% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 690 | 31% | 2,200 | 12% | 5,800 | 9% | 8,100 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 1,555 | 12% | 12,600 | 12% | 13,200 | 9% | 17,400 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | Weekday | 7:45 AM to 8:45 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 1,801 | 12% | 15,200 | 12% | 15,400 | 9% | 20,300 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | Weekday | 5:45 PM to 6:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,345 | 15% | 9,200 | 12% | 11,600 | 8% | 16,200 |
| Culver local | Avenue P | Avenue N | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,844 | 13% | 14,350 | 12% | 15,950 | 9% | 21,615 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | Weekday | 7:30 AM to 8:30 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 885 | 14% | 6,500 | 11% | 7,700 | 9% | 10,150 |
| Queens Blvd local | 169 St | Jamaica-179 St | Weekday | 4:30 PM to 5:30 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,985 | 12% | 16,200 | 11% | 17,400 | 8% | 23,580 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,003 | 13% | 7,600 | 11% | 8,800 | 9% | 11,600 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 995 | 25% | 4,000 | 11% | 8,800 | 9% | 11,600 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | Saturday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,243 | 25% | 5,000 | 11% | 11,000 | 9% | 14,500 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,092 | 14% | 8,000 | 11% | 9,800 | 9% | 12,684 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | Weekday | 7:15 AM to 8:15 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 12.0 | 1,870 | 12% | 15,840 | 11% | 16,800 | 9% | 21,744 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | Sunday | 5:45 AM to 6:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 480 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | Weekday | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 639 | 14% | 4,600 | 11% | 5,800 | 8% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 630 | 29% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,352 | 12% | 10,840 | 11% | 12,600 | 8% | 16,308 |
| Canarsie | New Lots Av | East 105 St | Weekday | 4:15 PM to 5:15 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,492 | 12% | 12,960 | 11% | 13,920 | 8% | 18,864 |
| Sea Beach | Avenue U | Kings Hwy | Weekday | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 1,039 | 13% | 8,000 | 11% | 9,800 | 8% | 12,684 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | Weekday | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 680 | 23% | 3,000 | 10% | 6,600 | 8% | 8,700 |
| Culver local | 18 Av | Avenue I | Weekday | 4:15 PM to 5:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 1,485 | 12% | 12,500 | 10% | 14,500 | 8% | 19,650 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 897 | 12% | 7,600 | 10% | 8,800 | 8% | 11,600 |
| Culver local | Kings Hwy | Avenue P | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 739 | 27% | 2,750 | 10% | 7,250 | 8% | 9,825 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | Weekday | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,568 | 12% | 13,000 | 10% | 15,400 | 8% | 20,300 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 883 | 13% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| Concourse local | Fordham Rd | Kingsbridge Rd | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 705 | 20% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | Weekday | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 1,814 | 10% | 17,560 | 10% | 18,200 | 8% | 23,556 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 985 | 11% | 8,800 | 10% | 9,900 | 8% | 13,050 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | Saturday | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 759 | 22% | 3,500 | 10% | 7,700 | 7% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,063 | 11% | 10,000 | 10% | 11,000 | 7% | 14,500 |
| Sea Beach | Kings Hwy | Avenue U | Saturday | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 675 | 19% | 3,600 | 10% | 7,000 | 7% | 9,060 |
| Brighton local | Sheepshead Bay | Neck Rd | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,211 | 11% | 10,840 | 10% | 12,600 | 7% | 16,308 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | Weekday | 4:45 PM to 5:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 632 | 12% | 5,400 | 10% | 6,600 | 7% | 8,700 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 666 | 12% | 5,520 | 10% | 6,960 | 7% | 9,432 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 555 | 25% | 2,200 | 10% | 5,800 | 7% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | Weekday | 8:00 AM to 9:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 933 | 12% | 8,000 | 10% | 9,800 | 7% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 933 | 12% | 8,000 | 10% | 9,800 | 7% | 12,684 |
| Culver local | Avenue I | Bay Pkwy | Weekday | 3:45 PM to 4:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 1,091 | 12% | 9,200 | 9% | 11,600 | 7% | 15,720 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 1,870 | 12% | 16,180 | 9% | 19,900 | 7% | 26,646 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 543 | 12% | 4,600 | 9% | 5,800 | 7% | 8,100 |
| Culver local | Bay Pkwy | Avenue N | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,605 | 10% | 16,200 | 9% | 17,400 | 7% | 23,580 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 199 | 24% | 825 | 9% | 2,175 | 7% | 2,948 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | Weekday | 4:15 PM to 5:15 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,263 | 10% | 12,960 | 9% | 13,920 | 7% | 18,864 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,135 | 10% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Dyre Av | Gun Hill Rd | Baychester Av | Weekday | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 691 | 11% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Nassau St | Fulton St | Broad St | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 1,029 | 10% | 10,000 | 9% | 11,600 | 7% | 15,720 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | Weekday | 7:00 AM to 8:00 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,023 | 11% | 9,200 | 9% | 11,600 | 6% | 16,200 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 767 | 11% | 6,900 | 9% | 8,700 | 7% | 11,790 |
| Nassau St | Broad St | Fulton St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 1,022 | 10% | 10,000 | 9% | 11,600 | 7% | 15,720 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,153 | 9% | 12,600 | 9% | 13,200 | 7% | 17,400 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | Saturday | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 766 | 19% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 496 | 11% | 4,600 | 9% | 5,800 | 6% | 8,100 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 836 | 10% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | Weekday | 7:45 AM to 8:45 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 2,055 | 10% | 20,130 | 8% | 24,250 | 6% | 32,721 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,559 | 10% | 14,900 | 8% | 18,500 | 6% | 24,834 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 601 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | Weekday | 6:30 AM to 7:30 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 528 | 10% | 5,400 | 8% | 6,600 | 6% | 8,700 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | Weekday | 6:45 AM to 7:45 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 788 | 9% | 8,800 | 8% | 9,900 | 6% | 13,050 |
| Culver local | Avenue N | Avenue P | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,366 | 8% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | Weekday | 7:30 AM to 8:30 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 604 | 9% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:15 PM to 6:15 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 1,453 | 8% | 18,050 | 8% | 18,850 | 6% | 25,545 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | Weekday | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 670 | 9% | 7,600 | 8% | 8,800 | 6% | 11,600 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 745 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 838 | 9% | 9,280 | 7% | 11,200 | 6% | 14,496 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | Weekday | 7:00 AM to 8:00 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 741 | 8% | 8,800 | 7% | 9,900 | 6% | 13,050 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 434 | 9% | 4,600 | 7% | 5,800 | 5% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 729 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| Sea Beach | Avenue U | 86 St | Saturday | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 518 | 14% | 3,600 | 7% | 7,000 | 6% | 9,060 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | Saturday | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 534 | 19% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Sunday | 12:15 PM to 1:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 158 | 19% | 825 | 7% | 2,175 | 5% | 2,948 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | Weekday | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 623 | 9% | 6,900 | 7% | 8,700 | 5% | 11,790 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,453 | 7% | 19,900 | 7% | 20,300 | 5% | 27,510 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | Weekday | 8:15 AM to 9:15 AM | 6 ![6X](/src/mta_od_data/bullets/6X.svg) | 6.0 | 472 | 9% | 5,400 | 7% | 6,600 | 5% | 8,700 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | Saturday | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 509 | 19% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | Weekday | 6:15 AM to 7:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 508 | 18% | 2,750 | 7% | 7,250 | 5% | 10,125 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 484 | 13% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 483 | 13% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Sea Beach | 86 St | Avenue U | Saturday | 3:00 PM to 4:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 478 | 13% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | Weekday | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 887 | 8% | 10,850 | 7% | 13,050 | 5% | 18,225 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | Weekday | 6:45 AM to 7:45 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 745 | 7% | 10,000 | 7% | 11,000 | 5% | 14,500 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 589 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 574 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | Weekday | 6:45 AM to 7:45 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 441 | 8% | 5,520 | 6% | 6,960 | 5% | 9,432 |
| Culver local | Avenue P | Kings Hwy | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,096 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | Weekday | 4:45 PM to 5:45 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 622 | 7% | 8,800 | 6% | 9,900 | 5% | 13,050 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | Saturday | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 423 | 12% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | Weekday | 4:45 PM to 5:45 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 448 | 7% | 6,500 | 6% | 7,700 | 4% | 10,150 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:45 PM to 5:45 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 568 | 7% | 8,000 | 6% | 9,800 | 4% | 12,684 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | Weekday | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 754 | 7% | 10,850 | 6% | 13,050 | 4% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 475 | 7% | 6,720 | 6% | 8,400 | 4% | 10,872 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 496 | 7% | 7,600 | 6% | 8,800 | 4% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 326 | 7% | 4,600 | 6% | 5,800 | 4% | 8,100 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | Weekday | 5:15 PM to 6:15 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 368 | 7% | 5,400 | 6% | 6,600 | 4% | 8,700 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | Weekday | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 382 | 7% | 5,750 | 5% | 7,250 | 4% | 9,825 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Saturday | 3:00 PM to 4:00 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 301 | 14% | 2,200 | 5% | 5,800 | 4% | 7,860 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 386 | 6% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 397 | 6% | 6,440 | 5% | 8,120 | 4% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | Weekday | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 589 | 5% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | Weekday | 7:00 AM to 8:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 404 | 6% | 6,720 | 5% | 8,400 | 4% | 10,872 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | Weekday | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 208 | 6% | 3,450 | 5% | 4,350 | 4% | 5,895 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 472 | 5% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | Weekday | 5:45 PM to 6:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 599 | 6% | 10,850 | 5% | 13,050 | 3% | 17,685 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | Weekday | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 492 | 5% | 10,000 | 4% | 11,000 | 3% | 14,500 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 96 | 12% | 825 | 4% | 2,175 | 3% | 2,948 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | Weekday | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 380 | 6% | 6,900 | 4% | 8,700 | 3% | 11,790 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 326 | 5% | 6,500 | 4% | 7,700 | 3% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 405 | 5% | 8,000 | 4% | 9,800 | 3% | 12,684 |
| White Plains Rd express | E 180 St | Gun Hill Rd | Weekday | 9:30 AM to 10:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 44 | 9% | 500 | 4% | 1,100 | 3% | 1,450 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | Weekday | 6:45 AM to 7:45 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 270 | 5% | 5,600 | 4% | 7,000 | 3% | 9,060 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | Sunday | 12:45 PM to 1:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 77 | 9% | 825 | 4% | 2,175 | 3% | 2,948 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 8:00 PM to 9:00 PM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 38 | 8% | 500 | 3% | 1,100 | 3% | 1,450 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | Weekday | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 144 | 4% | 3,450 | 3% | 4,350 | 2% | 5,895 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 10:30 AM to 11:30 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 102 | 7% | 1,500 | 3% | 3,300 | 2% | 4,350 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 255 | 4% | 6,900 | 3% | 8,700 | 2% | 11,790 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 251 | 3% | 7,600 | 3% | 8,800 | 2% | 11,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 61 | 7% | 825 | 3% | 2,175 | 2% | 2,948 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | Weekday | 6:45 AM to 7:45 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 55 | 3% | 1,725 | 3% | 2,175 | 2% | 2,948 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | Weekday | 6:45 AM to 7:45 AM | 2 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 2.0 | 28 | 2% | 1,150 | 2% | 1,450 | 1% | 1,965 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | Weekday | 5:30 PM to 6:30 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 42 | 2% | 1,725 | 2% | 2,175 | 1% | 2,948 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | Weekday | 6:30 AM to 7:30 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 36 | 2% | 1,725 | 2% | 2,175 | 1% | 2,948 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Each Interstation's Peak Load, Each Way, by % of Capacity](peak_loads-interstations-full.svg)

</details>

</details>

<details>
<summary><h2>Average Load by Route</h2></summary>

<details>
<summary>Table</summary>

| Route | Day | Peak Hour | Routes | Average Rider, % of AW2 | Average Train, % of AW2 | Average Rider, % of Guideline | Average Train, % of Guideline | Average Rider, % of AW3 | Average Train, % of AW3 | Both Ways: Average Rider, % of AW2 | Both Ways: Average Train, % of AW2 |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | Weekday | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 56% | 41% | 57% | 41% | 42% | 30% | 49% | 26% |
| ![G](/src/mta_od_data/bullets/G.svg) | Weekday | 5:30 PM to 6:30 PM | ![G](/src/mta_od_data/bullets/G.svg) | 53% | 40% | 67% | 51% | 38% | 29% | 51% | 39% |
| ![F](/src/mta_od_data/bullets/F.svg) | Saturday | 4:30 PM to 5:30 PM | ![F](/src/mta_od_data/bullets/F.svg) | 52% | 36% | 136% | 94% | 38% | 26% | 49% | 32% |
| ![E](/src/mta_od_data/bullets/E.svg) | Weekday | 7:45 AM to 8:45 AM | ![E](/src/mta_od_data/bullets/E.svg) | 51% | 37% | 52% | 37% | 38% | 27% | 43% | 26% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | Weekday | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 49% | 36% | 56% | 42% | 38% | 28% | 43% | 30% |
| ![4](/src/mta_od_data/bullets/4.svg) | Saturday | 3:15 PM to 4:15 PM | ![4](/src/mta_od_data/bullets/4.svg) | 47% | 32% | 104% | 70% | 36% | 24% | 43% | 30% |
| ![3](/src/mta_od_data/bullets/3.svg) | Weekday | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) | 44% | 21% | 47% | 23% | 34% | 16% | 42% | 24% |
| ![2](/src/mta_od_data/bullets/2.svg) | Weekday | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) | 42% | 26% | 45% | 28% | 32% | 19% | 38% | 24% |
| ![5](/src/mta_od_data/bullets/5.svg) | Weekday | 7:30 AM to 8:30 AM | ![5](/src/mta_od_data/bullets/5.svg) | 42% | 30% | 44% | 31% | 32% | 22% | 43% | 31% |
| ![C](/src/mta_od_data/bullets/C.svg) | Saturday | 5:00 PM to 6:00 PM | ![C](/src/mta_od_data/bullets/C.svg) | 42% | 28% | 109% | 74% | 30% | 20% | 38% | 26% |
| ![7](/src/mta_od_data/bullets/7.svg) | Weekday | 5:15 PM to 6:15 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 41% | 34% | 42% | 35% | 31% | 26% | 35% | 25% |
| ![W](/src/mta_od_data/bullets/W.svg) | Weekday | 8:15 AM to 9:15 AM | ![W](/src/mta_od_data/bullets/W.svg) | 41% | 26% | 42% | 27% | 32% | 20% | 35% | 18% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Weekday | 5:00 PM to 6:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 41% | 35% | 41% | 35% | 31% | 27% | 34% | 24% |
| ![N](/src/mta_od_data/bullets/N.svg) | Weekday | 5:15 PM to 6:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 41% | 30% | 47% | 35% | 31% | 23% | 35% | 25% |
| ![1](/src/mta_od_data/bullets/1.svg) | Weekday | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 38% | 31% | 38% | 31% | 29% | 23% | 34% | 25% |
| ![B](/src/mta_od_data/bullets/B.svg) | Weekday | 7:45 AM to 8:45 AM | ![B](/src/mta_od_data/bullets/B.svg) | 37% | 25% | 44% | 30% | 27% | 18% | 33% | 21% |
| ![6](/src/mta_od_data/bullets/6.svg) | Weekday | 7:45 AM to 8:45 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 36% | 29% | 37% | 30% | 27% | 22% | 33% | 23% |
| ![D](/src/mta_od_data/bullets/D.svg) | Saturday | 3:15 PM to 4:15 PM | ![D](/src/mta_od_data/bullets/D.svg) | 35% | 25% | 68% | 48% | 27% | 19% | 31% | 22% |
| ![M](/src/mta_od_data/bullets/M.svg) | Weekday | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 34% | 21% | 42% | 26% | 25% | 16% | 33% | 19% |
| ![A](/src/mta_od_data/bullets/A.svg) | Weekday | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) | 34% | 25% | 35% | 26% | 24% | 18% | 34% | 26% |
| ![J](/src/mta_od_data/bullets/J.svg) | Weekday | 8:45 AM to 9:45 AM | ![J](/src/mta_od_data/bullets/J.svg) | 33% | 25% | 42% | 32% | 25% | 19% | 27% | 15% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Weekday | 7:45 AM to 8:45 AM | ![Z](/src/mta_od_data/bullets/Z.svg) | 32% | 28% | 37% | 33% | 24% | 21% | 32% | 28% |
| ![R](/src/mta_od_data/bullets/R.svg) | Weekday | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 29% | 18% | 34% | 21% | 22% | 13% | 24% | 16% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Weekday | 3:30 PM to 4:30 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 23% | 22% | 29% | 28% | 18% | 17% | 20% | 18% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Sunday | 5:15 PM to 6:15 PM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7% | 5% | 19% | 14% | 5% | 4% | 6% | 4% |
| **All, each in its peak hour** | | | | 42% | 29% | 53% | 36% | 31% | 22% | 38% | 25% |

</details>

<details open>
<summary>Chart in the Peak Direction</summary>

![Average Load by Route in Its Peak Hour, Peak Direction](peak_loads-average-load-by-route.svg)

</details>

<details open>
<summary>Chart in Both Directions</summary>

![Average Load by Route in Its Peak Hour, Both Directions](peak_loads-average-load-by-route-both.svg)

</details>

</details>

<details>
<summary><h2>Average Load by Line</h2></summary>

<details>
<summary>Table</summary>

| Line | Day | Peak Hour | Routes | Average Rider, % of AW2 | Average Train, % of AW2 | Average Rider, % of Guideline | Average Train, % of Guideline | Average Rider, % of AW3 | Average Train, % of AW3 | Both Ways: Average Rider, % of AW2 | Both Ways: Average Train, % of AW2 |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 Av local | Saturday | 3:30 PM to 4:30 PM | ![F](/src/mta_od_data/bullets/F.svg) | 70% | 70% | 185% | 184% | 52% | 51% | 69% | 68% |
| Flushing local | Weekday | 3:45 PM to 4:45 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 66% | 56% | 74% | 62% | 50% | 42% | 50% | 34% |
| 63 St | Weekday | 8:15 AM to 9:15 AM | ![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 63% | 57% | 66% | 60% | 47% | 43% | 55% | 38% |
| 53 St | Weekday | 8:00 AM to 9:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg) | 60% | 52% | 63% | 55% | 44% | 38% | 52% | 35% |
| Crosstown | Weekday | 5:30 PM to 6:30 PM | ![G](/src/mta_od_data/bullets/G.svg) | 60% | 58% | 75% | 73% | 43% | 42% | 58% | 56% |
| Broadway-7 Av express | Weekday | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 59% | 53% | 63% | 56% | 45% | 40% | 53% | 46% |
| Queens Blvd, other tracks | Saturday | 8:15 AM to 9:15 AM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) | 57% | 45% | 151% | 118% | 42% | 33% | 48% | 28% |
| Canarsie | Weekday | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 56% | 41% | 57% | 41% | 42% | 30% | 49% | 26% |
| Flushing express | Weekday | 5:15 PM to 6:15 PM | ![7X](/src/mta_od_data/bullets/7X.svg) | 56% | 53% | 58% | 55% | 42% | 40% | 56% | 53% |
| 6 Av, other tracks | Saturday | 3:30 PM to 4:30 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) | 53% | 50% | 132% | 122% | 40% | 37% | 54% | 50% |
| Queens Blvd express | Weekday | 7:15 AM to 8:15 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 52% | 43% | 52% | 44% | 38% | 32% | 46% | 33% |
| Manhattan Bridge | Weekday | 8:00 AM to 9:00 AM | ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 51% | 44% | 59% | 51% | 39% | 34% | 45% | 31% |
| Lexington Av express | Weekday | 7:45 AM to 8:45 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 51% | 47% | 52% | 48% | 39% | 36% | 52% | 46% |
| Broadway express | Weekday | 8:15 AM to 9:15 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 51% | 45% | 59% | 52% | 39% | 35% | 45% | 38% |
| Culver express | Weekday | 7:00 AM to 8:00 AM | ![FX](/src/mta_od_data/bullets/FX.svg) | 49% | 48% | 62% | 60% | 36% | 35% | 49% | 48% |
| 6 Av express | Saturday | 3:45 PM to 4:45 PM | ![D](/src/mta_od_data/bullets/D.svg) | 48% | 47% | 93% | 91% | 37% | 36% | 43% | 41% |
| 4 Av express | Weekday | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 48% | 46% | 54% | 52% | 37% | 35% | 43% | 35% |
| 8 Av express | Weekday | 8:00 AM to 9:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 48% | 45% | 57% | 53% | 35% | 33% | 38% | 28% |
| 8 Av, other tracks | Weekday | 8:15 AM to 9:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 47% | 25% | 51% | 28% | 34% | 18% | 38% | 21% |
| Fulton St express | Weekday | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) | 47% | 40% | 47% | 40% | 33% | 28% | 42% | 32% |
| SAS Phase 1 | Weekday | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 47% | 36% | 54% | 41% | 36% | 28% | 42% | 30% |
| Brighton, other tracks | Weekday | 7:30 AM to 8:30 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 43% | 32% | 50% | 37% | 32% | 24% | 37% | 23% |
| Broadway, other tracks | Weekday | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 43% | 27% | 45% | 29% | 33% | 20% | 37% | 21% |
| Pelham express | Weekday | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) | 43% | 41% | 46% | 43% | 32% | 31% | 43% | 41% |
| Broadway-7 Av local | Weekday | 5:00 PM to 6:00 PM | ![1](/src/mta_od_data/bullets/1.svg) | 42% | 37% | 42% | 38% | 32% | 28% | 38% | 32% |
| Lexington Av local | Weekday | 8:15 AM to 9:15 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 42% | 31% | 42% | 31% | 32% | 24% | 37% | 26% |
| Eastern Pkwy express | Weekday | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 41% | 34% | 44% | 36% | 31% | 26% | 36% | 21% |
| 42 St Shuttle | Weekday | 5:00 PM to 6:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 41% | 35% | 41% | 35% | 31% | 27% | 34% | 24% |
| Lexington Av, other tracks | Weekday | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 40% | 34% | 43% | 36% | 31% | 25% | 36% | 28% |
| Astoria | Weekday | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 40% | 31% | 40% | 32% | 31% | 24% | 35% | 18% |
| Eastern Pkwy, other tracks | Weekday | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 39% | 31% | 45% | 35% | 30% | 24% | 33% | 18% |
| Lenox Av | Weekday | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 39% | 27% | 42% | 29% | 30% | 21% | 34% | 22% |
| Jerome Av local | Weekday | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 39% | 31% | 39% | 32% | 29% | 24% | 37% | 29% |
| 4 Av local | Weekday | 7:30 AM to 8:30 AM | ![R](/src/mta_od_data/bullets/R.svg) | 39% | 37% | 46% | 43% | 29% | 27% | 33% | 26% |
| 8 Av local | Saturday | 3:30 PM to 4:30 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 39% | 29% | 102% | 76% | 28% | 21% | 39% | 28% |
| Flushing, other tracks | Weekday | 8:00 AM to 9:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 38% | 33% | 38% | 33% | 29% | 25% | 33% | 22% |
| Pelham, other tracks | Weekday | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) ![6](/src/mta_od_data/bullets/6.svg) | 38% | 28% | 39% | 29% | 29% | 22% | 34% | 21% |
| Jamaica express | Weekday | 7:30 AM to 8:30 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 37% | 36% | 42% | 40% | 28% | 26% | 37% | 36% |
| White Plains Rd express | Weekday | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 37% | 33% | 37% | 33% | 28% | 25% | 37% | 33% |
| Concourse express | Weekday | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 37% | 36% | 45% | 44% | 29% | 28% | 37% | 36% |
| Eastern Pkwy local | Weekday | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 37% | 31% | 43% | 36% | 28% | 23% | 31% | 17% |
| 4 Av, other tracks | Weekday | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 36% | 25% | 42% | 29% | 27% | 18% | 31% | 17% |
| White Plains Rd, other tracks | Weekday | 7:15 AM to 8:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 36% | 22% | 37% | 23% | 27% | 16% | 33% | 21% |
| Brighton express | Weekday | 7:30 AM to 8:30 AM | ![B](/src/mta_od_data/bullets/B.svg) | 36% | 32% | 43% | 39% | 26% | 23% | 32% | 24% |
| Fulton St, other tracks | Weekday | 7:15 AM to 8:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 35% | 26% | 37% | 28% | 25% | 19% | 32% | 20% |
| Broadway local | Saturday | 3:30 PM to 4:30 PM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) | 35% | 31% | 79% | 70% | 27% | 23% | 33% | 29% |
| Jamaica local | Weekday | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 35% | 32% | 43% | 40% | 26% | 24% | 29% | 17% |
| West End | Weekday | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 34% | 27% | 39% | 30% | 27% | 20% | 30% | 19% |
| Pelham local | Weekday | 5:15 AM to 6:15 AM | ![6](/src/mta_od_data/bullets/6.svg) | 34% | 31% | 74% | 68% | 25% | 24% | 30% | 24% |
| Broadway-7 Av, other tracks | Weekday | 7:30 AM to 8:30 AM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 32% | 26% | 33% | 26% | 25% | 19% | 31% | 24% |
| Jamaica, other tracks | Weekday | 7:15 AM to 8:15 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) ![M](/src/mta_od_data/bullets/M.svg) | 32% | 28% | 39% | 34% | 24% | 20% | 29% | 23% |
| White Plains Rd local | Weekday | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 32% | 30% | 38% | 36% | 25% | 23% | 26% | 19% |
| Culver local | Weekday | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 32% | 23% | 36% | 26% | 23% | 17% | 26% | 14% |
| Nostrand Av | Weekday | 7:15 AM to 8:15 AM | ![5](/src/mta_od_data/bullets/5.svg) ![2](/src/mta_od_data/bullets/2.svg) | 31% | 23% | 36% | 27% | 24% | 18% | 27% | 15% |
| Fulton St local | Saturday | 11:00 PM to 12:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 30% | 23% | 78% | 61% | 21% | 17% | 25% | 17% |
| Sea Beach | Weekday | 7:30 AM to 8:30 AM | ![N](/src/mta_od_data/bullets/N.svg) | 28% | 20% | 32% | 23% | 22% | 16% | 25% | 16% |
| Brighton local | Weekday | 7:15 AM to 8:15 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 28% | 23% | 33% | 26% | 22% | 18% | 24% | 19% |
| Concourse local | Saturday | 2:15 PM to 3:15 PM | ![D](/src/mta_od_data/bullets/D.svg) | 28% | 21% | 54% | 41% | 21% | 16% | 23% | 18% |
| Queens Blvd local | Saturday | 10:15 PM to 11:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) | 27% | 22% | 71% | 58% | 20% | 16% | 24% | 17% |
| Dyre Av | Weekday | 7:15 AM to 8:15 AM | ![5](/src/mta_od_data/bullets/5.svg) | 25% | 19% | 29% | 23% | 19% | 15% | 22% | 15% |
| Myrtle Av | Weekday | 7:30 AM to 8:30 AM | ![M](/src/mta_od_data/bullets/M.svg) | 24% | 19% | 30% | 24% | 18% | 14% | 21% | 13% |
| Franklin Av Shuttle | Weekday | 3:30 PM to 4:30 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 23% | 22% | 29% | 28% | 18% | 17% | 20% | 18% |
| Nassau St | Saturday | 5:45 PM to 6:45 PM | ![J](/src/mta_od_data/bullets/J.svg) | 23% | 19% | 60% | 49% | 17% | 14% | 21% | 17% |
| Culver, other tracks | Weekday | 7:30 AM to 8:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 18% | 11% | 22% | 14% | 13% | 8% | 18% | 10% |
| Rockaway | Weekday | 7:00 AM to 8:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 13% | 9% | 15% | 11% | 9% | 6% | 11% | 8% |
| Concourse, other tracks | Weekday | 7:00 AM to 8:00 AM | ![D](/src/mta_od_data/bullets/D.svg) | 9% | 9% | 11% | 10% | 7% | 7% | 8% | 6% |
| Jerome Av express | Weekday | 10:00 AM to 11:00 AM | ![4](/src/mta_od_data/bullets/4.svg) | 3% | 3% | 7% | 6% | 2% | 2% | 3% | 3% |
| **All, each in its peak hour** | | | | 44% | 34% | 53% | 40% | 33% | 25% | 40% | 26% |

</details>

<details open>
<summary>Chart in the Peak Direction</summary>

![Average Load by Line in Its Peak Hour, Peak Direction](peak_loads-average-load-by-line.svg)

</details>

<details open>
<summary>Chart in Both Directions</summary>

![Average Load by Line in Its Peak Hour, Both Directions](peak_loads-average-load-by-line-both.svg)

</details>

</details>

<details>
<summary><h2>By Day</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Route | Weekday: Peak Hour | Weekday: Riders per Hour | Weekday: % of AW2 | Saturday: Peak Hour | Saturday: Riders per Hour | Saturday: % of AW2 | Sunday: Peak Hour | Sunday: Riders per Hour | Sunday: % of AW2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 8:15 AM to 9:15 AM | 18,466 | 80% | 5:15 PM to 6:15 PM | 8,927 | 51% | 4:45 PM to 5:45 PM | 6,922 | 40% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:45 AM to 8:45 AM | 16,206 | 75% | 7:15 PM to 8:15 PM | 4,266 | 49% | 5:15 PM to 6:15 PM | 4,233 | 58% |
| ![7](/src/mta_od_data/bullets/7.svg) | 7:30 AM to 8:30 AM | 15,510 | 44% | 3:30 PM to 4:30 PM | 8,288 | 49% | 4:15 PM to 5:15 PM | 6,200 | 43% |
| ![F](/src/mta_od_data/bullets/F.svg) | 5:15 PM to 6:15 PM | 13,236 | 65% | 2:15 PM to 3:15 PM | 5,616 | 77% | 4:45 PM to 5:45 PM | 4,927 | 57% |
| ![A](/src/mta_od_data/bullets/A.svg) | 7:45 AM to 8:45 AM | 11,761 | 48% | 4:00 PM to 5:00 PM | 3,826 | 44% | 4:15 PM to 5:15 PM | 3,099 | 36% |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:15 AM to 9:15 AM | 10,676 | 51% | 3:30 PM to 4:30 PM | 4,727 | 43% | 11:00 AM to 12:00 PM | 3,842 | 35% |
| ![4](/src/mta_od_data/bullets/4.svg) | 5:15 PM to 6:15 PM | 9,332 | 65% | 3:15 PM to 4:15 PM | 5,670 | 64% | 4:30 PM to 5:30 PM | 3,557 | 40% |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:00 PM to 6:00 PM | 9,074 | 55% | 3:15 PM to 4:15 PM | 5,176 | 47% | 4:45 PM to 5:45 PM | 4,362 | 40% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 8:00 AM to 9:00 AM | 8,718 | 62% | 5:15 PM to 6:15 PM | 5,752 | 51% | 4:45 PM to 5:45 PM | 5,173 | 46% |
| ![5](/src/mta_od_data/bullets/5.svg) | 5:00 PM to 6:00 PM | 8,604 | 60% | 6:00 PM to 7:00 PM | 2,872 | 37% | 4:30 PM to 5:30 PM | 2,092 | 27% |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:15 AM to 9:15 AM | 8,426 | 64% | 4:00 PM to 5:00 PM | 4,404 | 50% | 5:00 PM to 6:00 PM | 3,738 | 42% |
| ![3](/src/mta_od_data/bullets/3.svg) | 8:00 AM to 9:00 AM | 7,589 | 63% | 5:00 PM to 6:00 PM | 3,187 | 41% | 5:15 PM to 6:15 PM | 2,413 | 37% |
| ![B](/src/mta_od_data/bullets/B.svg) | 7:45 AM to 8:45 AM | 7,300 | 50% | | | | | | |
| ![R](/src/mta_od_data/bullets/R.svg) | 8:15 AM to 9:15 AM | 6,819 | 47% | 6:45 PM to 7:45 PM | 3,573 | 49% | 5:30 PM to 6:30 PM | 2,313 | 32% |
| ![D](/src/mta_od_data/bullets/D.svg) | 7:15 AM to 8:15 AM | 6,620 | 47% | 3:30 PM to 4:30 PM | 4,033 | 58% | 4:30 PM to 5:30 PM | 3,046 | 44% |
| ![N](/src/mta_od_data/bullets/N.svg) | 7:15 AM to 8:15 AM | 6,578 | 43% | 4:15 PM to 5:15 PM | 4,094 | 49% | 5:15 PM to 6:15 PM | 3,060 | 36% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | 6,271 | 56% | | | | | | |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:15 AM to 9:15 AM | 4,892 | 47% | 7:00 PM to 8:00 PM | 788 | 10% | 5:30 PM to 6:30 PM | 863 | 11% |
| ![C](/src/mta_od_data/bullets/C.svg) | 8:15 AM to 9:15 AM | 4,874 | 53% | 5:15 PM to 6:15 PM | 4,687 | 71% | 5:00 PM to 6:00 PM | 3,322 | 51% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:00 PM to 6:00 PM | 4,186 | 35% | 12:00 PM to 1:00 PM | 1,536 | 19% | 12:15 PM to 1:15 PM | 1,549 | 20% |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:30 PM to 6:30 PM | 3,769 | 65% | 2:15 PM to 3:15 PM | 2,219 | 38% | 1:00 PM to 2:00 PM | 1,872 | 32% |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:45 AM to 9:45 AM | 3,677 | 40% | 5:45 PM to 6:45 PM | 2,424 | 26% | 5:15 PM to 6:15 PM | 2,115 | 23% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:45 AM to 8:45 AM | 2,622 | 38% | | | | | | |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 3:30 PM to 4:30 PM | 543 | 26% | 2:30 PM to 3:30 PM | 403 | 19% | 3:45 PM to 4:45 PM | 357 | 17% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4:15 PM to 5:15 PM | 158 | 5% | 3:30 PM to 4:30 PM | 195 | 7% | 5:15 PM to 6:15 PM | 199 | 9% |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Each Route's Peak Load by Day](peak_loads-by-day.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Route | Weekday: Peak Hour | Weekday: Riders per Hour | Weekday: % of AW2 | Saturday: Peak Hour | Saturday: Riders per Hour | Saturday: % of AW2 | Sunday: Peak Hour | Sunday: Riders per Hour | Sunday: % of AW2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![7](/src/mta_od_data/bullets/7.svg) | 3:30 PM to 4:30 PM | 8,270 | 98% | 10:15 PM to 11:15 PM | 4,852 | 57% | 12:30 PM to 1:30 PM | 5,288 | 55% |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:15 PM to 6:15 PM | 16,871 | 86% | 10:45 PM to 11:45 PM | 3,799 | 65% | 4:45 PM to 5:45 PM | 6,922 | 40% |
| ![4](/src/mta_od_data/bullets/4.svg) | 5:30 PM to 6:30 PM | 8,021 | 81% | 3:15 PM to 4:15 PM | 5,151 | 67% | 6:15 PM to 7:15 PM | 2,888 | 53% |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:30 AM to 9:30 AM | 11,648 | 67% | 2:15 PM to 3:15 PM | 5,616 | 77% | 6:00 PM to 7:00 PM | 4,662 | 64% |
| ![5](/src/mta_od_data/bullets/5.svg) | 5:45 PM to 6:45 PM | 5,902 | 77% | 3:15 PM to 4:15 PM | 2,724 | 41% | 3:30 PM to 4:30 PM | 2,080 | 32% |
| ![E](/src/mta_od_data/bullets/E.svg) | 8:15 AM to 9:15 AM | 13,072 | 75% | 4:00 PM to 5:00 PM | 4,014 | 55% | 5:15 PM to 6:15 PM | 4,233 | 58% |
| ![C](/src/mta_od_data/bullets/C.svg) | 8:15 AM to 9:15 AM | 4,874 | 53% | 5:15 PM to 6:15 PM | 4,687 | 71% | 5:00 PM to 6:00 PM | 3,322 | 51% |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:15 PM to 6:15 PM | 3,427 | 68% | 7:30 PM to 8:30 PM | 1,836 | 42% | 1:00 PM to 2:00 PM | 1,872 | 32% |
| ![2](/src/mta_od_data/bullets/2.svg) | 5:00 PM to 6:00 PM | 7,302 | 66% | 10:45 PM to 11:45 PM | 2,911 | 53% | 4:15 PM to 5:15 PM | 3,335 | 43% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 8:15 AM to 9:15 AM | 7,289 | 65% | 5:15 PM to 6:15 PM | 5,752 | 51% | 5:00 PM to 6:00 PM | 4,781 | 49% |
| ![1](/src/mta_od_data/bullets/1.svg) | 7:15 AM to 8:15 AM | 6,221 | 63% | 3:15 PM to 4:15 PM | 5,176 | 47% | 7:00 PM to 8:00 PM | 3,716 | 48% |
| ![3](/src/mta_od_data/bullets/3.svg) | 8:00 AM to 9:00 AM | 7,589 | 63% | 3:45 PM to 4:45 PM | 2,982 | 45% | 5:15 PM to 6:15 PM | 2,413 | 37% |
| ![A](/src/mta_od_data/bullets/A.svg) | 7:15 AM to 8:15 AM | 6,854 | 59% | 10:15 PM to 11:15 PM | 2,717 | 47% | 4:15 PM to 5:15 PM | 3,099 | 36% |
| ![D](/src/mta_od_data/bullets/D.svg) | 7:30 AM to 8:30 AM | 4,559 | 54% | 3:30 PM to 4:30 PM | 4,033 | 58% | 4:30 PM to 5:30 PM | 3,046 | 44% |
| ![N](/src/mta_od_data/bullets/N.svg) | 8:30 AM to 9:30 AM | 5,526 | 56% | 4:00 PM to 5:00 PM | 3,050 | 54% | 5:00 PM to 6:00 PM | 2,671 | 38% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | 6,271 | 56% | | | | | | |
| ![B](/src/mta_od_data/bullets/B.svg) | 8:15 AM to 9:15 AM | 6,240 | 54% | | | | | | |
| ![6](/src/mta_od_data/bullets/6.svg) | 6:30 AM to 7:30 AM | 5,234 | 53% | 3:30 PM to 4:30 PM | 4,727 | 43% | 10:15 AM to 11:15 AM | 3,189 | 36% |
| ![R](/src/mta_od_data/bullets/R.svg) | 8:15 AM to 9:15 AM | 6,819 | 47% | 6:45 PM to 7:45 PM | 3,573 | 49% | 5:30 PM to 6:30 PM | 2,313 | 32% |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:15 AM to 9:15 AM | 4,892 | 47% | 9:00 PM to 10:00 PM | 730 | 13% | 5:15 PM to 6:15 PM | 800 | 11% |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:45 AM to 9:45 AM | 3,505 | 43% | 11:15 PM to 12:15 AM | 1,845 | 40% | 9:30 AM to 10:30 AM | 1,472 | 25% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:30 AM to 8:30 AM | 1,859 | 40% | | | | | | |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:00 PM to 6:00 PM | 4,186 | 35% | 12:00 PM to 1:00 PM | 1,536 | 19% | 12:15 PM to 1:15 PM | 1,549 | 20% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 3:30 PM to 4:30 PM | 543 | 26% | 2:30 PM to 3:30 PM | 403 | 19% | 3:45 PM to 4:45 PM | 357 | 17% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6:00 AM to 7:00 AM | 121 | 6% | 3:30 PM to 4:30 PM | 195 | 7% | 5:15 PM to 6:15 PM | 199 | 9% |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Each Route's Peak Load by Day, by % of Capacity](peak_loads-by-day-full.svg)

</details>

</details>

<details>
<summary><h2>Into Manhattan</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 17,276 | 74% | 23,200 | 74% | 23,200 | 55% | 31,440 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,786 | 60% | 24,800 | 53% | 28,000 | 41% | 36,240 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,817 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,813 | 59% | 21,750 | 59% | 21,750 | 43% | 29,475 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 12,659 | 42% | 30,400 | 41% | 30,800 | 31% | 40,600 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 10,085 | 41% | 24,900 | 35% | 28,500 | 26% | 38,370 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,696 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,095 | 45% | 20,160 | 39% | 23,200 | 29% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,242 | 36% | 22,600 | 34% | 24,200 | 26% | 31,900 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,669 | 47% | 16,200 | 44% | 17,400 | 33% | 23,580 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,489 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,510 | 98% | 3,600 | 50% | 7,000 | 39% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,076 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| **All, in its busiest hour** | | | Weekday | 8:00 AM to 9:00 AM | | 334.0 | 181,913 | 44% | 415,886 | 43% | 422,596 | 32% | 564,991 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Into Manhattan, by Track](peak_loads-into-manhattan.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Into Manhattan, by Track, by Capacity](peak_loads-into-manhattan-capacity.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 16,964 | 77% | 22,040 | 77% | 22,040 | 57% | 29,868 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 10:00 AM to 11:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,407 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 18,977 | 71% | 26,730 | 65% | 29,290 | 48% | 39,693 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Saturday | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,053 | 147% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,296 | 66% | 20,120 | 56% | 23,800 | 43% | 30,804 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,510 | 98% | 3,600 | 50% | 7,000 | 39% | 9,060 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,369 | 102% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,696 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 6:30 AM to 7:30 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 10,605 | 47% | 22,600 | 44% | 24,200 | 33% | 31,900 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,489 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,630 | 50% | 17,360 | 41% | 20,880 | 30% | 28,296 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,455 | 47% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Concourse express | Tremont Av | 145 St | Weekday | 5:30 AM to 6:30 AM | 1 ![D](/src/mta_od_data/bullets/D.svg) | 1.0 | 535 | 74% | 720 | 38% | 1,400 | 30% | 1,812 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 6:30 AM to 7:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,697 | 44% | 13,000 | 37% | 15,400 | 28% | 20,300 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,377 | 24% | 10,000 | 22% | 11,000 | 16% | 14,500 |
| **All, in its busiest hour** | | | Weekday | 8:15 AM to 9:15 AM | | 312.0 | 176,030 | 46% | 386,437 | 45% | 394,858 | 33% | 528,044 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Into Manhattan, by Track, by % of Capacity](peak_loads-into-manhattan-full.svg)

</details>

</details>

<details>
<summary><h2>Out of Manhattan</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,462 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,268 | 46% | 29,037 | 43% | 30,938 | 31% | 43,048 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Weekday | 5:15 PM to 6:15 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,236 | 67% | 19,900 | 65% | 20,300 | 48% | 27,510 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,387 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,207 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,601 | 47% | 16,200 | 44% | 17,400 | 32% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,457 | 42% | 17,920 | 36% | 20,880 | 26% | 28,296 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,032 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,458 | 32% | 20,100 | 29% | 22,000 | 22% | 29,000 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,388 | 56% | 7,790 | 26% | 17,050 | 19% | 22,809 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,904 | 39% | 10,000 | 35% | 11,000 | 27% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,818 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,497 | 16% | 15,200 | 16% | 15,400 | 12% | 20,300 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 314.0 | 164,115 | 42% | 389,716 | 41% | 396,906 | 31% | 530,218 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Out of Manhattan, by Track](peak_loads-out-of-manhattan.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Out of Manhattan, by Track, by Capacity](peak_loads-out-of-manhattan-capacity.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,462 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,306 | 193% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,233 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,556 | 118% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 10,710 | 54% | 20,000 | 49% | 22,000 | 37% | 29,000 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:30 PM to 6:30 PM | 13 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,898 | 51% | 23,255 | 47% | 25,413 | 34% | 35,377 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,306 | 120% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,800 | 50% | 7,600 | 43% | 8,800 | 33% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,032 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,826 | 104% | 1,760 | 39% | 4,640 | 29% | 6,288 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,772 | 44% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,087 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Weekday | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,969 | 43% | 6,900 | 34% | 8,700 | 24% | 12,150 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,308 | 35% | 17,800 | 32% | 19,800 | 24% | 26,100 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,721 | 34% | 8,000 | 28% | 9,800 | 21% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,456 | 19% | 12,600 | 19% | 13,200 | 14% | 17,400 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 314.0 | 164,115 | 42% | 389,716 | 41% | 396,906 | 31% | 530,218 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Manhattan, by Track, by % of Capacity](peak_loads-out-of-manhattan-full.svg)

</details>

</details>

<details>
<summary><h2>Into the Core (Manhattan Below 60 St)</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 17,276 | 74% | 23,200 | 74% | 23,200 | 55% | 31,440 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 15,034 | 49% | 30,400 | 49% | 30,800 | 37% | 40,600 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,786 | 60% | 24,800 | 53% | 28,000 | 41% | 36,240 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,817 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,740 | 58% | 21,780 | 50% | 25,700 | 37% | 34,746 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,303 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Weekday | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 10,161 | 51% | 19,900 | 50% | 20,300 | 37% | 27,510 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 10,085 | 41% | 24,900 | 35% | 28,500 | 26% | 38,370 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,095 | 45% | 20,160 | 39% | 23,200 | 29% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,242 | 36% | 22,600 | 34% | 24,200 | 26% | 31,900 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,993 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,669 | 47% | 16,200 | 44% | 17,400 | 33% | 23,580 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 6,904 | 37% | 18,700 | 37% | 18,700 | 28% | 24,650 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,732 | 37% | 15,446 | 29% | 19,476 | 21% | 27,063 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| **All, in its busiest hour** | | | Weekday | 8:00 AM to 9:00 AM | | 376.0 | 215,750 | 46% | 473,405 | 45% | 476,172 | 34% | 636,695 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Into the Core (Manhattan Below 60 St), by Track](peak_loads-into-the-core.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Into the Core (Manhattan Below 60 St), by Track, by Capacity](peak_loads-into-the-core-capacity.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 16,964 | 77% | 22,040 | 77% | 22,040 | 57% | 29,868 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 18,977 | 71% | 26,730 | 65% | 29,290 | 48% | 39,693 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,164 | 167% | 2,489 | 63% | 6,563 | 46% | 9,052 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,239 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Saturday | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,053 | 147% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 11,962 | 70% | 17,200 | 56% | 21,400 | 41% | 28,884 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,296 | 66% | 20,120 | 56% | 23,800 | 43% | 30,804 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 7:30 AM to 8:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,944 | 64% | 9,280 | 53% | 11,200 | 41% | 14,496 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 13,217 | 55% | 23,900 | 52% | 25,300 | 40% | 33,350 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,303 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 3:00 PM to 4:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,165 | 103% | 6,000 | 47% | 13,200 | 35% | 17,400 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,369 | 102% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,630 | 50% | 17,360 | 41% | 20,880 | 30% | 28,296 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,455 | 47% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 6:30 AM to 7:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,697 | 44% | 13,000 | 37% | 15,400 | 28% | 20,300 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| **All, in its busiest hour** | | | Weekday | 8:15 AM to 9:15 AM | | 365.0 | 214,741 | 47% | 458,460 | 47% | 461,584 | 35% | 617,303 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Into the Core (Manhattan Below 60 St), by Track, by % of Capacity](peak_loads-into-the-core-full.svg)

</details>

</details>

<details>
<summary><h2>Out of the Core (Manhattan Below 60 St)</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,462 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| Lexington Av express | 59 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 15,023 | 54% | 27,800 | 53% | 28,600 | 40% | 37,700 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,268 | 46% | 29,037 | 43% | 30,938 | 31% | 43,048 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,711 | 58% | 20,100 | 53% | 22,000 | 40% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,682 | 45% | 21,750 | 45% | 21,750 | 33% | 29,475 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,207 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,972 | 48% | 16,500 | 48% | 16,500 | 37% | 21,750 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,842 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,601 | 47% | 16,200 | 44% | 17,400 | 32% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,457 | 42% | 17,920 | 36% | 20,880 | 26% | 28,296 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,997 | 52% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,458 | 32% | 20,100 | 29% | 22,000 | 22% | 29,000 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Weekday | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,129 | 43% | 14,296 | 34% | 18,026 | 24% | 25,038 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 354.0 | 196,442 | 44% | 446,345 | 44% | 449,032 | 33% | 600,265 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Out of the Core (Manhattan Below 60 St), by Track](peak_loads-out-of-the-core.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Out of the Core (Manhattan Below 60 St), by Track, by Capacity](peak_loads-out-of-the-core-capacity.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,462 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,356 | 158% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,233 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Lexington Av express | 59 St | 86 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 12,616 | 63% | 20,000 | 57% | 22,000 | 44% | 29,000 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 11,299 | 64% | 17,600 | 57% | 19,800 | 43% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,556 | 118% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,234 | 59% | 8,800 | 53% | 9,900 | 40% | 13,050 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 6:45 AM to 7:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 4,001 | 62% | 6,500 | 52% | 7,700 | 39% | 10,150 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Saturday | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,382 | 136% | 2,489 | 52% | 6,563 | 37% | 9,052 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,318 | 61% | 10,400 | 50% | 12,600 | 39% | 16,308 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:30 PM to 6:30 PM | 13 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,898 | 51% | 23,255 | 47% | 25,413 | 34% | 35,377 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,306 | 120% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,826 | 104% | 1,760 | 39% | 4,640 | 29% | 6,288 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,772 | 44% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,087 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,308 | 35% | 17,800 | 32% | 19,800 | 24% | 26,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 354.0 | 196,442 | 44% | 446,345 | 44% | 449,032 | 33% | 600,265 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of the Core (Manhattan Below 60 St), by Track, by % of Capacity](peak_loads-out-of-the-core-full.svg)

</details>

</details>

<details>
<summary><h2>Into Midtown (34 St to 60 St)</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 17,835 | 64% | 27,800 | 62% | 28,600 | 47% | 37,700 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 15,034 | 49% | 30,400 | 49% | 30,800 | 37% | 40,600 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,817 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,421 | 67% | 20,100 | 61% | 22,000 | 46% | 29,000 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,740 | 58% | 21,780 | 50% | 25,700 | 37% | 34,746 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,417 | 50% | 24,800 | 44% | 28,000 | 34% | 36,240 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,971 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,303 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Weekday | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 10,161 | 51% | 19,900 | 50% | 20,300 | 37% | 27,510 |
| 6 Av local | 23 St | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,451 | 37% | 23,030 | 32% | 26,390 | 24% | 35,763 |
| 8 Av local | 23 St | 34 St-Penn Station | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 8,243 | 33% | 25,337 | 29% | 28,038 | 22% | 38,218 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,993 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 6,904 | 37% | 18,700 | 37% | 18,700 | 28% | 24,650 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,739 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,488 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Lexington Av local | 28 St | 33 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,444 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,732 | 37% | 15,446 | 29% | 19,476 | 21% | 27,063 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,713 | 46% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| **All, in its busiest hour** | | | Weekday | 8:15 AM to 9:15 AM | | 394.0 | 200,601 | 40% | 498,455 | 40% | 499,542 | 30% | 666,620 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Into Midtown (34 St to 60 St), by Track](peak_loads-into-midtown.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Into Midtown (34 St to 60 St), by Track, by Capacity](peak_loads-into-midtown-capacity.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 Av local | 23 St | 34 St-Herald Sq | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,135 | 187% | 2,750 | 71% | 7,250 | 52% | 9,825 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 7:45 AM to 8:45 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 16,116 | 75% | 21,400 | 70% | 23,100 | 53% | 30,450 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 18,977 | 71% | 26,730 | 65% | 29,290 | 48% | 39,693 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,164 | 167% | 2,489 | 63% | 6,563 | 46% | 9,052 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 11,575 | 71% | 16,400 | 62% | 18,700 | 47% | 24,650 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,239 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 11,962 | 70% | 17,200 | 56% | 21,400 | 41% | 28,884 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 7:30 AM to 8:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,944 | 64% | 9,280 | 53% | 11,200 | 41% | 14,496 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 13,217 | 55% | 23,900 | 52% | 25,300 | 40% | 33,350 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,303 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,739 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 3:00 PM to 4:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,165 | 103% | 6,000 | 47% | 13,200 | 35% | 17,400 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,971 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,369 | 102% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,664 | 54% | 21,680 | 46% | 25,200 | 36% | 32,616 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,427 | 50% | 10,850 | 42% | 13,050 | 30% | 18,225 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,488 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| 8 Av local | 23 St | 34 St-Penn Station | Saturday | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,092 | 97% | 5,239 | 37% | 13,813 | 27% | 18,877 |
| Lexington Av local | 28 St | 33 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,876 | 78% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| **All, in its busiest hour** | | | Weekday | 8:15 AM to 9:15 AM | | 394.0 | 200,601 | 40% | 498,455 | 40% | 499,542 | 30% | 666,620 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Into Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-into-midtown-full.svg)

</details>

</details>

<details>
<summary><h2>Out of Midtown (34 St to 60 St)</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 16,802 | 58% | 29,100 | 57% | 29,700 | 43% | 39,150 |
| Lexington Av express | 59 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 15,023 | 54% | 27,800 | 53% | 28,600 | 40% | 37,700 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 13,843 | 61% | 22,600 | 57% | 24,200 | 43% | 31,900 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,226 | 61% | 21,680 | 52% | 25,200 | 41% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,012 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,711 | 58% | 20,100 | 53% | 22,000 | 40% | 29,000 |
| 6 Av local | 34 St-Herald Sq | 23 St | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,743 | 47% | 22,640 | 42% | 25,520 | 31% | 34,584 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,682 | 45% | 21,750 | 45% | 21,750 | 33% | 29,475 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,877 | 41% | 21,750 | 41% | 21,750 | 29% | 30,375 |
| Lexington Av local | 33 St | 28 St | Weekday | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,309 | 38% | 22,000 | 38% | 22,000 | 29% | 29,000 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,972 | 48% | 16,500 | 48% | 16,500 | 37% | 21,750 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,842 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,997 | 52% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| 8 Av local | 34 St-Penn Station | 23 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,684 | 25% | 27,187 | 23% | 29,488 | 17% | 40,183 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,475 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Weekday | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,129 | 43% | 14,296 | 34% | 18,026 | 24% | 25,038 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,921 | 93% | 6,350 | 42% | 14,250 | 31% | 18,885 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 369.0 | 201,140 | 43% | 466,921 | 43% | 468,689 | 32% | 625,352 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Out of Midtown (34 St to 60 St), by Track](peak_loads-out-of-midtown.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by Capacity](peak_loads-out-of-midtown-capacity.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Track | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 13,748 | 90% | 15,300 | 78% | 17,600 | 59% | 23,200 |
| 6 Av local | 34 St-Herald Sq | 23 St | Saturday | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,170 | 188% | 2,750 | 71% | 7,250 | 53% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,356 | 158% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,233 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Lexington Av express | 59 St | 86 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 12,616 | 63% | 20,000 | 57% | 22,000 | 44% | 29,000 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 13,843 | 61% | 22,600 | 57% | 24,200 | 43% | 31,900 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 11,299 | 64% | 17,600 | 57% | 19,800 | 43% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,556 | 118% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,234 | 59% | 8,800 | 53% | 9,900 | 40% | 13,050 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,226 | 61% | 21,680 | 52% | 25,200 | 41% | 32,616 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 6:45 AM to 7:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 4,001 | 62% | 6,500 | 52% | 7,700 | 39% | 10,150 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Saturday | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,382 | 136% | 2,489 | 52% | 6,563 | 37% | 9,052 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,318 | 61% | 10,400 | 50% | 12,600 | 39% | 16,308 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,702 | 62% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 11,025 | 58% | 18,850 | 48% | 22,850 | 36% | 30,909 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,921 | 93% | 6,350 | 42% | 14,250 | 31% | 18,885 |
| Lexington Av local | 33 St | 28 St | Saturday | 12:15 PM to 1:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,416 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,416 | 39% | 13,900 | 38% | 14,300 | 29% | 18,850 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,087 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| 8 Av local | 34 St-Penn Station | 23 St | Saturday | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,460 | 85% | 5,239 | 32% | 13,813 | 24% | 18,877 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 369.0 | 201,140 | 43% | 466,921 | 43% | 468,689 | 32% | 625,352 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
