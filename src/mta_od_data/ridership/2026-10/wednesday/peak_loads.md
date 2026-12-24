# Peak Loads on Wednesdays

[Highest](../peak_loads.md) | [Weekday](../weekday/peak_loads.md) | [Monday](../monday/peak_loads.md) | [Tuesday](../tuesday/peak_loads.md) | **Wednesday** | [Thursday](../thursday/peak_loads.md) | [Friday](../friday/peak_loads.md) | [Weekend](../weekend/peak_loads.md) | [Saturday](../saturday/peak_loads.md) | [Sunday](../sunday/peak_loads.md)

Riders, including fare evaders, are for an average Wednesday, based on 4 Wednesdays, all counted as 2026-10-21, as `raptor assign-range` routes them.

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

(0.0%) 0 of the 227,691 daily train runs between two stops are on no track in `lines.json5`, for example because of reroutes. The track, interstation, and line numbers leave them out.

Produced by `mta-od-data peak-loads --month 2026-10 --each-day --markdown-out src/mta_od_data/ridership/2026-10/peak_loads.md`.

<details>
<summary><h2>By Route</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Route | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,382 | 92% | 24,360 | 92% | 24,360 | 68% | 33,012 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 20,451 | 98% | 20,880 | 98% | 20,880 | 72% | 28,296 |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 20,110 | 92% | 21,750 | 92% | 21,750 | 68% | 29,475 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 14,016 | 64% | 21,750 | 64% | 21,750 | 48% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Court Sq-23 St | Lexington Av/53 St | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,029 | 74% | 21,750 | 74% | 21,750 | 54% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 13,202 | 61% | 21,750 | 61% | 21,750 | 45% | 29,475 |
| ![7](/src/mta_od_data/bullets/7.svg) | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,953 | 53% | 30,250 | 53% | 30,250 | 40% | 39,875 |
| ![7](/src/mta_od_data/bullets/7.svg) | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,876 | 47% | 31,460 | 47% | 31,460 | 36% | 41,470 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 14,171 | 65% | 21,750 | 65% | 21,750 | 47% | 30,375 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 13,868 | 64% | 21,750 | 64% | 21,750 | 46% | 30,375 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,655 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 10,223 | 52% | 19,800 | 52% | 19,800 | 39% | 26,100 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 11,443 | 82% | 13,900 | 80% | 14,300 | 61% | 18,850 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 10,410 | 83% | 12,600 | 79% | 13,200 | 60% | 17,400 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 10,763 | 87% | 12,400 | 77% | 14,000 | 59% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 9,625 | 78% | 12,400 | 69% | 14,000 | 53% | 18,120 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 10,502 | 83% | 12,600 | 80% | 13,200 | 60% | 17,400 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 9,416 | 94% | 10,000 | 86% | 11,000 | 65% | 14,500 |
| ![2](/src/mta_od_data/bullets/2.svg) | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 10,459 | 83% | 12,600 | 79% | 13,200 | 60% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 8,561 | 86% | 10,000 | 78% | 11,000 | 59% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,828 | 53% | 18,700 | 53% | 18,700 | 40% | 24,650 |
| ![1](/src/mta_od_data/bullets/1.svg) | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,626 | 58% | 16,500 | 58% | 16,500 | 44% | 21,750 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 8,874 | 79% | 11,300 | 73% | 12,100 | 56% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 7,422 | 74% | 10,000 | 67% | 11,000 | 51% | 14,500 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 8,823 | 71% | 12,500 | 61% | 14,500 | 44% | 20,250 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 8,758 | 81% | 10,850 | 67% | 13,050 | 48% | 18,225 |
| ![N](/src/mta_od_data/bullets/N.svg) | Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,217 | 66% | 12,400 | 59% | 14,000 | 45% | 18,120 |
| ![N](/src/mta_od_data/bullets/N.svg) | Canal St | Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,995 | 65% | 10,840 | 56% | 12,600 | 43% | 16,308 |
| ![D](/src/mta_od_data/bullets/D.svg) | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 7,802 | 63% | 12,400 | 56% | 14,000 | 43% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,957 | 56% | 12,400 | 50% | 14,000 | 38% | 18,120 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,616 | 61% | 12,500 | 53% | 14,500 | 39% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,919 | 47% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 6,676 | 72% | 9,280 | 60% | 11,200 | 46% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:30 PM to 6:30 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 6,112 | 76% | 8,000 | 62% | 9,800 | 48% | 12,684 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,433 | 74% | 8,680 | 62% | 10,440 | 45% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,660 | 65% | 8,680 | 54% | 10,440 | 40% | 14,148 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 5,212 | 42% | 12,540 | 42% | 12,540 | 32% | 16,530 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,581 | 29% | 12,540 | 29% | 12,540 | 22% | 16,530 |
| ![C](/src/mta_od_data/bullets/C.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 9:15 AM to 10:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 5,106 | 146% | 3,485 | 56% | 9,188 | 40% | 12,673 |
| ![C](/src/mta_od_data/bullets/C.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,809 | 66% | 7,287 | 52% | 9,188 | 38% | 12,673 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,609 | 100% | 4,600 | 79% | 5,800 | 57% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,509 | 98% | 4,600 | 78% | 5,800 | 56% | 8,100 |
| ![J](/src/mta_od_data/bullets/J.svg) | Myrtle Av | Marcy Av | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,797 | 52% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,761 | 51% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,881 | 52% | 5,520 | 41% | 6,960 | 31% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | 5:00 PM to 6:00 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,219 | 40% | 5,520 | 32% | 6,960 | 24% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 566 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 522 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 161 | 15% | 1,100 | 6% | 2,900 | 4% | 4,050 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 157 | 7% | 2,300 | 5% | 2,900 | 4% | 4,050 |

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

| Route | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 17,801 | 110% | 16,200 | 102% | 17,400 | 75% | 23,580 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/53 St | Court Sq-23 St | 6:00 PM to 7:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 11,031 | 77% | 14,350 | 69% | 15,950 | 51% | 21,615 |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 19,621 | 99% | 19,720 | 99% | 19,720 | 73% | 26,724 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,382 | 92% | 24,360 | 92% | 24,360 | 68% | 33,012 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 6,836 | 105% | 6,500 | 89% | 7,700 | 67% | 10,150 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 9,942 | 88% | 11,300 | 82% | 12,100 | 62% | 15,950 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 8,612 | 98% | 8,800 | 87% | 9,900 | 66% | 13,050 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 8,828 | 88% | 10,000 | 80% | 11,000 | 61% | 14,500 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 10,336 | 91% | 11,300 | 85% | 12,100 | 65% | 15,950 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 8,320 | 95% | 8,800 | 84% | 9,900 | 64% | 13,050 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,238 | 105% | 4,025 | 84% | 5,075 | 60% | 7,088 |
| ![G](/src/mta_od_data/bullets/G.svg) | Greenpoint Av | 21 St | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,996 | 99% | 4,025 | 79% | 5,075 | 56% | 7,088 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 4:30 AM to 5:30 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 1,193 | 217% | 550 | 82% | 1,450 | 61% | 1,965 |
| ![E](/src/mta_od_data/bullets/E.svg) | Court Sq-23 St | Lexington Av/53 St | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,029 | 74% | 21,750 | 74% | 21,750 | 54% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 12,478 | 69% | 18,050 | 66% | 18,850 | 49% | 25,545 |
| ![7](/src/mta_od_data/bullets/7.svg) | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,739 | 93% | 8,360 | 80% | 9,680 | 61% | 12,760 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,461 | 147% | 4,400 | 67% | 9,680 | 51% | 12,760 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 9,687 | 89% | 10,840 | 77% | 12,600 | 59% | 16,308 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 7,987 | 86% | 9,280 | 71% | 11,200 | 55% | 14,496 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 8,107 | 81% | 10,000 | 74% | 11,000 | 56% | 14,500 |
| ![3](/src/mta_od_data/bullets/3.svg) | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 7,422 | 74% | 10,000 | 67% | 11,000 | 51% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 6,946 | 79% | 8,800 | 70% | 9,900 | 53% | 13,050 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,150 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| ![A](/src/mta_od_data/bullets/A.svg) | 125 St | 59 St-Columbus Circle | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 7,036 | 87% | 8,050 | 69% | 10,150 | 50% | 14,175 |
| ![A](/src/mta_od_data/bullets/A.svg) | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 13,474 | 68% | 19,900 | 66% | 20,300 | 48% | 28,350 |
| ![N](/src/mta_od_data/bullets/N.svg) | Lexington Av/63 St | 72 St | 4:45 PM to 5:45 PM | 1 ![N](/src/mta_od_data/bullets/N.svg) | 1.0 | 961 | 86% | 1,120 | 69% | 1,400 | 53% | 1,812 |
| ![N](/src/mta_od_data/bullets/N.svg) | Lexington Av/59 St | Queensboro Plaza | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 5,611 | 84% | 6,720 | 67% | 8,400 | 52% | 10,872 |
| ![N](/src/mta_od_data/bullets/N.svg) | Canal St | Atlantic Av | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 6,413 | 69% | 9,280 | 57% | 11,200 | 44% | 14,496 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 8,762 | 81% | 10,850 | 67% | 13,050 | 48% | 18,225 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 8,758 | 81% | 10,850 | 67% | 13,050 | 48% | 18,225 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:45 PM to 6:45 PM | 6 ![W](/src/mta_od_data/bullets/W.svg) | 6.0 | 5,575 | 83% | 6,720 | 66% | 8,400 | 51% | 10,872 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 6,676 | 72% | 9,280 | 60% | 11,200 | 46% | 14,496 |
| ![M](/src/mta_od_data/bullets/M.svg) | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,754 | 78% | 7,360 | 62% | 9,280 | 46% | 12,576 |
| ![M](/src/mta_od_data/bullets/M.svg) | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 5,004 | 78% | 6,440 | 62% | 8,120 | 45% | 11,004 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,655 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,913 | 67% | 8,800 | 60% | 9,900 | 45% | 13,050 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 5,858 | 73% | 8,000 | 60% | 9,800 | 46% | 12,684 |
| ![D](/src/mta_od_data/bullets/D.svg) | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 4,496 | 67% | 6,720 | 54% | 8,400 | 41% | 10,872 |
| ![C](/src/mta_od_data/bullets/C.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 4,559 | 73% | 6,246 | 58% | 7,876 | 42% | 10,863 |
| ![C](/src/mta_od_data/bullets/C.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,809 | 66% | 7,287 | 52% | 9,188 | 38% | 12,673 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,616 | 61% | 12,500 | 53% | 14,500 | 39% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | Union St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 5,099 | 55% | 9,200 | 44% | 11,600 | 32% | 15,720 |
| ![J](/src/mta_od_data/bullets/J.svg) | Gates Av | Kosciuszko St | 8:00 AM to 9:00 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 1,155 | 63% | 1,840 | 50% | 2,320 | 37% | 3,144 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | 8:30 AM to 9:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 3,256 | 59% | 5,520 | 47% | 6,960 | 35% | 9,432 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,407 | 53% | 6,440 | 42% | 8,120 | 31% | 11,004 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Van Siclen Av | Alabama Av | 6:45 AM to 7:45 AM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 547 | 59% | 920 | 47% | 1,160 | 35% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | 7:15 AM to 8:15 AM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,507 | 55% | 2,760 | 43% | 3,480 | 32% | 4,716 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Alabama Av | Van Siclen Av | 4:30 PM to 5:30 PM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 444 | 48% | 920 | 38% | 1,160 | 28% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | 5:30 PM to 6:30 PM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,319 | 48% | 2,760 | 38% | 3,480 | 28% | 4,716 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 5,157 | 43% | 11,880 | 43% | 11,880 | 33% | 15,660 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 3,481 | 29% | 11,880 | 29% | 11,880 | 22% | 15,660 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 566 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 522 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 6:00 AM to 7:00 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 134 | 16% | 825 | 6% | 2,175 | 4% | 3,038 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 157 | 7% | 2,300 | 5% | 2,900 | 4% | 4,050 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,928 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,125 | 65% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 32,990 | 76% | 43,500 | 76% | 43,500 | 56% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 24,244 | 58% | 41,650 | 58% | 42,050 | 43% | 56,985 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,382 | 92% | 24,360 | 92% | 24,360 | 68% | 33,012 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 20,451 | 98% | 20,880 | 98% | 20,880 | 72% | 28,296 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 20,312 | 81% | 25,200 | 77% | 26,400 | 58% | 34,800 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 19,157 | 72% | 26,500 | 70% | 27,500 | 53% | 36,250 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,649 | 61% | 30,487 | 58% | 32,388 | 41% | 45,073 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 17,904 | 64% | 27,996 | 60% | 29,626 | 43% | 41,238 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,509 | 61% | 30,487 | 57% | 32,388 | 41% | 45,073 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 17,269 | 59% | 29,037 | 56% | 30,938 | 40% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,842 | 72% | 24,800 | 64% | 28,000 | 49% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,404 | 77% | 20,120 | 65% | 23,800 | 50% | 30,804 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 17,387 | 82% | 21,300 | 75% | 23,100 | 57% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 16,658 | 83% | 20,100 | 76% | 22,000 | 57% | 29,000 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,621 | 66% | 25,200 | 63% | 26,400 | 48% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,608 | 54% | 25,200 | 52% | 26,400 | 39% | 34,800 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 16,163 | 75% | 21,690 | 63% | 25,650 | 47% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 14,784 | 63% | 23,340 | 55% | 27,100 | 40% | 36,558 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,953 | 53% | 30,250 | 53% | 30,250 | 40% | 39,875 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,876 | 47% | 31,460 | 47% | 31,460 | 36% | 41,470 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 15,800 | 68% | 23,250 | 58% | 27,050 | 43% | 36,345 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,989 | 69% | 21,690 | 58% | 25,650 | 43% | 34,533 |
| Broadway express | 14 St-Union Sq | Canal St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,684 | 72% | 21,680 | 62% | 25,200 | 48% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 15,661 | 67% | 23,240 | 59% | 26,600 | 45% | 34,428 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 15,202 | 76% | 19,900 | 75% | 20,300 | 55% | 27,510 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,458 | 53% | 21,750 | 53% | 21,750 | 39% | 29,475 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 15,126 | 64% | 23,560 | 57% | 26,680 | 42% | 36,156 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 12,573 | 43% | 29,110 | 41% | 31,030 | 30% | 42,051 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 15,085 | 64% | 23,630 | 56% | 27,150 | 41% | 36,771 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,337 | 57% | 21,780 | 48% | 25,700 | 36% | 34,746 |
| 4 Av express | 36 St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 14,922 | 64% | 23,240 | 56% | 26,600 | 43% | 34,428 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,286 | 61% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,205 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,652 | 46% | 25,200 | 44% | 26,400 | 33% | 34,800 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 13,651 | 59% | 23,200 | 59% | 23,200 | 42% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 11,980 | 55% | 21,750 | 55% | 21,750 | 39% | 30,375 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,102 | 60% | 21,690 | 51% | 25,650 | 38% | 34,533 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,155 | 55% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,655 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 10,223 | 52% | 19,800 | 52% | 19,800 | 39% | 26,100 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,487 | 58% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,870 | 55% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,226 | 75% | 16,200 | 70% | 17,400 | 52% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 11,309 | 70% | 16,200 | 65% | 17,400 | 48% | 23,580 |
| Eastern Pkwy express | Nevins St | Borough Hall | 8:15 AM to 9:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,029 | 48% | 25,200 | 46% | 26,400 | 35% | 34,800 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,894 | 39% | 25,200 | 37% | 26,400 | 28% | 34,800 |
| Flushing local | 69 St | 61 St-Woodside | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,411 | 36% | 31,460 | 36% | 31,460 | 28% | 41,470 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 4:30 PM to 5:30 PM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 7,768 | 71% | 11,000 | 64% | 12,100 | 49% | 15,950 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 11,407 | 84% | 13,520 | 74% | 15,400 | 57% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,528 | 71% | 11,960 | 61% | 14,000 | 47% | 18,120 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,306 | 35% | 31,850 | 33% | 34,050 | 25% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,826 | 36% | 30,200 | 33% | 32,600 | 25% | 42,900 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 11,271 | 45% | 25,200 | 43% | 26,400 | 32% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,273 | 46% | 20,000 | 42% | 22,000 | 32% | 29,000 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 11,158 | 55% | 20,160 | 48% | 23,200 | 35% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,778 | 49% | 17,920 | 42% | 20,880 | 31% | 28,296 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 11,023 | 52% | 21,000 | 52% | 21,000 | 41% | 27,180 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 8,834 | 42% | 21,000 | 42% | 21,000 | 33% | 27,180 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 10,731 | 54% | 19,775 | 48% | 22,475 | 35% | 30,728 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 7,957 | 47% | 17,100 | 39% | 20,300 | 29% | 27,750 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,136 | 75% | 13,520 | 66% | 15,400 | 51% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,558 | 63% | 13,520 | 56% | 15,400 | 43% | 19,932 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 9,976 | 53% | 18,800 | 48% | 20,900 | 36% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 9,808 | 46% | 21,300 | 42% | 23,100 | 32% | 30,450 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,964 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,119 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,862 | 57% | 17,330 | 46% | 21,350 | 34% | 28,671 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,702 | 55% | 17,740 | 46% | 21,300 | 34% | 28,458 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,828 | 53% | 18,700 | 53% | 18,700 | 40% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,626 | 58% | 16,500 | 58% | 16,500 | 44% | 21,750 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 9,804 | 44% | 22,500 | 38% | 26,100 | 28% | 35,370 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 7,676 | 46% | 16,560 | 37% | 20,880 | 27% | 28,296 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,622 | 58% | 16,500 | 58% | 16,500 | 44% | 21,750 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,928 | 45% | 19,800 | 45% | 19,800 | 34% | 26,100 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,405 | 34% | 27,996 | 32% | 29,626 | 23% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,725 | 31% | 27,996 | 29% | 29,626 | 22% | 40,338 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,952 | 64% | 13,900 | 63% | 14,300 | 47% | 18,850 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 7,122 | 63% | 11,300 | 59% | 12,100 | 45% | 15,950 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 8,721 | 41% | 21,300 | 38% | 23,100 | 29% | 30,450 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,809 | 34% | 20,000 | 31% | 22,000 | 23% | 29,000 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,720 | 50% | 17,600 | 44% | 19,800 | 33% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,584 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 8,296 | 60% | 13,860 | 57% | 14,520 | 43% | 19,140 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 8,101 | 45% | 18,150 | 45% | 18,150 | 34% | 23,925 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,034 | 46% | 17,600 | 41% | 19,800 | 31% | 26,100 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,966 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,994 | 64% | 12,500 | 55% | 14,500 | 39% | 20,250 |
| Brighton express | Prospect Park | Church Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,124 | 56% | 10,850 | 47% | 13,050 | 34% | 18,225 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,791 | 41% | 18,800 | 37% | 20,900 | 28% | 27,550 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,219 | 31% | 20,000 | 28% | 22,000 | 21% | 29,000 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 7,637 | 41% | 18,800 | 37% | 20,900 | 28% | 27,550 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 6,516 | 31% | 21,300 | 28% | 23,100 | 21% | 30,450 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,616 | 61% | 12,500 | 53% | 14,500 | 39% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,919 | 47% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| 4 Av local | Union St | Atlantic Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,182 | 57% | 12,500 | 50% | 14,500 | 37% | 19,650 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,880 | 47% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,805 | 29% | 23,200 | 29% | 23,200 | 21% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 5,191 | 26% | 19,900 | 26% | 20,300 | 18% | 28,350 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,795 | 54% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,782 | 46% | 12,500 | 40% | 14,500 | 29% | 19,650 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,791 | 28% | 24,200 | 28% | 24,200 | 21% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,195 | 26% | 24,200 | 26% | 24,200 | 19% | 31,900 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,433 | 74% | 8,680 | 62% | 10,440 | 45% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,280 | 61% | 8,680 | 51% | 10,440 | 37% | 14,148 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,334 | 45% | 14,100 | 38% | 16,500 | 29% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,246 | 66% | 8,000 | 30% | 17,600 | 23% | 23,200 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 6,253 | 58% | 10,840 | 50% | 12,600 | 38% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,242 | 48% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 6,196 | 55% | 11,300 | 51% | 12,100 | 39% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,515 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 6,128 | 38% | 16,200 | 35% | 17,400 | 26% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,323 | 29% | 18,050 | 28% | 18,850 | 21% | 25,545 |
| Brighton local | Parkside Av | Prospect Park | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,049 | 56% | 10,840 | 48% | 12,600 | 37% | 16,308 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,648 | 78% | 7,200 | 40% | 14,000 | 31% | 18,120 |
| Jamaica local | Hewes St | Marcy Av | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 5,942 | 59% | 10,000 | 51% | 11,600 | 38% | 15,720 |
| Jamaica local | Marcy Av | Hewes St | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,952 | 54% | 7,360 | 43% | 9,280 | 31% | 12,576 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,784 | 36% | 16,200 | 33% | 17,400 | 25% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,895 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,713 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,156 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,672 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,064 | 36% | 11,300 | 34% | 12,100 | 25% | 15,950 |
| Sea Beach | 8 Av | 59 St | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 5,672 | 40% | 14,120 | 37% | 15,400 | 28% | 19,932 |
| Sea Beach | 59 St | 8 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,598 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,660 | 65% | 8,680 | 54% | 10,440 | 40% | 14,148 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,154 | 70% | 7,360 | 56% | 9,280 | 41% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,611 | 45% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,157 | 41% | 12,500 | 36% | 14,500 | 25% | 20,250 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,403 | 48% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,187 | 42% | 10,000 | 38% | 11,000 | 29% | 14,500 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 5,333 | 46% | 11,480 | 42% | 12,760 | 31% | 17,292 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,933 | 30% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 5,212 | 42% | 12,540 | 42% | 12,540 | 32% | 16,530 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,581 | 29% | 12,540 | 29% | 12,540 | 22% | 16,530 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,899 | 43% | 11,480 | 38% | 12,760 | 28% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,129 | 41% | 10,000 | 36% | 11,600 | 26% | 15,720 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,874 | 67% | 7,287 | 53% | 9,188 | 38% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,261 | 58% | 7,287 | 46% | 9,188 | 34% | 12,673 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,792 | 42% | 11,480 | 38% | 12,760 | 28% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,964 | 31% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,744 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,110 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,609 | 100% | 4,600 | 79% | 5,800 | 57% | 8,100 |
| Crosstown | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,509 | 98% | 4,600 | 78% | 5,800 | 56% | 8,100 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 6:45 PM to 7:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 2 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 4,587 | 67% | 6,860 | 33% | 14,100 | 25% | 18,546 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,556 | 41% | 8,680 | 19% | 18,400 | 15% | 24,408 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,051 | 44% | 9,280 | 36% | 11,200 | 28% | 14,496 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,200 | 30% | 10,840 | 25% | 12,600 | 20% | 16,308 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,944 | 54% | 7,360 | 43% | 9,280 | 31% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,659 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,885 | 38% | 10,300 | 32% | 12,100 | 24% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,732 | 31% | 8,800 | 28% | 9,900 | 21% | 13,050 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,631 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 4:15 PM to 5:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,558 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,606 | 90% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,529 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,305 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,740 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 3,186 | 25% | 12,600 | 24% | 13,200 | 18% | 17,400 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,265 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,747 | 60% | 4,600 | 47% | 5,800 | 34% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,397 | 52% | 4,600 | 41% | 5,800 | 30% | 8,100 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,664 | 41% | 6,500 | 35% | 7,700 | 26% | 10,150 |
| Dyre Av | E 180 St | Morris Park | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,011 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,410 | 10% | 23,250 | 9% | 27,050 | 7% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 2,001 | 9% | 21,600 | 8% | 25,600 | 6% | 34,320 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,280 | 18% | 12,500 | 16% | 14,500 | 11% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,829 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,256 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,245 | 26% | 8,680 | 22% | 10,440 | 16% | 14,148 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 2,227 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,629 | 57% | 2,880 | 29% | 5,600 | 22% | 7,248 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,987 | 11% | 17,800 | 10% | 19,800 | 8% | 26,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,535 | 13% | 11,800 | 12% | 13,200 | 9% | 17,400 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,866 | 9% | 19,900 | 9% | 20,300 | 7% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,833 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,743 | 76% | 2,300 | 60% | 2,900 | 44% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,122 | 49% | 2,300 | 39% | 2,900 | 29% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,382 | 9% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 1,011 | 13% | 8,050 | 10% | 10,150 | 7% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 932 | 9% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 792 | 9% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:30 AM to 8:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 758 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 673 | 6% | 10,840 | 5% | 12,600 | 4% | 16,308 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 566 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 522 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 526 | 6% | 9,200 | 5% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 274 | 3% | 8,050 | 3% | 10,150 | 2% | 13,755 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 289 | 6% | 5,175 | 4% | 6,525 | 3% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 249 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 19,621 | 99% | 19,720 | 99% | 19,720 | 73% | 26,724 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,382 | 92% | 24,360 | 92% | 24,360 | 68% | 33,012 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,818 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 23,973 | 70% | 34,250 | 66% | 36,250 | 49% | 49,125 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 16,252 | 98% | 16,500 | 87% | 18,700 | 66% | 24,650 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 19,960 | 84% | 23,900 | 79% | 25,300 | 60% | 33,350 |
| Crosstown | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,238 | 105% | 4,025 | 84% | 5,075 | 60% | 7,088 |
| Crosstown | Greenpoint Av | 21 St | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,996 | 99% | 4,025 | 79% | 5,075 | 56% | 7,088 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 30,925 | 86% | 36,100 | 82% | 37,700 | 61% | 51,090 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 4:00 PM to 5:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 19,419 | 68% | 28,700 | 61% | 31,900 | 45% | 43,230 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,739 | 93% | 8,360 | 80% | 9,680 | 61% | 12,760 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,461 | 147% | 4,400 | 67% | 9,680 | 51% | 12,760 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 13,685 | 84% | 16,200 | 79% | 17,400 | 58% | 23,580 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 6:00 PM to 7:00 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,748 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 16,142 | 86% | 18,800 | 77% | 20,900 | 59% | 27,550 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 16,850 | 84% | 20,100 | 77% | 22,000 | 58% | 29,000 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 11,407 | 84% | 13,520 | 74% | 15,400 | 57% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,528 | 71% | 11,960 | 61% | 14,000 | 47% | 18,120 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,226 | 75% | 16,200 | 70% | 17,400 | 52% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 11,309 | 70% | 16,200 | 65% | 17,400 | 48% | 23,580 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 6,946 | 79% | 8,800 | 70% | 9,900 | 53% | 13,050 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,808 | 53% | 16,500 | 53% | 16,500 | 40% | 21,750 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 9,681 | 81% | 11,960 | 69% | 14,000 | 53% | 18,120 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,212 | 69% | 10,400 | 57% | 12,600 | 44% | 16,308 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 14,920 | 80% | 18,560 | 67% | 22,400 | 51% | 28,992 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,404 | 77% | 20,120 | 65% | 23,800 | 50% | 30,804 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 15,806 | 79% | 20,130 | 65% | 24,250 | 48% | 32,721 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 11,779 | 68% | 17,330 | 55% | 21,350 | 41% | 28,671 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 7,504 | 82% | 9,200 | 65% | 11,600 | 46% | 16,200 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,903 | 75% | 9,200 | 60% | 11,600 | 43% | 16,200 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,874 | 73% | 13,520 | 64% | 15,400 | 50% | 19,932 |
| Broadway express | Canal St | 14 St-Union Sq | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 14,063 | 70% | 20,120 | 59% | 23,800 | 46% | 30,804 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 9,265 | 74% | 12,500 | 64% | 14,500 | 46% | 20,250 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,756 | 70% | 12,500 | 60% | 14,500 | 43% | 20,250 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 6,309 | 72% | 8,800 | 64% | 9,900 | 48% | 13,050 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,952 | 64% | 13,900 | 63% | 14,300 | 47% | 18,850 |
| Flushing express | 61 St-Woodside | Junction Blvd | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,683 | 70% | 11,000 | 63% | 12,100 | 48% | 15,950 |
| Flushing express | Junction Blvd | 74 St-Broadway | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 7,514 | 49% | 15,290 | 48% | 15,730 | 36% | 20,735 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 15,068 | 73% | 20,596 | 63% | 23,826 | 45% | 33,138 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 17,904 | 64% | 27,996 | 60% | 29,626 | 43% | 41,238 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,621 | 66% | 25,200 | 63% | 26,400 | 48% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,884 | 68% | 17,600 | 60% | 19,800 | 46% | 26,100 |
| Culver express | 7 Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 911 | 79% | 1,150 | 63% | 1,450 | 46% | 1,965 |
| Culver express | Jay St-MetroTech | 7 Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 625 | 54% | 1,150 | 43% | 1,450 | 32% | 1,965 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,296 | 62% | 18,150 | 62% | 18,150 | 47% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,005 | 130% | 3,850 | 59% | 8,470 | 45% | 11,165 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,297 | 67% | 27,187 | 62% | 29,488 | 45% | 41,023 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 14,314 | 64% | 22,446 | 57% | 25,276 | 41% | 35,163 |
| 4 Av express | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 12,981 | 75% | 17,280 | 62% | 21,000 | 48% | 27,180 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,286 | 61% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,433 | 74% | 8,680 | 62% | 10,440 | 45% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 5,004 | 78% | 6,440 | 62% | 8,120 | 45% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 8,768 | 63% | 13,900 | 61% | 14,300 | 47% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,150 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 14,734 | 71% | 20,790 | 61% | 24,070 | 45% | 32,619 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 12,571 | 51% | 24,880 | 45% | 27,840 | 33% | 37,728 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 14,748 | 73% | 20,130 | 61% | 24,250 | 45% | 32,721 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 13,822 | 73% | 18,850 | 60% | 22,850 | 45% | 30,909 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,655 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| Lexington Av local | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,913 | 67% | 8,800 | 60% | 9,900 | 45% | 13,050 |
| Brighton express | Church Av | Prospect Park | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 7,005 | 76% | 9,200 | 60% | 11,600 | 43% | 16,200 |
| Brighton express | Prospect Park | Church Av | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 5,352 | 66% | 8,050 | 53% | 10,150 | 38% | 14,175 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,630 | 67% | 14,350 | 60% | 15,950 | 45% | 21,615 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,294 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 623 | 125% | 500 | 57% | 1,100 | 43% | 1,450 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 4,156 | 64% | 6,500 | 54% | 7,700 | 41% | 10,150 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 4,393 | 58% | 7,600 | 50% | 8,800 | 38% | 11,600 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,154 | 70% | 7,360 | 56% | 9,280 | 41% | 12,576 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,475 | 69% | 6,440 | 55% | 8,120 | 41% | 11,004 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,825 | 63% | 7,600 | 55% | 8,800 | 42% | 11,600 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 4:30 AM to 5:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 522 | 104% | 500 | 47% | 1,100 | 36% | 1,450 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,239 | 45% | 13,900 | 44% | 14,300 | 33% | 18,850 |
| Jamaica local | Hewes St | Marcy Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,627 | 65% | 8,680 | 54% | 10,440 | 40% | 14,148 |
| Jamaica local | Marcy Av | Hewes St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,744 | 58% | 6,440 | 46% | 8,120 | 34% | 11,004 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,874 | 67% | 7,287 | 53% | 9,188 | 38% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,771 | 60% | 6,246 | 48% | 7,876 | 35% | 10,863 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,537 | 66% | 16,050 | 53% | 19,950 | 39% | 26,859 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,574 | 56% | 18,850 | 46% | 22,850 | 34% | 30,909 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 11,001 | 59% | 18,800 | 53% | 20,900 | 40% | 27,550 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,205 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,616 | 61% | 12,500 | 53% | 14,500 | 39% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,919 | 47% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 11,023 | 52% | 21,000 | 52% | 21,000 | 41% | 27,180 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 8,674 | 49% | 17,560 | 48% | 18,200 | 37% | 23,556 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 10,839 | 62% | 17,360 | 52% | 20,880 | 38% | 28,296 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 7,928 | 54% | 14,720 | 43% | 18,560 | 32% | 25,152 |
| 4 Av local | Union St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 6,693 | 62% | 10,850 | 51% | 13,050 | 38% | 17,685 |
| 4 Av local | Atlantic Av | Union St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 5,099 | 55% | 9,200 | 44% | 11,600 | 32% | 15,720 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,735 | 62% | 17,330 | 50% | 21,350 | 37% | 28,671 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,761 | 58% | 20,130 | 48% | 24,250 | 36% | 32,721 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 548 | 110% | 500 | 50% | 1,100 | 38% | 1,450 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,847 | 50% | 23,900 | 47% | 25,300 | 36% | 33,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 8,303 | 44% | 18,800 | 40% | 20,900 | 30% | 27,550 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 6,253 | 58% | 10,840 | 50% | 12,600 | 38% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 5,021 | 54% | 9,280 | 45% | 11,200 | 35% | 14,496 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 6,412 | 59% | 10,850 | 49% | 13,050 | 36% | 17,685 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,782 | 46% | 12,500 | 40% | 14,500 | 29% | 19,650 |
| Brighton local | Parkside Av | Prospect Park | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,461 | 59% | 9,280 | 49% | 11,200 | 38% | 14,496 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,723 | 51% | 9,280 | 42% | 11,200 | 33% | 14,496 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 683 | 95% | 720 | 49% | 1,400 | 38% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 610 | 85% | 720 | 44% | 1,400 | 34% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,575 | 73% | 2,160 | 37% | 4,200 | 29% | 5,436 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:15 AM to 6:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,340 | 62% | 2,160 | 32% | 4,200 | 25% | 5,436 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 9,976 | 53% | 18,800 | 48% | 20,900 | 36% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,373 | 51% | 16,400 | 45% | 18,700 | 34% | 24,650 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,747 | 60% | 4,600 | 47% | 5,800 | 34% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,228 | 55% | 4,025 | 44% | 5,075 | 31% | 7,088 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 8,026 | 59% | 13,620 | 47% | 17,100 | 35% | 23,022 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,702 | 55% | 17,740 | 46% | 21,300 | 34% | 28,458 |
| Sea Beach | 8 Av | 59 St | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 4,545 | 57% | 8,000 | 46% | 9,800 | 36% | 12,684 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,890 | 49% | 8,000 | 40% | 9,800 | 31% | 12,684 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,607 | 52% | 16,400 | 46% | 18,700 | 35% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,584 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,964 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,119 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,941 | 49% | 10,000 | 45% | 11,000 | 34% | 14,500 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,678 | 48% | 7,600 | 42% | 8,800 | 32% | 11,600 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 4,914 | 51% | 9,700 | 45% | 11,000 | 34% | 14,500 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,365 | 44% | 10,000 | 40% | 11,000 | 30% | 14,500 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,692 | 55% | 6,720 | 44% | 8,400 | 34% | 10,872 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,632 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 5,157 | 43% | 11,880 | 43% | 11,880 | 33% | 15,660 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 3,481 | 29% | 11,880 | 29% | 11,880 | 22% | 15,660 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,007 | 54% | 9,200 | 43% | 11,600 | 31% | 16,200 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,812 | 47% | 8,050 | 38% | 10,150 | 27% | 14,175 |
| Nassau St | Delancey St-Essex St | Bowery | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,954 | 50% | 10,000 | 43% | 11,600 | 32% | 15,720 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,220 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 8,413 | 54% | 15,640 | 43% | 19,720 | 31% | 26,724 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 7,556 | 48% | 15,640 | 38% | 19,720 | 28% | 26,724 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,461 | 54% | 6,440 | 43% | 8,120 | 31% | 11,004 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,494 | 47% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,944 | 54% | 7,360 | 43% | 9,280 | 31% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 9:00 AM to 10:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,045 | 47% | 6,440 | 37% | 8,120 | 28% | 11,004 |
| Jamaica express | Myrtle Av | Marcy Av | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,476 | 53% | 2,760 | 42% | 3,480 | 31% | 4,716 |
| Jamaica express | Marcy Av | Myrtle Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,913 | 45% | 8,680 | 37% | 10,440 | 28% | 14,148 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,408 | 53% | 6,440 | 42% | 8,120 | 31% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,282 | 45% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,606 | 90% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,529 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,614 | 46% | 16,400 | 41% | 18,700 | 31% | 24,650 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,715 | 42% | 6,500 | 35% | 7,700 | 27% | 10,150 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 445 | 49% | 900 | 40% | 1,100 | 31% | 1,450 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,672 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,963 | 44% | 4,500 | 36% | 5,500 | 27% | 7,250 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,345 | 45% | 16,400 | 39% | 18,700 | 30% | 24,650 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,150 | 38% | 16,400 | 33% | 18,700 | 25% | 24,650 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 7,620 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 9:30 PM to 10:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,751 | 70% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 6,341 | 48% | 13,146 | 38% | 16,576 | 28% | 23,013 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,499 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,659 | 101% | 1,650 | 38% | 4,350 | 28% | 5,895 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:15 PM to 5:15 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 4,835 | 34% | 14,350 | 30% | 15,950 | 22% | 21,615 |
| Dyre Av | Morris Park | E 180 St | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,475 | 46% | 5,400 | 38% | 6,600 | 28% | 8,700 |
| Dyre Av | E 180 St | Morris Park | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,850 | 34% | 5,400 | 28% | 6,600 | 21% | 8,700 |
| Nostrand Av | Sterling St | President St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 6,902 | 42% | 16,400 | 37% | 18,700 | 28% | 24,650 |
| Nostrand Av | President St | Sterling St | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,980 | 66% | 3,000 | 30% | 6,600 | 23% | 8,700 |
| Concourse local | 145 St | 155 St | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,020 | 70% | 5,760 | 36% | 11,200 | 28% | 14,496 |
| Concourse local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,927 | 42% | 6,900 | 34% | 8,700 | 24% | 12,150 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,305 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,740 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,568 | 42% | 10,850 | 35% | 13,050 | 26% | 17,685 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,289 | 36% | 9,200 | 28% | 11,600 | 21% | 15,720 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,713 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,156 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 3,042 | 40% | 7,600 | 35% | 8,800 | 26% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,300 | 35% | 6,500 | 30% | 7,700 | 23% | 10,150 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,466 | 90% | 2,750 | 34% | 7,250 | 25% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,081 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 6:15 AM to 7:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,362 | 88% | 4,950 | 33% | 13,050 | 24% | 18,225 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,715 | 40% | 9,200 | 32% | 11,600 | 23% | 16,200 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,826 | 36% | 30,200 | 33% | 32,600 | 25% | 42,900 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,306 | 35% | 31,850 | 33% | 34,050 | 25% | 44,865 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,017 | 37% | 5,520 | 29% | 6,960 | 21% | 9,432 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,775 | 32% | 5,520 | 26% | 6,960 | 19% | 9,432 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 2,196 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,265 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,791 | 28% | 24,200 | 28% | 24,200 | 21% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:45 PM to 6:45 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 6 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 6,052 | 26% | 22,990 | 26% | 22,990 | 20% | 30,305 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 566 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 522 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,337 | 61% | 2,200 | 23% | 5,800 | 17% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,462 | 25% | 5,750 | 20% | 7,250 | 14% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,344 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,274 | 14% | 8,800 | 13% | 9,900 | 10% | 13,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 1,013 | 15% | 6,900 | 12% | 8,700 | 9% | 11,790 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 971 | 14% | 6,900 | 11% | 8,700 | 8% | 11,790 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,417 | 13% | 10,840 | 11% | 12,600 | 9% | 16,308 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,010 | 13% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,756 | 11% | 16,200 | 10% | 17,400 | 7% | 23,580 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,833 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 717 | 11% | 6,720 | 9% | 8,400 | 7% | 10,872 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 637 | 8% | 8,000 | 7% | 9,800 | 5% | 12,684 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 843 | 9% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:00 AM to 8:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 613 | 9% | 6,720 | 7% | 8,400 | 6% | 10,872 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 6:00 AM to 7:00 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 208 | 15% | 1,375 | 6% | 3,625 | 4% | 5,062 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 215 | 6% | 3,450 | 5% | 4,350 | 4% | 6,075 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 526 | 6% | 9,200 | 5% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 241 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,928 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 32,990 | 76% | 43,500 | 76% | 43,500 | 56% | 58,950 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 32,575 | 78% | 41,650 | 77% | 42,050 | 57% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,125 | 65% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 13 ![E](/src/mta_od_data/bullets/E.svg) | 27.0 | 27,018 | 71% | 37,950 | 69% | 39,150 | 51% | 53,055 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 24,495 | 56% | 43,500 | 56% | 43,500 | 42% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 24,244 | 58% | 41,650 | 58% | 42,050 | 43% | 56,985 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,382 | 92% | 24,360 | 92% | 24,360 | 68% | 33,012 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 22,325 | 54% | 41,650 | 53% | 42,050 | 39% | 56,985 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,302 | 87% | 24,360 | 87% | 24,360 | 65% | 33,012 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 20,827 | 85% | 24,360 | 85% | 24,360 | 63% | 33,012 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 20,451 | 98% | 20,880 | 98% | 20,880 | 72% | 28,296 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 20,312 | 81% | 25,200 | 77% | 26,400 | 58% | 34,800 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 19,621 | 99% | 19,720 | 99% | 19,720 | 73% | 26,724 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 19,157 | 72% | 26,500 | 70% | 27,500 | 53% | 36,250 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,649 | 61% | 30,487 | 58% | 32,388 | 41% | 45,073 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,509 | 61% | 30,487 | 57% | 32,388 | 41% | 45,073 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 18,130 | 87% | 20,880 | 87% | 20,880 | 64% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,069 | 65% | 27,996 | 61% | 29,626 | 44% | 41,238 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 17,904 | 64% | 27,996 | 60% | 29,626 | 43% | 41,238 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,842 | 72% | 24,800 | 64% | 28,000 | 49% | 36,240 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 17,387 | 82% | 21,300 | 75% | 23,100 | 57% | 30,450 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 17,269 | 59% | 29,037 | 56% | 30,938 | 40% | 43,048 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 17,232 | 65% | 26,500 | 63% | 27,500 | 48% | 36,250 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 17,072 | 39% | 43,500 | 39% | 43,500 | 29% | 58,950 |
| Canarsie | Lorimer St | Bedford Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 16,743 | 69% | 24,360 | 69% | 24,360 | 51% | 33,012 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 16,658 | 83% | 20,100 | 76% | 22,000 | 57% | 29,000 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,621 | 66% | 25,200 | 63% | 26,400 | 48% | 34,800 |
| Lexington Av express | Grand Central-42 St | 59 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,543 | 66% | 25,200 | 63% | 26,400 | 48% | 34,800 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,493 | 77% | 21,400 | 71% | 23,100 | 54% | 30,450 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,437 | 77% | 21,300 | 71% | 23,100 | 54% | 30,450 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,409 | 62% | 26,500 | 60% | 27,500 | 45% | 36,250 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 16,163 | 75% | 21,690 | 63% | 25,650 | 47% | 34,533 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 16,142 | 86% | 18,800 | 77% | 20,900 | 59% | 27,550 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 8:00 AM to 9:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 16,092 | 67% | 23,900 | 64% | 25,300 | 48% | 33,350 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,969 | 57% | 27,996 | 54% | 29,626 | 39% | 41,238 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,953 | 53% | 30,250 | 53% | 30,250 | 40% | 39,875 |
| Lexington Av express | 59 St | Grand Central-42 St | 7:30 AM to 8:30 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 15,874 | 60% | 26,500 | 58% | 27,500 | 44% | 36,250 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 15,800 | 68% | 23,250 | 58% | 27,050 | 43% | 36,345 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,766 | 63% | 25,200 | 60% | 26,400 | 45% | 34,800 |
| Broadway express | 14 St-Union Sq | Canal St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,684 | 72% | 21,680 | 62% | 25,200 | 48% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 15,661 | 67% | 23,240 | 59% | 26,600 | 45% | 34,428 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,527 | 73% | 21,400 | 67% | 23,100 | 51% | 30,450 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,524 | 72% | 21,680 | 62% | 25,200 | 48% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,444 | 49% | 31,460 | 49% | 31,460 | 37% | 41,470 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,406 | 61% | 25,200 | 58% | 26,400 | 44% | 34,800 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,404 | 77% | 20,120 | 65% | 23,800 | 50% | 30,804 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 15,202 | 76% | 19,900 | 75% | 20,300 | 55% | 27,510 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,188 | 76% | 20,000 | 69% | 22,000 | 52% | 29,000 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 15,126 | 64% | 23,560 | 57% | 26,680 | 42% | 36,156 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 15,100 | 36% | 41,650 | 36% | 42,050 | 26% | 56,985 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 15,085 | 64% | 23,630 | 56% | 27,150 | 41% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,056 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 15,039 | 52% | 29,040 | 52% | 29,040 | 39% | 38,280 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,989 | 69% | 21,690 | 58% | 25,650 | 43% | 34,533 |
| 4 Av express | 36 St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 14,922 | 64% | 23,240 | 56% | 26,600 | 43% | 34,428 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,878 | 69% | 21,690 | 58% | 25,650 | 43% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,876 | 47% | 31,460 | 47% | 31,460 | 36% | 41,470 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,800 | 68% | 21,690 | 58% | 25,650 | 43% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 14,784 | 63% | 23,340 | 55% | 27,100 | 40% | 36,558 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 14,734 | 71% | 20,790 | 61% | 24,070 | 45% | 32,619 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,677 | 45% | 32,670 | 45% | 32,670 | 34% | 43,065 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 14,590 | 42% | 35,090 | 42% | 35,090 | 32% | 46,255 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,577 | 59% | 24,800 | 52% | 28,000 | 40% | 36,240 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,499 | 72% | 20,040 | 60% | 24,200 | 45% | 32,508 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,486 | 46% | 31,460 | 46% | 31,460 | 35% | 41,470 |
| Canarsie | Graham Av | Lorimer St | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 14,466 | 59% | 24,360 | 59% | 24,360 | 44% | 33,012 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,314 | 71% | 20,040 | 59% | 24,200 | 44% | 32,508 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,205 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Canarsie | Bedford Av | Lorimer St | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 14,192 | 68% | 20,880 | 68% | 20,880 | 50% | 28,296 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 14,001 | 55% | 25,410 | 55% | 25,410 | 42% | 33,495 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 14,001 | 55% | 25,410 | 55% | 25,410 | 42% | 33,495 |
| Broadway-7 Av express | Chambers St | 14 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 13,988 | 74% | 18,800 | 67% | 20,900 | 51% | 27,550 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,876 | 48% | 29,037 | 45% | 30,938 | 32% | 43,048 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 13,775 | 42% | 32,670 | 42% | 32,670 | 32% | 43,065 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 13,771 | 59% | 23,340 | 51% | 27,100 | 38% | 36,558 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,686 | 60% | 22,640 | 54% | 25,520 | 40% | 34,584 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 13,651 | 59% | 23,200 | 59% | 23,200 | 42% | 32,400 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,608 | 54% | 25,200 | 52% | 26,400 | 39% | 34,800 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,604 | 63% | 21,690 | 53% | 25,650 | 39% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 13,545 | 41% | 32,670 | 41% | 32,670 | 31% | 43,065 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,441 | 62% | 21,710 | 53% | 25,230 | 39% | 34,191 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 13,306 | 47% | 28,580 | 43% | 30,740 | 32% | 41,658 |
| Lexington Av express | 86 St | 125 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 13,179 | 55% | 23,900 | 52% | 25,300 | 40% | 33,350 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,102 | 60% | 21,690 | 51% | 25,650 | 38% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 13,076 | 43% | 30,250 | 43% | 30,250 | 33% | 39,875 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,857 | 39% | 32,670 | 39% | 32,670 | 30% | 43,065 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 12,852 | 57% | 22,640 | 50% | 25,520 | 37% | 34,584 |
| Broadway-7 Av express | 14 St | Chambers St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,834 | 64% | 20,100 | 58% | 22,000 | 44% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,697 | 40% | 31,460 | 40% | 31,460 | 31% | 41,470 |
| Canarsie | Grand St | Graham Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,666 | 52% | 24,360 | 52% | 24,360 | 38% | 33,012 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,655 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,625 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 12,573 | 43% | 29,110 | 41% | 31,030 | 30% | 42,051 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 12,571 | 51% | 24,880 | 45% | 27,840 | 33% | 37,728 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 12,537 | 41% | 30,250 | 41% | 30,250 | 31% | 39,875 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,487 | 58% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,426 | 57% | 21,690 | 48% | 25,650 | 36% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 12,413 | 37% | 33,880 | 37% | 33,880 | 28% | 44,660 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,376 | 57% | 21,690 | 48% | 25,650 | 36% | 34,533 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 12,343 | 44% | 27,996 | 42% | 29,626 | 30% | 41,238 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,337 | 57% | 21,780 | 48% | 25,700 | 36% | 34,746 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,286 | 61% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 12,254 | 56% | 22,000 | 56% | 22,000 | 42% | 29,000 |
| Canarsie | Montrose Av | Grand St | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,253 | 50% | 24,360 | 50% | 24,360 | 37% | 33,012 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,226 | 75% | 16,200 | 70% | 17,400 | 52% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,122 | 39% | 31,460 | 39% | 31,460 | 29% | 41,470 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 12,110 | 61% | 19,720 | 61% | 19,720 | 45% | 26,724 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 12,087 | 36% | 33,880 | 36% | 33,880 | 27% | 44,660 |
| Eastern Pkwy express | Nevins St | Borough Hall | 8:15 AM to 9:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,029 | 48% | 25,200 | 46% | 26,400 | 35% | 34,800 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,015 | 48% | 25,200 | 46% | 26,400 | 35% | 34,800 |
| Lexington Av local | 59 St | 51 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 11,985 | 54% | 22,000 | 54% | 22,000 | 41% | 29,000 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 11,980 | 55% | 21,750 | 55% | 21,750 | 39% | 30,375 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 11,956 | 40% | 30,250 | 40% | 30,250 | 30% | 39,875 |
| Broadway-7 Av express | 72 St | 96 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,876 | 59% | 20,000 | 54% | 22,000 | 41% | 29,000 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,870 | 55% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 11,838 | 45% | 26,500 | 43% | 27,500 | 33% | 36,250 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,725 | 56% | 20,900 | 56% | 20,900 | 43% | 27,550 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,652 | 46% | 25,200 | 44% | 26,400 | 33% | 34,800 |
| Canarsie | Morgan Av | Montrose Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 11,645 | 48% | 24,360 | 48% | 24,360 | 35% | 33,012 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,458 | 53% | 21,750 | 53% | 21,750 | 39% | 29,475 |
| Flushing local | 69 St | 61 St-Woodside | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,411 | 36% | 31,460 | 36% | 31,460 | 28% | 41,470 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 11,407 | 84% | 13,520 | 74% | 15,400 | 57% | 19,932 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 11,399 | 55% | 20,880 | 55% | 20,880 | 40% | 28,296 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,388 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 11,309 | 70% | 16,200 | 65% | 17,400 | 48% | 23,580 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,306 | 35% | 31,850 | 33% | 34,050 | 25% | 44,865 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 11,279 | 45% | 25,200 | 43% | 26,400 | 32% | 34,800 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,276 | 56% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 11,271 | 45% | 25,200 | 43% | 26,400 | 32% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 11,158 | 55% | 20,160 | 48% | 23,200 | 35% | 31,440 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,155 | 55% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| Fulton St express | Utica Av | Nostrand Av | 7:30 AM to 8:30 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 11,087 | 51% | 21,750 | 51% | 21,750 | 37% | 30,375 |
| Lexington Av local | Grand Central-42 St | 33 St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 11,077 | 53% | 20,900 | 53% | 20,900 | 40% | 27,550 |
| 53 St | 5 Av/53 St | 7 Av | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 11,046 | 51% | 21,750 | 51% | 21,750 | 37% | 29,475 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 11,023 | 52% | 21,000 | 52% | 21,000 | 41% | 27,180 |
| Flushing local | 74 St-Broadway | 69 St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 11,021 | 34% | 32,670 | 34% | 32,670 | 26% | 43,065 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 11,018 | 68% | 16,200 | 63% | 17,400 | 47% | 23,580 |
| Canarsie | Jefferson St | Morgan Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 10,901 | 45% | 24,360 | 45% | 24,360 | 33% | 33,012 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 10,892 | 47% | 23,340 | 40% | 27,100 | 30% | 36,558 |
| 53 St | 7 Av | 5 Av/53 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 10,880 | 50% | 21,750 | 50% | 21,750 | 37% | 29,475 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,854 | 47% | 23,030 | 41% | 26,390 | 30% | 35,763 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,826 | 36% | 30,200 | 33% | 32,600 | 25% | 42,900 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 10,731 | 54% | 19,775 | 48% | 22,475 | 35% | 30,728 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 10,716 | 43% | 25,200 | 41% | 26,400 | 31% | 34,800 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,708 | 46% | 23,030 | 41% | 26,390 | 30% | 35,763 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 10,574 | 50% | 21,000 | 50% | 21,000 | 39% | 27,180 |
| 6 Av local | 14 St | 23 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 10,547 | 49% | 21,710 | 42% | 25,230 | 31% | 34,191 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,409 | 50% | 20,900 | 50% | 20,900 | 38% | 27,550 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 10,357 | 31% | 33,500 | 29% | 35,500 | 22% | 46,830 |
| Canarsie | Grand St | Montrose Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,341 | 52% | 19,720 | 52% | 19,720 | 39% | 26,724 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) | 14.0 | 10,293 | 62% | 16,720 | 61% | 16,940 | 46% | 22,330 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 10,249 | 47% | 22,000 | 47% | 22,000 | 35% | 29,000 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 10,231 | 47% | 21,710 | 41% | 25,230 | 30% | 34,191 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 10,223 | 52% | 19,800 | 52% | 19,800 | 39% | 26,100 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,136 | 75% | 13,520 | 66% | 15,400 | 51% | 19,932 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 8:00 AM to 9:00 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 10,134 | 29% | 35,090 | 29% | 35,090 | 22% | 46,255 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 10,096 | 32% | 31,780 | 30% | 34,100 | 22% | 45,018 |
| Canarsie | DeKalb Av | Jefferson St | 7:30 AM to 8:30 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 10,023 | 43% | 23,200 | 43% | 23,200 | 32% | 31,440 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 10,003 | 48% | 20,880 | 48% | 20,880 | 35% | 28,296 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 9,976 | 53% | 18,800 | 48% | 20,900 | 36% | 27,550 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,964 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,894 | 39% | 25,200 | 37% | 26,400 | 28% | 34,800 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,874 | 73% | 13,520 | 64% | 15,400 | 50% | 19,932 |
| Canarsie | 14 St-Union Sq | 6 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 9,873 | 41% | 24,360 | 41% | 24,360 | 30% | 33,012 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,862 | 57% | 17,330 | 46% | 21,350 | 34% | 28,671 |
| Lexington Av local | 51 St | 59 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,841 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,828 | 53% | 18,700 | 53% | 18,700 | 40% | 24,650 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 9,808 | 46% | 21,300 | 42% | 23,100 | 32% | 30,450 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 9,804 | 44% | 22,500 | 38% | 26,100 | 28% | 35,370 |
| Fulton St express | Nostrand Av | Utica Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,797 | 45% | 21,750 | 45% | 21,750 | 32% | 30,375 |
| 8 Av express | Chambers St | Canal St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,783 | 45% | 21,750 | 45% | 21,750 | 32% | 30,375 |
| Astoria | Broadway | 36 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 9,727 | 46% | 21,000 | 46% | 21,000 | 36% | 27,180 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,709 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,702 | 55% | 17,740 | 46% | 21,300 | 34% | 28,458 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,630 | 67% | 14,350 | 60% | 15,950 | 45% | 21,615 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,626 | 58% | 16,500 | 58% | 16,500 | 44% | 21,750 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,622 | 58% | 16,500 | 58% | 16,500 | 44% | 21,750 |
| Canarsie | Montrose Av | Morgan Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,620 | 49% | 19,720 | 49% | 19,720 | 36% | 26,724 |
| Fulton St express | Broadway Junction | Utica Av | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,505 | 44% | 21,750 | 44% | 21,750 | 31% | 30,375 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,486 | 59% | 16,200 | 55% | 17,400 | 40% | 23,580 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 9,473 | 50% | 18,890 | 42% | 22,750 | 31% | 30,483 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,441 | 66% | 14,350 | 59% | 15,950 | 44% | 21,615 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,441 | 58% | 16,200 | 54% | 17,400 | 40% | 23,580 |
| Lexington Av local | 33 St | Grand Central-42 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,419 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,405 | 34% | 27,996 | 32% | 29,626 | 23% | 40,338 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,383 | 50% | 18,700 | 50% | 18,700 | 38% | 24,650 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 9,297 | 61% | 15,290 | 59% | 15,730 | 45% | 20,735 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,278 | 52% | 17,740 | 44% | 21,300 | 33% | 28,458 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,273 | 46% | 20,000 | 42% | 22,000 | 32% | 29,000 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,264 | 56% | 16,500 | 56% | 16,500 | 43% | 21,750 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 9,215 | 32% | 28,480 | 30% | 31,200 | 22% | 41,088 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 9,136 | 52% | 17,600 | 46% | 19,800 | 35% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 5:15 PM to 6:15 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 9,097 | 38% | 23,900 | 36% | 25,300 | 27% | 33,350 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,963 | 51% | 17,600 | 45% | 19,800 | 34% | 26,100 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,955 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| Broadway local | 57 St-7 Av | 49 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,952 | 28% | 31,850 | 26% | 34,050 | 20% | 44,865 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,952 | 64% | 13,900 | 63% | 14,300 | 47% | 18,850 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,950 | 32% | 27,996 | 30% | 29,626 | 22% | 40,338 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,942 | 55% | 16,200 | 51% | 17,400 | 38% | 23,580 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,928 | 45% | 19,800 | 45% | 19,800 | 34% | 26,100 |
| Culver local | Smith-9 Sts | Carroll St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,913 | 44% | 20,225 | 40% | 22,475 | 29% | 30,668 |
| 8 Av express | Canal St | Chambers St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,903 | 41% | 21,750 | 41% | 21,750 | 29% | 30,375 |
| Canarsie | Morgan Av | Jefferson St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,841 | 45% | 19,720 | 45% | 19,720 | 33% | 26,724 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 8,834 | 42% | 21,000 | 42% | 21,000 | 33% | 27,180 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,808 | 53% | 16,500 | 53% | 16,500 | 40% | 21,750 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 5:30 PM to 6:30 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 8,801 | 37% | 23,900 | 35% | 25,300 | 26% | 33,350 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,778 | 49% | 17,920 | 42% | 20,880 | 31% | 28,296 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 8,750 | 38% | 23,200 | 38% | 23,200 | 27% | 32,400 |
| Fulton St express | Utica Av | Broadway Junction | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 8,747 | 38% | 23,200 | 38% | 23,200 | 27% | 32,400 |
| 8 Av local | 50 St | 42 St-PABT | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,725 | 31% | 27,996 | 29% | 29,626 | 22% | 40,338 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 8,721 | 41% | 21,300 | 38% | 23,100 | 29% | 30,450 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,720 | 50% | 17,600 | 44% | 19,800 | 33% | 26,100 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,719 | 40% | 21,750 | 40% | 21,750 | 29% | 30,375 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,676 | 46% | 18,800 | 42% | 20,900 | 31% | 27,550 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 8,674 | 49% | 17,560 | 48% | 18,200 | 37% | 23,556 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,614 | 45% | 18,950 | 40% | 21,750 | 29% | 29,715 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,613 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| Lexington Av local | 28 St | 23 St-Baruch College | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 8,575 | 41% | 20,900 | 41% | 20,900 | 31% | 27,550 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,558 | 63% | 13,520 | 56% | 15,400 | 43% | 19,932 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 7:00 AM to 8:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 8,553 | 39% | 21,750 | 39% | 21,750 | 29% | 29,475 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 8,531 | 30% | 28,480 | 27% | 31,200 | 21% | 41,088 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,528 | 71% | 11,960 | 61% | 14,000 | 47% | 18,120 |
| 8 Av express | 145 St | 125 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,526 | 68% | 12,500 | 59% | 14,500 | 42% | 20,250 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,526 | 46% | 18,700 | 46% | 18,700 | 35% | 24,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 8,522 | 34% | 25,200 | 32% | 26,400 | 24% | 34,800 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,499 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 8,496 | 32% | 26,500 | 31% | 27,500 | 23% | 36,250 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,479 | 43% | 19,800 | 43% | 19,800 | 32% | 26,100 |
| Lexington Av local | 68 St-Hunter College | 77 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,465 | 41% | 20,900 | 41% | 20,900 | 31% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,456 | 48% | 17,600 | 43% | 19,800 | 32% | 26,100 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,455 | 30% | 27,996 | 29% | 29,626 | 21% | 40,338 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,452 | 28% | 30,200 | 26% | 32,600 | 20% | 42,900 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 8:15 AM to 9:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,434 | 67% | 12,500 | 58% | 14,500 | 42% | 20,250 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,426 | 59% | 14,350 | 53% | 15,950 | 39% | 21,615 |
| Eastern Pkwy express | Borough Hall | Nevins St | 5:15 PM to 6:15 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 8,399 | 32% | 26,500 | 31% | 27,500 | 23% | 36,250 |
| 53 St | 7 Av | 50 St | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 8,395 | 39% | 21,750 | 39% | 21,750 | 28% | 29,475 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,388 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 8,381 | 34% | 24,360 | 34% | 24,360 | 25% | 33,012 |
| Broadway local | 49 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,363 | 28% | 30,060 | 26% | 32,700 | 19% | 43,206 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 8,296 | 60% | 13,860 | 57% | 14,520 | 43% | 19,140 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,271 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,180 | 41% | 19,800 | 41% | 19,800 | 31% | 26,100 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,178 | 41% | 19,800 | 41% | 19,800 | 31% | 26,100 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,168 | 39% | 20,900 | 39% | 20,900 | 30% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 6:00 PM to 7:00 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 8,168 | 45% | 18,050 | 43% | 18,850 | 32% | 25,545 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,141 | 37% | 21,750 | 37% | 21,750 | 27% | 30,375 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 8,101 | 45% | 18,150 | 45% | 18,150 | 34% | 23,925 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,092 | 49% | 16,500 | 49% | 16,500 | 37% | 21,750 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 8,084 | 65% | 12,400 | 58% | 14,000 | 45% | 18,120 |
| Canarsie | Jefferson St | DeKalb Av | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,053 | 41% | 19,720 | 41% | 19,720 | 30% | 26,724 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,034 | 46% | 17,600 | 41% | 19,800 | 31% | 26,100 |
| Lexington Av local | 23 St-Baruch College | 28 St | 8:15 AM to 9:15 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,014 | 38% | 20,900 | 38% | 20,900 | 29% | 27,550 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,994 | 64% | 12,500 | 55% | 14,500 | 39% | 20,250 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 7,988 | 28% | 28,480 | 26% | 31,200 | 19% | 41,088 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,964 | 38% | 20,800 | 34% | 23,200 | 25% | 31,680 |
| Broadway-7 Av local | 79 St | 72 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,960 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 7,957 | 47% | 17,100 | 39% | 20,300 | 29% | 27,750 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,945 | 37% | 21,300 | 34% | 23,100 | 26% | 30,450 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,943 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| SAS Phase 1 | 86 St | 72 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,927 | 59% | 13,520 | 51% | 15,400 | 40% | 19,932 |
| 4 Av express | 59 St | 36 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,901 | 64% | 12,400 | 56% | 14,000 | 44% | 18,120 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,888 | 45% | 17,600 | 40% | 19,800 | 30% | 26,100 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,831 | 44% | 17,600 | 40% | 19,800 | 30% | 26,100 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,825 | 29% | 27,187 | 27% | 29,488 | 19% | 40,183 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,817 | 37% | 20,900 | 37% | 20,900 | 28% | 27,550 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 7,810 | 39% | 19,900 | 38% | 20,300 | 28% | 27,510 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,791 | 41% | 18,800 | 37% | 20,900 | 28% | 27,550 |
| 8 Av local | 14 St | 23 St | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 7,776 | 30% | 26,146 | 28% | 28,176 | 20% | 38,373 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 7,770 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| Astoria | 36 Av | Broadway | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,768 | 40% | 19,280 | 40% | 19,600 | 31% | 25,368 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 4:30 PM to 5:30 PM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 7,768 | 71% | 11,000 | 64% | 12,100 | 49% | 15,950 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,759 | 56% | 13,900 | 54% | 14,300 | 41% | 18,850 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,756 | 56% | 13,900 | 54% | 14,300 | 41% | 18,850 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,741 | 28% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,727 | 47% | 16,500 | 47% | 16,500 | 36% | 21,750 |
| Broadway-7 Av local | 72 St | 79 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,708 | 47% | 16,500 | 47% | 16,500 | 35% | 21,750 |
| 8 Av express | 168 St | 145 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,697 | 62% | 12,500 | 53% | 14,500 | 38% | 20,250 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,681 | 39% | 19,800 | 39% | 19,800 | 29% | 26,100 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 7,676 | 46% | 16,560 | 37% | 20,880 | 27% | 28,296 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,671 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 7,637 | 41% | 18,800 | 37% | 20,900 | 28% | 27,550 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 7,623 | 43% | 17,880 | 35% | 22,040 | 26% | 29,868 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,616 | 61% | 12,500 | 53% | 14,500 | 39% | 19,650 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 5:15 PM to 6:15 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 7,594 | 38% | 19,900 | 37% | 20,300 | 27% | 28,350 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,584 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,582 | 46% | 16,500 | 41% | 18,700 | 31% | 24,650 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 7,582 | 53% | 14,350 | 48% | 15,950 | 34% | 22,275 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,537 | 63% | 11,960 | 54% | 14,000 | 42% | 18,120 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,534 | 35% | 21,400 | 33% | 23,100 | 25% | 30,450 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,515 | 34% | 22,000 | 34% | 22,000 | 26% | 29,000 |
| Astoria | 30 Av | Broadway | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,474 | 36% | 21,000 | 36% | 21,000 | 27% | 27,180 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 5:30 AM to 6:30 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,438 | 104% | 7,150 | 47% | 15,730 | 36% | 20,735 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,370 | 68% | 10,850 | 56% | 13,050 | 40% | 18,225 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,328 | 42% | 17,600 | 37% | 19,800 | 28% | 26,100 |
| Broadway-7 Av local | 79 St | 86 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 7,307 | 42% | 17,600 | 42% | 17,600 | 31% | 23,200 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 4:00 PM to 5:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 7,296 | 75% | 9,680 | 67% | 10,890 | 51% | 14,355 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,294 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Broadway-7 Av local | 28 St | 23 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,266 | 37% | 19,800 | 37% | 19,800 | 28% | 26,100 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 7,239 | 38% | 18,850 | 32% | 22,850 | 24% | 30,369 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,198 | 31% | 23,200 | 31% | 23,200 | 22% | 32,400 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,183 | 86% | 8,360 | 74% | 9,680 | 56% | 12,760 |
| 4 Av local | Union St | Atlantic Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,182 | 57% | 12,500 | 50% | 14,500 | 37% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 7,165 | 41% | 17,600 | 41% | 17,600 | 31% | 23,200 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,163 | 66% | 10,850 | 55% | 13,050 | 39% | 18,225 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,159 | 43% | 16,500 | 43% | 16,500 | 33% | 21,750 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 7,122 | 63% | 11,300 | 59% | 12,100 | 45% | 15,950 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,119 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,110 | 43% | 16,500 | 43% | 16,500 | 33% | 21,750 |
| Queens Blvd local | Steinway St | 36 St | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 7,098 | 32% | 22,500 | 27% | 26,100 | 20% | 35,370 |
| 8 Av express | 125 St | 145 St | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,093 | 57% | 12,500 | 49% | 14,500 | 35% | 20,250 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 7:45 AM to 8:45 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 7,083 | 33% | 21,750 | 33% | 21,750 | 24% | 29,475 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 7,068 | 46% | 15,337 | 37% | 19,338 | 26% | 26,848 |
| Broadway-7 Av local | 86 St | 79 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,996 | 35% | 19,800 | 35% | 19,800 | 27% | 26,100 |
| Fulton St express | Euclid Av | Broadway Junction | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,992 | 32% | 21,750 | 32% | 21,750 | 23% | 30,375 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,966 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,958 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Brighton express | Newkirk Plaza | Church Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,957 | 56% | 12,500 | 48% | 14,500 | 34% | 20,250 |
| 8 Av local | 23 St | 14 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,943 | 25% | 27,996 | 23% | 29,626 | 17% | 40,338 |
| Lexington Av local | 77 St | 86 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,912 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,903 | 75% | 9,200 | 60% | 11,600 | 43% | 16,200 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,878 | 34% | 20,100 | 31% | 22,000 | 24% | 29,000 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 6,863 | 35% | 19,720 | 35% | 19,720 | 26% | 26,724 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,852 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,844 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Lexington Av local | 110 St | 103 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,817 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,809 | 34% | 20,000 | 31% | 22,000 | 23% | 29,000 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,805 | 29% | 23,200 | 29% | 23,200 | 21% | 32,400 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,795 | 54% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,791 | 28% | 24,200 | 28% | 24,200 | 21% | 31,900 |
| Nostrand Av | Winthrop St | Sterling St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,784 | 36% | 18,800 | 32% | 20,900 | 25% | 27,550 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,773 | 41% | 16,400 | 36% | 18,700 | 27% | 24,650 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,768 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,763 | 36% | 18,950 | 31% | 21,750 | 23% | 29,715 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,759 | 55% | 12,400 | 48% | 14,000 | 37% | 18,120 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,757 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Culver local | Carroll St | Smith-9 Sts | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,755 | 37% | 18,375 | 32% | 21,025 | 24% | 28,702 |
| Jerome Av local | 170 St | 167 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,679 | 48% | 13,900 | 47% | 14,300 | 35% | 18,850 |
| Lexington Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,663 | 32% | 20,900 | 32% | 20,900 | 24% | 27,550 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 6,632 | 32% | 20,500 | 27% | 24,300 | 21% | 32,334 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 6,608 | 66% | 10,000 | 60% | 11,000 | 46% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,584 | 43% | 15,200 | 43% | 15,400 | 32% | 20,300 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,576 | 30% | 21,750 | 30% | 21,750 | 22% | 29,475 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,519 | 37% | 17,600 | 37% | 17,600 | 28% | 23,200 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 6,516 | 31% | 21,300 | 28% | 23,100 | 21% | 30,450 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 6,511 | 33% | 19,900 | 32% | 20,300 | 24% | 27,510 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,499 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| 8 Av local | 81 St | 72 St | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,483 | 42% | 15,337 | 34% | 19,338 | 24% | 26,848 |
| Lexington Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,435 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,433 | 74% | 8,680 | 62% | 10,440 | 45% | 14,148 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 6,429 | 33% | 19,530 | 27% | 23,490 | 20% | 31,833 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 8:15 AM to 9:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,429 | 23% | 27,996 | 22% | 29,626 | 16% | 40,338 |
| Broadway-7 Av local | 23 St | 18 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,424 | 32% | 19,800 | 32% | 19,800 | 25% | 26,100 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,411 | 42% | 15,290 | 41% | 15,730 | 31% | 20,735 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,376 | 36% | 17,600 | 32% | 19,800 | 24% | 26,100 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,334 | 45% | 14,100 | 38% | 16,500 | 29% | 21,750 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 6,319 | 35% | 18,050 | 34% | 18,850 | 25% | 25,545 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,303 | 32% | 20,000 | 29% | 22,000 | 22% | 29,000 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 6,281 | 24% | 26,146 | 22% | 28,176 | 16% | 38,373 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 6,253 | 58% | 10,840 | 50% | 12,600 | 38% | 16,308 |
| Queens Blvd local | 36 St | Steinway St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 6,243 | 35% | 17,880 | 28% | 22,040 | 21% | 29,868 |
| Broadway local | 23 St | 28 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,242 | 36% | 17,200 | 29% | 21,400 | 22% | 28,404 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,239 | 45% | 13,900 | 44% | 14,300 | 33% | 18,850 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 8:15 AM to 9:15 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,238 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Queens Blvd local | 46 St | Steinway St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 6,234 | 30% | 20,850 | 25% | 24,650 | 19% | 33,405 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,230 | 35% | 17,600 | 35% | 17,600 | 27% | 23,200 |
| Lexington Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,219 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,219 | 31% | 20,000 | 28% | 22,000 | 21% | 29,000 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,208 | 51% | 12,100 | 43% | 14,300 | 33% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,205 | 38% | 16,500 | 38% | 16,500 | 29% | 21,750 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 6,196 | 55% | 11,300 | 51% | 12,100 | 39% | 15,950 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,195 | 26% | 24,200 | 26% | 24,200 | 19% | 31,900 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 6,172 | 25% | 24,296 | 23% | 26,726 | 17% | 36,408 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,134 | 73% | 8,360 | 63% | 9,680 | 48% | 12,760 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 6,128 | 38% | 16,200 | 35% | 17,400 | 26% | 23,580 |
| Fulton St express | Broadway Junction | Euclid Av | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,126 | 26% | 23,200 | 26% | 23,200 | 19% | 32,400 |
| Lexington Av local | 96 St | 103 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,126 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| Brighton express | Prospect Park | Church Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,124 | 56% | 10,850 | 47% | 13,050 | 34% | 18,225 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,119 | 44% | 13,900 | 43% | 14,300 | 32% | 18,850 |
| Brighton local | Parkside Av | Prospect Park | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,049 | 56% | 10,840 | 48% | 12,600 | 37% | 16,308 |
| 4 Av local | 4 Av-9 St | Union St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,035 | 48% | 12,500 | 42% | 14,500 | 31% | 19,650 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 6,034 | 19% | 31,460 | 19% | 31,460 | 15% | 41,470 |
| Broadway-7 Av local | 23 St | 28 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,995 | 36% | 16,500 | 36% | 16,500 | 28% | 21,750 |
| White Plains Rd local | Prospect Av | Intervale Av | 3:15 PM to 4:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,991 | 75% | 8,000 | 34% | 17,600 | 26% | 23,200 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,980 | 26% | 23,200 | 26% | 23,200 | 18% | 32,400 |
| Astoria | Broadway | 30 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 5,946 | 31% | 19,280 | 30% | 19,600 | 23% | 25,368 |
| Jamaica local | Hewes St | Marcy Av | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 5,942 | 59% | 10,000 | 51% | 11,600 | 38% | 15,720 |
| Broadway-7 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,937 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| 8 Av express | 145 St | 168 St | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,937 | 55% | 10,850 | 45% | 13,050 | 33% | 18,225 |
| Queens Blvd local | Steinway St | 46 St | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,937 | 72% | 8,250 | 27% | 21,750 | 20% | 29,475 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,919 | 30% | 19,900 | 29% | 20,300 | 22% | 27,510 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,919 | 47% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| 8 Av local | 86 St | 81 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,904 | 41% | 14,296 | 33% | 18,026 | 24% | 25,038 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,889 | 33% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,880 | 47% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,880 | 31% | 18,950 | 27% | 21,750 | 20% | 29,715 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,876 | 47% | 12,400 | 42% | 14,000 | 32% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,864 | 33% | 17,600 | 33% | 17,600 | 25% | 23,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 8:15 AM to 9:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 5,854 | 18% | 32,670 | 18% | 32,670 | 14% | 43,065 |
| Broadway-7 Av local | 18 St | 14 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,839 | 29% | 19,800 | 29% | 19,800 | 22% | 26,100 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,831 | 31% | 18,700 | 31% | 18,700 | 24% | 24,650 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 5,821 | 30% | 19,720 | 30% | 19,720 | 22% | 26,724 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 3:30 PM to 4:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,817 | 51% | 11,300 | 48% | 12,100 | 36% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 7:30 AM to 8:30 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,807 | 47% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| Broadway local | 23 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,806 | 30% | 19,220 | 25% | 22,900 | 19% | 30,522 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,801 | 47% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| Lexington Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,791 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| 4 Av local | Prospect Av | 4 Av-9 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 5,785 | 48% | 11,970 | 40% | 14,450 | 30% | 19,497 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,784 | 36% | 16,200 | 33% | 17,400 | 25% | 23,580 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,782 | 46% | 12,500 | 40% | 14,500 | 29% | 19,650 |
| SAS Phase 1 | 72 St | 86 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,772 | 48% | 11,960 | 41% | 14,000 | 32% | 18,120 |
| Nostrand Av | Church Av | Winthrop St | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 5,758 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 5,743 | 34% | 16,720 | 34% | 16,940 | 26% | 22,330 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,738 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,726 | 62% | 9,280 | 51% | 11,200 | 39% | 14,496 |
| Flushing express | Junction Blvd | Mets-Willets Point | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 5,714 | 37% | 15,290 | 36% | 15,730 | 28% | 20,735 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,713 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| Broadway-7 Av local | 86 St | 96 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,706 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| Broadway-7 Av local | Houston St | Canal St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,691 | 29% | 19,800 | 29% | 19,800 | 22% | 26,100 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,679 | 20% | 27,996 | 19% | 29,626 | 14% | 40,338 |
| Broadway local | 28 St | 23 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 5,674 | 28% | 20,500 | 23% | 24,300 | 18% | 32,334 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,672 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Sea Beach | 8 Av | 59 St | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 5,672 | 40% | 14,120 | 37% | 15,400 | 28% | 19,932 |
| Queens Blvd local | 46 St | Northern Blvd | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,663 | 69% | 8,250 | 26% | 21,750 | 19% | 29,475 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,660 | 65% | 8,680 | 54% | 10,440 | 40% | 14,148 |
| Flushing local | 61 St-Woodside | 69 St | 2:15 PM to 3:15 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 5,657 | 94% | 6,050 | 43% | 13,310 | 32% | 17,545 |
| Flushing local | 69 St | 74 St-Broadway | 2:15 PM to 3:15 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 5,657 | 94% | 6,050 | 43% | 13,310 | 32% | 17,545 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,648 | 78% | 7,200 | 40% | 14,000 | 31% | 18,120 |
| Brighton local | Church Av | Parkside Av | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,642 | 46% | 12,400 | 40% | 14,000 | 31% | 18,120 |
| 4 Av local | 45 St | 36 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,640 | 45% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,631 | 32% | 17,600 | 28% | 19,800 | 22% | 26,100 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,611 | 45% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,583 | 33% | 17,100 | 28% | 20,300 | 20% | 27,750 |
| Queens Blvd local | Northern Blvd | 65 St | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,558 | 67% | 8,250 | 26% | 21,750 | 19% | 29,475 |
| White Plains Rd local | Intervale Av | Simpson St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,532 | 43% | 13,000 | 36% | 15,400 | 27% | 20,300 |
| Brighton express | Kings Hwy | Newkirk Plaza | 7:15 AM to 8:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,499 | 51% | 10,850 | 42% | 13,050 | 30% | 18,225 |
| Nostrand Av | Sterling St | Winthrop St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 5,474 | 27% | 20,000 | 25% | 22,000 | 19% | 29,000 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,471 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,458 | 44% | 12,400 | 39% | 14,000 | 30% | 18,120 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,447 | 66% | 8,250 | 25% | 21,750 | 18% | 29,475 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,436 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Queens Blvd local | Northern Blvd | 46 St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 5,435 | 26% | 20,850 | 22% | 24,650 | 16% | 33,405 |
| Lexington Av local | Bleecker St | Astor Pl | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,424 | 26% | 20,900 | 26% | 20,900 | 20% | 27,550 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,403 | 48% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,386 | 35% | 15,200 | 35% | 15,400 | 27% | 20,300 |
| Brighton express | Church Av | Newkirk Plaza | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,385 | 50% | 10,850 | 41% | 13,050 | 30% | 18,225 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,367 | 62% | 8,680 | 51% | 10,440 | 38% | 14,148 |
| 8 Av local | 72 St | 81 St | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 5,349 | 41% | 13,146 | 32% | 16,576 | 23% | 23,013 |
| Jerome Av local | 167 St | 170 St | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,339 | 47% | 11,300 | 44% | 12,100 | 33% | 15,950 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 5,333 | 46% | 11,480 | 42% | 12,760 | 31% | 17,292 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,323 | 29% | 18,050 | 28% | 18,850 | 21% | 25,545 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 5,322 | 24% | 22,500 | 20% | 26,100 | 15% | 35,370 |
| Broadway-7 Av local | 18 St | 23 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,320 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 5,319 | 41% | 12,960 | 38% | 13,920 | 28% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,313 | 35% | 15,200 | 34% | 15,400 | 26% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,309 | 27% | 20,000 | 24% | 22,000 | 18% | 29,000 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,280 | 61% | 8,680 | 51% | 10,440 | 37% | 14,148 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,272 | 43% | 12,400 | 38% | 14,000 | 29% | 18,120 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,246 | 66% | 8,000 | 30% | 17,600 | 23% | 23,200 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,242 | 48% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 5:30 PM to 6:30 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,231 | 28% | 18,900 | 25% | 20,900 | 19% | 27,550 |
| White Plains Rd local | Freeman St | 174 St | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,223 | 37% | 14,100 | 32% | 16,500 | 24% | 21,750 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 5,212 | 42% | 12,540 | 42% | 12,540 | 32% | 16,530 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,211 | 60% | 8,680 | 50% | 10,440 | 37% | 14,148 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 5,191 | 26% | 19,900 | 26% | 20,300 | 18% | 28,350 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,181 | 48% | 10,840 | 41% | 12,600 | 32% | 16,308 |
| White Plains Rd local | Simpson St | Freeman St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,173 | 40% | 13,000 | 34% | 15,400 | 25% | 20,300 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,166 | 60% | 8,680 | 49% | 10,440 | 37% | 14,148 |
| Lexington Av local | 110 St | 116 St | 5:00 PM to 6:00 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,165 | 25% | 20,900 | 25% | 20,900 | 19% | 27,550 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,159 | 62% | 8,360 | 53% | 9,680 | 40% | 12,760 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,157 | 41% | 12,500 | 36% | 14,500 | 25% | 20,250 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,156 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,154 | 70% | 7,360 | 56% | 9,280 | 41% | 12,576 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,131 | 26% | 19,900 | 25% | 20,300 | 19% | 27,510 |
| Lexington Av local | Astor Pl | Bleecker St | 5:00 PM to 6:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 5,124 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| Canarsie | 6 Av | 8 Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 5,118 | 21% | 24,360 | 21% | 24,360 | 16% | 33,012 |
| 4 Av local | 25 St | Prospect Av | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,099 | 41% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| 4 Av local | Union St | 4 Av-9 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,094 | 47% | 10,850 | 39% | 13,050 | 29% | 17,685 |
| Broadway local | 14 St-Union Sq | 23 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,087 | 29% | 17,570 | 24% | 21,450 | 18% | 28,557 |
| Nassau St | Bowery | Canal St | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 5,070 | 39% | 12,960 | 36% | 13,920 | 27% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 7:45 AM to 8:45 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,069 | 31% | 16,500 | 31% | 16,500 | 23% | 21,750 |
| Canarsie | 8 Av | 6 Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 5,065 | 26% | 19,720 | 26% | 19,720 | 19% | 26,724 |
| 8 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,039 | 35% | 14,296 | 28% | 18,026 | 20% | 25,038 |
| Jerome Av local | Burnside Av | 176 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,031 | 36% | 13,900 | 35% | 14,300 | 27% | 18,850 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 5,026 | 28% | 18,050 | 27% | 18,850 | 20% | 25,545 |
| Broadway-7 Av local | 14 St | 18 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,992 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Queens Blvd local | 65 St | Northern Blvd | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,987 | 24% | 21,180 | 20% | 24,940 | 15% | 33,798 |
| Brighton local | Parkside Av | Church Av | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,984 | 69% | 7,200 | 36% | 14,000 | 28% | 18,120 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,965 | 25% | 19,900 | 24% | 20,300 | 18% | 28,350 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,919 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,909 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| Lexington Av local | 116 St | 125 St | 4:30 PM to 5:30 PM | 9 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 17.0 | 4,902 | 26% | 18,700 | 26% | 18,700 | 20% | 24,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,901 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,899 | 43% | 11,480 | 38% | 12,760 | 28% | 17,292 |
| Astoria | Astoria Blvd | 30 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,899 | 23% | 21,000 | 23% | 21,000 | 18% | 27,180 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,896 | 26% | 18,850 | 21% | 22,850 | 16% | 30,369 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,895 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,875 | 26% | 18,950 | 22% | 21,750 | 16% | 29,715 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,874 | 67% | 7,287 | 53% | 9,188 | 38% | 12,673 |
| Canarsie | Wilson Av | Halsey St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,866 | 26% | 18,560 | 26% | 18,560 | 19% | 25,152 |
| Broadway-7 Av local | Canal St | Franklin St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,860 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,825 | 63% | 7,600 | 55% | 8,800 | 42% | 11,600 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 4,812 | 34% | 14,100 | 29% | 16,500 | 22% | 21,750 |
| 4 Av local | 36 St | 25 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,810 | 40% | 11,970 | 33% | 14,450 | 25% | 19,497 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,797 | 20% | 24,296 | 18% | 26,726 | 13% | 36,408 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,792 | 42% | 11,480 | 38% | 12,760 | 28% | 17,292 |
| 4 Av local | 36 St | 45 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,780 | 44% | 10,850 | 37% | 13,050 | 27% | 17,685 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,757 | 24% | 19,720 | 24% | 19,720 | 18% | 26,724 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 7:15 AM to 8:15 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,750 | 36% | 13,100 | 33% | 14,300 | 25% | 18,850 |
| Jerome Av local | 170 St | Mt Eden Av | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,748 | 42% | 11,300 | 39% | 12,100 | 30% | 15,950 |
| 8 Av local | 81 St | 86 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,744 | 36% | 13,146 | 29% | 16,576 | 21% | 23,013 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,744 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,738 | 22% | 21,180 | 19% | 24,940 | 14% | 33,798 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,734 | 44% | 10,850 | 36% | 13,050 | 27% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,722 | 44% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,706 | 54% | 8,680 | 45% | 10,440 | 33% | 14,148 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:45 PM to 6:45 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 4,705 | 38% | 12,500 | 32% | 14,500 | 23% | 20,250 |
| White Plains Rd local | Prospect Av | Jackson Av | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,700 | 38% | 12,400 | 33% | 14,300 | 25% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,692 | 38% | 12,400 | 34% | 14,000 | 26% | 18,120 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,688 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,681 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,678 | 64% | 7,287 | 51% | 9,188 | 37% | 12,673 |
| White Plains Rd local | Simpson St | Intervale Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,677 | 31% | 15,300 | 27% | 17,600 | 20% | 23,200 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,657 | 25% | 18,850 | 20% | 22,850 | 15% | 30,369 |
| Jamaica local | Gates Av | Kosciuszko St | 7:45 AM to 8:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,656 | 36% | 12,960 | 33% | 13,920 | 25% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:45 PM to 6:45 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,636 | 26% | 17,600 | 26% | 17,600 | 20% | 23,200 |
| Pelham express | Parkchester | Hunts Point Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,621 | 41% | 11,300 | 38% | 12,100 | 29% | 15,950 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:00 AM to 8:00 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,618 | 21% | 21,750 | 21% | 21,750 | 15% | 30,375 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,609 | 100% | 4,600 | 79% | 5,800 | 57% | 8,100 |
| Nostrand Av | Winthrop St | Church Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 4,606 | 23% | 20,000 | 21% | 22,000 | 16% | 29,000 |
| Sea Beach | 59 St | 8 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,598 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,597 | 37% | 12,400 | 33% | 14,000 | 25% | 18,120 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 6:45 PM to 7:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 2 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 4,587 | 67% | 6,860 | 33% | 14,100 | 25% | 18,546 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,580 | 26% | 17,600 | 23% | 19,800 | 18% | 26,100 |
| 4 Av local | 53 St | 45 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,571 | 38% | 11,970 | 32% | 14,450 | 23% | 19,497 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,561 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,559 | 33% | 13,900 | 32% | 14,300 | 24% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,549 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,519 | 21% | 21,750 | 21% | 21,750 | 15% | 30,375 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,515 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| Crosstown | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,509 | 98% | 4,600 | 78% | 5,800 | 56% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,503 | 45% | 10,000 | 39% | 11,600 | 29% | 15,720 |
| Nostrand Av | Beverly Rd | Church Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 4,500 | 24% | 18,800 | 22% | 20,900 | 16% | 27,550 |
| 8 Av express | 145 St | 125 St | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,500 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,494 | 45% | 10,000 | 41% | 11,000 | 31% | 14,500 |
| 8 Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,493 | 31% | 14,296 | 25% | 18,026 | 18% | 25,038 |
| Broadway-7 Av local | Canal St | Houston St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,475 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,472 | 23% | 19,720 | 23% | 19,720 | 17% | 26,724 |
| 4 Av local | Prospect Av | 25 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,461 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,452 | 39% | 11,480 | 35% | 12,760 | 26% | 17,292 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,418 | 25% | 17,600 | 25% | 17,600 | 19% | 23,200 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,417 | 60% | 7,360 | 48% | 9,280 | 35% | 12,576 |
| Brighton local | Beverley Rd | Church Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,412 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 4,409 | 23% | 19,530 | 19% | 23,490 | 14% | 31,833 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,402 | 24% | 18,050 | 23% | 18,850 | 17% | 25,545 |
| Crosstown | 21 St | Court Sq | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,396 | 96% | 4,600 | 76% | 5,800 | 54% | 8,100 |
| White Plains Rd local | Intervale Av | Prospect Av | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,352 | 35% | 12,400 | 30% | 14,300 | 23% | 18,850 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,341 | 31% | 13,900 | 30% | 14,300 | 23% | 18,850 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 4,331 | 24% | 18,375 | 21% | 21,025 | 15% | 28,702 |
| 8 Av local | Spring St | Canal St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,309 | 15% | 27,996 | 15% | 29,626 | 11% | 40,338 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 4,293 | 21% | 20,800 | 19% | 23,200 | 14% | 31,680 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,289 | 34% | 12,500 | 30% | 14,500 | 21% | 20,250 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,261 | 58% | 7,287 | 46% | 9,188 | 34% | 12,673 |
| 4 Av local | 25 St | 36 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,248 | 34% | 12,500 | 29% | 14,500 | 22% | 19,650 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,248 | 34% | 12,400 | 30% | 14,000 | 23% | 18,120 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,239 | 23% | 18,560 | 23% | 18,560 | 17% | 25,152 |
| Crosstown | Clinton-Washington Avs | Fulton St | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 4,227 | 78% | 5,425 | 65% | 6,525 | 46% | 9,112 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,225 | 39% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,219 | 23% | 18,050 | 22% | 18,850 | 17% | 25,545 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,219 | 92% | 4,600 | 73% | 5,800 | 52% | 8,100 |
| Crosstown | Greenpoint Av | Nassau Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,214 | 92% | 4,600 | 73% | 5,800 | 52% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,199 | 37% | 11,480 | 33% | 12,760 | 24% | 17,292 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,187 | 42% | 10,000 | 38% | 11,000 | 29% | 14,500 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,174 | 91% | 4,600 | 72% | 5,800 | 52% | 8,100 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 6:15 PM to 7:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,171 | 46% | 9,000 | 21% | 19,800 | 16% | 26,100 |
| 8 Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 4,162 | 29% | 14,187 | 23% | 17,888 | 17% | 24,823 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,154 | 32% | 13,000 | 27% | 15,400 | 20% | 20,300 |
| Brighton local | Church Av | Beverley Rd | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,153 | 58% | 7,200 | 30% | 14,000 | 23% | 18,120 |
| Crosstown | Broadway | Metropolitan Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,153 | 90% | 4,600 | 72% | 5,800 | 51% | 8,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:45 PM to 6:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,136 | 19% | 21,750 | 19% | 21,750 | 14% | 30,375 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,129 | 41% | 10,000 | 36% | 11,600 | 26% | 15,720 |
| 8 Av local | 110 St | 103 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,126 | 29% | 14,296 | 23% | 18,026 | 16% | 25,038 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,110 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,106 | 41% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| Crosstown | Court Sq | 21 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,101 | 102% | 4,025 | 81% | 5,075 | 58% | 7,088 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,078 | 29% | 13,900 | 29% | 14,300 | 22% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,064 | 36% | 11,300 | 34% | 12,100 | 25% | 15,950 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,051 | 44% | 9,280 | 36% | 11,200 | 28% | 14,496 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 4,046 | 22% | 18,000 | 20% | 19,800 | 16% | 26,100 |
| Crosstown | Nassau Av | Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,034 | 88% | 4,600 | 70% | 5,800 | 50% | 8,100 |
| Concourse local | 145 St | 155 St | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,020 | 70% | 5,760 | 36% | 11,200 | 28% | 14,496 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,010 | 46% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,010 | 22% | 18,050 | 21% | 18,850 | 16% | 25,545 |
| Broadway-7 Av local | Franklin St | Chambers St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,002 | 20% | 19,800 | 20% | 19,800 | 15% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,000 | 32% | 12,400 | 29% | 14,000 | 22% | 18,120 |
| Crosstown | Classon Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,989 | 74% | 5,425 | 61% | 6,525 | 44% | 9,112 |
| 4 Av local | 59 St | 53 St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,970 | 32% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,966 | 86% | 4,600 | 68% | 5,800 | 49% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,964 | 31% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| Crosstown | Nassau Av | Greenpoint Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,961 | 86% | 4,600 | 68% | 5,800 | 49% | 8,100 |
| Sea Beach | 18 Av | New Utrecht Av | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,959 | 32% | 12,400 | 28% | 14,000 | 22% | 18,120 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,954 | 34% | 11,480 | 31% | 12,760 | 23% | 17,292 |
| Jamaica local | Marcy Av | Hewes St | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,952 | 54% | 7,360 | 43% | 9,280 | 31% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,951 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,944 | 54% | 7,360 | 43% | 9,280 | 31% | 12,576 |
| White Plains Rd local | Freeman St | Simpson St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,942 | 28% | 14,100 | 24% | 16,500 | 18% | 21,750 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,933 | 30% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| 8 Av express | 125 St | 145 St | 6:30 PM to 7:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,924 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| 4 Av local | 45 St | 53 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,918 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,897 | 85% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| Pelham express | Hunts Point Av | Parkchester | 4:45 PM to 5:45 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 3,893 | 44% | 8,800 | 39% | 9,900 | 30% | 13,050 |
| Nassau St | Canal St | Bowery | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,890 | 30% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| Flushing local | 111 St | 103 St-Corona Plaza | 4:30 PM to 5:30 PM | 26 ![7](/src/mta_od_data/bullets/7.svg) | 26.0 | 3,889 | 12% | 31,460 | 12% | 31,460 | 9% | 41,470 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,885 | 38% | 10,300 | 32% | 12,100 | 24% | 15,950 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,878 | 22% | 17,800 | 20% | 19,800 | 15% | 26,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,875 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,853 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Astoria | 30 Av | Astoria Blvd | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 3,845 | 20% | 19,280 | 20% | 19,600 | 15% | 25,368 |
| Canarsie | Atlantic Av | Broadway Junction | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,844 | 19% | 19,720 | 19% | 19,720 | 14% | 26,724 |
| Crosstown | Flushing Av | Broadway | 8:30 AM to 9:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,828 | 71% | 5,425 | 59% | 6,525 | 42% | 9,112 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,821 | 21% | 18,050 | 20% | 18,850 | 15% | 25,545 |
| Crosstown | Metropolitan Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,798 | 83% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| Brighton local | Beverley Rd | Cortelyou Rd | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,788 | 31% | 12,400 | 27% | 14,000 | 21% | 18,120 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,786 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Broadway local | Prince St | 8 St-NYU | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,786 | 20% | 18,850 | 17% | 22,850 | 12% | 30,369 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 10:00 PM to 11:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,782 | 42% | 9,000 | 19% | 19,800 | 14% | 26,100 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,773 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| Jamaica local | Halsey St | Gates Av | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,770 | 33% | 11,480 | 30% | 12,760 | 22% | 17,292 |
| Jerome Av local | Fordham Rd | 183 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,769 | 27% | 13,900 | 26% | 14,300 | 20% | 18,850 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,764 | 52% | 7,287 | 41% | 9,188 | 30% | 12,673 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,764 | 21% | 17,600 | 21% | 17,600 | 16% | 23,200 |
| White Plains Rd local | 174 St | Freeman St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,749 | 27% | 14,100 | 23% | 16,500 | 17% | 21,750 |
| Canarsie | Halsey St | Wilson Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,748 | 19% | 19,720 | 19% | 19,720 | 14% | 26,724 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,735 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Crosstown | Metropolitan Av | Broadway | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,721 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Jamaica local | Hewes St | Lorimer St | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,720 | 51% | 7,360 | 40% | 9,280 | 30% | 12,576 |
| Nassau St | Canal St | Chambers St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,712 | 32% | 11,480 | 29% | 12,760 | 21% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,705 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Broadway local | 8 St-NYU | Prince St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 3,705 | 18% | 20,500 | 15% | 24,300 | 11% | 32,334 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,702 | 27% | 13,900 | 26% | 14,300 | 20% | 18,850 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,702 | 92% | 4,025 | 73% | 5,075 | 52% | 7,088 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,701 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:45 PM to 6:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,675 | 17% | 21,750 | 17% | 21,750 | 12% | 30,375 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,668 | 32% | 11,480 | 29% | 12,760 | 21% | 17,292 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,667 | 20% | 18,375 | 17% | 21,025 | 13% | 28,702 |
| Queens Blvd local | 36 St | Queens Plaza | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,661 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,659 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Broadway-7 Av local | Franklin St | Canal St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,657 | 22% | 16,500 | 22% | 16,500 | 17% | 21,750 |
| Flushing local | Mets-Willets Point | 111 St | 4:45 PM to 5:45 PM | 19 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 3,650 | 16% | 22,990 | 16% | 22,990 | 12% | 30,305 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,640 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| 8 Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,633 | 25% | 14,296 | 20% | 18,026 | 15% | 25,038 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,631 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Jamaica local | Lorimer St | Flushing Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,624 | 92% | 3,960 | 35% | 10,440 | 26% | 14,148 |
| Culver local | Ditmas Av | Church Av | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 3,610 | 22% | 16,200 | 21% | 17,400 | 15% | 23,580 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,606 | 90% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| Jerome Av local | Burnside Av | 183 St | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,587 | 32% | 11,300 | 30% | 12,100 | 22% | 15,950 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,582 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,581 | 29% | 12,540 | 29% | 12,540 | 22% | 16,530 |
| Sea Beach | New Utrecht Av | 18 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,571 | 33% | 10,840 | 28% | 12,600 | 22% | 16,308 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,568 | 78% | 4,600 | 62% | 5,800 | 44% | 8,100 |
| 4 Av local | 53 St | 59 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,560 | 28% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 4:15 PM to 5:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,558 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 3,558 | 19% | 18,800 | 17% | 20,900 | 13% | 27,550 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,556 | 41% | 8,680 | 19% | 18,400 | 15% | 24,408 |
| 8 Av local | 96 St | 103 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,554 | 27% | 13,146 | 21% | 16,576 | 15% | 23,013 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,551 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,546 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 7:45 AM to 8:45 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,545 | 65% | 5,425 | 54% | 6,525 | 39% | 9,112 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,537 | 20% | 17,600 | 20% | 17,600 | 15% | 23,200 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,531 | 31% | 11,480 | 28% | 12,760 | 20% | 17,292 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:00 PM to 6:00 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 3,511 | 24% | 14,350 | 22% | 15,950 | 16% | 22,275 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 3,510 | 40% | 8,800 | 15% | 23,200 | 11% | 31,440 |
| Canarsie | Sutter Av | Atlantic Av | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,501 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,495 | 25% | 14,100 | 21% | 16,500 | 16% | 21,750 |
| 8 Av local | 125 St | 135 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,494 | 24% | 14,296 | 19% | 18,026 | 14% | 25,038 |
| Jamaica local | Flushing Av | Myrtle Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,490 | 88% | 3,960 | 33% | 10,440 | 25% | 14,148 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 3,485 | 48% | 7,240 | 22% | 15,600 | 17% | 20,784 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 3,481 | 90% | 3,850 | 34% | 10,150 | 25% | 13,755 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,462 | 18% | 19,720 | 18% | 19,720 | 13% | 26,724 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,462 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,457 | 27% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,456 | 23% | 15,300 | 20% | 17,600 | 15% | 23,200 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,424 | 30% | 11,480 | 27% | 12,760 | 20% | 17,292 |
| Canarsie | Livonia Av | Sutter Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,421 | 17% | 19,720 | 17% | 19,720 | 13% | 26,724 |
| Pelham local | Cypress Av | Brook Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,414 | 85% | 4,000 | 39% | 8,800 | 29% | 11,600 |
| Jamaica local | Chauncey St | Halsey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,411 | 26% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 3,407 | 17% | 19,530 | 15% | 23,490 | 11% | 31,833 |
| Nostrand Av | Church Av | Beverly Rd | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 3,404 | 18% | 18,800 | 16% | 20,900 | 12% | 27,550 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,390 | 47% | 7,287 | 37% | 9,188 | 27% | 12,673 |
| Sea Beach | 20 Av | 18 Av | 7:00 AM to 8:00 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,379 | 27% | 12,400 | 24% | 14,000 | 19% | 18,120 |
| Broadway local | Rector St | Cortlandt St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,374 | 18% | 19,220 | 15% | 22,900 | 11% | 30,522 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,366 | 27% | 12,400 | 24% | 14,000 | 19% | 18,120 |
| Broadway local | Whitehall St-South Ferry | Rector St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 3,359 | 16% | 20,500 | 14% | 24,300 | 10% | 32,334 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,355 | 84% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Concourse local | 167 St | 170 St | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,351 | 42% | 7,960 | 20% | 17,000 | 15% | 22,596 |
| Pelham local | Longwood Av | E 149 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,344 | 84% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Lexington Av local | Spring St | Bleecker St | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 3,338 | 17% | 19,800 | 17% | 19,800 | 13% | 26,100 |
| Concourse local | 155 St | 145 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,331 | 41% | 8,050 | 33% | 10,150 | 23% | 14,175 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,305 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,301 | 25% | 13,255 | 20% | 16,713 | 14% | 23,227 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,299 | 19% | 17,800 | 17% | 19,800 | 13% | 26,100 |
| 8 Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,280 | 23% | 14,296 | 18% | 18,026 | 13% | 25,038 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,277 | 18% | 18,560 | 18% | 18,560 | 13% | 25,152 |
| Flushing local | 111 St | Mets-Willets Point | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,272 | 46% | 7,150 | 39% | 8,470 | 29% | 11,165 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,248 | 81% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Jamaica local | Broadway Junction | Chauncey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,247 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,247 | 81% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| 8 Av local | 103 St | 110 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,244 | 25% | 13,146 | 20% | 16,576 | 14% | 23,013 |
| Culver local | 18 Av | Ditmas Av | 7:45 AM to 8:45 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 3,240 | 20% | 16,200 | 19% | 17,400 | 14% | 23,580 |
| Sea Beach | Bay Pkwy | 20 Av | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,239 | 26% | 12,400 | 23% | 14,000 | 18% | 18,120 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,200 | 30% | 10,840 | 25% | 12,600 | 20% | 16,308 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 3,188 | 16% | 19,900 | 16% | 20,300 | 12% | 27,510 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 3,186 | 25% | 12,600 | 24% | 13,200 | 18% | 17,400 |
| Queens Blvd local | 169 St | Parsons Blvd | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 3,185 | 20% | 16,200 | 18% | 17,400 | 14% | 23,580 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,179 | 26% | 12,400 | 23% | 14,000 | 18% | 18,120 |
| Broadway local | Rector St | Whitehall St-South Ferry | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,177 | 17% | 19,220 | 14% | 22,900 | 10% | 30,522 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,176 | 31% | 10,300 | 26% | 12,100 | 20% | 15,950 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,169 | 28% | 11,480 | 25% | 12,760 | 18% | 17,292 |
| Jerome Av local | 183 St | Fordham Rd | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,169 | 28% | 11,300 | 26% | 12,100 | 20% | 15,950 |
| Jamaica local | Kosciuszko St | Gates Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,165 | 32% | 10,000 | 27% | 11,600 | 20% | 15,720 |
| Broadway local | City Hall | Canal St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 3,137 | 16% | 20,130 | 13% | 24,250 | 10% | 32,181 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,129 | 24% | 12,960 | 22% | 13,920 | 17% | 18,864 |
| Broadway-7 Av local | Chambers St | Franklin St | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 3,123 | 17% | 18,700 | 17% | 18,700 | 13% | 24,650 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,112 | 29% | 10,840 | 25% | 12,600 | 19% | 16,308 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,104 | 69% | 4,500 | 31% | 9,900 | 24% | 13,050 |
| Sea Beach | 18 Av | 20 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,100 | 29% | 10,840 | 25% | 12,600 | 19% | 16,308 |
| Brighton express | Sheepshead Bay | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 3,088 | 25% | 12,500 | 21% | 14,500 | 15% | 20,250 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 3,077 | 19% | 16,200 | 18% | 17,400 | 13% | 23,580 |
| Broadway local | Cortlandt St | Rector St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,072 | 16% | 19,220 | 13% | 22,900 | 10% | 30,522 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,066 | 23% | 13,600 | 20% | 15,400 | 15% | 20,300 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,060 | 19% | 16,500 | 19% | 16,500 | 14% | 21,750 |
| Brighton local | Avenue H | Newkirk Plaza | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,053 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,051 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,049 | 22% | 13,900 | 21% | 14,300 | 16% | 18,850 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,029 | 35% | 8,680 | 29% | 10,440 | 21% | 14,148 |
| Fulton St local | Nostrand Av | Franklin Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,026 | 42% | 7,287 | 33% | 9,188 | 24% | 12,673 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,025 | 26% | 11,500 | 23% | 13,200 | 17% | 17,400 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,016 | 37% | 8,250 | 14% | 21,750 | 10% | 29,475 |
| Broadway local | City Hall | Cortlandt St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,998 | 16% | 19,220 | 13% | 22,900 | 10% | 30,522 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,996 | 18% | 16,600 | 17% | 17,600 | 13% | 23,200 |
| Brighton local | Newkirk Plaza | Avenue H | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,995 | 24% | 12,400 | 21% | 14,000 | 17% | 18,120 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 6:00 PM to 7:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,987 | 39% | 7,600 | 34% | 8,800 | 26% | 11,600 |
| 8 Av local | Canal St | Chambers St | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,985 | 41% | 7,287 | 32% | 9,188 | 24% | 12,673 |
| Broadway local | Prince St | Canal St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,981 | 16% | 19,220 | 13% | 22,900 | 10% | 30,522 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,970 | 21% | 13,900 | 21% | 14,300 | 16% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,969 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| Culver local | Fort Hamilton Pkwy | Church Av | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 2,951 | 16% | 18,950 | 14% | 21,750 | 10% | 29,715 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,950 | 74% | 4,000 | 34% | 8,800 | 25% | 11,600 |
| 8 Av local | 110 St | 116 St | 5:45 PM to 6:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,945 | 21% | 14,296 | 16% | 18,026 | 12% | 25,038 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 5:45 PM to 6:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,935 | 40% | 7,287 | 32% | 9,188 | 23% | 12,673 |
| Myrtle Av | Knickerbocker Av | Central Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,935 | 34% | 8,680 | 28% | 10,440 | 21% | 14,148 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 9:15 AM to 10:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,932 | 37% | 7,960 | 17% | 17,000 | 13% | 22,596 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 7:45 AM to 8:45 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,915 | 33% | 8,800 | 29% | 9,900 | 22% | 13,050 |
| Broadway local | Canal St | City Hall | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,912 | 14% | 20,500 | 12% | 24,300 | 9% | 32,334 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,912 | 23% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,890 | 21% | 13,900 | 20% | 14,300 | 15% | 18,850 |
| SAS Phase 1 | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,871 | 21% | 13,520 | 19% | 15,400 | 14% | 19,932 |
| Brighton local | Avenue H | Avenue J | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,863 | 40% | 7,200 | 20% | 14,000 | 16% | 18,120 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,861 | 23% | 12,500 | 20% | 14,500 | 14% | 20,250 |
| Concourse express | Fordham Rd | Tremont Av | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,858 | 36% | 8,000 | 29% | 9,800 | 23% | 12,684 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,858 | 38% | 7,600 | 32% | 8,800 | 25% | 11,600 |
| 8 Av local | 135 St | 145 St | 5:30 PM to 6:30 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,856 | 35% | 8,050 | 28% | 10,150 | 20% | 14,175 |
| Brighton local | Avenue J | Avenue H | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,854 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,848 | 25% | 11,480 | 22% | 12,760 | 16% | 17,292 |
| Canarsie | Broadway Junction | Atlantic Av | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,847 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 2,843 | 34% | 8,250 | 13% | 21,750 | 10% | 29,475 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,821 | 26% | 10,840 | 22% | 12,600 | 17% | 16,308 |
| Broadway local | Cortlandt St | City Hall | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,816 | 14% | 20,500 | 12% | 24,300 | 9% | 32,334 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,797 | 22% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,792 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,776 | 15% | 18,800 | 13% | 20,900 | 10% | 27,550 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,771 | 38% | 7,287 | 30% | 9,188 | 22% | 12,673 |
| Jamaica local | Gates Av | Halsey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,759 | 24% | 11,480 | 22% | 12,760 | 16% | 17,292 |
| Brighton local | Avenue U | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,747 | 22% | 12,400 | 20% | 14,000 | 15% | 18,120 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,747 | 60% | 4,600 | 47% | 5,800 | 34% | 8,100 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,740 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,732 | 31% | 8,800 | 28% | 9,900 | 21% | 13,050 |
| Nassau St | Chambers St | Fulton St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,728 | 24% | 11,480 | 21% | 12,760 | 16% | 17,292 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,723 | 14% | 19,280 | 14% | 19,600 | 11% | 25,368 |
| Canarsie | Atlantic Av | Sutter Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,717 | 14% | 19,720 | 14% | 19,720 | 10% | 26,724 |
| Broadway local | Canal St | Prince St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,702 | 15% | 18,480 | 12% | 22,800 | 9% | 30,216 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,699 | 19% | 14,350 | 17% | 15,950 | 12% | 21,615 |
| Nassau St | Chambers St | Canal St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,679 | 23% | 11,480 | 21% | 12,760 | 15% | 17,292 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,664 | 41% | 6,500 | 35% | 7,700 | 26% | 10,150 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 2,661 | 13% | 19,900 | 13% | 20,300 | 10% | 27,510 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,660 | 13% | 19,800 | 13% | 19,800 | 10% | 26,100 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:30 AM to 8:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 2,645 | 13% | 20,000 | 12% | 22,000 | 9% | 29,000 |
| Sea Beach | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,642 | 24% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| White Plains Rd local | Burke Av | Allerton Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,639 | 16% | 16,700 | 14% | 18,700 | 11% | 24,650 |
| Culver local | Bay Pkwy | Avenue I | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,623 | 18% | 14,350 | 16% | 15,950 | 12% | 21,615 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,623 | 16% | 16,200 | 15% | 17,400 | 11% | 23,580 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,621 | 58% | 4,500 | 26% | 9,900 | 20% | 13,050 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,599 | 20% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,587 | 25% | 10,300 | 21% | 12,100 | 16% | 15,950 |
| Canarsie | Sutter Av | Livonia Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 2,578 | 12% | 20,880 | 12% | 20,880 | 9% | 28,296 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,570 | 30% | 8,500 | 26% | 9,900 | 20% | 13,050 |
| Myrtle Av | Forest Av | Seneca Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,557 | 35% | 7,360 | 28% | 9,280 | 20% | 12,576 |
| Queens Blvd local | Jamaica-179 St | 169 St | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,556 | 14% | 18,050 | 14% | 18,850 | 10% | 25,545 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 2,555 | 15% | 17,330 | 12% | 21,350 | 9% | 28,671 |
| 8 Av local | 116 St | 125 St | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,553 | 18% | 14,187 | 14% | 17,888 | 10% | 24,823 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,551 | 40% | 6,440 | 31% | 8,120 | 23% | 11,004 |
| Brighton local | Avenue M | Avenue J | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,546 | 23% | 10,840 | 20% | 12,600 | 16% | 16,308 |
| 8 Av local | Chambers St | Canal St | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,536 | 35% | 7,287 | 28% | 9,188 | 20% | 12,673 |
| Lexington Av local | Canal St | Spring St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,531 | 12% | 20,900 | 12% | 20,900 | 9% | 27,550 |
| Concourse local | 170 St | 174-175 Sts | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,531 | 38% | 6,690 | 18% | 14,150 | 13% | 18,759 |
| Brighton local | Avenue J | Avenue M | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,530 | 35% | 7,200 | 18% | 14,000 | 14% | 18,120 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,529 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Culver local | Church Av | Ditmas Av | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,508 | 15% | 16,200 | 14% | 17,400 | 11% | 23,580 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,506 | 22% | 11,480 | 20% | 12,760 | 14% | 17,292 |
| Concourse express | Tremont Av | Fordham Rd | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,491 | 23% | 10,840 | 20% | 12,600 | 15% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,489 | 22% | 11,300 | 21% | 12,100 | 16% | 15,950 |
| Fulton St local | Franklin Av | Nostrand Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,488 | 66% | 3,798 | 25% | 10,013 | 18% | 13,960 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 5:00 PM to 6:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,478 | 22% | 11,300 | 20% | 12,100 | 16% | 15,950 |
| 8 Av local | 145 St | 135 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,475 | 31% | 8,050 | 24% | 10,150 | 17% | 14,175 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,466 | 90% | 2,750 | 34% | 7,250 | 25% | 9,825 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 6:15 PM to 7:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,462 | 55% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,459 | 14% | 17,800 | 12% | 19,800 | 9% | 26,100 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 7:30 AM to 8:30 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 2,451 | 25% | 9,700 | 22% | 11,000 | 17% | 14,500 |
| Concourse local | 170 St | 167 St | 9:15 AM to 10:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,443 | 33% | 7,410 | 16% | 15,550 | 12% | 20,571 |
| Lexington Av local | Bleecker St | Spring St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,442 | 12% | 20,900 | 12% | 20,900 | 9% | 27,550 |
| Concourse local | 174-175 Sts | Tremont Av | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,429 | 34% | 7,070 | 16% | 15,650 | 12% | 20,997 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,425 | 15% | 16,500 | 15% | 16,500 | 11% | 21,750 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,416 | 28% | 8,680 | 23% | 10,440 | 17% | 14,148 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,413 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,410 | 10% | 23,250 | 9% | 27,050 | 7% | 36,345 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,409 | 33% | 7,360 | 26% | 9,280 | 19% | 12,576 |
| Fulton St local | Ralph Av | Utica Av | 7:30 AM to 8:30 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,397 | 33% | 7,287 | 26% | 9,188 | 19% | 12,673 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,397 | 52% | 4,600 | 41% | 5,800 | 30% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,389 | 22% | 10,850 | 18% | 13,050 | 14% | 17,685 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:45 PM to 6:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,378 | 33% | 7,287 | 26% | 9,188 | 19% | 12,673 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 2,373 | 22% | 10,850 | 18% | 13,050 | 13% | 18,225 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 2,370 | 19% | 12,400 | 17% | 14,300 | 13% | 18,850 |
| Jamaica local | Halsey St | Chauncey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,369 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,360 | 21% | 11,480 | 18% | 12,760 | 14% | 17,292 |
| Myrtle Av | Central Av | Knickerbocker Av | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,347 | 32% | 7,360 | 25% | 9,280 | 19% | 12,576 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,323 | 12% | 19,280 | 12% | 19,600 | 9% | 25,368 |
| Sea Beach | Kings Hwy | Bay Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,316 | 19% | 12,400 | 17% | 14,000 | 13% | 18,120 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,294 | 21% | 10,850 | 18% | 13,050 | 13% | 18,225 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,290 | 27% | 8,500 | 23% | 9,900 | 18% | 13,050 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,289 | 16% | 13,900 | 16% | 14,300 | 12% | 18,850 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,280 | 18% | 12,500 | 16% | 14,500 | 11% | 20,250 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,280 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Culver local | Ditmas Av | 18 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,274 | 14% | 16,200 | 13% | 17,400 | 10% | 23,580 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,265 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 8:00 PM to 9:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 2,264 | 37% | 6,050 | 14% | 15,950 | 10% | 21,615 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,256 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,252 | 17% | 12,960 | 16% | 13,920 | 12% | 18,864 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,251 | 14% | 16,500 | 14% | 16,500 | 10% | 21,750 |
| Queens Blvd local | 169 St | Jamaica-179 St | 4:30 PM to 5:30 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,249 | 14% | 16,200 | 13% | 17,400 | 10% | 23,580 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,245 | 26% | 8,680 | 22% | 10,440 | 16% | 14,148 |
| Jamaica local | Chauncey St | Broadway Junction | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,245 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Pelham local | Brook Av | Cypress Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,239 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,237 | 18% | 12,500 | 15% | 14,500 | 11% | 20,250 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 2,227 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Nassau St | Fulton St | Chambers St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,219 | 19% | 11,480 | 17% | 12,760 | 13% | 17,292 |
| Canarsie | East 105 St | New Lots Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,211 | 12% | 18,560 | 12% | 18,560 | 9% | 25,152 |
| Concourse local | Tremont Av | 174-175 Sts | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,204 | 27% | 8,130 | 13% | 16,950 | 10% | 22,383 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,201 | 18% | 12,500 | 15% | 14,500 | 11% | 20,250 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,201 | 15% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Concourse local | 174-175 Sts | 170 St | 5:15 AM to 6:15 AM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,197 | 35% | 6,350 | 15% | 14,250 | 11% | 19,185 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,167 | 19% | 11,300 | 18% | 12,100 | 14% | 15,950 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 6:15 PM to 7:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,163 | 62% | 3,485 | 24% | 9,188 | 17% | 12,673 |
| Dyre Av | Pelham Pkwy | Morris Park | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,155 | 33% | 6,500 | 28% | 7,700 | 21% | 10,150 |
| Myrtle Av | Seneca Av | Forest Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,147 | 33% | 6,440 | 26% | 8,120 | 20% | 11,004 |
| Brighton local | Kings Hwy | Avenue M | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,138 | 17% | 12,400 | 15% | 14,000 | 12% | 18,120 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,135 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Culver local | 18 Av | Avenue I | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 2,129 | 12% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,126 | 47% | 4,500 | 21% | 9,900 | 16% | 13,050 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,119 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| SAS Phase 1 | 86 St | 96 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,112 | 16% | 13,520 | 14% | 15,400 | 11% | 19,932 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 7:30 AM to 8:30 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,094 | 19% | 10,840 | 17% | 12,600 | 13% | 16,308 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,090 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,089 | 77% | 2,698 | 29% | 7,113 | 21% | 9,910 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,072 | 17% | 12,500 | 14% | 14,500 | 10% | 20,250 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,071 | 17% | 12,500 | 14% | 14,500 | 11% | 19,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,061 | 20% | 10,300 | 17% | 12,100 | 13% | 15,950 |
| Brighton local | Kings Hwy | Avenue U | 5:45 PM to 6:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,059 | 19% | 10,840 | 16% | 12,600 | 13% | 16,308 |
| Culver local | Avenue I | Bay Pkwy | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 2,058 | 11% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,045 | 11% | 18,800 | 10% | 20,900 | 7% | 27,550 |
| Brighton local | Avenue M | Kings Hwy | 7:00 PM to 8:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,028 | 28% | 7,200 | 14% | 14,000 | 11% | 18,120 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,023 | 27% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Dyre Av | E 180 St | Morris Park | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,011 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Canarsie | Livonia Av | New Lots Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,010 | 10% | 19,720 | 10% | 19,720 | 8% | 26,724 |
| White Plains Rd local | Allerton Av | Burke Av | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 2,007 | 16% | 12,400 | 14% | 14,300 | 11% | 18,850 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 2,001 | 9% | 21,600 | 8% | 25,600 | 6% | 34,320 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,993 | 72% | 2,750 | 27% | 7,250 | 20% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,987 | 11% | 17,800 | 10% | 19,800 | 8% | 26,100 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 1,976 | 9% | 22,500 | 8% | 26,100 | 6% | 35,370 |
| Culver local | Bay Pkwy | Avenue N | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,969 | 11% | 18,050 | 10% | 18,850 | 8% | 25,545 |
| Concourse local | Tremont Av | 182-183 Sts | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 1,966 | 28% | 7,070 | 13% | 15,650 | 9% | 20,997 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 7:00 AM to 8:00 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 1,937 | 15% | 12,600 | 15% | 13,200 | 11% | 17,400 |
| Sea Beach | Bay Pkwy | Kings Hwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,915 | 18% | 10,840 | 15% | 12,600 | 12% | 16,308 |
| Brighton local | Neck Rd | Avenue U | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,909 | 15% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,866 | 9% | 19,900 | 9% | 20,300 | 7% | 27,510 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,854 | 49% | 3,798 | 19% | 10,013 | 13% | 13,960 |
| Fulton St local | Rockaway Av | Ralph Av | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,843 | 68% | 2,698 | 26% | 7,113 | 19% | 9,910 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,833 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 5:15 PM to 6:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,832 | 11% | 17,330 | 9% | 21,350 | 6% | 28,671 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,829 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,829 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 7:15 AM to 8:15 AM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,822 | 14% | 12,960 | 13% | 13,920 | 10% | 18,864 |
| Concourse local | 182-183 Sts | Fordham Rd | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,821 | 23% | 7,960 | 11% | 17,000 | 8% | 22,596 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:45 PM to 6:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,808 | 17% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,793 | 28% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 1,792 | 14% | 12,400 | 13% | 14,300 | 10% | 18,850 |
| Culver local | Kings Hwy | Avenue P | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,791 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,789 | 16% | 11,300 | 15% | 12,100 | 11% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,783 | 10% | 17,600 | 10% | 17,600 | 8% | 23,200 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,761 | 24% | 7,360 | 19% | 9,280 | 14% | 12,576 |
| Pelham local | Longwood Av | Hunts Point Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,752 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,743 | 76% | 2,300 | 60% | 2,900 | 44% | 3,930 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,741 | 16% | 10,850 | 13% | 13,050 | 10% | 18,225 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,741 | 15% | 11,300 | 14% | 12,100 | 11% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 1,740 | 20% | 8,500 | 18% | 9,900 | 13% | 13,050 |
| Pelham local | E 149 St | Longwood Av | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,733 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 1,731 | 9% | 18,700 | 9% | 18,700 | 7% | 24,650 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,715 | 23% | 7,600 | 19% | 8,800 | 15% | 11,600 |
| Concourse local | 182-183 Sts | Tremont Av | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,705 | 20% | 8,510 | 9% | 18,450 | 7% | 24,621 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,698 | 30% | 5,750 | 23% | 7,250 | 17% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 6:45 AM to 7:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,693 | 14% | 12,500 | 12% | 14,500 | 8% | 20,250 |
| Brighton local | Avenue U | Neck Rd | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,678 | 15% | 10,840 | 13% | 12,600 | 10% | 16,308 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,669 | 76% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,668 | 22% | 7,600 | 19% | 8,800 | 14% | 11,600 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,658 | 75% | 2,200 | 29% | 5,800 | 20% | 8,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,643 | 16% | 10,300 | 14% | 12,100 | 10% | 15,950 |
| Fulton St local | Utica Av | Ralph Av | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,635 | 22% | 7,287 | 18% | 9,188 | 13% | 12,673 |
| Pelham local | Parkchester | St Lawrence Av | 3:00 PM to 4:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 1,630 | 18% | 9,000 | 8% | 19,800 | 6% | 26,100 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,629 | 57% | 2,880 | 29% | 5,600 | 22% | 7,248 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,624 | 25% | 6,500 | 21% | 7,700 | 16% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,610 | 15% | 10,850 | 12% | 13,050 | 9% | 18,225 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,607 | 11% | 14,900 | 9% | 18,500 | 6% | 24,834 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,604 | 73% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Canarsie | New Lots Av | East 105 St | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,599 | 9% | 18,560 | 9% | 18,560 | 6% | 25,152 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,597 | 10% | 16,500 | 9% | 18,700 | 6% | 24,650 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,542 | 57% | 2,698 | 22% | 7,113 | 16% | 9,910 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,535 | 13% | 11,800 | 12% | 13,200 | 9% | 17,400 |
| Pelham local | Whitlock Av | Elder Av | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,534 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,527 | 21% | 7,360 | 16% | 9,280 | 12% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,524 | 19% | 8,050 | 15% | 10,150 | 11% | 14,175 |
| Culver local | Avenue N | Avenue P | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,519 | 11% | 14,350 | 10% | 15,950 | 7% | 21,615 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,518 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,515 | 12% | 12,400 | 11% | 14,000 | 8% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,503 | 17% | 8,800 | 15% | 9,900 | 12% | 13,050 |
| Culver express | Church Av | 7 Av | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,454 | 63% | 2,300 | 50% | 2,900 | 37% | 3,930 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 1,443 | 10% | 13,900 | 10% | 14,300 | 8% | 18,850 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,437 | 13% | 11,300 | 12% | 12,100 | 9% | 15,950 |
| Concourse local | Fordham Rd | 182-183 Sts | 3:15 PM to 4:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,433 | 17% | 8,510 | 8% | 18,450 | 6% | 24,621 |
| Lexington Av local | Spring St | Canal St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 1,430 | 7% | 20,900 | 7% | 20,900 | 5% | 27,550 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,428 | 37% | 3,850 | 14% | 10,150 | 10% | 14,175 |
| Fulton St local | Euclid Av | Shepherd Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,421 | 53% | 2,698 | 20% | 7,113 | 14% | 9,910 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,413 | 25% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,390 | 20% | 6,900 | 16% | 8,700 | 11% | 12,150 |
| Fulton St local | Ralph Av | Rockaway Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,384 | 36% | 3,798 | 14% | 10,013 | 10% | 13,960 |
| 8 Av local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,383 | 22% | 6,246 | 18% | 7,876 | 13% | 10,863 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,382 | 9% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,376 | 13% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,366 | 8% | 17,330 | 6% | 21,350 | 5% | 28,671 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 1,355 | 8% | 17,880 | 6% | 22,040 | 5% | 29,868 |
| Sea Beach | Avenue U | Kings Hwy | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,334 | 12% | 10,840 | 11% | 12,600 | 8% | 16,308 |
| Pelham local | St Lawrence Av | Parkchester | 8:00 AM to 9:00 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 1,329 | 8% | 16,500 | 8% | 16,500 | 6% | 21,750 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,324 | 12% | 10,840 | 11% | 12,600 | 8% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 7:15 AM to 8:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,320 | 7% | 18,000 | 7% | 19,800 | 5% | 26,100 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,319 | 7% | 18,560 | 7% | 18,560 | 5% | 25,152 |
| Nassau St | Fulton St | Broad St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,315 | 11% | 11,480 | 10% | 12,760 | 8% | 17,292 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 1,292 | 13% | 10,000 | 12% | 11,000 | 9% | 14,500 |
| Culver local | Avenue P | Kings Hwy | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,283 | 9% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,273 | 20% | 6,500 | 17% | 7,700 | 13% | 10,150 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,272 | 10% | 12,960 | 9% | 13,920 | 7% | 18,864 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,264 | 16% | 8,050 | 12% | 10,150 | 9% | 14,175 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,264 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,242 | 12% | 10,600 | 10% | 12,100 | 8% | 15,950 |
| Nassau St | Broad St | Fulton St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,241 | 11% | 11,480 | 10% | 12,760 | 7% | 17,292 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,238 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Pelham local | Elder Av | Morrison Av-Soundview | 7:45 AM to 8:45 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 1,232 | 8% | 15,200 | 8% | 15,400 | 6% | 20,300 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,229 | 11% | 10,850 | 9% | 13,050 | 7% | 18,225 |
| Sea Beach | Kings Hwy | Avenue U | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,227 | 11% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,227 | 16% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| Fulton St local | Broadway Junction | Liberty Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,219 | 32% | 3,850 | 12% | 10,150 | 9% | 14,175 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,214 | 12% | 10,300 | 10% | 12,100 | 8% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 1,190 | 13% | 9,400 | 11% | 11,000 | 8% | 14,500 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,185 | 43% | 2,750 | 16% | 7,250 | 12% | 10,125 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,185 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,170 | 30% | 3,850 | 12% | 10,150 | 8% | 14,175 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 7:45 AM to 8:45 AM | 13 ![6](/src/mta_od_data/bullets/6.svg) | 13.0 | 1,167 | 8% | 13,900 | 8% | 14,300 | 6% | 18,850 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,152 | 33% | 3,450 | 26% | 4,350 | 20% | 5,895 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,150 | 17% | 6,900 | 13% | 8,700 | 9% | 12,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,145 | 7% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Brighton local | Neck Rd | Sheepshead Bay | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,140 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,122 | 49% | 2,300 | 39% | 2,900 | 29% | 3,930 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,116 | 20% | 5,520 | 16% | 6,960 | 12% | 9,432 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,113 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| 8 Av local | 145 St | 135 St | 4:30 PM to 5:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,105 | 11% | 9,696 | 9% | 12,226 | 7% | 16,938 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,104 | 18% | 6,246 | 14% | 7,876 | 10% | 10,863 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,092 | 9% | 12,500 | 8% | 14,500 | 5% | 20,250 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,048 | 38% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,046 | 10% | 10,840 | 8% | 12,600 | 6% | 16,308 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,025 | 18% | 5,750 | 14% | 7,250 | 10% | 10,125 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 1,011 | 13% | 8,050 | 10% | 10,150 | 7% | 13,755 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,006 | 13% | 7,600 | 11% | 8,800 | 9% | 11,600 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 996 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 995 | 14% | 6,900 | 11% | 8,700 | 8% | 12,150 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:45 PM to 12:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 995 | 30% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 7:00 AM to 8:00 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 961 | 10% | 10,000 | 9% | 11,000 | 7% | 14,500 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 960 | 10% | 9,280 | 9% | 11,200 | 7% | 14,496 |
| Fulton St local | Shepherd Av | Euclid Av | 11:45 PM to 12:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 941 | 29% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 941 | 11% | 8,800 | 10% | 9,900 | 7% | 13,050 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 939 | 14% | 6,900 | 11% | 8,700 | 8% | 12,150 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 936 | 8% | 11,300 | 8% | 12,100 | 6% | 15,950 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 934 | 6% | 16,700 | 5% | 18,700 | 4% | 24,650 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 932 | 9% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 923 | 7% | 12,500 | 6% | 14,500 | 5% | 19,650 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 923 | 28% | 3,248 | 11% | 8,563 | 8% | 11,935 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 920 | 5% | 19,800 | 5% | 19,800 | 4% | 26,100 |
| Dyre Av | Gun Hill Rd | Baychester Av | 5:30 PM to 6:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 916 | 14% | 6,500 | 12% | 7,700 | 9% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 901 | 11% | 8,050 | 9% | 10,150 | 6% | 14,175 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:30 AM to 8:30 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 886 | 9% | 10,000 | 8% | 11,000 | 6% | 14,500 |
| Culver express | 7 Av | Church Av | 5:15 PM to 6:15 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 855 | 37% | 2,300 | 29% | 2,900 | 22% | 3,930 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 850 | 12% | 6,900 | 10% | 8,700 | 7% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 6:30 AM to 7:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 846 | 12% | 6,900 | 10% | 8,700 | 7% | 12,150 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 844 | 24% | 3,450 | 19% | 4,350 | 14% | 5,895 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 829 | 10% | 8,500 | 8% | 9,900 | 6% | 13,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 7:00 AM to 8:00 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 9.0 | 827 | 8% | 10,850 | 6% | 13,050 | 5% | 17,685 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 820 | 10% | 8,050 | 8% | 10,150 | 6% | 13,755 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 805 | 5% | 16,500 | 5% | 16,500 | 4% | 21,750 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 796 | 12% | 6,900 | 9% | 8,700 | 7% | 12,150 |
| Sea Beach | 86 St | Avenue U | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 795 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 792 | 9% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 785 | 8% | 10,300 | 6% | 12,100 | 5% | 15,950 |
| Sea Beach | Avenue U | 86 St | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 774 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 770 | 7% | 11,300 | 6% | 12,100 | 5% | 15,950 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 761 | 12% | 6,500 | 10% | 7,700 | 8% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 759 | 9% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:30 AM to 8:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 758 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 730 | 6% | 12,500 | 5% | 14,500 | 4% | 19,650 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:45 PM to 5:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 719 | 7% | 10,000 | 7% | 11,000 | 5% | 14,500 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 698 | 11% | 6,246 | 9% | 7,876 | 6% | 10,863 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 682 | 9% | 7,360 | 7% | 9,280 | 5% | 12,576 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 673 | 6% | 10,840 | 5% | 12,600 | 4% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 672 | 12% | 5,750 | 9% | 7,250 | 7% | 10,125 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 664 | 7% | 10,000 | 6% | 11,000 | 5% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 657 | 8% | 8,000 | 7% | 9,800 | 5% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 656 | 7% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 649 | 7% | 9,200 | 6% | 11,600 | 4% | 15,720 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 5:15 PM to 6:15 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 640 | 3% | 19,800 | 3% | 19,800 | 2% | 26,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 637 | 5% | 13,600 | 4% | 15,400 | 3% | 20,300 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 622 | 27% | 2,300 | 21% | 2,900 | 16% | 3,930 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 575 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 575 | 8% | 6,900 | 7% | 8,700 | 5% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 573 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 569 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 568 | 7% | 8,050 | 6% | 10,150 | 4% | 13,755 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 566 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 560 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 549 | 7% | 8,050 | 5% | 10,150 | 4% | 14,175 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 543 | 8% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 542 | 5% | 10,000 | 5% | 11,000 | 4% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 541 | 6% | 9,400 | 5% | 11,000 | 4% | 14,500 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 541 | 7% | 7,360 | 6% | 9,280 | 4% | 12,576 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 526 | 6% | 9,200 | 5% | 11,600 | 3% | 15,720 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 522 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 517 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 5:45 PM to 6:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 512 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 481 | 6% | 7,600 | 5% | 8,800 | 4% | 11,600 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 476 | 28% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 475 | 6% | 8,050 | 5% | 10,150 | 3% | 13,755 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 469 | 20% | 2,300 | 16% | 2,900 | 12% | 3,930 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 454 | 27% | 1,680 | 22% | 2,100 | 17% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 439 | 6% | 6,900 | 5% | 8,700 | 4% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 388 | 4% | 10,840 | 3% | 12,600 | 2% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 5:45 PM to 6:45 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 357 | 3% | 11,300 | 3% | 12,100 | 2% | 15,950 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 332 | 3% | 10,000 | 3% | 11,000 | 2% | 14,500 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 289 | 6% | 5,175 | 4% | 6,525 | 3% | 9,112 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 274 | 3% | 8,050 | 3% | 10,150 | 2% | 13,755 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 5:30 PM to 6:30 PM | 2 ![5](/src/mta_od_data/bullets/5.svg) | 2.0 | 261 | 15% | 1,800 | 12% | 2,200 | 9% | 2,900 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 249 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 185 | 4% | 5,175 | 3% | 6,525 | 2% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 7:00 AM to 8:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 155 | 2% | 6,325 | 2% | 7,975 | 1% | 11,138 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:45 PM to 5:45 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 2 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 138 | 3% | 4,600 | 2% | 5,800 | 2% | 8,100 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 104 | 2% | 5,750 | 1% | 7,250 | 1% | 10,125 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 88 | 2% | 5,175 | 1% | 6,525 | 1% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 63 | 1% | 5,175 | 1% | 6,525 | 1% | 9,112 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 19,621 | 99% | 19,720 | 99% | 19,720 | 73% | 26,724 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 20,451 | 98% | 20,880 | 98% | 20,880 | 72% | 28,296 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,382 | 92% | 24,360 | 92% | 24,360 | 68% | 33,012 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 21,184 | 91% | 23,200 | 91% | 23,200 | 67% | 31,440 |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,561 | 89% | 19,720 | 89% | 19,720 | 66% | 26,724 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,818 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 16,252 | 98% | 16,500 | 87% | 18,700 | 66% | 24,650 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 20,827 | 85% | 24,360 | 85% | 24,360 | 63% | 33,012 |
| Crosstown | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,238 | 105% | 4,025 | 84% | 5,075 | 60% | 7,088 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 30,977 | 86% | 36,100 | 82% | 37,700 | 61% | 51,090 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 30,925 | 86% | 36,100 | 82% | 37,700 | 61% | 51,090 |
| Crosstown | Court Sq | 21 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,101 | 102% | 4,025 | 81% | 5,075 | 58% | 7,088 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,739 | 93% | 8,360 | 80% | 9,680 | 61% | 12,760 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 19,960 | 84% | 23,900 | 79% | 25,300 | 60% | 33,350 |
| Crosstown | Greenpoint Av | 21 St | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,996 | 99% | 4,025 | 79% | 5,075 | 56% | 7,088 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 13,685 | 84% | 16,200 | 79% | 17,400 | 58% | 23,580 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,928 | 98% | 4,025 | 77% | 5,075 | 55% | 7,088 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 16,142 | 86% | 18,800 | 77% | 20,900 | 59% | 27,550 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 16,850 | 84% | 20,100 | 77% | 22,000 | 58% | 29,000 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 6,464 | 90% | 7,150 | 76% | 8,470 | 58% | 11,165 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,867 | 96% | 4,025 | 76% | 5,075 | 55% | 7,088 |
| Crosstown | 21 St | Court Sq | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,396 | 96% | 4,600 | 76% | 5,800 | 54% | 8,100 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 16,658 | 83% | 20,100 | 76% | 22,000 | 57% | 29,000 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,183 | 86% | 8,360 | 74% | 9,680 | 56% | 12,760 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 11,407 | 84% | 13,520 | 74% | 15,400 | 57% | 19,932 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,739 | 93% | 4,025 | 74% | 5,075 | 53% | 7,088 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,702 | 92% | 4,025 | 73% | 5,075 | 52% | 7,088 |
| Crosstown | Greenpoint Av | Nassau Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,214 | 92% | 4,600 | 73% | 5,800 | 52% | 8,100 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,792 | 79% | 20,100 | 72% | 22,000 | 54% | 29,000 |
| Crosstown | Broadway | Metropolitan Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,153 | 90% | 4,600 | 72% | 5,800 | 51% | 8,100 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,493 | 77% | 21,400 | 71% | 23,100 | 54% | 30,450 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,226 | 75% | 16,200 | 70% | 17,400 | 52% | 23,580 |
| Crosstown | Metropolitan Av | Nassau Av | 5:15 PM to 6:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 3,056 | 89% | 3,450 | 70% | 4,350 | 50% | 6,075 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 6,946 | 79% | 8,800 | 70% | 9,900 | 53% | 13,050 |
| Canarsie | Lorimer St | Bedford Av | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 16,276 | 70% | 23,200 | 70% | 23,200 | 52% | 31,440 |
| Canarsie | Bedford Av | Lorimer St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 13,803 | 70% | 19,720 | 70% | 19,720 | 52% | 26,724 |
| Crosstown | Nassau Av | Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,034 | 88% | 4,600 | 70% | 5,800 | 50% | 8,100 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 25,142 | 73% | 34,250 | 69% | 36,250 | 51% | 49,125 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 9,681 | 81% | 11,960 | 69% | 14,000 | 53% | 18,120 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,188 | 76% | 20,000 | 69% | 22,000 | 52% | 29,000 |
| Crosstown | Flushing Av | Broadway | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,498 | 87% | 4,025 | 69% | 5,075 | 49% | 7,088 |
| Crosstown | Nassau Av | Greenpoint Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,961 | 86% | 4,600 | 68% | 5,800 | 49% | 8,100 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,436 | 85% | 4,025 | 68% | 5,075 | 48% | 7,088 |
| Lexington Av express | Grand Central-42 St | 59 St | 5:15 PM to 6:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 16,379 | 72% | 22,600 | 68% | 24,200 | 51% | 31,900 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,527 | 73% | 21,400 | 67% | 23,100 | 51% | 30,450 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,897 | 85% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| Crosstown | Metropolitan Av | Broadway | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,407 | 85% | 4,025 | 67% | 5,075 | 48% | 7,088 |
| Broadway-7 Av express | Chambers St | 14 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 13,988 | 74% | 18,800 | 67% | 20,900 | 51% | 27,550 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,461 | 147% | 4,400 | 67% | 9,680 | 51% | 12,760 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 14,920 | 80% | 18,560 | 67% | 22,400 | 51% | 28,992 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 23,973 | 70% | 34,250 | 66% | 36,250 | 49% | 49,125 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 15,806 | 79% | 20,130 | 65% | 24,250 | 48% | 32,721 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,773 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 11,309 | 70% | 16,200 | 65% | 17,400 | 48% | 23,580 |
| Crosstown | Clinton-Washington Avs | Fulton St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,768 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,404 | 77% | 20,120 | 65% | 23,800 | 50% | 30,804 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 7,504 | 82% | 9,200 | 65% | 11,600 | 46% | 16,200 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,735 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,874 | 73% | 13,520 | 64% | 15,400 | 50% | 19,932 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 9,265 | 74% | 12,500 | 64% | 14,500 | 46% | 20,250 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 8,050 | 74% | 10,840 | 64% | 12,600 | 49% | 16,308 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,182 | 75% | 20,120 | 64% | 23,800 | 49% | 30,804 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,170 | 140% | 4,400 | 64% | 9,680 | 48% | 12,760 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 6,309 | 72% | 8,800 | 64% | 9,900 | 48% | 13,050 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 8:00 AM to 9:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 16,092 | 67% | 23,900 | 64% | 25,300 | 48% | 33,350 |
| Flushing express | 61 St-Woodside | Junction Blvd | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,683 | 70% | 11,000 | 63% | 12,100 | 48% | 15,950 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,134 | 73% | 8,360 | 63% | 9,680 | 48% | 12,760 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 11,018 | 68% | 16,200 | 63% | 17,400 | 47% | 23,580 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 15,068 | 73% | 20,596 | 63% | 23,826 | 45% | 33,138 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,621 | 66% | 25,200 | 63% | 26,400 | 48% | 34,800 |
| Culver express | 7 Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 911 | 79% | 1,150 | 63% | 1,450 | 46% | 1,965 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 17,232 | 65% | 26,500 | 63% | 27,500 | 48% | 36,250 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,952 | 64% | 13,900 | 63% | 14,300 | 47% | 18,850 |
| Broadway express | 14 St-Union Sq | Canal St | 5:00 PM to 6:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 14,013 | 76% | 18,560 | 63% | 22,400 | 48% | 28,992 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 12,487 | 78% | 15,920 | 62% | 20,000 | 46% | 27,072 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,296 | 62% | 18,150 | 62% | 18,150 | 47% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 3:45 PM to 4:45 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 12,797 | 62% | 20,570 | 62% | 20,570 | 47% | 27,115 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,297 | 67% | 27,187 | 62% | 29,488 | 45% | 41,023 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 12,255 | 70% | 17,600 | 62% | 19,800 | 47% | 26,100 |
| 4 Av express | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 12,981 | 75% | 17,280 | 62% | 21,000 | 48% | 27,180 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,433 | 74% | 8,680 | 62% | 10,440 | 45% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 5,004 | 78% | 6,440 | 62% | 8,120 | 45% | 11,004 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 6:00 PM to 7:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 10,843 | 71% | 15,300 | 62% | 17,600 | 47% | 23,200 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 12,110 | 61% | 19,720 | 61% | 19,720 | 45% | 26,724 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 8,768 | 63% | 13,900 | 61% | 14,300 | 47% | 18,850 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 4:15 PM to 5:15 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 14,085 | 61% | 22,990 | 61% | 22,990 | 46% | 30,305 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,551 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 14,734 | 71% | 20,790 | 61% | 24,070 | 45% | 32,619 |
| Crosstown | Classon Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,989 | 74% | 5,425 | 61% | 6,525 | 44% | 9,112 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,069 | 65% | 27,996 | 61% | 29,626 | 44% | 41,238 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,951 | 73% | 10,850 | 61% | 13,050 | 44% | 18,225 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,528 | 71% | 11,960 | 61% | 14,000 | 47% | 18,120 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 4:00 PM to 5:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 19,419 | 68% | 28,700 | 61% | 31,900 | 45% | 43,230 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 14,748 | 73% | 20,130 | 61% | 24,250 | 45% | 32,721 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,655 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| Lexington Av express | 86 St | 59 St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,972 | 63% | 25,200 | 60% | 26,400 | 46% | 34,800 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 13,822 | 73% | 18,850 | 60% | 22,850 | 45% | 30,909 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 13,820 | 73% | 18,850 | 60% | 22,850 | 45% | 30,909 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 17,904 | 64% | 27,996 | 60% | 29,626 | 43% | 41,238 |
| Brighton express | Church Av | Prospect Park | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 7,005 | 76% | 9,200 | 60% | 11,600 | 43% | 16,200 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,756 | 70% | 12,500 | 60% | 14,500 | 43% | 20,250 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,630 | 67% | 14,350 | 60% | 15,950 | 45% | 21,615 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 6,608 | 66% | 10,000 | 60% | 11,000 | 46% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,884 | 68% | 17,600 | 60% | 19,800 | 46% | 26,100 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,499 | 72% | 20,040 | 60% | 24,200 | 45% | 32,508 |
| Lexington Av local | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,913 | 67% | 8,800 | 60% | 9,900 | 45% | 13,050 |
| 53 St | Court Sq-23 St | Queens Plaza | 6:00 PM to 7:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 24.0 | 20,781 | 64% | 32,400 | 60% | 34,800 | 44% | 47,160 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,462 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Canarsie | Graham Av | Lorimer St | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 13,810 | 60% | 23,200 | 60% | 23,200 | 44% | 31,440 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,903 | 75% | 9,200 | 60% | 11,600 | 43% | 16,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 10,791 | 59% | 18,150 | 59% | 18,150 | 45% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 10,791 | 59% | 18,150 | 59% | 18,150 | 45% | 23,925 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,441 | 66% | 14,350 | 59% | 15,950 | 44% | 21,615 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,314 | 71% | 20,040 | 59% | 24,200 | 44% | 32,508 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,005 | 130% | 3,850 | 59% | 8,470 | 45% | 11,165 |
| Broadway express | Canal St | 14 St-Union Sq | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 14,063 | 70% | 20,120 | 59% | 23,800 | 46% | 30,804 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 5,836 | 66% | 8,800 | 59% | 9,900 | 45% | 13,050 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,471 | 129% | 5,000 | 59% | 11,000 | 45% | 14,500 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,824 | 66% | 8,800 | 59% | 9,900 | 45% | 13,050 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,812 | 74% | 9,200 | 59% | 11,600 | 42% | 16,200 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 14,048 | 68% | 20,790 | 58% | 24,070 | 43% | 32,619 |
| Broadway-7 Av express | 14 St | Chambers St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,834 | 64% | 20,100 | 58% | 22,000 | 44% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,927 | 128% | 3,850 | 58% | 8,470 | 44% | 11,165 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,064 | 70% | 20,040 | 58% | 24,200 | 43% | 32,508 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,621 | 128% | 4,400 | 58% | 9,680 | 44% | 12,760 |
| Lexington Av express | 59 St | Grand Central-42 St | 7:30 AM to 8:30 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 15,874 | 60% | 26,500 | 58% | 27,500 | 44% | 36,250 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 9,186 | 64% | 14,350 | 58% | 15,950 | 42% | 21,615 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,339 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| Lexington Av express | 86 St | 125 St | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 12,008 | 64% | 18,900 | 57% | 20,900 | 44% | 27,550 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,654 | 72% | 9,200 | 57% | 11,600 | 41% | 16,200 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,212 | 69% | 10,400 | 57% | 12,600 | 44% | 16,308 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,620 | 72% | 9,200 | 57% | 11,600 | 41% | 16,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,827 | 125% | 3,850 | 57% | 8,470 | 43% | 11,165 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,063 | 63% | 14,350 | 57% | 15,950 | 42% | 21,615 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 623 | 125% | 500 | 57% | 1,100 | 43% | 1,450 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 14,314 | 64% | 22,446 | 57% | 25,276 | 41% | 35,163 |
| Flushing local | 61 St-Woodside | 69 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,476 | 66% | 8,360 | 57% | 9,680 | 43% | 12,760 |
| Flushing local | 69 St | 74 St-Broadway | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,476 | 66% | 8,360 | 57% | 9,680 | 43% | 12,760 |
| 4 Av express | 59 St | 36 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,901 | 64% | 12,400 | 56% | 14,000 | 44% | 18,120 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,515 | 71% | 9,200 | 56% | 11,600 | 40% | 16,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,431 | 123% | 4,400 | 56% | 9,680 | 43% | 12,760 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,725 | 56% | 20,900 | 56% | 20,900 | 43% | 27,550 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,782 | 123% | 5,500 | 56% | 12,100 | 43% | 15,950 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 6:00 PM to 7:00 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,748 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| Fulton St express | Nostrand Av | Utica Av | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,496 | 71% | 9,200 | 56% | 11,600 | 40% | 16,200 |
| Fulton St express | Utica Av | Nostrand Av | 7:00 AM to 8:00 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 9,733 | 60% | 16,200 | 56% | 17,400 | 40% | 24,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,976 | 57% | 13,900 | 56% | 14,300 | 42% | 18,850 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 12,254 | 56% | 22,000 | 56% | 22,000 | 42% | 29,000 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:45 PM to 6:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 20,171 | 59% | 34,250 | 56% | 36,250 | 41% | 49,125 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,154 | 70% | 7,360 | 56% | 9,280 | 41% | 12,576 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,373 | 122% | 4,400 | 56% | 9,680 | 42% | 12,760 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,150 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| Broadway-7 Av express | 72 St | 96 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 11,541 | 61% | 18,800 | 55% | 20,900 | 42% | 27,550 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 11,779 | 68% | 17,330 | 55% | 21,350 | 41% | 28,671 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,475 | 69% | 6,440 | 55% | 8,120 | 41% | 11,004 |
| 8 Av express | 34 St-Penn Station | 14 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,387 | 69% | 9,200 | 55% | 11,600 | 39% | 16,200 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,825 | 63% | 7,600 | 55% | 8,800 | 42% | 11,600 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 11,399 | 55% | 20,880 | 55% | 20,880 | 40% | 28,296 |
| 8 Av express | 168 St | 145 St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,124 | 66% | 10,850 | 55% | 13,050 | 39% | 18,225 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 14,784 | 63% | 23,340 | 55% | 27,100 | 40% | 36,558 |
| Lexington Av local | 59 St | 51 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 10,798 | 55% | 19,800 | 55% | 19,800 | 41% | 26,100 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 7,197 | 57% | 12,600 | 55% | 13,200 | 41% | 17,400 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,486 | 59% | 16,200 | 55% | 17,400 | 40% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,691 | 61% | 14,350 | 54% | 15,950 | 40% | 21,615 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,615 | 120% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 14,474 | 62% | 23,487 | 54% | 26,588 | 39% | 36,973 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,756 | 56% | 13,900 | 54% | 14,300 | 41% | 18,850 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 4,156 | 64% | 6,500 | 54% | 7,700 | 41% | 10,150 |
| Jamaica local | Hewes St | Marcy Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,627 | 65% | 8,680 | 54% | 10,440 | 40% | 14,148 |
| Canarsie | Grand St | Graham Av | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 9,373 | 54% | 17,400 | 54% | 17,400 | 40% | 23,580 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,537 | 63% | 11,960 | 54% | 14,000 | 42% | 18,120 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,686 | 60% | 22,640 | 54% | 25,520 | 40% | 34,584 |
| Flushing local | 69 St | 61 St-Woodside | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,538 | 118% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,808 | 53% | 16,500 | 53% | 16,500 | 40% | 21,750 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,159 | 62% | 8,360 | 53% | 9,680 | 40% | 12,760 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,441 | 62% | 21,710 | 53% | 25,230 | 39% | 34,191 |
| 8 Av express | 125 St | 145 St | 5:45 PM to 6:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 5,399 | 67% | 8,050 | 53% | 10,150 | 38% | 14,175 |
| Flushing local | 74 St-Broadway | 69 St | 4:45 AM to 5:45 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,858 | 117% | 3,300 | 53% | 7,260 | 40% | 9,570 |
| Culver express | Church Av | 7 Av | 7:30 AM to 8:30 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 770 | 67% | 1,150 | 53% | 1,450 | 39% | 1,965 |
| Brighton express | Newkirk Plaza | Church Av | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 6,163 | 67% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,874 | 67% | 7,287 | 53% | 9,188 | 38% | 12,673 |
| 53 St | 5 Av/53 St | 7 Av | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 10,763 | 54% | 19,900 | 53% | 20,300 | 39% | 27,510 |
| Lexington Av local | Grand Central-42 St | 33 St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 11,077 | 53% | 20,900 | 53% | 20,900 | 40% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,837 | 116% | 3,300 | 53% | 7,260 | 40% | 9,570 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,426 | 59% | 14,350 | 53% | 15,950 | 39% | 21,615 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,537 | 66% | 16,050 | 53% | 19,950 | 39% | 26,859 |
| Brighton express | Prospect Park | Church Av | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 5,352 | 66% | 8,050 | 53% | 10,150 | 38% | 14,175 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 11,001 | 59% | 18,800 | 53% | 20,900 | 40% | 27,550 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,993 | 60% | 23,240 | 53% | 26,600 | 41% | 34,428 |
| Canarsie | Montrose Av | Grand St | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 9,145 | 53% | 17,400 | 53% | 17,400 | 39% | 23,580 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,616 | 61% | 12,500 | 53% | 14,500 | 39% | 19,650 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 11,023 | 52% | 21,000 | 52% | 21,000 | 41% | 27,180 |
| Canarsie | Grand St | Montrose Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,341 | 52% | 19,720 | 52% | 19,720 | 39% | 26,724 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:00 AM to 9:00 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,763 | 52% | 18,700 | 52% | 18,700 | 40% | 24,650 |
| 8 Av express | Chambers St | Canal St | 5:30 PM to 6:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 5,285 | 66% | 8,050 | 52% | 10,150 | 37% | 14,175 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,775 | 114% | 3,300 | 52% | 7,260 | 39% | 9,570 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 10,839 | 62% | 17,360 | 52% | 20,880 | 38% | 28,296 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,851 | 54% | 12,600 | 52% | 13,200 | 39% | 17,400 |
| Broadway-7 Av local | 72 St | 79 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,704 | 114% | 5,000 | 52% | 11,000 | 39% | 14,500 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,286 | 61% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,055 | 63% | 8,000 | 52% | 9,800 | 40% | 12,684 |
| SAS Phase 1 | 86 St | 72 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,927 | 59% | 13,520 | 51% | 15,400 | 40% | 19,932 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,733 | 113% | 3,300 | 51% | 7,260 | 39% | 9,570 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,367 | 62% | 8,680 | 51% | 10,440 | 38% | 14,148 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,523 | 113% | 4,000 | 51% | 8,800 | 39% | 11,600 |
| 4 Av local | Union St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 6,693 | 62% | 10,850 | 51% | 13,050 | 38% | 17,685 |
| 53 St | 7 Av | 5 Av/53 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 9,644 | 53% | 18,050 | 51% | 18,850 | 38% | 25,545 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,726 | 62% | 9,280 | 51% | 11,200 | 39% | 14,496 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,660 | 61% | 10,850 | 51% | 13,050 | 37% | 18,225 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 8,137 | 57% | 14,350 | 51% | 15,950 | 38% | 21,615 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,678 | 64% | 7,287 | 51% | 9,188 | 37% | 12,673 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 7,838 | 52% | 15,200 | 51% | 15,400 | 39% | 20,300 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 13,771 | 59% | 23,340 | 51% | 27,100 | 38% | 36,558 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 10,073 | 62% | 16,180 | 51% | 19,900 | 38% | 26,646 |
| Fulton St express | Utica Av | Broadway Junction | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,585 | 61% | 10,850 | 50% | 13,050 | 36% | 18,225 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 12,852 | 57% | 22,640 | 50% | 25,520 | 37% | 34,584 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 10,574 | 50% | 21,000 | 50% | 21,000 | 39% | 27,180 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,735 | 62% | 17,330 | 50% | 21,350 | 37% | 28,671 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 11,536 | 50% | 22,990 | 50% | 22,990 | 38% | 30,305 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,700 | 62% | 17,330 | 50% | 21,350 | 37% | 28,671 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 4,393 | 58% | 7,600 | 50% | 8,800 | 38% | 11,600 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,211 | 60% | 8,680 | 50% | 10,440 | 37% | 14,148 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 548 | 110% | 500 | 50% | 1,100 | 38% | 1,450 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 12,082 | 60% | 20,130 | 50% | 24,250 | 37% | 32,721 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,409 | 50% | 20,900 | 50% | 20,900 | 38% | 27,550 |
| Canarsie | Morgan Av | Montrose Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 9,232 | 50% | 18,560 | 50% | 18,560 | 37% | 25,152 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,205 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 6,253 | 58% | 10,840 | 50% | 12,600 | 38% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,909 | 56% | 8,800 | 50% | 9,900 | 38% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 4:30 PM to 5:30 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 12,580 | 50% | 25,410 | 50% | 25,410 | 38% | 33,495 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,166 | 60% | 8,680 | 49% | 10,440 | 37% | 14,148 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 12,600 | 56% | 22,640 | 49% | 25,520 | 36% | 34,584 |
| Fulton St express | Broadway Junction | Utica Av | 6:30 AM to 7:30 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 7,860 | 55% | 14,350 | 49% | 15,950 | 35% | 22,275 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 6,412 | 59% | 10,850 | 49% | 13,050 | 36% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 8:30 AM to 9:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,309 | 57% | 7,600 | 49% | 8,800 | 37% | 11,600 |
| Canarsie | Montrose Av | Morgan Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,620 | 49% | 19,720 | 49% | 19,720 | 36% | 26,724 |
| Brighton local | Parkside Av | Prospect Park | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,461 | 59% | 9,280 | 49% | 11,200 | 38% | 14,496 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 683 | 95% | 720 | 49% | 1,400 | 38% | 1,812 |
| Broadway-7 Av local | 79 St | 86 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,360 | 107% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,953 | 50% | 13,900 | 49% | 14,300 | 37% | 18,850 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,761 | 58% | 20,130 | 48% | 24,250 | 36% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,934 | 61% | 6,440 | 48% | 8,120 | 36% | 11,004 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,861 | 107% | 5,500 | 48% | 12,100 | 37% | 15,950 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 7:45 AM to 8:45 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,610 | 61% | 9,200 | 48% | 11,600 | 35% | 16,200 |
| Culver local | Carroll St | Bergen St | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 10,515 | 55% | 18,950 | 48% | 21,750 | 35% | 29,715 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 9,357 | 48% | 19,360 | 48% | 19,360 | 37% | 25,520 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,839 | 106% | 5,500 | 48% | 12,100 | 37% | 15,950 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 10,003 | 48% | 20,880 | 48% | 20,880 | 35% | 28,296 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,771 | 60% | 6,246 | 48% | 7,876 | 35% | 10,863 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| Flushing express | Junction Blvd | 74 St-Broadway | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 7,514 | 49% | 15,290 | 48% | 15,730 | 36% | 20,735 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 9,976 | 53% | 18,800 | 48% | 20,900 | 36% | 27,550 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 8,674 | 49% | 17,560 | 48% | 18,200 | 37% | 23,556 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 4,000 | 60% | 6,720 | 48% | 8,400 | 37% | 10,872 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 7,328 | 48% | 15,200 | 48% | 15,400 | 36% | 20,300 |
| Canarsie | Jefferson St | Morgan Av | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 8,280 | 48% | 17,400 | 48% | 17,400 | 35% | 23,580 |
| Brighton express | Church Av | Newkirk Plaza | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,828 | 60% | 8,050 | 48% | 10,150 | 34% | 14,175 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 4:30 AM to 5:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 522 | 104% | 500 | 47% | 1,100 | 36% | 1,450 |
| Lexington Av local | 68 St-Hunter College | 77 St | 6:00 AM to 7:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 3,130 | 104% | 3,000 | 47% | 6,600 | 36% | 8,700 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,747 | 60% | 4,600 | 47% | 5,800 | 34% | 8,100 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 2,054 | 124% | 1,650 | 47% | 4,350 | 35% | 5,895 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,762 | 47% | 16,500 | 47% | 16,500 | 36% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,199 | 49% | 12,600 | 47% | 13,200 | 36% | 17,400 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 8,026 | 59% | 13,620 | 47% | 17,100 | 35% | 23,022 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,847 | 50% | 23,900 | 47% | 25,300 | 36% | 33,350 |
| Jerome Av local | 170 St | 167 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,679 | 48% | 13,900 | 47% | 14,300 | 35% | 18,850 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 10,249 | 47% | 22,000 | 47% | 22,000 | 35% | 29,000 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,276 | 56% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 11,758 | 49% | 23,900 | 46% | 25,300 | 35% | 33,350 |
| Jerome Av local | 167 St | 170 St | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 4,601 | 102% | 4,500 | 46% | 9,900 | 35% | 13,050 |
| Pelham express | Parkchester | Hunts Point Av | 5:30 AM to 6:30 AM | 2 ![6X](/src/mta_od_data/bullets/6X.svg) | 2.0 | 1,022 | 102% | 1,000 | 46% | 2,200 | 35% | 2,900 |
| Sea Beach | 8 Av | 59 St | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 4,545 | 57% | 8,000 | 46% | 9,800 | 36% | 12,684 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:00 PM to 5:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 8,161 | 53% | 15,300 | 46% | 17,600 | 35% | 23,200 |
| Astoria | Broadway | 36 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 9,727 | 46% | 21,000 | 46% | 21,000 | 36% | 27,180 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,574 | 56% | 18,850 | 46% | 22,850 | 34% | 30,909 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 9,136 | 52% | 17,600 | 46% | 19,800 | 35% | 26,100 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,594 | 47% | 13,900 | 46% | 14,300 | 35% | 18,850 |
| Jamaica local | Marcy Av | Hewes St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,744 | 58% | 6,440 | 46% | 8,120 | 34% | 11,004 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,607 | 52% | 16,400 | 46% | 18,700 | 35% | 24,650 |
| Lexington Av local | 33 St | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 8,089 | 46% | 17,600 | 46% | 17,600 | 35% | 23,200 |
| 8 Av express | 145 St | 168 St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,326 | 58% | 9,200 | 46% | 11,600 | 33% | 16,200 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,294 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 8,312 | 47% | 17,560 | 46% | 18,200 | 35% | 23,556 |
| Canarsie | DeKalb Av | Jefferson St | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,995 | 46% | 19,720 | 46% | 19,720 | 34% | 26,724 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,526 | 46% | 18,700 | 46% | 18,700 | 35% | 24,650 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 8:45 AM to 9:45 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,519 | 51% | 22,446 | 46% | 25,276 | 33% | 35,163 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,702 | 55% | 17,740 | 46% | 21,300 | 34% | 28,458 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 11,021 | 49% | 22,600 | 46% | 24,200 | 35% | 31,900 |
| Broadway-7 Av local | 86 St | 96 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,009 | 100% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 7:30 AM to 8:30 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,619 | 57% | 8,050 | 46% | 10,150 | 33% | 14,175 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 6:45 AM to 7:45 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,997 | 50% | 10,000 | 45% | 11,000 | 34% | 14,500 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 9,024 | 56% | 16,180 | 45% | 19,900 | 34% | 26,646 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,964 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,963 | 51% | 17,600 | 45% | 19,800 | 34% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,972 | 47% | 12,600 | 45% | 13,200 | 34% | 17,400 |
| Lexington Av local | 28 St | 23 St-Baruch College | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,445 | 45% | 18,700 | 45% | 18,700 | 34% | 24,650 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 12,571 | 51% | 24,880 | 45% | 27,840 | 33% | 37,728 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,928 | 45% | 19,800 | 45% | 19,800 | 34% | 26,100 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,706 | 54% | 8,680 | 45% | 10,440 | 33% | 14,148 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,388 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Pelham express | Parkchester | Hunts Point Av | 5:45 AM to 6:45 AM | 3 ![6X](/src/mta_od_data/bullets/6X.svg) | 3.0 | 1,485 | 99% | 1,500 | 45% | 3,300 | 34% | 4,350 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,941 | 49% | 10,000 | 45% | 11,000 | 34% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 5,021 | 54% | 9,280 | 45% | 11,200 | 35% | 14,496 |
| Canarsie | Morgan Av | Jefferson St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,841 | 45% | 19,720 | 45% | 19,720 | 33% | 26,724 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,373 | 51% | 16,400 | 45% | 18,700 | 34% | 24,650 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,631 | 52% | 10,840 | 45% | 12,600 | 35% | 16,308 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 4,914 | 51% | 9,700 | 45% | 11,000 | 34% | 14,500 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 16,162 | 47% | 34,250 | 45% | 36,250 | 33% | 49,125 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 7:00 AM to 8:00 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,841 | 45% | 15,200 | 44% | 15,400 | 34% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,386 | 50% | 8,800 | 44% | 9,900 | 34% | 13,050 |
| Broadway-7 Av local | 79 St | 72 St | 9:00 AM to 10:00 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,826 | 46% | 12,600 | 44% | 13,200 | 33% | 17,400 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,720 | 50% | 17,600 | 44% | 19,800 | 33% | 26,100 |
| 4 Av local | Atlantic Av | Union St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 5,099 | 55% | 9,200 | 44% | 11,600 | 32% | 15,720 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,692 | 55% | 6,720 | 44% | 8,400 | 34% | 10,872 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,228 | 55% | 4,025 | 44% | 5,075 | 31% | 7,088 |
| Brighton local | Church Av | Parkside Av | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,896 | 53% | 9,280 | 44% | 11,200 | 34% | 14,496 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,440 | 55% | 6,246 | 44% | 7,876 | 32% | 10,863 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,239 | 45% | 13,900 | 44% | 14,300 | 33% | 18,850 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 610 | 85% | 720 | 44% | 1,400 | 34% | 1,812 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 4,269 | 53% | 8,000 | 44% | 9,800 | 34% | 12,684 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 5,157 | 43% | 11,880 | 43% | 11,880 | 33% | 15,660 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,159 | 43% | 16,500 | 43% | 16,500 | 33% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,521 | 55% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 10,943 | 46% | 23,900 | 43% | 25,300 | 33% | 33,350 |
| Jamaica local | Hewes St | Lorimer St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,512 | 55% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| 4 Av local | 4 Av-9 St | Union St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,639 | 52% | 10,850 | 43% | 13,050 | 32% | 17,685 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,007 | 54% | 9,200 | 43% | 11,600 | 31% | 16,200 |
| Culver express | Jay St-MetroTech | 7 Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 625 | 54% | 1,150 | 43% | 1,450 | 32% | 1,965 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 7:45 AM to 8:45 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 10,427 | 46% | 22,600 | 43% | 24,200 | 33% | 31,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 3:45 PM to 4:45 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 8,851 | 43% | 20,570 | 43% | 20,570 | 33% | 27,115 |
| Brighton express | Kings Hwy | Newkirk Plaza | 8:00 AM to 9:00 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,981 | 54% | 9,200 | 43% | 11,600 | 31% | 16,200 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,499 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,133 | 44% | 13,900 | 43% | 14,300 | 33% | 18,850 |
| 8 Av express | Canal St | Chambers St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 7,462 | 46% | 16,200 | 43% | 17,400 | 31% | 24,300 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:15 AM to 9:15 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,849 | 45% | 23,900 | 43% | 25,300 | 33% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 9:00 AM to 10:00 AM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 9,854 | 43% | 22,990 | 43% | 22,990 | 33% | 30,305 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 5:45 PM to 6:45 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 10,195 | 50% | 20,596 | 43% | 23,826 | 31% | 33,138 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,119 | 44% | 13,900 | 43% | 14,300 | 32% | 18,850 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 3:45 PM to 4:45 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 8,789 | 43% | 20,570 | 43% | 20,570 | 32% | 27,115 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 7,928 | 54% | 14,720 | 43% | 18,560 | 32% | 25,152 |
| Nassau St | Delancey St-Essex St | Bowery | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,954 | 50% | 10,000 | 43% | 11,600 | 32% | 15,720 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,987 | 49% | 16,400 | 43% | 18,700 | 32% | 24,650 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 7:45 AM to 8:45 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 7,898 | 53% | 14,900 | 43% | 18,500 | 32% | 24,834 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 8,413 | 54% | 15,640 | 43% | 19,720 | 31% | 26,724 |
| Jerome Av local | 170 St | Mt Eden Av | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 4,220 | 94% | 4,500 | 43% | 9,900 | 32% | 13,050 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,461 | 54% | 6,440 | 43% | 8,120 | 31% | 11,004 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,944 | 54% | 7,360 | 43% | 9,280 | 31% | 12,576 |
| Broadway-7 Av local | 28 St | 23 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,605 | 93% | 6,000 | 42% | 13,200 | 32% | 17,400 |
| Jamaica express | Myrtle Av | Marcy Av | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,476 | 53% | 2,760 | 42% | 3,480 | 31% | 4,716 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,723 | 51% | 9,280 | 42% | 11,200 | 33% | 14,496 |
| Jamaica local | Kosciuszko St | Myrtle Av | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,906 | 53% | 7,360 | 42% | 9,280 | 31% | 12,576 |
| 4 Av local | 45 St | 36 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,486 | 51% | 10,850 | 42% | 13,050 | 31% | 17,685 |
| Nassau St | Bowery | Canal St | 8:30 AM to 9:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 4,388 | 51% | 8,680 | 42% | 10,440 | 31% | 14,148 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,408 | 53% | 6,440 | 42% | 8,120 | 31% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,876 | 47% | 12,400 | 42% | 14,000 | 32% | 18,120 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 4:30 PM to 5:30 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 21.0 | 10,659 | 42% | 25,410 | 42% | 25,410 | 32% | 33,495 |
| 4 Av local | Prospect Av | 4 Av-9 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,459 | 50% | 10,850 | 42% | 13,050 | 31% | 17,685 |
| 6 Av local | 14 St | 23 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 10,547 | 49% | 21,710 | 42% | 25,230 | 31% | 34,191 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,678 | 48% | 7,600 | 42% | 8,800 | 32% | 11,600 |
| Flushing express | Junction Blvd | Mets-Willets Point | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 5,047 | 46% | 11,000 | 42% | 12,100 | 32% | 15,950 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,497 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 8:45 AM to 9:45 AM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,531 | 47% | 9,680 | 42% | 10,890 | 32% | 14,355 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 6:45 AM to 7:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,860 | 52% | 7,360 | 42% | 9,280 | 31% | 12,576 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 8,232 | 47% | 17,600 | 42% | 19,800 | 32% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,801 | 47% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,915 | 49% | 12,100 | 41% | 14,300 | 31% | 18,850 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,178 | 41% | 19,800 | 41% | 19,800 | 31% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,624 | 50% | 9,280 | 41% | 11,200 | 32% | 14,496 |
| SAS Phase 1 | 72 St | 86 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,772 | 48% | 11,960 | 41% | 14,000 | 32% | 18,120 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,854 | 47% | 23,030 | 41% | 26,390 | 30% | 35,763 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,064 | 46% | 8,800 | 41% | 9,900 | 31% | 13,050 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:45 PM to 6:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 11,529 | 45% | 25,410 | 41% | 28,130 | 30% | 38,121 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,606 | 90% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,757 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:00 PM to 6:00 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,560 | 52% | 6,900 | 41% | 8,700 | 29% | 12,150 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,579 | 49% | 9,280 | 41% | 11,200 | 32% | 14,496 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,494 | 45% | 10,000 | 41% | 11,000 | 31% | 14,500 |
| Canarsie | Jefferson St | DeKalb Av | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,053 | 41% | 19,720 | 41% | 19,720 | 30% | 26,724 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,919 | 47% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,614 | 46% | 16,400 | 41% | 18,700 | 31% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,922 | 44% | 11,300 | 41% | 12,100 | 31% | 15,950 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,034 | 46% | 17,600 | 41% | 19,800 | 31% | 26,100 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,708 | 46% | 23,030 | 41% | 26,390 | 30% | 35,763 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,139 | 89% | 8,000 | 41% | 17,600 | 31% | 23,200 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 10,231 | 47% | 21,710 | 41% | 25,230 | 30% | 34,191 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,582 | 46% | 16,500 | 41% | 18,700 | 31% | 24,650 |
| Canarsie | 14 St-Union Sq | 6 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 9,873 | 41% | 24,360 | 41% | 24,360 | 30% | 33,012 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,336 | 89% | 1,500 | 40% | 3,300 | 31% | 4,350 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,119 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 445 | 49% | 900 | 40% | 1,100 | 31% | 1,450 |
| Lexington Av local | 23 St-Baruch College | 28 St | 8:00 AM to 9:00 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,547 | 40% | 18,700 | 40% | 18,700 | 31% | 24,650 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 10,892 | 47% | 23,340 | 40% | 27,100 | 30% | 36,558 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,738 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Pelham express | Hunts Point Av | Parkchester | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,525 | 46% | 7,600 | 40% | 8,800 | 30% | 11,600 |
| Culver local | Smith-9 Sts | Carroll St | 8:15 AM to 9:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,385 | 47% | 17,925 | 40% | 21,025 | 29% | 28,762 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,782 | 46% | 12,500 | 40% | 14,500 | 29% | 19,650 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 8,303 | 44% | 18,800 | 40% | 20,900 | 30% | 27,550 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,607 | 50% | 9,200 | 40% | 11,600 | 29% | 15,720 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,890 | 49% | 8,000 | 40% | 9,800 | 31% | 12,684 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,365 | 44% | 10,000 | 40% | 11,000 | 30% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,887 | 49% | 8,000 | 40% | 9,800 | 31% | 12,684 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,672 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Astoria | 36 Av | Broadway | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,768 | 40% | 19,280 | 40% | 19,600 | 31% | 25,368 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,614 | 45% | 18,950 | 40% | 21,750 | 29% | 29,715 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,831 | 44% | 17,600 | 40% | 19,800 | 30% | 26,100 |
| Jamaica local | Lorimer St | Flushing Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,211 | 50% | 6,440 | 40% | 8,120 | 29% | 11,004 |
| Broadway-7 Av local | 86 St | 79 St | 7:15 AM to 8:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,646 | 41% | 13,900 | 39% | 14,300 | 30% | 18,850 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,345 | 45% | 16,400 | 39% | 18,700 | 30% | 24,650 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 7,957 | 47% | 17,100 | 39% | 20,300 | 29% | 27,750 |
| Jamaica local | Flushing Av | Myrtle Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,180 | 49% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,871 | 44% | 8,800 | 39% | 9,900 | 30% | 13,050 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 6:30 AM to 7:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,720 | 49% | 5,520 | 39% | 6,960 | 29% | 9,432 |
| 4 Av local | Union St | 4 Av-9 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,094 | 47% | 10,850 | 39% | 13,050 | 29% | 17,685 |
| Pelham local | Cypress Av | Brook Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,414 | 85% | 4,000 | 39% | 8,800 | 29% | 11,600 |
| 53 St | 7 Av | 50 St | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 6,743 | 42% | 16,200 | 39% | 17,400 | 29% | 23,580 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,828 | 40% | 14,440 | 39% | 15,080 | 29% | 20,436 |
| Flushing local | 111 St | Mets-Willets Point | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,272 | 46% | 7,150 | 39% | 8,470 | 29% | 11,165 |
| Broadway-7 Av local | 23 St | 28 St | 4:00 PM to 5:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,674 | 41% | 11,300 | 39% | 12,100 | 29% | 15,950 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,972 | 85% | 3,500 | 39% | 7,700 | 29% | 10,150 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 7,620 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 7,810 | 39% | 19,900 | 38% | 20,300 | 28% | 27,510 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,562 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 7,556 | 48% | 15,640 | 38% | 19,720 | 28% | 26,724 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,584 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Fulton St express | Broadway Junction | Euclid Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,441 | 48% | 9,200 | 38% | 11,600 | 27% | 16,200 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 6,341 | 48% | 13,146 | 38% | 16,576 | 28% | 23,013 |
| White Plains Rd local | Prospect Av | Intervale Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,621 | 45% | 10,300 | 38% | 12,100 | 29% | 15,950 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,659 | 101% | 1,650 | 38% | 4,350 | 28% | 5,895 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,355 | 84% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| 4 Av local | 36 St | 45 St | 4:30 PM to 5:30 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 3,867 | 48% | 8,050 | 38% | 10,150 | 28% | 13,755 |
| Brighton local | Parkside Av | Church Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,792 | 44% | 10,840 | 38% | 12,600 | 29% | 16,308 |
| Pelham local | Longwood Av | E 149 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,344 | 84% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 23.0 | 12,656 | 41% | 30,550 | 38% | 33,350 | 28% | 45,195 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 8:45 AM to 9:45 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,988 | 48% | 6,246 | 38% | 7,876 | 28% | 10,863 |
| Fulton St express | Euclid Av | Broadway Junction | 6:15 AM to 7:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,477 | 100% | 5,500 | 38% | 14,500 | 27% | 20,250 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,229 | 46% | 9,280 | 38% | 11,200 | 29% | 14,496 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,700 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Broadway-7 Av local | 23 St | 18 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,982 | 83% | 6,000 | 38% | 13,200 | 29% | 17,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,728 | 42% | 8,800 | 38% | 9,900 | 29% | 13,050 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,494 | 47% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,812 | 47% | 8,050 | 38% | 10,150 | 27% | 14,175 |
| Dyre Av | Morris Park | E 180 St | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,475 | 46% | 5,400 | 38% | 6,600 | 28% | 8,700 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 9:00 AM to 10:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,045 | 47% | 6,440 | 37% | 8,120 | 28% | 11,004 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,575 | 73% | 2,160 | 37% | 4,200 | 29% | 5,436 |
| Jamaica express | Marcy Av | Myrtle Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,913 | 45% | 8,680 | 37% | 10,440 | 28% | 14,148 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,817 | 37% | 20,900 | 37% | 20,900 | 28% | 27,550 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,184 | 45% | 9,280 | 37% | 11,200 | 29% | 14,496 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,106 | 41% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| 4 Av local | 25 St | Prospect Av | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,870 | 45% | 10,850 | 37% | 13,050 | 28% | 17,685 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 7,384 | 42% | 17,600 | 37% | 19,800 | 28% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,688 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 6,473 | 40% | 16,200 | 37% | 17,400 | 27% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,318 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,681 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,756 | 41% | 18,800 | 37% | 20,900 | 28% | 27,550 |
| 8 Av express | 125 St | 145 St | 6:45 PM to 7:45 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,634 | 72% | 5,040 | 37% | 9,800 | 29% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,481 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,328 | 42% | 17,600 | 37% | 19,800 | 28% | 26,100 |
| Nostrand Av | Sterling St | President St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 6,902 | 42% | 16,400 | 37% | 18,700 | 28% | 24,650 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,247 | 81% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| White Plains Rd local | Intervale Av | Simpson St | 4:00 PM to 5:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,864 | 42% | 11,500 | 37% | 13,200 | 28% | 17,400 |
| White Plains Rd local | Prospect Av | Jackson Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 4,047 | 42% | 9,700 | 37% | 11,000 | 28% | 14,500 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:45 AM to 8:45 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 5,739 | 38% | 15,290 | 36% | 15,730 | 28% | 20,735 |
| Jamaica local | Gates Av | Kosciuszko St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,793 | 44% | 8,680 | 36% | 10,440 | 27% | 14,148 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,949 | 46% | 6,440 | 36% | 8,120 | 27% | 11,004 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,773 | 41% | 16,400 | 36% | 18,700 | 27% | 24,650 |
| Lexington Av local | 86 St | 96 St | 6:15 AM to 7:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,785 | 80% | 3,500 | 36% | 7,700 | 27% | 10,150 |
| 4 Av local | 53 St | 45 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,187 | 46% | 9,200 | 36% | 11,600 | 27% | 15,720 |
| Lexington Av local | 77 St | 86 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,349 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,499 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| Fulton St local | Nostrand Av | Franklin Av | 8:45 AM to 9:45 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,828 | 45% | 6,246 | 36% | 7,876 | 26% | 10,863 |
| Broadway-7 Av local | 96 St | 86 St | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,527 | 36% | 15,200 | 36% | 15,400 | 27% | 20,300 |
| Concourse local | 145 St | 155 St | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,020 | 70% | 5,760 | 36% | 11,200 | 28% | 14,496 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 5,826 | 37% | 15,920 | 36% | 16,240 | 26% | 22,008 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,680 | 43% | 10,850 | 36% | 13,050 | 26% | 17,685 |
| 4 Av local | Prospect Av | 25 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,156 | 45% | 9,200 | 36% | 11,600 | 26% | 15,720 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,963 | 44% | 4,500 | 36% | 5,500 | 27% | 7,250 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,305 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| Astoria | 30 Av | Broadway | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,474 | 36% | 21,000 | 36% | 21,000 | 27% | 27,180 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 5:15 AM to 6:15 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,435 | 78% | 4,400 | 35% | 9,680 | 27% | 12,760 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,973 | 43% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,783 | 39% | 20,100 | 35% | 22,000 | 27% | 29,000 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,282 | 45% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,277 | 45% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 6,603 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,715 | 42% | 6,500 | 35% | 7,700 | 27% | 10,150 |
| 4 Av local | 36 St | 25 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,600 | 42% | 10,850 | 35% | 13,050 | 26% | 17,685 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,944 | 43% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,941 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,966 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Jerome Av local | Burnside Av | 176 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,031 | 36% | 13,900 | 35% | 14,300 | 27% | 18,850 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,958 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,081 | 41% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| 8 Av local | 81 St | 72 St | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 5,806 | 44% | 13,146 | 35% | 16,576 | 25% | 23,013 |
| Brighton local | Beverley Rd | Church Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,412 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,568 | 42% | 10,850 | 35% | 13,050 | 26% | 17,685 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,220 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Broadway-7 Av local | 18 St | 14 St | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,953 | 76% | 6,500 | 35% | 14,300 | 26% | 18,850 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,713 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,855 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 7,623 | 43% | 17,880 | 35% | 22,040 | 26% | 29,868 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 3,042 | 40% | 7,600 | 35% | 8,800 | 26% | 11,600 |
| White Plains Rd local | Simpson St | Freeman St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,555 | 41% | 11,200 | 35% | 13,200 | 26% | 17,400 |
| 8 Av local | Canal St | Chambers St | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,714 | 43% | 6,246 | 34% | 7,876 | 25% | 10,863 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,987 | 37% | 16,200 | 34% | 17,400 | 25% | 23,580 |
| Nassau St | Canal St | Bowery | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,190 | 43% | 7,360 | 34% | 9,280 | 25% | 12,576 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,964 | 38% | 20,800 | 34% | 23,200 | 25% | 31,680 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 3,481 | 90% | 3,850 | 34% | 10,150 | 25% | 13,755 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,515 | 34% | 22,000 | 34% | 22,000 | 26% | 29,000 |
| Jamaica local | Myrtle Av | Kosciuszko St | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,772 | 90% | 3,080 | 34% | 8,120 | 25% | 11,004 |
| 4 Av local | 25 St | 36 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,959 | 43% | 9,200 | 34% | 11,600 | 25% | 15,720 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,450 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,466 | 90% | 2,750 | 34% | 7,250 | 25% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,751 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,749 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Broadway-7 Av local | 18 St | 23 St | 4:00 PM to 5:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,459 | 35% | 12,600 | 34% | 13,200 | 26% | 17,400 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,740 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Concourse local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,927 | 42% | 6,900 | 34% | 8,700 | 24% | 12,150 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,849 | 36% | 16,200 | 34% | 17,400 | 25% | 23,580 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,950 | 74% | 4,000 | 34% | 8,800 | 25% | 11,600 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 1,458 | 88% | 1,650 | 34% | 4,350 | 24% | 6,075 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 6:15 AM to 7:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,362 | 88% | 4,950 | 33% | 13,050 | 24% | 18,225 |
| 8 Av local | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 8,420 | 38% | 22,446 | 33% | 25,276 | 24% | 34,443 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,860 | 42% | 9,200 | 33% | 11,600 | 24% | 16,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,392 | 35% | 12,600 | 33% | 13,200 | 25% | 17,400 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,784 | 36% | 16,200 | 33% | 17,400 | 25% | 23,580 |
| White Plains Rd local | Intervale Av | Prospect Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,655 | 38% | 9,700 | 33% | 11,000 | 25% | 14,500 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,826 | 36% | 30,200 | 33% | 32,600 | 25% | 42,900 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,306 | 35% | 31,850 | 33% | 34,050 | 25% | 44,865 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,695 | 42% | 6,440 | 33% | 8,120 | 24% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,350 | 35% | 12,600 | 33% | 13,200 | 25% | 17,400 |
| Sea Beach | 18 Av | New Utrecht Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,686 | 40% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,150 | 38% | 16,400 | 33% | 18,700 | 25% | 24,650 |
| 4 Av local | 45 St | 53 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,802 | 41% | 9,200 | 33% | 11,600 | 24% | 15,720 |
| 8 Av local | 86 St | 81 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,904 | 41% | 14,296 | 33% | 18,026 | 24% | 25,038 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,121 | 37% | 16,400 | 33% | 18,700 | 25% | 24,650 |
| Brighton local | Church Av | Beverley Rd | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,664 | 39% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,663 | 39% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| Nostrand Av | Winthrop St | Sterling St | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,471 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Lexington Av local | 110 St | 103 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,817 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,097 | 37% | 16,400 | 33% | 18,700 | 25% | 24,650 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 5:15 PM to 6:15 PM | 16 ![6](/src/mta_od_data/bullets/6.svg) | 16.0 | 5,728 | 33% | 17,600 | 33% | 17,600 | 25% | 23,200 |
| Jerome Av local | Burnside Av | 183 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,575 | 36% | 10,000 | 32% | 11,000 | 25% | 14,500 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,858 | 38% | 7,600 | 32% | 8,800 | 25% | 11,600 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 8:00 AM to 9:00 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 6,070 | 32% | 18,700 | 32% | 18,700 | 25% | 24,650 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,548 | 41% | 6,246 | 32% | 7,876 | 23% | 10,863 |
| White Plains Rd local | Freeman St | 174 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,270 | 38% | 11,200 | 32% | 13,200 | 25% | 17,400 |
| Jamaica local | Halsey St | Gates Av | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,373 | 39% | 8,680 | 32% | 10,440 | 24% | 14,148 |
| 8 Av local | 72 St | 81 St | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 5,349 | 41% | 13,146 | 32% | 16,576 | 23% | 23,013 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,547 | 35% | 10,000 | 32% | 11,000 | 24% | 14,500 |
| Culver local | Carroll St | Smith-9 Sts | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,755 | 37% | 18,375 | 32% | 21,025 | 24% | 28,702 |
| Lexington Av local | 96 St | 103 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 5,297 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,715 | 40% | 9,200 | 32% | 11,600 | 23% | 16,200 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,600 | 40% | 6,440 | 32% | 8,120 | 24% | 11,004 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,560 | 34% | 16,200 | 32% | 17,400 | 24% | 23,580 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,829 | 40% | 17,200 | 32% | 21,400 | 24% | 28,404 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:15 AM to 6:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,340 | 62% | 2,160 | 32% | 4,200 | 25% | 5,436 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,769 | 40% | 6,900 | 32% | 8,700 | 23% | 12,150 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 9:30 PM to 10:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,751 | 70% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Fulton St local | Ralph Av | Utica Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,842 | 84% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,405 | 34% | 27,996 | 32% | 29,626 | 23% | 40,338 |
| Queens Blvd local | Steinway St | 36 St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 6,628 | 40% | 16,560 | 32% | 20,880 | 23% | 28,296 |
| White Plains Rd local | Simpson St | Intervale Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,485 | 36% | 9,700 | 32% | 11,000 | 24% | 14,500 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,837 | 83% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 7,978 | 36% | 22,446 | 32% | 25,276 | 23% | 34,443 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,974 | 37% | 10,840 | 32% | 12,600 | 24% | 16,308 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,551 | 40% | 6,440 | 31% | 8,120 | 23% | 11,004 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 7 ![R](/src/mta_od_data/bullets/R.svg) | 14.0 | 5,737 | 40% | 14,490 | 31% | 18,270 | 23% | 24,759 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,104 | 69% | 4,500 | 31% | 9,900 | 24% | 13,050 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,757 | 36% | 7,600 | 31% | 8,800 | 24% | 11,600 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 8:15 AM to 9:15 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 5,086 | 32% | 15,920 | 31% | 16,240 | 23% | 22,008 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,878 | 34% | 20,100 | 31% | 22,000 | 24% | 29,000 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,061 | 38% | 8,000 | 31% | 9,800 | 24% | 12,684 |
| Lexington Av local | 103 St | 110 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 5,149 | 31% | 16,500 | 31% | 16,500 | 24% | 21,750 |
| Queens Blvd local | 36 St | Queens Plaza | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 3.0 | 1,356 | 82% | 1,650 | 31% | 4,350 | 23% | 5,895 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,763 | 36% | 18,950 | 31% | 21,750 | 23% | 29,715 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,141 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 8:00 AM to 9:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,725 | 36% | 7,600 | 31% | 8,800 | 23% | 11,600 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,465 | 37% | 9,280 | 31% | 11,200 | 24% | 14,496 |
| Broadway-7 Av local | 14 St | 18 St | 4:00 PM to 5:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,069 | 32% | 12,600 | 31% | 13,200 | 23% | 17,400 |
| Lexington Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,435 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| Nassau St | Canal St | Chambers St | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,560 | 36% | 10,000 | 31% | 11,600 | 23% | 15,720 |
| Culver express | 7 Av | Church Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 445 | 39% | 1,150 | 31% | 1,450 | 23% | 1,965 |
| Myrtle Av | Knickerbocker Av | Central Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,838 | 39% | 7,360 | 31% | 9,280 | 23% | 12,576 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 9,948 | 33% | 30,200 | 31% | 32,600 | 23% | 42,900 |
| Concourse express | Fordham Rd | Tremont Av | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,563 | 38% | 6,720 | 31% | 8,400 | 24% | 10,872 |
| Fulton St local | Rockaway Av | Ralph Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,765 | 80% | 2,200 | 30% | 5,800 | 22% | 8,100 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,341 | 31% | 13,900 | 30% | 14,300 | 23% | 18,850 |
| Astoria | Broadway | 30 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 5,946 | 31% | 19,280 | 30% | 19,600 | 23% | 25,368 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:15 PM to 5:15 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 4,835 | 34% | 14,350 | 30% | 15,950 | 22% | 21,615 |
| 8 Av local | Chambers St | Canal St | 9:15 AM to 10:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,386 | 80% | 2,987 | 30% | 7,876 | 22% | 10,863 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,054 | 79% | 3,850 | 30% | 10,150 | 22% | 14,175 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,440 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Nostrand Av | President St | Sterling St | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,980 | 66% | 3,000 | 30% | 6,600 | 23% | 8,700 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 8,434 | 32% | 26,146 | 30% | 28,176 | 22% | 38,373 |
| Dyre Av | Pelham Pkwy | Morris Park | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,972 | 37% | 5,400 | 30% | 6,600 | 23% | 8,700 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,426 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,300 | 35% | 6,500 | 30% | 7,700 | 23% | 10,150 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 5:45 PM to 6:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,575 | 34% | 16,400 | 30% | 18,700 | 23% | 24,650 |
| Lexington Av local | 125 St | 116 St | 5:00 AM to 6:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 1,967 | 66% | 3,000 | 30% | 6,600 | 23% | 8,700 |
| Brighton local | Beverley Rd | Cortelyou Rd | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,915 | 36% | 8,000 | 30% | 9,800 | 23% | 12,684 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,916 | 35% | 11,200 | 30% | 13,200 | 23% | 17,400 |
| Flushing local | 111 St | 103 St-Corona Plaza | 8:45 AM to 9:45 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,869 | 34% | 8,360 | 30% | 9,680 | 22% | 12,760 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,912 | 31% | 12,600 | 30% | 13,200 | 22% | 17,400 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,274 | 35% | 6,500 | 30% | 7,700 | 22% | 10,150 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 9,215 | 32% | 28,480 | 30% | 31,200 | 22% | 41,088 |
| Fulton St local | Franklin Av | Nostrand Av | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,324 | 37% | 6,246 | 30% | 7,876 | 21% | 10,863 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,271 | 78% | 5,500 | 29% | 14,500 | 22% | 19,650 |
| Sea Beach | New Utrecht Av | 18 Av | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,872 | 36% | 8,000 | 29% | 9,800 | 23% | 12,684 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 3,481 | 29% | 11,880 | 29% | 11,880 | 22% | 15,660 |
| Queens Blvd local | 36 St | Steinway St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 6,117 | 37% | 16,560 | 29% | 20,880 | 22% | 28,296 |
| Nostrand Av | Church Av | Winthrop St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,472 | 33% | 16,400 | 29% | 18,700 | 22% | 24,650 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 7,392 | 33% | 22,446 | 29% | 25,276 | 21% | 34,443 |
| Broadway-7 Av local | Houston St | Canal St | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 5,467 | 29% | 18,700 | 29% | 18,700 | 22% | 24,650 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 10,357 | 31% | 33,500 | 29% | 35,500 | 22% | 46,830 |
| Broadway local | 23 St | 28 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,242 | 36% | 17,200 | 29% | 21,400 | 22% | 28,404 |
| 8 Av local | 14 St | 23 St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 7,360 | 33% | 22,446 | 29% | 25,276 | 21% | 34,443 |
| Sea Beach | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,257 | 35% | 9,280 | 29% | 11,200 | 22% | 14,496 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,356 | 37% | 6,440 | 29% | 8,120 | 21% | 11,004 |
| Lexington Av local | 110 St | 116 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,101 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,017 | 37% | 5,520 | 29% | 6,960 | 21% | 9,432 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,226 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,802 | 34% | 11,200 | 29% | 13,200 | 22% | 17,400 |
| Jamaica local | Kosciuszko St | Gates Av | 6:15 PM to 7:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,671 | 76% | 3,520 | 29% | 9,280 | 21% | 12,576 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,669 | 76% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Jerome Av local | 183 St | Fordham Rd | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,162 | 32% | 10,000 | 29% | 11,000 | 22% | 14,500 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,529 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,329 | 36% | 9,200 | 29% | 11,600 | 21% | 16,200 |
| 8 Av local | 81 St | 86 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,744 | 36% | 13,146 | 29% | 16,576 | 21% | 23,013 |
| Myrtle Av | Central Av | Knickerbocker Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,323 | 36% | 6,440 | 29% | 8,120 | 21% | 11,004 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,658 | 75% | 2,200 | 29% | 5,800 | 20% | 8,100 |
| White Plains Rd local | Freeman St | Simpson St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,773 | 33% | 11,500 | 29% | 13,200 | 22% | 17,400 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 2,196 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,252 | 63% | 2,000 | 28% | 4,400 | 22% | 5,800 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,505 | 33% | 7,600 | 28% | 8,800 | 22% | 11,600 |
| 8 Av local | 135 St | 145 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,476 | 36% | 6,900 | 28% | 8,700 | 20% | 12,150 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,631 | 32% | 17,600 | 28% | 19,800 | 22% | 26,100 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,289 | 36% | 9,200 | 28% | 11,600 | 21% | 15,720 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,872 | 36% | 8,050 | 28% | 10,150 | 20% | 14,175 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,228 | 36% | 6,246 | 28% | 7,876 | 21% | 10,863 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 981 | 74% | 1,320 | 28% | 3,480 | 21% | 4,716 |
| Lexington Av local | 116 St | 125 St | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 4,652 | 28% | 16,500 | 28% | 16,500 | 21% | 21,750 |
| Lexington Av local | Bleecker St | Astor Pl | 5:30 PM to 6:30 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,269 | 28% | 18,700 | 28% | 18,700 | 21% | 24,650 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,081 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| Queens Blvd local | 46 St | Steinway St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,362 | 74% | 3,190 | 28% | 8,410 | 21% | 11,397 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,791 | 28% | 24,200 | 28% | 24,200 | 21% | 31,900 |
| Queens Blvd local | Steinway St | 46 St | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 5,692 | 74% | 7,700 | 28% | 20,300 | 21% | 27,510 |
| Dyre Av | E 180 St | Morris Park | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,850 | 34% | 5,400 | 28% | 6,600 | 21% | 8,700 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,242 | 32% | 16,400 | 28% | 18,700 | 21% | 24,650 |
| 4 Av local | 53 St | 59 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,250 | 35% | 9,200 | 28% | 11,600 | 21% | 15,720 |
| 8 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,039 | 35% | 14,296 | 28% | 18,026 | 20% | 25,038 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:30 AM to 9:30 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 6,371 | 34% | 18,480 | 28% | 22,800 | 21% | 30,216 |
| 4 Av local | 59 St | 53 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,646 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 6:15 AM to 7:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,032 | 73% | 5,500 | 28% | 14,500 | 20% | 20,250 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 7:00 AM to 8:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,407 | 35% | 6,900 | 28% | 8,700 | 20% | 12,150 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 7:00 PM to 8:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,710 | 54% | 5,040 | 28% | 9,800 | 21% | 12,684 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,604 | 73% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,919 | 35% | 5,520 | 28% | 6,960 | 20% | 9,432 |
| Myrtle Av | Forest Av | Seneca Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,557 | 35% | 7,360 | 28% | 9,280 | 20% | 12,576 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,583 | 33% | 17,100 | 28% | 20,300 | 20% | 27,750 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,993 | 72% | 2,750 | 27% | 7,250 | 20% | 10,125 |
| Jamaica local | Chauncey St | Halsey St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,860 | 33% | 8,680 | 27% | 10,440 | 20% | 14,148 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 397 | 72% | 550 | 27% | 1,450 | 20% | 1,965 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 8,531 | 30% | 28,480 | 27% | 31,200 | 21% | 41,088 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,200 | 60% | 2,000 | 27% | 4,400 | 21% | 5,800 |
| Broadway-7 Av local | Canal St | Houston St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,475 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 9:15 PM to 10:15 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 4,172 | 60% | 7,000 | 27% | 15,400 | 21% | 20,300 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,880 | 31% | 18,950 | 27% | 21,750 | 20% | 29,715 |
| Queens Blvd local | Northern Blvd | 46 St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,661 | 71% | 3,740 | 27% | 9,860 | 20% | 13,362 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,968 | 30% | 10,000 | 27% | 11,000 | 20% | 14,500 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 566 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,632 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Lexington Av local | Astor Pl | Bleecker St | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,001 | 27% | 18,700 | 27% | 18,700 | 20% | 24,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,875 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| White Plains Rd local | 174 St | Freeman St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,526 | 31% | 11,500 | 27% | 13,200 | 20% | 17,400 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,481 | 32% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| Queens Blvd local | 46 St | Northern Blvd | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 5,413 | 70% | 7,700 | 27% | 20,300 | 20% | 27,510 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,984 | 30% | 16,400 | 27% | 18,700 | 20% | 24,650 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,473 | 34% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,152 | 33% | 3,450 | 26% | 4,350 | 20% | 5,895 |
| Broadway local | 23 St | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,682 | 32% | 17,570 | 26% | 21,450 | 20% | 28,557 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 4,223 | 29% | 14,350 | 26% | 15,950 | 20% | 21,615 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,621 | 58% | 4,500 | 26% | 9,900 | 20% | 13,050 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,451 | 32% | 10,850 | 26% | 13,050 | 20% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 6:00 PM to 7:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,962 | 32% | 9,280 | 26% | 11,200 | 20% | 14,496 |
| Myrtle Av | Seneca Av | Forest Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,147 | 33% | 6,440 | 26% | 8,120 | 20% | 11,004 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,449 | 33% | 7,360 | 26% | 9,280 | 19% | 12,576 |
| Jerome Av local | Fordham Rd | 183 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,769 | 27% | 13,900 | 26% | 14,300 | 20% | 18,850 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:45 PM to 6:45 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 6 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 6,052 | 26% | 22,990 | 26% | 22,990 | 20% | 30,305 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,026 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,071 | 33% | 6,246 | 26% | 7,876 | 19% | 10,863 |
| Broadway local | 57 St-7 Av | 49 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,952 | 28% | 31,850 | 26% | 34,050 | 20% | 44,865 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,132 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Canarsie | Wilson Av | Halsey St | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 4,263 | 27% | 15,920 | 26% | 16,240 | 19% | 22,008 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 5:15 AM to 6:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 2,887 | 58% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,741 | 28% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,115 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,156 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 3,143 | 28% | 11,300 | 26% | 12,100 | 20% | 15,950 |
| Jamaica local | Broadway Junction | Chauncey St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,712 | 31% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,409 | 33% | 7,360 | 26% | 9,280 | 19% | 12,576 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,267 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,452 | 28% | 30,200 | 26% | 32,600 | 20% | 42,900 |
| Queens Blvd local | 65 St | Northern Blvd | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,545 | 68% | 3,740 | 26% | 9,860 | 19% | 13,362 |
| Broadway local | 28 St | 23 St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 5 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 5,173 | 31% | 16,450 | 26% | 20,050 | 19% | 26,745 |
| White Plains Rd local | Bronx Park East | E 180 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,549 | 29% | 8,800 | 26% | 9,900 | 20% | 13,050 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,265 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,981 | 32% | 9,200 | 26% | 11,600 | 18% | 16,200 |
| Canarsie | 8 Av | 6 Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 5,065 | 26% | 19,720 | 26% | 19,720 | 19% | 26,724 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,516 | 31% | 8,000 | 26% | 9,800 | 20% | 12,684 |
| Queens Blvd local | Northern Blvd | 65 St | 10:45 PM to 11:45 PM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,835 | 68% | 7,150 | 26% | 18,850 | 19% | 25,545 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,820 | 28% | 10,000 | 26% | 11,000 | 19% | 14,500 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 7,988 | 28% | 28,480 | 26% | 31,200 | 19% | 41,088 |
| Broadway local | 49 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,363 | 28% | 30,060 | 26% | 32,700 | 19% | 43,206 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 6:15 AM to 7:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,708 | 67% | 5,500 | 26% | 14,500 | 18% | 20,250 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,775 | 32% | 5,520 | 26% | 6,960 | 19% | 9,432 |
| 8 Av local | 103 St | 96 St | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,228 | 32% | 13,146 | 26% | 16,576 | 18% | 23,013 |
| Pelham local | Brook Av | Cypress Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,239 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| Brighton local | Avenue H | Newkirk Plaza | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,836 | 31% | 9,280 | 25% | 11,200 | 20% | 14,496 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,761 | 32% | 5,520 | 25% | 6,960 | 19% | 9,432 |
| Nostrand Av | Sterling St | Winthrop St | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,665 | 55% | 3,000 | 25% | 6,600 | 19% | 8,700 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 4,438 | 29% | 15,200 | 25% | 17,600 | 19% | 23,200 |
| Sea Beach | 18 Av | 20 Av | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,469 | 31% | 8,000 | 25% | 9,800 | 19% | 12,684 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,481 | 66% | 3,740 | 25% | 9,860 | 19% | 13,362 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:45 PM to 11:45 PM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,731 | 66% | 7,150 | 25% | 18,850 | 19% | 25,545 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,986 | 28% | 14,350 | 25% | 15,950 | 18% | 21,615 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 522 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Nassau St | Chambers St | Canal St | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 2,018 | 31% | 6,440 | 25% | 8,120 | 18% | 11,004 |
| Broadway-7 Av local | Canal St | Franklin St | 8:00 AM to 9:00 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 4,637 | 25% | 18,700 | 25% | 18,700 | 19% | 24,650 |
| 8 Av local | 145 St | 135 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,157 | 31% | 6,900 | 25% | 8,700 | 18% | 12,150 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,266 | 28% | 11,500 | 25% | 13,200 | 19% | 17,400 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,174 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 3,715 | 26% | 14,440 | 25% | 15,080 | 18% | 20,436 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,896 | 29% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 517 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,894 | 29% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,709 | 31% | 5,520 | 25% | 6,960 | 18% | 9,432 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 5:45 PM to 6:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 512 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,386 | 30% | 8,000 | 24% | 9,800 | 19% | 12,684 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 11:00 PM to 12:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 2,676 | 54% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,757 | 24% | 19,720 | 24% | 19,720 | 18% | 26,724 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 6,077 | 27% | 22,446 | 24% | 25,276 | 18% | 34,443 |
| Brighton local | Avenue J | Avenue H | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,692 | 29% | 9,280 | 24% | 11,200 | 19% | 14,496 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,942 | 30% | 6,440 | 24% | 8,120 | 18% | 11,004 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,366 | 27% | 8,800 | 24% | 9,900 | 18% | 13,050 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 8:00 AM to 9:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 4,984 | 30% | 16,560 | 24% | 20,880 | 18% | 28,296 |
| 8 Av local | 86 St | 96 St | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,953 | 30% | 13,146 | 24% | 16,576 | 17% | 23,013 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 11:00 PM to 12:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) 4 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,360 | 52% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Jamaica local | Gates Av | Halsey St | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,204 | 30% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Broadway local | 14 St-Union Sq | 23 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,087 | 29% | 17,570 | 24% | 21,450 | 18% | 28,557 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,189 | 30% | 7,360 | 24% | 9,280 | 17% | 12,576 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,420 | 27% | 12,500 | 24% | 14,500 | 17% | 20,250 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,760 | 26% | 14,350 | 24% | 15,950 | 17% | 21,615 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 11:15 PM to 12:15 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,308 | 46% | 5,040 | 24% | 9,800 | 18% | 12,684 |
| Sea Beach | Bay Pkwy | 20 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 2,634 | 28% | 9,280 | 24% | 11,200 | 18% | 14,496 |
| 8 Av local | 23 St | 14 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,943 | 25% | 27,996 | 23% | 29,626 | 17% | 40,338 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 340 | 30% | 1,150 | 23% | 1,450 | 17% | 1,965 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,698 | 30% | 5,750 | 23% | 7,250 | 17% | 10,125 |
| 8 Av local | 110 St | 103 St | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,871 | 29% | 13,146 | 23% | 16,576 | 17% | 23,013 |
| Astoria | Astoria Blvd | 30 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,899 | 23% | 21,000 | 23% | 21,000 | 18% | 27,180 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,793 | 28% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| Concourse local | 167 St | 170 St | 7:15 PM to 8:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,280 | 45% | 5,040 | 23% | 9,800 | 18% | 12,684 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,881 | 29% | 6,440 | 23% | 8,120 | 17% | 11,004 |
| Broadway local | 8 St-NYU | Prince St | 11:30 PM to 12:30 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,591 | 45% | 5,760 | 23% | 11,200 | 18% | 14,496 |
| Brighton local | Newkirk Plaza | Avenue H | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,913 | 27% | 10,840 | 23% | 12,600 | 18% | 16,308 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 6,172 | 25% | 24,296 | 23% | 26,726 | 17% | 36,408 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,337 | 61% | 2,200 | 23% | 5,800 | 17% | 8,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,027 | 27% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,593 | 29% | 5,520 | 23% | 6,960 | 17% | 9,432 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,510 | 28% | 5,400 | 23% | 6,600 | 17% | 8,700 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,239 | 23% | 18,560 | 23% | 18,560 | 17% | 25,152 |
| White Plains Rd local | Allerton Av | Burke Av | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,756 | 27% | 6,500 | 23% | 7,700 | 17% | 10,150 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 476 | 28% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,315 | 60% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,314 | 60% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Nassau St | Chambers St | Fulton St | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,619 | 26% | 10,000 | 23% | 11,600 | 17% | 15,720 |
| Brighton express | Sheepshead Bay | Kings Hwy | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,286 | 28% | 8,050 | 23% | 10,150 | 16% | 14,175 |
| Concourse local | 170 St | 167 St | 4:30 AM to 5:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 944 | 44% | 2,160 | 22% | 4,200 | 17% | 5,436 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,875 | 26% | 18,950 | 22% | 21,750 | 16% | 29,715 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 8:30 AM to 9:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,708 | 26% | 10,300 | 22% | 12,100 | 17% | 15,950 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 4:30 PM to 5:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,205 | 25% | 8,800 | 22% | 9,900 | 17% | 13,050 |
| Broadway-7 Av local | Franklin St | Canal St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,657 | 22% | 16,500 | 22% | 16,500 | 17% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,924 | 23% | 12,600 | 22% | 13,200 | 17% | 17,400 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,564 | 28% | 9,200 | 22% | 11,600 | 16% | 16,200 |
| Canarsie | 6 Av | 8 Av | 8:45 AM to 9:45 AM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 4,611 | 22% | 20,880 | 22% | 20,880 | 16% | 28,296 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 3,840 | 24% | 16,200 | 22% | 17,400 | 16% | 23,580 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 4,308 | 26% | 16,525 | 22% | 19,575 | 16% | 26,738 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,690 | 26% | 6,500 | 22% | 7,700 | 17% | 10,150 |
| Jamaica local | Halsey St | Chauncey St | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,771 | 27% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Nostrand Av | Beverly Rd | Church Av | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 4,314 | 25% | 17,600 | 22% | 19,800 | 17% | 26,100 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 8:15 AM to 9:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,429 | 23% | 27,996 | 22% | 29,626 | 16% | 40,338 |
| Canarsie | Halsey St | Wilson Av | 4:00 PM to 5:00 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,515 | 22% | 15,920 | 22% | 16,240 | 16% | 22,008 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 454 | 27% | 1,680 | 22% | 2,100 | 17% | 2,718 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,504 | 27% | 5,520 | 22% | 6,960 | 16% | 9,432 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,138 | 24% | 8,800 | 22% | 9,900 | 16% | 13,050 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,815 | 26% | 10,850 | 22% | 13,050 | 16% | 17,685 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) 3 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,112 | 42% | 5,040 | 22% | 9,800 | 17% | 12,684 |
| Flushing local | Mets-Willets Point | 111 St | 2:45 PM to 3:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 3,120 | 47% | 6,600 | 21% | 14,520 | 16% | 19,140 |
| Jamaica local | Chauncey St | Broadway Junction | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,744 | 27% | 6,440 | 21% | 8,120 | 16% | 11,004 |
| Brighton local | Avenue H | Avenue J | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,707 | 25% | 10,840 | 21% | 12,600 | 17% | 16,308 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,126 | 47% | 4,500 | 21% | 9,900 | 16% | 13,050 |
| 8 Av local | 96 St | 103 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,554 | 27% | 13,146 | 21% | 16,576 | 15% | 23,013 |
| Pelham local | E 149 St | Longwood Av | 3:30 PM to 4:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,640 | 25% | 6,500 | 21% | 7,700 | 16% | 10,150 |
| Nostrand Av | Winthrop St | Church Av | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 4,216 | 24% | 17,600 | 21% | 19,800 | 16% | 26,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,234 | 56% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Concourse express | Tremont Av | Fordham Rd | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,081 | 26% | 8,000 | 21% | 9,800 | 16% | 12,684 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,154 | 27% | 8,050 | 21% | 10,150 | 15% | 14,175 |
| Culver local | Ditmas Av | Church Av | 7:45 AM to 8:45 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 3,385 | 24% | 14,350 | 21% | 15,950 | 16% | 21,615 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 4,181 | 27% | 15,640 | 21% | 19,720 | 16% | 26,724 |
| Fulton St local | Euclid Av | Shepherd Av | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,228 | 56% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Brighton local | Avenue U | Kings Hwy | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,371 | 26% | 9,280 | 21% | 11,200 | 16% | 14,496 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 2,783 | 22% | 12,600 | 21% | 13,200 | 16% | 17,400 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,357 | 23% | 14,350 | 21% | 15,950 | 16% | 21,615 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,775 | 22% | 12,600 | 21% | 13,200 | 16% | 17,400 |
| Sea Beach | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,642 | 24% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Nassau St | Fulton St | Chambers St | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 1,938 | 26% | 7,360 | 21% | 9,280 | 15% | 12,576 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,828 | 24% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Broadway-7 Av local | Franklin St | Chambers St | 8:00 AM to 9:00 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 3,864 | 21% | 18,700 | 21% | 18,700 | 16% | 24,650 |
| Concourse local | 170 St | 174-175 Sts | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,735 | 40% | 4,320 | 21% | 8,400 | 16% | 10,872 |
| Astoria | 30 Av | Astoria Blvd | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 13.0 | 3,738 | 21% | 17,560 | 21% | 18,200 | 16% | 23,556 |
| Fulton St local | Utica Av | Ralph Av | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,614 | 26% | 6,246 | 20% | 7,876 | 15% | 10,863 |
| Broadway-7 Av local | Chambers St | Franklin St | 7:15 AM to 8:15 AM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,477 | 22% | 11,300 | 20% | 12,100 | 16% | 15,950 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:45 PM to 5:45 PM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,568 | 24% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| 8 Av local | 125 St | 135 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,370 | 26% | 13,146 | 20% | 16,576 | 15% | 23,013 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:30 PM to 12:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,767 | 54% | 3,300 | 20% | 8,700 | 15% | 12,150 |
| Canarsie | Atlantic Av | Broadway Junction | 7:30 AM to 8:30 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,765 | 20% | 18,560 | 20% | 18,560 | 15% | 25,152 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 6:00 PM to 7:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,265 | 24% | 9,280 | 20% | 11,200 | 16% | 14,496 |
| Brighton local | Avenue M | Avenue J | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,546 | 23% | 10,840 | 20% | 12,600 | 16% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,462 | 25% | 5,750 | 20% | 7,250 | 14% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,462 | 25% | 5,750 | 20% | 7,250 | 14% | 10,125 |
| 8 Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,633 | 25% | 14,296 | 20% | 18,026 | 15% | 25,038 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 3:45 PM to 4:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 3,032 | 21% | 14,440 | 20% | 15,080 | 15% | 20,436 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 291 | 53% | 550 | 20% | 1,450 | 15% | 1,965 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,756 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Pelham local | Longwood Av | Hunts Point Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,752 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,740 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,301 | 25% | 13,255 | 20% | 16,713 | 14% | 23,227 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,144 | 25% | 4,600 | 20% | 5,800 | 14% | 8,100 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:30 AM to 6:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 685 | 52% | 1,320 | 20% | 3,480 | 15% | 4,716 |
| Concourse local | 174-175 Sts | 170 St | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,098 | 38% | 2,880 | 20% | 5,600 | 15% | 7,248 |
| Broadway local | Prince St | 8 St-NYU | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) 3 ![N](/src/mta_od_data/bullets/N.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,202 | 39% | 5,590 | 20% | 11,250 | 15% | 14,649 |
| 8 Av local | 103 St | 110 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,244 | 25% | 13,146 | 20% | 16,576 | 14% | 23,013 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,413 | 25% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 4:15 PM to 5:15 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,130 | 25% | 4,600 | 19% | 5,800 | 14% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 7:00 AM to 8:00 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,252 | 24% | 9,200 | 19% | 11,600 | 14% | 15,720 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 844 | 24% | 3,450 | 19% | 4,350 | 14% | 5,895 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:15 AM to 6:15 AM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 1,962 | 51% | 3,850 | 19% | 10,150 | 14% | 13,755 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,483 | 23% | 6,500 | 19% | 7,700 | 15% | 10,150 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,674 | 21% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Brighton local | Avenue J | Avenue M | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,880 | 24% | 8,000 | 19% | 9,800 | 15% | 12,684 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 6,034 | 19% | 31,460 | 19% | 31,460 | 15% | 41,470 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,679 | 20% | 27,996 | 19% | 29,626 | 14% | 40,338 |
| Canarsie | Sutter Av | Atlantic Av | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,097 | 19% | 15,920 | 19% | 16,240 | 14% | 22,008 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,467 | 23% | 6,500 | 19% | 7,700 | 14% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,103 | 50% | 2,200 | 19% | 5,800 | 14% | 8,100 |
| Concourse local | 174-175 Sts | Tremont Av | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,861 | 37% | 5,040 | 19% | 9,800 | 15% | 12,684 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,761 | 24% | 7,360 | 19% | 9,280 | 14% | 12,576 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,667 | 22% | 7,600 | 19% | 8,800 | 14% | 11,600 |
| Culver local | 18 Av | Ditmas Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 3,018 | 21% | 14,350 | 19% | 15,950 | 14% | 21,615 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,366 | 50% | 2,750 | 19% | 7,250 | 13% | 10,125 |
| Brighton local | Kings Hwy | Avenue M | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,312 | 36% | 3,600 | 19% | 7,000 | 14% | 9,060 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 8:45 AM to 9:45 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 22.0 | 4,963 | 19% | 26,620 | 19% | 26,620 | 14% | 35,090 |
| SAS Phase 1 | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,871 | 21% | 13,520 | 19% | 15,400 | 14% | 19,932 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,456 | 21% | 11,800 | 19% | 13,200 | 14% | 17,400 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,077 | 49% | 2,200 | 19% | 5,800 | 13% | 8,100 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,060 | 19% | 16,500 | 19% | 16,500 | 14% | 21,750 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 4,293 | 21% | 20,800 | 19% | 23,200 | 14% | 31,680 |
| 8 Av local | 125 St | 116 St | 7:30 AM to 8:30 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,034 | 23% | 13,146 | 18% | 16,576 | 13% | 23,013 |
| Queens Blvd local | 169 St | Parsons Blvd | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 3,185 | 20% | 16,200 | 18% | 17,400 | 14% | 23,580 |
| Brighton local | Kings Hwy | Avenue U | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,050 | 22% | 9,280 | 18% | 11,200 | 14% | 14,496 |
| White Plains Rd local | Burke Av | Allerton Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,812 | 21% | 8,800 | 18% | 9,900 | 14% | 13,050 |
| Pelham local | Parkchester | St Lawrence Av | 5:00 AM to 6:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,608 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Concourse local | Tremont Av | 174-175 Sts | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,009 | 35% | 2,880 | 18% | 5,600 | 14% | 7,248 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,016 | 22% | 9,280 | 18% | 11,200 | 14% | 14,496 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,797 | 20% | 24,296 | 18% | 26,726 | 13% | 36,408 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,063 | 22% | 9,200 | 18% | 11,600 | 13% | 16,200 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,170 | 22% | 5,400 | 18% | 6,600 | 13% | 8,700 |
| Pelham local | Whitlock Av | Elder Av | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,361 | 21% | 6,500 | 18% | 7,700 | 13% | 10,150 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,280 | 47% | 2,750 | 18% | 7,250 | 13% | 10,125 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 3,483 | 20% | 17,600 | 18% | 19,800 | 13% | 26,100 |
| Canarsie | Livonia Av | Sutter Av | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 2,854 | 18% | 15,920 | 18% | 16,240 | 13% | 22,008 |
| 8 Av local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,383 | 22% | 6,246 | 18% | 7,876 | 13% | 10,863 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,420 | 22% | 6,440 | 17% | 8,120 | 13% | 11,004 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,667 | 20% | 18,375 | 17% | 21,025 | 13% | 28,702 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 6:30 AM to 7:30 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 1,516 | 22% | 6,900 | 17% | 8,700 | 13% | 11,790 |
| Queens Blvd local | Parsons Blvd | 169 St | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,773 | 19% | 14,350 | 17% | 15,950 | 13% | 21,615 |
| Brighton local | Avenue M | Kings Hwy | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,934 | 21% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,518 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 4:45 PM to 5:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,083 | 18% | 11,300 | 17% | 12,100 | 13% | 15,950 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 249 | 22% | 1,150 | 17% | 1,450 | 13% | 1,965 |
| Sea Beach | Kings Hwy | Bay Pkwy | 8:00 AM to 9:00 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,156 | 20% | 10,840 | 17% | 12,600 | 13% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,982 | 22% | 9,200 | 17% | 11,600 | 12% | 16,200 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 1,971 | 21% | 9,200 | 17% | 11,600 | 13% | 15,720 |
| Nostrand Av | Church Av | Beverly Rd | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,979 | 20% | 15,200 | 17% | 17,600 | 13% | 23,200 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,699 | 19% | 14,350 | 17% | 15,950 | 12% | 21,615 |
| Lexington Av local | Spring St | Bleecker St | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 3,338 | 17% | 19,800 | 17% | 19,800 | 13% | 26,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 978 | 21% | 4,600 | 17% | 5,800 | 12% | 8,100 |
| Fulton St local | Ralph Av | Rockaway Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,205 | 44% | 2,750 | 17% | 7,250 | 12% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 962 | 21% | 4,600 | 17% | 5,800 | 12% | 8,100 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,273 | 20% | 6,500 | 17% | 7,700 | 13% | 10,150 |
| Culver local | Bay Pkwy | Avenue I | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,623 | 18% | 14,350 | 16% | 15,950 | 12% | 21,615 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 7:00 AM to 8:00 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,260 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,185 | 43% | 2,750 | 16% | 7,250 | 12% | 10,125 |
| Canarsie | Broadway Junction | Atlantic Av | 3:45 PM to 4:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,465 | 17% | 14,440 | 16% | 15,080 | 12% | 20,436 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,255 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| 8 Av local | Spring St | Canal St | 10:45 PM to 11:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 2,594 | 43% | 6,050 | 16% | 15,950 | 12% | 21,975 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,597 | 18% | 8,800 | 16% | 9,900 | 12% | 13,050 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,116 | 20% | 5,520 | 16% | 6,960 | 12% | 9,432 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,289 | 16% | 13,900 | 16% | 14,300 | 12% | 18,850 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,223 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 917 | 42% | 2,200 | 16% | 5,800 | 11% | 8,100 |
| Canarsie | Atlantic Av | Sutter Av | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,382 | 16% | 14,440 | 16% | 15,080 | 12% | 20,436 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:00 PM to 11:00 PM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 2,962 | 41% | 7,150 | 16% | 18,850 | 12% | 25,545 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 905 | 20% | 4,600 | 16% | 5,800 | 11% | 8,100 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,129 | 41% | 2,750 | 16% | 7,250 | 11% | 10,125 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,366 | 18% | 7,600 | 16% | 8,800 | 12% | 11,600 |
| Broadway local | Whitehall St-South Ferry | Rector St | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,303 | 19% | 17,570 | 15% | 21,450 | 12% | 28,557 |
| Brighton local | Neck Rd | Avenue U | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,714 | 18% | 9,280 | 15% | 11,200 | 12% | 14,496 |
| Concourse local | Tremont Av | 182-183 Sts | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,499 | 30% | 5,040 | 15% | 9,800 | 12% | 12,684 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,344 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| Sea Beach | Bay Pkwy | Kings Hwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,915 | 18% | 10,840 | 15% | 12,600 | 12% | 16,308 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,623 | 16% | 16,200 | 15% | 17,400 | 11% | 23,580 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 8:00 AM to 9:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 17.0 | 3,360 | 18% | 18,210 | 15% | 22,330 | 11% | 30,261 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,792 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Broadway local | Rector St | Cortlandt St | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,195 | 18% | 17,570 | 15% | 21,450 | 11% | 28,557 |
| SAS Phase 1 | 86 St | 96 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,858 | 18% | 10,400 | 15% | 12,600 | 11% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:00 PM to 6:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,651 | 18% | 9,280 | 15% | 11,200 | 11% | 14,496 |
| Canarsie | Sutter Av | Livonia Av | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,046 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Culver local | Church Av | Ditmas Av | 5:15 PM to 6:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,327 | 16% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 7:00 AM to 8:00 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 1,688 | 17% | 10,000 | 15% | 11,600 | 11% | 15,720 |
| Culver local | Fort Hamilton Pkwy | Church Av | 4:30 PM to 5:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 2,837 | 17% | 16,525 | 14% | 19,575 | 11% | 26,738 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,048 | 38% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,741 | 15% | 11,300 | 14% | 12,100 | 11% | 15,950 |
| Concourse local | 182-183 Sts | Tremont Av | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 801 | 28% | 2,880 | 14% | 5,600 | 11% | 7,248 |
| Queens Blvd local | Jamaica-179 St | 169 St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,270 | 16% | 14,350 | 14% | 15,950 | 11% | 21,615 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 824 | 37% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,025 | 18% | 5,750 | 14% | 7,250 | 10% | 10,125 |
| Broadway local | Rector St | Whitehall St-South Ferry | 11:30 PM to 12:30 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 789 | 27% | 2,880 | 14% | 5,600 | 11% | 7,248 |
| Broadway local | Cortlandt St | Rector St | 11:45 PM to 12:45 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 787 | 27% | 2,880 | 14% | 5,600 | 11% | 7,248 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,104 | 18% | 6,246 | 14% | 7,876 | 10% | 10,863 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 809 | 37% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,227 | 16% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,723 | 14% | 19,280 | 14% | 19,600 | 11% | 25,368 |
| Broadway local | Prince St | Canal St | 11:30 PM to 12:30 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 778 | 27% | 2,880 | 14% | 5,600 | 11% | 7,248 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,444 | 16% | 15,200 | 14% | 17,600 | 11% | 23,200 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,016 | 37% | 8,250 | 14% | 21,750 | 10% | 29,475 |
| Lexington Av local | Canal St | Spring St | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 911 | 30% | 3,000 | 14% | 6,600 | 10% | 8,700 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,201 | 15% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 7:45 AM to 8:45 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,124 | 14% | 15,200 | 14% | 15,400 | 10% | 20,300 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,545 | 17% | 14,900 | 14% | 18,500 | 10% | 24,834 |
| Fulton St local | Broadway Junction | Liberty Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 992 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 2,579 | 14% | 18,050 | 14% | 18,850 | 10% | 25,545 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,251 | 14% | 16,500 | 14% | 16,500 | 10% | 21,750 |
| Broadway local | City Hall | Canal St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,892 | 17% | 17,200 | 14% | 21,400 | 10% | 28,404 |
| Broadway local | Canal St | City Hall | 11:30 PM to 12:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 944 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,563 | 17% | 9,200 | 13% | 11,600 | 10% | 16,200 |
| Broadway local | City Hall | Cortlandt St | 11:30 PM to 12:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 942 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Brighton local | Avenue U | Neck Rd | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,310 | 16% | 8,000 | 13% | 9,800 | 10% | 12,684 |
| Culver local | Ditmas Av | 18 Av | 4:15 PM to 5:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,733 | 16% | 10,850 | 13% | 13,050 | 10% | 17,685 |
| Concourse local | 182-183 Sts | Fordham Rd | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,300 | 26% | 5,040 | 13% | 9,800 | 10% | 12,684 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 1,115 | 35% | 3,190 | 13% | 8,410 | 10% | 11,397 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,020 | 16% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 766 | 35% | 2,200 | 13% | 5,800 | 9% | 8,100 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 2,843 | 34% | 8,250 | 13% | 21,750 | 10% | 29,475 |
| Queens Blvd local | 169 St | Jamaica-179 St | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,082 | 15% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Lexington Av local | Bleecker St | Spring St | 9:30 AM to 10:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 2,129 | 28% | 7,500 | 13% | 16,500 | 10% | 21,750 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 991 | 15% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,274 | 14% | 8,800 | 13% | 9,900 | 10% | 13,050 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,516 | 14% | 17,600 | 13% | 19,800 | 10% | 26,100 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 6:00 PM to 7:00 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 139 | 15% | 900 | 13% | 1,100 | 10% | 1,450 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 734 | 16% | 4,600 | 13% | 5,800 | 9% | 8,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 971 | 15% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| 8 Av local | 145 St | 135 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 991 | 16% | 6,246 | 13% | 7,876 | 9% | 10,863 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,225 | 33% | 3,740 | 12% | 9,860 | 9% | 13,362 |
| Broadway local | Cortlandt St | City Hall | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,649 | 15% | 17,570 | 12% | 21,450 | 9% | 28,557 |
| Broadway local | Canal St | Prince St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,620 | 15% | 17,200 | 12% | 21,400 | 9% | 28,404 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 799 | 27% | 3,000 | 12% | 6,600 | 9% | 8,700 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:45 PM to 12:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,053 | 32% | 3,300 | 12% | 8,700 | 9% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 698 | 15% | 4,600 | 12% | 5,800 | 9% | 8,100 |
| Pelham local | Elder Av | Morrison Av-Soundview | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,058 | 14% | 7,600 | 12% | 8,800 | 9% | 11,600 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 2,181 | 12% | 17,560 | 12% | 18,200 | 9% | 23,556 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,311 | 13% | 10,000 | 12% | 11,000 | 9% | 14,500 |
| Canarsie | East 105 St | New Lots Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,211 | 12% | 18,560 | 12% | 18,560 | 9% | 25,152 |
| Dyre Av | Gun Hill Rd | Baychester Av | 5:30 PM to 6:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 916 | 14% | 6,500 | 12% | 7,700 | 9% | 10,150 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 1,292 | 13% | 10,000 | 12% | 11,000 | 9% | 14,500 |
| Sea Beach | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,315 | 14% | 9,280 | 12% | 11,200 | 9% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 1,013 | 15% | 6,900 | 12% | 8,700 | 9% | 11,790 |
| Culver local | 18 Av | Avenue I | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,023 | 12% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 673 | 31% | 2,200 | 12% | 5,800 | 8% | 8,100 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:45 PM to 12:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 995 | 30% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Canarsie | Livonia Av | New Lots Av | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,591 | 12% | 12,960 | 11% | 13,920 | 8% | 18,864 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,006 | 13% | 7,600 | 11% | 8,800 | 9% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 998 | 13% | 7,600 | 11% | 8,800 | 9% | 11,600 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,417 | 13% | 10,840 | 11% | 12,600 | 9% | 16,308 |
| Culver local | Kings Hwy | Avenue P | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,791 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| Concourse local | Fordham Rd | 182-183 Sts | 4:15 AM to 5:15 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 469 | 22% | 2,160 | 11% | 4,200 | 9% | 5,436 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 971 | 14% | 6,900 | 11% | 8,700 | 8% | 11,790 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 980 | 13% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| Culver local | Avenue I | Bay Pkwy | 5:30 PM to 6:30 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,764 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| Fulton St local | Shepherd Av | Euclid Av | 5:15 AM to 6:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 473 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Nassau St | Fulton St | Broad St | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 1,252 | 13% | 10,000 | 11% | 11,600 | 8% | 15,720 |
| Nassau St | Broad St | Fulton St | 5:30 PM to 6:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 1,115 | 13% | 8,680 | 11% | 10,440 | 8% | 14,148 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,056 | 12% | 8,800 | 11% | 9,900 | 8% | 13,050 |
| Brighton local | Neck Rd | Sheepshead Bay | 7:15 AM to 8:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 895 | 13% | 6,720 | 11% | 8,400 | 8% | 10,872 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,324 | 12% | 10,840 | 11% | 12,600 | 8% | 16,308 |
| Culver local | Bay Pkwy | Avenue N | 5:00 PM to 6:00 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,669 | 12% | 14,350 | 10% | 15,950 | 8% | 21,615 |
| Pelham local | St Lawrence Av | Parkchester | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 918 | 12% | 7,600 | 10% | 8,800 | 8% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,362 | 11% | 12,600 | 10% | 13,200 | 8% | 17,400 |
| Sea Beach | Kings Hwy | Avenue U | 5:45 PM to 6:45 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 1,010 | 13% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,010 | 13% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 597 | 27% | 2,200 | 10% | 5,800 | 7% | 8,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 790 | 12% | 6,500 | 10% | 7,700 | 8% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,000 | 12% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 3:45 PM to 4:45 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) | 14.0 | 1,564 | 12% | 13,000 | 10% | 15,400 | 8% | 20,300 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,756 | 11% | 16,200 | 10% | 17,400 | 7% | 23,580 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:00 PM to 6:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 732 | 13% | 5,750 | 10% | 7,250 | 7% | 10,125 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 7:00 AM to 8:00 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,166 | 13% | 9,200 | 10% | 11,600 | 7% | 16,200 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 574 | 12% | 4,600 | 10% | 5,800 | 7% | 8,100 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 761 | 12% | 6,500 | 10% | 7,700 | 8% | 10,150 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 825 | 19% | 4,320 | 10% | 8,400 | 8% | 10,872 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 2,306 | 12% | 20,040 | 10% | 24,200 | 7% | 32,508 |
| Culver local | Avenue N | Avenue P | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,519 | 11% | 14,350 | 10% | 15,950 | 7% | 21,615 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,066 | 11% | 9,280 | 10% | 11,200 | 7% | 14,496 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 8:00 AM to 9:00 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,667 | 9% | 17,600 | 9% | 17,600 | 7% | 23,200 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 7:45 AM to 8:45 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) | 7.0 | 942 | 12% | 8,050 | 9% | 10,150 | 7% | 13,755 |
| Canarsie | New Lots Av | East 105 St | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 1,487 | 9% | 15,920 | 9% | 16,240 | 7% | 22,008 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 6:45 AM to 7:45 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 904 | 10% | 8,800 | 9% | 9,900 | 7% | 13,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 790 | 11% | 6,900 | 9% | 8,700 | 7% | 11,790 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 1,519 | 11% | 13,620 | 9% | 17,100 | 7% | 23,022 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 871 | 11% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 698 | 11% | 6,246 | 9% | 7,876 | 6% | 10,863 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,869 | 11% | 17,330 | 9% | 21,350 | 7% | 28,671 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 3:30 PM to 4:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 674 | 10% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 504 | 11% | 4,600 | 9% | 5,800 | 6% | 8,100 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:15 AM to 8:15 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 852 | 10% | 8,800 | 9% | 9,900 | 7% | 13,050 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 717 | 11% | 6,720 | 9% | 8,400 | 7% | 10,872 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,833 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 937 | 10% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 713 | 9% | 7,600 | 8% | 8,800 | 6% | 11,600 |
| Culver local | Avenue P | Kings Hwy | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,283 | 9% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 6:45 AM to 7:45 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 871 | 9% | 10,000 | 8% | 11,000 | 6% | 14,500 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,017 | 9% | 10,850 | 8% | 13,050 | 6% | 18,225 |
| Lexington Av local | Spring St | Canal St | 5:30 PM to 6:30 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 1,428 | 8% | 18,700 | 8% | 18,700 | 6% | 24,650 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 437 | 20% | 2,200 | 8% | 5,800 | 5% | 8,100 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 843 | 9% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 1,132 | 8% | 14,440 | 8% | 15,080 | 6% | 20,436 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 658 | 9% | 7,600 | 7% | 8,800 | 6% | 11,600 |
| Sea Beach | 86 St | Avenue U | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 732 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 604 | 9% | 6,440 | 7% | 8,120 | 5% | 11,004 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 8:15 AM to 9:15 AM | 6 ![6X](/src/mta_od_data/bullets/6X.svg) | 6.0 | 482 | 9% | 5,400 | 7% | 6,600 | 6% | 8,700 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:00 AM to 8:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 613 | 9% | 6,720 | 7% | 8,400 | 6% | 10,872 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 543 | 8% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 918 | 8% | 10,850 | 7% | 13,050 | 5% | 17,685 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 7:30 AM to 8:30 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 707 | 9% | 8,050 | 7% | 10,150 | 5% | 13,755 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 8:00 AM to 9:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 583 | 9% | 6,720 | 7% | 8,400 | 5% | 10,872 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 527 | 8% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 5:15 PM to 6:15 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 5.0 | 485 | 8% | 5,750 | 7% | 7,250 | 5% | 9,825 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 586 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 651 | 8% | 8,000 | 7% | 9,800 | 5% | 12,684 |
| Sea Beach | Avenue U | 86 St | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 741 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 383 | 8% | 4,600 | 7% | 5,800 | 5% | 8,100 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 553 | 13% | 4,320 | 7% | 8,400 | 5% | 10,872 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:45 PM to 5:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 719 | 7% | 10,000 | 7% | 11,000 | 5% | 14,500 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 637 | 8% | 8,000 | 7% | 9,800 | 5% | 12,684 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 560 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 1:00 AM to 2:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 3 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 411 | 14% | 3,000 | 6% | 6,600 | 5% | 8,700 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 493 | 8% | 6,440 | 6% | 8,120 | 4% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 800 | 6% | 12,600 | 6% | 13,200 | 5% | 17,400 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 523 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 6:00 AM to 7:00 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 208 | 15% | 1,375 | 6% | 3,625 | 4% | 5,062 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 649 | 7% | 9,200 | 6% | 11,600 | 4% | 15,720 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:00 AM to 8:00 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 431 | 7% | 6,500 | 6% | 7,700 | 4% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 646 | 7% | 9,200 | 6% | 11,600 | 4% | 15,720 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 455 | 7% | 6,720 | 5% | 8,400 | 4% | 10,872 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 532 | 6% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 523 | 6% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 7:15 AM to 8:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 509 | 6% | 8,000 | 5% | 9,800 | 4% | 12,684 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 575 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 215 | 6% | 3,450 | 5% | 4,350 | 4% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 420 | 6% | 6,900 | 5% | 8,700 | 4% | 11,790 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 526 | 6% | 9,200 | 5% | 11,600 | 3% | 15,720 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 341 | 4% | 7,600 | 4% | 8,800 | 3% | 11,600 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 164 | 5% | 3,450 | 4% | 4,350 | 3% | 5,895 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 6:45 AM to 7:45 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 259 | 5% | 5,600 | 4% | 7,000 | 3% | 9,060 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 102 | 9% | 1,100 | 4% | 2,900 | 3% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 98 | 4% | 2,300 | 3% | 2,900 | 2% | 4,050 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 290 | 4% | 7,600 | 3% | 8,800 | 3% | 11,600 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 241 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 70 | 6% | 1,100 | 2% | 2,900 | 2% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 65 | 3% | 2,300 | 2% | 2,900 | 2% | 4,050 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 96 | 3% | 3,450 | 2% | 4,350 | 2% | 5,895 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 50 | 5% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 47 | 2% | 2,300 | 2% | 2,900 | 1% | 4,050 |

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

| Route | Peak Hour | Routes | Average Rider, % of AW2 | Average Train, % of AW2 | Average Rider, % of Guideline | Average Train, % of Guideline | Average Rider, % of AW3 | Average Train, % of AW3 | Both Ways: Average Rider, % of AW2 | Both Ways: Average Train, % of AW2 |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 61% | 45% | 61% | 45% | 45% | 33% | 53% | 29% |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) | 59% | 28% | 60% | 29% | 43% | 21% | 51% | 26% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 57% | 40% | 66% | 47% | 44% | 31% | 49% | 32% |
| ![G](/src/mta_od_data/bullets/G.svg) | 8:00 AM to 9:00 AM | ![G](/src/mta_od_data/bullets/G.svg) | 56% | 45% | 71% | 57% | 40% | 32% | 53% | 40% |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) | 56% | 32% | 61% | 34% | 43% | 24% | 48% | 28% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:45 AM to 8:45 AM | ![E](/src/mta_od_data/bullets/E.svg) | 53% | 40% | 53% | 41% | 39% | 30% | 45% | 28% |
| ![4](/src/mta_od_data/bullets/4.svg) | 7:30 AM to 8:30 AM | ![4](/src/mta_od_data/bullets/4.svg) | 51% | 37% | 53% | 38% | 39% | 28% | 47% | 35% |
| ![5](/src/mta_od_data/bullets/5.svg) | 7:30 AM to 8:30 AM | ![5](/src/mta_od_data/bullets/5.svg) | 51% | 34% | 53% | 36% | 38% | 26% | 49% | 34% |
| ![B](/src/mta_od_data/bullets/B.svg) | 8:00 AM to 9:00 AM | ![B](/src/mta_od_data/bullets/B.svg) | 50% | 30% | 60% | 36% | 36% | 21% | 43% | 26% |
| ![7](/src/mta_od_data/bullets/7.svg) | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 49% | 40% | 49% | 41% | 37% | 31% | 40% | 27% |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:00 PM to 6:00 PM | ![3](/src/mta_od_data/bullets/3.svg) | 48% | 24% | 53% | 26% | 37% | 18% | 44% | 26% |
| ![N](/src/mta_od_data/bullets/N.svg) | 7:30 AM to 8:30 AM | ![N](/src/mta_od_data/bullets/N.svg) | 46% | 32% | 53% | 36% | 36% | 25% | 41% | 27% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 46% | 42% | 46% | 42% | 35% | 32% | 38% | 29% |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:00 AM to 9:00 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 44% | 33% | 45% | 34% | 33% | 25% | 40% | 27% |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 44% | 28% | 54% | 35% | 32% | 21% | 40% | 23% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | ![W](/src/mta_od_data/bullets/W.svg) | 43% | 31% | 44% | 33% | 33% | 24% | 37% | 21% |
| ![D](/src/mta_od_data/bullets/D.svg) | 8:00 AM to 9:00 AM | ![D](/src/mta_od_data/bullets/D.svg) | 42% | 29% | 49% | 34% | 33% | 22% | 38% | 26% |
| ![A](/src/mta_od_data/bullets/A.svg) | 8:00 AM to 9:00 AM | ![A](/src/mta_od_data/bullets/A.svg) | 41% | 28% | 41% | 28% | 30% | 20% | 44% | 28% |
| ![1](/src/mta_od_data/bullets/1.svg) | 8:00 AM to 9:00 AM | ![1](/src/mta_od_data/bullets/1.svg) | 39% | 33% | 39% | 33% | 29% | 25% | 37% | 29% |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:30 AM to 9:30 AM | ![J](/src/mta_od_data/bullets/J.svg) | 36% | 28% | 45% | 34% | 27% | 20% | 29% | 17% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:45 AM to 8:45 AM | ![Z](/src/mta_od_data/bullets/Z.svg) | 34% | 30% | 39% | 35% | 25% | 22% | 34% | 30% |
| ![C](/src/mta_od_data/bullets/C.svg) | 5:30 PM to 6:30 PM | ![C](/src/mta_od_data/bullets/C.svg) | 33% | 23% | 42% | 29% | 24% | 16% | 28% | 20% |
| ![R](/src/mta_od_data/bullets/R.svg) | 8:00 AM to 9:00 AM | ![R](/src/mta_od_data/bullets/R.svg) | 32% | 21% | 38% | 25% | 24% | 15% | 28% | 18% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 25% | 23% | 31% | 29% | 19% | 18% | 23% | 22% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5:30 AM to 6:30 AM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5% | 4% | 13% | 10% | 3% | 3% | 4% | 3% |
| **All, each in its peak hour** | | | 48% | 32% | 52% | 35% | 36% | 24% | 43% | 27% |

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

| Line | Peak Hour | Routes | Average Rider, % of AW2 | Average Train, % of AW2 | Average Rider, % of Guideline | Average Train, % of Guideline | Average Rider, % of AW3 | Average Train, % of AW3 | Both Ways: Average Rider, % of AW2 | Both Ways: Average Train, % of AW2 |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | 8:00 AM to 9:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 77% | 70% | 78% | 71% | 57% | 52% | 67% | 45% |
| Broadway-7 Av express | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 73% | 68% | 79% | 73% | 55% | 51% | 63% | 54% |
| Crosstown | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 67% | 65% | 85% | 82% | 48% | 47% | 69% | 67% |
| Broadway express | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 64% | 60% | 74% | 70% | 49% | 46% | 54% | 47% |
| Lexington Av express | 7:45 AM to 8:45 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 63% | 58% | 65% | 60% | 48% | 44% | 61% | 52% |
| SAS Phase 1 | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 62% | 48% | 70% | 55% | 48% | 37% | 52% | 36% |
| Canarsie | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 61% | 45% | 61% | 45% | 45% | 33% | 53% | 29% |
| Queens Blvd express | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 61% | 52% | 61% | 53% | 45% | 39% | 54% | 36% |
| 63 St | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 61% | 54% | 72% | 65% | 46% | 41% | 52% | 37% |
| Manhattan Bridge | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 60% | 56% | 69% | 64% | 46% | 43% | 53% | 38% |
| 4 Av express | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 59% | 57% | 68% | 66% | 46% | 44% | 53% | 42% |
| 6 Av local | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 57% | 54% | 64% | 62% | 42% | 40% | 47% | 39% |
| Culver express | 7:00 AM to 8:00 AM | ![FX](/src/mta_od_data/bullets/FX.svg) | 56% | 56% | 71% | 70% | 42% | 41% | 56% | 56% |
| 6 Av express | 8:00 AM to 9:00 AM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 56% | 52% | 66% | 61% | 42% | 39% | 50% | 43% |
| 8 Av, other tracks | 8:00 AM to 9:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 55% | 30% | 57% | 32% | 39% | 22% | 45% | 25% |
| 8 Av express | 8:15 AM to 9:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 54% | 51% | 63% | 59% | 39% | 37% | 44% | 33% |
| 6 Av, other tracks | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) ![M](/src/mta_od_data/bullets/M.svg) | 53% | 48% | 61% | 55% | 39% | 35% | 47% | 40% |
| Flushing express | 5:00 PM to 6:00 PM | ![7X](/src/mta_od_data/bullets/7X.svg) | 53% | 50% | 56% | 53% | 40% | 38% | 53% | 50% |
| Brighton, other tracks | 7:30 AM to 8:30 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 50% | 37% | 58% | 43% | 37% | 28% | 43% | 26% |
| Fulton St express | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) | 50% | 44% | 50% | 44% | 35% | 31% | 45% | 35% |
| Flushing local | 7:00 AM to 8:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 50% | 39% | 51% | 40% | 38% | 29% | 39% | 21% |
| Lexington Av, other tracks | 8:00 AM to 9:00 AM | ![5](/src/mta_od_data/bullets/5.svg) ![4](/src/mta_od_data/bullets/4.svg) | 49% | 42% | 52% | 44% | 38% | 32% | 45% | 34% |
| Flushing, other tracks | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 49% | 41% | 49% | 41% | 37% | 31% | 41% | 28% |
| Broadway, other tracks | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 48% | 32% | 50% | 34% | 36% | 24% | 42% | 25% |
| Jerome Av local | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 48% | 38% | 49% | 39% | 36% | 29% | 43% | 32% |
| Pelham express | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) | 47% | 45% | 51% | 48% | 36% | 34% | 47% | 45% |
| Lexington Av local | 8:15 AM to 9:15 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 47% | 36% | 47% | 36% | 36% | 27% | 43% | 31% |
| Astoria | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 47% | 39% | 47% | 39% | 36% | 30% | 42% | 22% |
| 42 St Shuttle | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 46% | 42% | 46% | 42% | 35% | 32% | 38% | 29% |
| Eastern Pkwy express | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 45% | 40% | 48% | 42% | 34% | 30% | 40% | 24% |
| Lenox Av | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 44% | 33% | 47% | 35% | 33% | 25% | 37% | 24% |
| Brighton express | 7:15 AM to 8:15 AM | ![B](/src/mta_od_data/bullets/B.svg) | 44% | 39% | 53% | 47% | 32% | 28% | 39% | 28% |
| Jamaica local | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 44% | 39% | 53% | 47% | 32% | 28% | 37% | 21% |
| White Plains Rd express | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 42% | 40% | 44% | 41% | 32% | 30% | 42% | 40% |
| Jamaica, other tracks | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 41% | 32% | 48% | 38% | 30% | 23% | 35% | 23% |
| 4 Av, other tracks | 8:00 AM to 9:00 AM | ![R](/src/mta_od_data/bullets/R.svg) | 41% | 31% | 48% | 37% | 30% | 23% | 35% | 20% |
| Jamaica express | 7:30 AM to 8:30 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 40% | 38% | 45% | 43% | 30% | 28% | 40% | 38% |
| West End | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 40% | 31% | 46% | 36% | 31% | 24% | 34% | 22% |
| Broadway-7 Av local | 8:15 AM to 9:15 AM | ![1](/src/mta_od_data/bullets/1.svg) | 40% | 37% | 40% | 37% | 30% | 28% | 37% | 32% |
| Pelham, other tracks | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) ![6](/src/mta_od_data/bullets/6.svg) | 40% | 28% | 40% | 29% | 30% | 21% | 36% | 21% |
| White Plains Rd, other tracks | 7:15 AM to 8:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 39% | 23% | 41% | 24% | 30% | 17% | 36% | 21% |
| 4 Av local | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 39% | 37% | 46% | 44% | 29% | 28% | 34% | 28% |
| Fulton St, other tracks | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 39% | 29% | 41% | 30% | 28% | 21% | 35% | 22% |
| Eastern Pkwy, other tracks | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 39% | 33% | 44% | 37% | 29% | 25% | 32% | 20% |
| Culver local | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 39% | 28% | 43% | 32% | 28% | 21% | 32% | 16% |
| Broadway-7 Av, other tracks | 8:00 AM to 9:00 AM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 38% | 30% | 39% | 31% | 29% | 23% | 36% | 28% |
| Concourse express | 7:30 AM to 8:30 AM | ![D](/src/mta_od_data/bullets/D.svg) | 37% | 34% | 44% | 41% | 28% | 26% | 37% | 34% |
| Fulton St local | 8:00 AM to 9:00 AM | ![C](/src/mta_od_data/bullets/C.svg) | 36% | 25% | 45% | 32% | 26% | 18% | 31% | 17% |
| Pelham local | 5:15 AM to 6:15 AM | ![6](/src/mta_od_data/bullets/6.svg) | 35% | 33% | 78% | 72% | 27% | 25% | 32% | 26% |
| Eastern Pkwy local | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 35% | 32% | 39% | 36% | 26% | 24% | 30% | 19% |
| Queens Blvd, other tracks | 7:00 AM to 8:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg) | 35% | 31% | 38% | 34% | 26% | 23% | 30% | 24% |
| White Plains Rd local | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 33% | 32% | 39% | 37% | 25% | 24% | 27% | 21% |
| Brighton local | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 31% | 25% | 36% | 29% | 24% | 19% | 26% | 19% |
| Sea Beach | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) | 30% | 22% | 34% | 25% | 23% | 17% | 26% | 17% |
| Nostrand Av | 7:30 AM to 8:30 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 30% | 24% | 33% | 27% | 23% | 18% | 26% | 15% |
| Myrtle Av | 7:15 AM to 8:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 30% | 25% | 38% | 31% | 22% | 18% | 26% | 16% |
| Dyre Av | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 29% | 23% | 35% | 28% | 22% | 18% | 24% | 17% |
| 8 Av local | 5:15 PM to 6:15 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![B](/src/mta_od_data/bullets/B.svg) | 28% | 23% | 33% | 27% | 20% | 17% | 26% | 20% |
| Broadway local | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg) ![N](/src/mta_od_data/bullets/N.svg) | 27% | 20% | 29% | 23% | 21% | 16% | 24% | 17% |
| Queens Blvd local | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 27% | 22% | 30% | 24% | 20% | 16% | 23% | 16% |
| Concourse local | 3:00 PM to 4:00 PM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 26% | 16% | 51% | 33% | 20% | 13% | 22% | 14% |
| Nassau St | 5:00 PM to 6:00 PM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 25% | 21% | 27% | 23% | 18% | 16% | 22% | 16% |
| Franklin Av Shuttle | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 25% | 23% | 31% | 29% | 19% | 18% | 23% | 22% |
| Culver, other tracks | 7:30 AM to 8:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 23% | 14% | 29% | 17% | 17% | 10% | 22% | 11% |
| Rockaway | 7:00 AM to 8:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 14% | 10% | 16% | 12% | 10% | 7% | 12% | 9% |
| Concourse, other tracks | 5:30 PM to 6:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 5% | 5% | 6% | 6% | 4% | 4% | 5% | 4% |
| **All, each in its peak hour** | | | 49% | 37% | 54% | 41% | 37% | 28% | 44% | 28% |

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
<summary><h2>Into Manhattan</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,928 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 20,827 | 85% | 24,360 | 85% | 24,360 | 63% | 33,012 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,509 | 61% | 30,487 | 57% | 32,388 | 41% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,842 | 72% | 24,800 | 64% | 28,000 | 49% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,876 | 47% | 31,460 | 47% | 31,460 | 36% | 41,470 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,205 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,102 | 60% | 21,690 | 51% | 25,650 | 38% | 34,533 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 11,279 | 45% | 25,200 | 43% | 26,400 | 32% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 11,158 | 55% | 20,160 | 48% | 23,200 | 35% | 31,440 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,964 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,942 | 55% | 16,200 | 51% | 17,400 | 38% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,676 | 46% | 18,800 | 42% | 20,900 | 31% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,660 | 65% | 8,680 | 54% | 10,440 | 40% | 14,148 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,403 | 48% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,919 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,051 | 44% | 9,280 | 36% | 11,200 | 28% | 14,496 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,556 | 41% | 8,680 | 19% | 18,400 | 15% | 24,408 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,537 | 20% | 17,600 | 20% | 17,600 | 15% | 23,200 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 338.0 | 217,934 | 52% | 420,637 | 51% | 427,518 | 38% | 571,422 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,818 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 20,827 | 85% | 24,360 | 85% | 24,360 | 63% | 33,012 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 14,920 | 80% | 18,560 | 67% | 22,400 | 51% | 28,992 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,297 | 67% | 27,187 | 62% | 29,488 | 45% | 41,023 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,475 | 69% | 6,440 | 55% | 8,120 | 41% | 11,004 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,691 | 61% | 14,350 | 54% | 15,950 | 40% | 21,615 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,837 | 116% | 3,300 | 53% | 7,260 | 40% | 9,570 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,537 | 66% | 16,050 | 53% | 19,950 | 39% | 26,859 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 10,839 | 62% | 17,360 | 52% | 20,880 | 38% | 28,296 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,205 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,607 | 52% | 16,400 | 46% | 18,700 | 35% | 24,650 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,964 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,941 | 49% | 10,000 | 45% | 11,000 | 34% | 14,500 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,692 | 55% | 6,720 | 44% | 8,400 | 34% | 10,872 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:15 AM to 9:15 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,849 | 45% | 23,900 | 43% | 25,300 | 33% | 33,350 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,450 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,769 | 40% | 6,900 | 32% | 8,700 | 23% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,820 | 28% | 10,000 | 26% | 11,000 | 19% | 14,500 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 314.0 | 211,204 | 54% | 389,416 | 53% | 397,566 | 40% | 531,552 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,125 | 65% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 18,130 | 87% | 20,880 | 87% | 20,880 | 64% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 17,269 | 59% | 29,037 | 56% | 30,938 | 40% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,404 | 77% | 20,120 | 65% | 23,800 | 50% | 30,804 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,056 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,652 | 46% | 25,200 | 44% | 26,400 | 33% | 34,800 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,155 | 55% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,486 | 59% | 16,200 | 55% | 17,400 | 40% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,778 | 49% | 17,920 | 42% | 20,880 | 31% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 8,496 | 32% | 26,500 | 31% | 27,500 | 23% | 36,250 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,584 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,119 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,154 | 70% | 7,360 | 56% | 9,280 | 41% | 12,576 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 6:45 PM to 7:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 2 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 4,587 | 67% | 6,860 | 33% | 14,100 | 25% | 18,546 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,187 | 42% | 10,000 | 38% | 11,000 | 29% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,701 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,200 | 30% | 10,840 | 25% | 12,600 | 20% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,890 | 21% | 13,900 | 20% | 14,300 | 15% | 18,850 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 322.0 | 191,117 | 48% | 399,047 | 47% | 406,388 | 35% | 542,997 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,561 | 89% | 19,720 | 89% | 19,720 | 66% | 26,724 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 23,973 | 70% | 34,250 | 66% | 36,250 | 49% | 49,125 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,404 | 77% | 20,120 | 65% | 23,800 | 50% | 30,804 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 14,314 | 64% | 22,446 | 57% | 25,276 | 41% | 35,163 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,154 | 70% | 7,360 | 56% | 9,280 | 41% | 12,576 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,486 | 59% | 16,200 | 55% | 17,400 | 40% | 23,580 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 11,001 | 59% | 18,800 | 53% | 20,900 | 40% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 11,536 | 50% | 22,990 | 50% | 22,990 | 38% | 30,305 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,574 | 56% | 18,850 | 46% | 22,850 | 34% | 30,909 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 7,928 | 54% | 14,720 | 43% | 18,560 | 32% | 25,152 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,678 | 48% | 7,600 | 42% | 8,800 | 32% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,119 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,584 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 6,603 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,941 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,632 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,451 | 32% | 10,850 | 26% | 13,050 | 20% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,775 | 22% | 12,600 | 21% | 13,200 | 16% | 17,400 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 322.0 | 191,117 | 48% | 399,047 | 47% | 406,388 | 35% | 542,997 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,928 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 20,827 | 85% | 24,360 | 85% | 24,360 | 63% | 33,012 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,509 | 61% | 30,487 | 57% | 32,388 | 41% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,842 | 72% | 24,800 | 64% | 28,000 | 49% | 36,240 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 17,387 | 82% | 21,300 | 75% | 23,100 | 57% | 30,450 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,409 | 62% | 26,500 | 60% | 27,500 | 45% | 36,250 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 15,085 | 64% | 23,630 | 56% | 27,150 | 41% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,876 | 47% | 31,460 | 47% | 31,460 | 36% | 41,470 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,102 | 60% | 21,690 | 51% | 25,650 | 38% | 34,533 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,725 | 56% | 20,900 | 56% | 20,900 | 43% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 11,279 | 45% | 25,200 | 43% | 26,400 | 32% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 11,158 | 55% | 20,160 | 48% | 23,200 | 35% | 31,440 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,136 | 75% | 13,520 | 66% | 15,400 | 51% | 19,932 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,942 | 55% | 16,200 | 51% | 17,400 | 38% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,676 | 46% | 18,800 | 42% | 20,900 | 31% | 27,550 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,613 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 7,068 | 46% | 15,337 | 37% | 19,338 | 26% | 26,848 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,919 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,640 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 378.0 | 264,608 | 56% | 476,540 | 55% | 478,944 | 41% | 640,379 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,818 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 20,827 | 85% | 24,360 | 85% | 24,360 | 63% | 33,012 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 16,850 | 84% | 20,100 | 77% | 22,000 | 58% | 29,000 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 9,681 | 81% | 11,960 | 69% | 14,000 | 53% | 18,120 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 14,920 | 80% | 18,560 | 67% | 22,400 | 51% | 28,992 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 12,487 | 78% | 15,920 | 62% | 20,000 | 46% | 27,072 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,297 | 67% | 27,187 | 62% | 29,488 | 45% | 41,023 |
| Lexington Av express | 86 St | 59 St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,972 | 63% | 25,200 | 60% | 26,400 | 46% | 34,800 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,725 | 56% | 20,900 | 56% | 20,900 | 43% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,691 | 61% | 14,350 | 54% | 15,950 | 40% | 21,615 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,837 | 116% | 3,300 | 53% | 7,260 | 40% | 9,570 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,537 | 66% | 16,050 | 53% | 19,950 | 39% | 26,859 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 10,839 | 62% | 17,360 | 52% | 20,880 | 38% | 28,296 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,861 | 107% | 5,500 | 48% | 12,100 | 37% | 15,950 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,607 | 52% | 16,400 | 46% | 18,700 | 35% | 24,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:15 AM to 9:15 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,849 | 45% | 23,900 | 43% | 25,300 | 33% | 33,350 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,562 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 6,341 | 48% | 13,146 | 38% | 16,576 | 28% | 23,013 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,450 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 361.0 | 259,706 | 57% | 454,070 | 57% | 457,194 | 42% | 611,472 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,125 | 65% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 18,130 | 87% | 20,880 | 87% | 20,880 | 64% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 17,269 | 59% | 29,037 | 56% | 30,938 | 40% | 43,048 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,766 | 63% | 25,200 | 60% | 26,400 | 45% | 34,800 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,404 | 77% | 20,120 | 65% | 23,800 | 50% | 30,804 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,188 | 76% | 20,000 | 69% | 22,000 | 52% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,056 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,337 | 57% | 21,780 | 48% | 25,700 | 36% | 34,746 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,155 | 55% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,486 | 59% | 16,200 | 55% | 17,400 | 40% | 23,580 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,383 | 50% | 18,700 | 50% | 18,700 | 38% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,955 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,778 | 49% | 17,920 | 42% | 20,880 | 31% | 28,296 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,558 | 63% | 13,520 | 56% | 15,400 | 43% | 19,932 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 8,496 | 32% | 26,500 | 31% | 27,500 | 23% | 36,250 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,584 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,499 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,010 | 46% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,701 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 356.0 | 232,682 | 52% | 448,810 | 52% | 451,214 | 39% | 603,254 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,561 | 89% | 19,720 | 89% | 19,720 | 66% | 26,724 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,188 | 76% | 20,000 | 69% | 22,000 | 52% | 29,000 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 23,973 | 70% | 34,250 | 66% | 36,250 | 49% | 49,125 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,404 | 77% | 20,120 | 65% | 23,800 | 50% | 30,804 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 12,255 | 70% | 17,600 | 62% | 19,800 | 47% | 26,100 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,471 | 129% | 5,000 | 59% | 11,000 | 45% | 14,500 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,824 | 66% | 8,800 | 59% | 9,900 | 45% | 13,050 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,212 | 69% | 10,400 | 57% | 12,600 | 44% | 16,308 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 14,314 | 64% | 22,446 | 57% | 25,276 | 41% | 35,163 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,486 | 59% | 16,200 | 55% | 17,400 | 40% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 11,536 | 50% | 22,990 | 50% | 22,990 | 38% | 30,305 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,700 | 62% | 17,330 | 50% | 21,350 | 37% | 28,671 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,574 | 56% | 18,850 | 46% | 22,850 | 34% | 30,909 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,521 | 55% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 7,928 | 54% | 14,720 | 43% | 18,560 | 32% | 25,152 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,584 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,499 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 6,603 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,451 | 32% | 10,850 | 26% | 13,050 | 20% | 17,685 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 356.0 | 232,682 | 52% | 448,810 | 52% | 451,214 | 39% | 603,254 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,928 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 20,312 | 81% | 25,200 | 77% | 26,400 | 58% | 34,800 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 17,387 | 82% | 21,300 | 75% | 23,100 | 57% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 16,658 | 83% | 20,100 | 76% | 22,000 | 57% | 29,000 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,409 | 62% | 26,500 | 60% | 27,500 | 45% | 36,250 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 15,800 | 68% | 23,250 | 58% | 27,050 | 43% | 36,345 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 15,085 | 64% | 23,630 | 56% | 27,150 | 41% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,876 | 47% | 31,460 | 47% | 31,460 | 36% | 41,470 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,577 | 59% | 24,800 | 52% | 28,000 | 40% | 36,240 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,725 | 56% | 20,900 | 56% | 20,900 | 43% | 27,550 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,854 | 47% | 23,030 | 41% | 26,390 | 30% | 35,763 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,136 | 75% | 13,520 | 66% | 15,400 | 51% | 19,932 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,613 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,168 | 39% | 20,900 | 39% | 20,900 | 30% | 27,550 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,825 | 29% | 27,187 | 27% | 29,488 | 19% | 40,183 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,370 | 68% | 10,850 | 56% | 13,050 | 40% | 18,225 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 7,239 | 38% | 18,850 | 32% | 22,850 | 24% | 30,369 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 7,068 | 46% | 15,337 | 37% | 19,338 | 26% | 26,848 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,844 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,640 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 394.0 | 245,711 | 49% | 500,440 | 49% | 501,164 | 37% | 668,629 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,818 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 19,960 | 84% | 23,900 | 79% | 25,300 | 60% | 33,350 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 16,850 | 84% | 20,100 | 77% | 22,000 | 58% | 29,000 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 16,658 | 83% | 20,100 | 76% | 22,000 | 57% | 29,000 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 9,681 | 81% | 11,960 | 69% | 14,000 | 53% | 18,120 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 12,487 | 78% | 15,920 | 62% | 20,000 | 46% | 27,072 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 14,748 | 73% | 20,130 | 61% | 24,250 | 45% | 32,721 |
| Lexington Av express | 86 St | 59 St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,972 | 63% | 25,200 | 60% | 26,400 | 46% | 34,800 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,620 | 72% | 9,200 | 57% | 11,600 | 41% | 16,200 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,725 | 56% | 20,900 | 56% | 20,900 | 43% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,837 | 116% | 3,300 | 53% | 7,260 | 40% | 9,570 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,993 | 60% | 23,240 | 53% | 26,600 | 41% | 34,428 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,861 | 107% | 5,500 | 48% | 12,100 | 37% | 15,950 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,269 | 51% | 31,600 | 48% | 34,000 | 36% | 44,712 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,133 | 44% | 13,900 | 43% | 14,300 | 33% | 18,850 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,854 | 47% | 23,030 | 41% | 26,390 | 30% | 35,763 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,139 | 89% | 8,000 | 41% | 17,600 | 31% | 23,200 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,562 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 6,341 | 48% | 13,146 | 38% | 16,576 | 28% | 23,013 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,829 | 40% | 17,200 | 32% | 21,400 | 24% | 28,404 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 7,392 | 33% | 22,446 | 29% | 25,276 | 21% | 34,443 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 391.0 | 244,664 | 49% | 495,895 | 49% | 496,257 | 37% | 662,294 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,125 | 65% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 19,157 | 72% | 26,500 | 70% | 27,500 | 53% | 36,250 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,437 | 77% | 21,300 | 71% | 23,100 | 54% | 30,450 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,766 | 63% | 25,200 | 60% | 26,400 | 45% | 34,800 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,524 | 72% | 21,680 | 62% | 25,200 | 48% | 32,616 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,188 | 76% | 20,000 | 69% | 22,000 | 52% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,056 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,800 | 68% | 21,690 | 58% | 25,650 | 43% | 34,533 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,441 | 62% | 21,710 | 53% | 25,230 | 39% | 34,191 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,337 | 57% | 21,780 | 48% | 25,700 | 36% | 34,746 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 10,249 | 47% | 22,000 | 47% | 22,000 | 35% | 29,000 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,383 | 50% | 18,700 | 50% | 18,700 | 38% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,955 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,719 | 40% | 21,750 | 40% | 21,750 | 29% | 30,375 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,558 | 63% | 13,520 | 56% | 15,400 | 43% | 19,932 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,388 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,741 | 28% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 6,632 | 32% | 20,500 | 27% | 24,300 | 21% | 32,334 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,499 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,010 | 46% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 378.0 | 236,594 | 49% | 478,825 | 49% | 479,912 | 37% | 640,549 |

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

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 16,252 | 98% | 16,500 | 87% | 18,700 | 66% | 24,650 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,792 | 79% | 20,100 | 72% | 22,000 | 54% | 29,000 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,188 | 76% | 20,000 | 69% | 22,000 | 52% | 29,000 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 23,973 | 70% | 34,250 | 66% | 36,250 | 49% | 49,125 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,182 | 75% | 20,120 | 64% | 23,800 | 49% | 30,804 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 12,255 | 70% | 17,600 | 62% | 19,800 | 47% | 26,100 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 13,820 | 73% | 18,850 | 60% | 22,850 | 45% | 30,909 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,471 | 129% | 5,000 | 59% | 11,000 | 45% | 14,500 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,824 | 66% | 8,800 | 59% | 9,900 | 45% | 13,050 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,212 | 69% | 10,400 | 57% | 12,600 | 44% | 16,308 |
| 8 Av express | 34 St-Penn Station | 14 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,387 | 69% | 9,200 | 55% | 11,600 | 39% | 16,200 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,441 | 62% | 21,710 | 53% | 25,230 | 39% | 34,191 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 11,536 | 50% | 22,990 | 50% | 22,990 | 38% | 30,305 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,700 | 62% | 17,330 | 50% | 21,350 | 37% | 28,671 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,953 | 50% | 13,900 | 49% | 14,300 | 37% | 18,850 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,211 | 53% | 26,760 | 48% | 29,800 | 36% | 39,276 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 10,249 | 47% | 22,000 | 47% | 22,000 | 35% | 29,000 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,521 | 55% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,499 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:30 AM to 9:30 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 6,371 | 34% | 18,480 | 28% | 22,800 | 21% | 30,216 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,741 | 28% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 368.0 | 235,825 | 51% | 466,145 | 50% | 467,232 | 38% | 623,385 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
