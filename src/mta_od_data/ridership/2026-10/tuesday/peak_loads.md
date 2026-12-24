# Peak Loads on Tuesdays

[Highest](../peak_loads.md) | [Weekday](../weekday/peak_loads.md) | [Monday](../monday/peak_loads.md) | **Tuesday** | [Wednesday](../wednesday/peak_loads.md) | [Thursday](../thursday/peak_loads.md) | [Friday](../friday/peak_loads.md) | [Weekend](../weekend/peak_loads.md) | [Saturday](../saturday/peak_loads.md) | [Sunday](../sunday/peak_loads.md)

Riders, including fare evaders, are for an average Tuesday, based on 4 Tuesdays, all counted as 2026-10-20, as `raptor assign-range` routes them.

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
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,813 | 94% | 24,360 | 94% | 24,360 | 69% | 33,012 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 19,880 | 95% | 20,880 | 95% | 20,880 | 70% | 28,296 |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 20,075 | 92% | 21,750 | 92% | 21,750 | 68% | 29,475 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 14,195 | 65% | 21,750 | 65% | 21,750 | 48% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Court Sq-23 St | Lexington Av/53 St | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,056 | 74% | 21,750 | 74% | 21,750 | 54% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 13,392 | 62% | 21,750 | 62% | 21,750 | 45% | 29,475 |
| ![7](/src/mta_od_data/bullets/7.svg) | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,845 | 52% | 30,250 | 52% | 30,250 | 40% | 39,875 |
| ![7](/src/mta_od_data/bullets/7.svg) | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,115 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| ![A](/src/mta_od_data/bullets/A.svg) | High St | Fulton St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 14,225 | 65% | 21,750 | 65% | 21,750 | 47% | 30,375 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 13,880 | 64% | 21,750 | 64% | 21,750 | 46% | 30,375 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,777 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 10,182 | 51% | 19,800 | 51% | 19,800 | 39% | 26,100 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 11,595 | 83% | 13,900 | 81% | 14,300 | 62% | 18,850 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 10,553 | 84% | 12,600 | 80% | 13,200 | 61% | 17,400 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 10,934 | 88% | 12,400 | 78% | 14,000 | 60% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 9,596 | 77% | 12,400 | 69% | 14,000 | 53% | 18,120 |
| ![2](/src/mta_od_data/bullets/2.svg) | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 10,425 | 83% | 12,600 | 79% | 13,200 | 60% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 8,750 | 88% | 10,000 | 80% | 11,000 | 60% | 14,500 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 10,322 | 82% | 12,600 | 78% | 13,200 | 59% | 17,400 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 9,452 | 95% | 10,000 | 86% | 11,000 | 65% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,954 | 60% | 16,500 | 60% | 16,500 | 46% | 21,750 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,831 | 53% | 18,700 | 53% | 18,700 | 40% | 24,650 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 9,153 | 81% | 11,300 | 76% | 12,100 | 57% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 7,387 | 74% | 10,000 | 67% | 11,000 | 51% | 14,500 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 8,847 | 82% | 10,850 | 68% | 13,050 | 49% | 18,225 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 8,789 | 70% | 12,500 | 61% | 14,500 | 43% | 20,250 |
| ![N](/src/mta_od_data/bullets/N.svg) | Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,114 | 65% | 12,400 | 58% | 14,000 | 45% | 18,120 |
| ![N](/src/mta_od_data/bullets/N.svg) | Canal St | Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,969 | 64% | 10,840 | 55% | 12,600 | 43% | 16,308 |
| ![D](/src/mta_od_data/bullets/D.svg) | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 7,882 | 64% | 12,400 | 56% | 14,000 | 44% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,916 | 56% | 12,400 | 49% | 14,000 | 38% | 18,120 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,543 | 60% | 12,500 | 52% | 14,500 | 38% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,966 | 48% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 6,720 | 72% | 9,280 | 60% | 11,200 | 46% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:30 PM to 6:30 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 6,185 | 77% | 8,000 | 63% | 9,800 | 49% | 12,684 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,448 | 74% | 8,680 | 62% | 10,440 | 46% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,546 | 64% | 8,680 | 53% | 10,440 | 39% | 14,148 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 5,412 | 43% | 12,540 | 43% | 12,540 | 33% | 16,530 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,660 | 29% | 12,540 | 29% | 12,540 | 22% | 16,530 |
| ![C](/src/mta_od_data/bullets/C.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 9:15 AM to 10:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,989 | 143% | 3,485 | 54% | 9,188 | 39% | 12,673 |
| ![C](/src/mta_od_data/bullets/C.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,833 | 66% | 7,287 | 53% | 9,188 | 38% | 12,673 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,641 | 101% | 4,600 | 80% | 5,800 | 57% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,461 | 97% | 4,600 | 77% | 5,800 | 55% | 8,100 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,879 | 53% | 7,360 | 42% | 9,280 | 31% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Myrtle Av | Marcy Av | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,778 | 51% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,851 | 52% | 5,520 | 41% | 6,960 | 30% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | 5:00 PM to 6:00 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,265 | 41% | 5,520 | 33% | 6,960 | 24% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 569 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 511 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 160 | 15% | 1,100 | 6% | 2,900 | 4% | 4,050 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 147 | 6% | 2,300 | 5% | 2,900 | 4% | 4,050 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 17,706 | 109% | 16,200 | 102% | 17,400 | 75% | 23,580 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/53 St | Court Sq-23 St | 6:00 PM to 7:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 11,040 | 77% | 14,350 | 69% | 15,950 | 51% | 21,615 |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 19,049 | 97% | 19,720 | 97% | 19,720 | 71% | 26,724 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,813 | 94% | 24,360 | 94% | 24,360 | 69% | 33,012 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 6,881 | 106% | 6,500 | 89% | 7,700 | 68% | 10,150 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 10,091 | 89% | 11,300 | 83% | 12,100 | 63% | 15,950 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 8,693 | 99% | 8,800 | 88% | 9,900 | 67% | 13,050 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 8,706 | 87% | 10,000 | 79% | 11,000 | 60% | 14,500 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 8,499 | 97% | 8,800 | 86% | 9,900 | 65% | 13,050 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 10,192 | 90% | 11,300 | 84% | 12,100 | 64% | 15,950 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,279 | 106% | 4,025 | 84% | 5,075 | 60% | 7,088 |
| ![G](/src/mta_od_data/bullets/G.svg) | Greenpoint Av | 21 St | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,978 | 99% | 4,025 | 78% | 5,075 | 56% | 7,088 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 4:30 AM to 5:30 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 1,193 | 217% | 550 | 82% | 1,450 | 61% | 1,965 |
| ![E](/src/mta_od_data/bullets/E.svg) | Court Sq-23 St | Lexington Av/53 St | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,056 | 74% | 21,750 | 74% | 21,750 | 54% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 12,596 | 70% | 18,050 | 67% | 18,850 | 49% | 25,545 |
| ![7](/src/mta_od_data/bullets/7.svg) | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,850 | 94% | 8,360 | 81% | 9,680 | 62% | 12,760 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,424 | 146% | 4,400 | 66% | 9,680 | 50% | 12,760 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 10,934 | 88% | 12,400 | 78% | 14,000 | 60% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 7,961 | 86% | 9,280 | 71% | 11,200 | 55% | 14,496 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 8,351 | 84% | 10,000 | 76% | 11,000 | 58% | 14,500 |
| ![3](/src/mta_od_data/bullets/3.svg) | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 7,387 | 74% | 10,000 | 67% | 11,000 | 51% | 14,500 |
| ![N](/src/mta_od_data/bullets/N.svg) | Lexington Av/63 St | 72 St | 4:45 PM to 5:45 PM | 1 ![N](/src/mta_od_data/bullets/N.svg) | 1.0 | 1,009 | 90% | 1,120 | 72% | 1,400 | 56% | 1,812 |
| ![N](/src/mta_od_data/bullets/N.svg) | Lexington Av/59 St | Queensboro Plaza | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 5,719 | 85% | 6,720 | 68% | 8,400 | 53% | 10,872 |
| ![N](/src/mta_od_data/bullets/N.svg) | Canal St | Atlantic Av | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 6,406 | 69% | 9,280 | 57% | 11,200 | 44% | 14,496 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 7,019 | 80% | 8,800 | 71% | 9,900 | 54% | 13,050 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,148 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| ![A](/src/mta_od_data/bullets/A.svg) | 125 St | 59 St-Columbus Circle | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 6,969 | 87% | 8,050 | 69% | 10,150 | 49% | 14,175 |
| ![A](/src/mta_od_data/bullets/A.svg) | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 13,501 | 68% | 19,900 | 67% | 20,300 | 48% | 28,350 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 8,847 | 82% | 10,850 | 68% | 13,050 | 49% | 18,225 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 8,738 | 81% | 10,850 | 67% | 13,050 | 48% | 18,225 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:45 PM to 6:45 PM | 6 ![W](/src/mta_od_data/bullets/W.svg) | 6.0 | 5,628 | 84% | 6,720 | 67% | 8,400 | 52% | 10,872 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 6,720 | 72% | 9,280 | 60% | 11,200 | 46% | 14,496 |
| ![M](/src/mta_od_data/bullets/M.svg) | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 5,175 | 80% | 6,440 | 64% | 8,120 | 47% | 11,004 |
| ![M](/src/mta_od_data/bullets/M.svg) | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,790 | 79% | 7,360 | 62% | 9,280 | 46% | 12,576 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,777 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,803 | 66% | 8,800 | 59% | 9,900 | 44% | 13,050 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 5,772 | 72% | 8,000 | 59% | 9,800 | 46% | 12,684 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 5,229 | 65% | 8,000 | 53% | 9,800 | 41% | 12,684 |
| ![C](/src/mta_od_data/bullets/C.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 4,531 | 73% | 6,246 | 58% | 7,876 | 42% | 10,863 |
| ![C](/src/mta_od_data/bullets/C.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,833 | 66% | 7,287 | 53% | 9,188 | 38% | 12,673 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,543 | 60% | 12,500 | 52% | 14,500 | 38% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | Union St | 5:45 PM to 6:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 5,200 | 57% | 9,200 | 45% | 11,600 | 33% | 15,720 |
| ![J](/src/mta_od_data/bullets/J.svg) | Gates Av | Kosciuszko St | 8:00 AM to 9:00 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 1,123 | 61% | 1,840 | 48% | 2,320 | 36% | 3,144 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | 8:30 AM to 9:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 3,220 | 58% | 5,520 | 46% | 6,960 | 34% | 9,432 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,521 | 55% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Van Siclen Av | Alabama Av | 6:45 AM to 7:45 AM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 561 | 61% | 920 | 48% | 1,160 | 36% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | 7:15 AM to 8:15 AM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,498 | 54% | 2,760 | 43% | 3,480 | 32% | 4,716 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | 5:30 PM to 6:30 PM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,358 | 49% | 2,760 | 39% | 3,480 | 29% | 4,716 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 5,384 | 45% | 11,880 | 45% | 11,880 | 34% | 15,660 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 3,592 | 30% | 11,880 | 30% | 11,880 | 23% | 15,660 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 569 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 511 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 6:00 AM to 7:00 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 131 | 16% | 825 | 6% | 2,175 | 4% | 3,038 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 147 | 6% | 2,300 | 5% | 2,900 | 4% | 4,050 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,933 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,530 | 66% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 32,824 | 75% | 43,500 | 75% | 43,500 | 56% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 24,542 | 59% | 41,650 | 58% | 42,050 | 43% | 56,985 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,813 | 94% | 24,360 | 94% | 24,360 | 69% | 33,012 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 19,880 | 95% | 20,880 | 95% | 20,880 | 70% | 28,296 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 20,613 | 82% | 25,200 | 78% | 26,400 | 59% | 34,800 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 19,278 | 73% | 26,500 | 70% | 27,500 | 53% | 36,250 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,794 | 62% | 30,487 | 58% | 32,388 | 42% | 45,073 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 17,989 | 64% | 27,996 | 61% | 29,626 | 44% | 41,238 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,638 | 61% | 30,487 | 58% | 32,388 | 41% | 45,073 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 17,554 | 60% | 29,037 | 57% | 30,938 | 41% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,711 | 71% | 24,800 | 63% | 28,000 | 49% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,321 | 76% | 20,120 | 64% | 23,800 | 50% | 30,804 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 17,240 | 81% | 21,300 | 75% | 23,100 | 57% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 17,197 | 86% | 20,100 | 78% | 22,000 | 59% | 29,000 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,723 | 66% | 25,200 | 63% | 26,400 | 48% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,837 | 55% | 25,200 | 52% | 26,400 | 40% | 34,800 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 16,125 | 74% | 21,690 | 63% | 25,650 | 47% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 14,809 | 63% | 23,340 | 55% | 27,100 | 41% | 36,558 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 15,981 | 69% | 23,250 | 59% | 27,050 | 44% | 36,345 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 15,105 | 70% | 21,690 | 59% | 25,650 | 44% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,845 | 52% | 30,250 | 52% | 30,250 | 40% | 39,875 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,115 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| Broadway express | 14 St-Union Sq | Canal St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,553 | 72% | 21,680 | 62% | 25,200 | 48% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 15,553 | 67% | 23,240 | 58% | 26,600 | 45% | 34,428 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 15,470 | 66% | 23,560 | 58% | 26,680 | 43% | 36,156 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 12,930 | 52% | 24,880 | 46% | 27,840 | 34% | 37,728 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 15,150 | 76% | 19,900 | 75% | 20,300 | 55% | 27,510 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,528 | 53% | 21,750 | 53% | 21,750 | 39% | 29,475 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 14,853 | 63% | 23,630 | 55% | 27,150 | 40% | 36,771 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,338 | 57% | 21,780 | 48% | 25,700 | 36% | 34,746 |
| 4 Av express | 36 St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 14,746 | 63% | 23,240 | 55% | 26,600 | 43% | 34,428 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,444 | 62% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,076 | 51% | 27,800 | 49% | 28,600 | 37% | 37,700 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,125 | 44% | 25,200 | 42% | 26,400 | 32% | 34,800 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 13,616 | 59% | 23,200 | 59% | 23,200 | 42% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 12,031 | 55% | 21,750 | 55% | 21,750 | 40% | 30,375 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,129 | 61% | 21,690 | 51% | 25,650 | 38% | 34,533 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,244 | 56% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,777 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 10,182 | 51% | 19,800 | 51% | 19,800 | 39% | 26,100 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,492 | 58% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,934 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,474 | 77% | 16,200 | 72% | 17,400 | 53% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 11,510 | 71% | 16,200 | 66% | 17,400 | 49% | 23,580 |
| Eastern Pkwy express | Nevins St | Borough Hall | 8:15 AM to 9:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,016 | 48% | 25,200 | 46% | 26,400 | 35% | 34,800 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 10,183 | 40% | 25,200 | 39% | 26,400 | 29% | 34,800 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 11,590 | 86% | 13,520 | 75% | 15,400 | 58% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,939 | 75% | 11,960 | 64% | 14,000 | 49% | 18,120 |
| Flushing local | 69 St | 61 St-Woodside | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,449 | 36% | 31,460 | 36% | 31,460 | 28% | 41,470 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,850 | 94% | 8,360 | 81% | 9,680 | 62% | 12,760 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,395 | 36% | 31,850 | 33% | 34,050 | 25% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,826 | 36% | 30,200 | 33% | 32,600 | 25% | 42,900 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 11,174 | 53% | 21,000 | 53% | 21,000 | 41% | 27,180 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 9,057 | 43% | 21,000 | 43% | 21,000 | 33% | 27,180 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 11,130 | 55% | 20,160 | 48% | 23,200 | 35% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 9,092 | 51% | 17,920 | 44% | 20,880 | 32% | 28,296 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 11,094 | 44% | 25,200 | 42% | 26,400 | 32% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,395 | 47% | 20,000 | 43% | 22,000 | 32% | 29,000 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 10,773 | 54% | 19,775 | 48% | 22,475 | 35% | 30,728 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 8,155 | 48% | 17,100 | 40% | 20,300 | 29% | 27,750 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,323 | 76% | 13,520 | 67% | 15,400 | 52% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,001 | 67% | 13,520 | 58% | 15,400 | 45% | 19,932 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 10,027 | 53% | 18,800 | 48% | 20,900 | 36% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 9,749 | 46% | 21,300 | 42% | 23,100 | 32% | 30,450 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,954 | 60% | 16,500 | 60% | 16,500 | 46% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,831 | 53% | 18,700 | 53% | 18,700 | 40% | 24,650 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,942 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,097 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 9,812 | 44% | 22,500 | 38% | 26,100 | 28% | 35,370 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 7,739 | 47% | 16,560 | 37% | 20,880 | 27% | 28,296 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,811 | 57% | 17,330 | 46% | 21,350 | 34% | 28,671 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,664 | 54% | 17,740 | 45% | 21,300 | 34% | 28,458 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,757 | 59% | 16,500 | 59% | 16,500 | 45% | 21,750 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 9,049 | 46% | 19,800 | 46% | 19,800 | 35% | 26,100 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,448 | 34% | 27,996 | 32% | 29,626 | 23% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | 5:00 PM to 6:00 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 8,794 | 36% | 24,296 | 33% | 26,726 | 24% | 36,408 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,876 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,737 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,850 | 64% | 13,900 | 62% | 14,300 | 47% | 18,850 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 6,998 | 62% | 11,300 | 58% | 12,100 | 44% | 15,950 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 8,526 | 40% | 21,300 | 37% | 23,100 | 28% | 30,450 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,823 | 34% | 20,000 | 31% | 22,000 | 24% | 29,000 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 8,242 | 59% | 13,860 | 57% | 14,520 | 43% | 19,140 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 8,047 | 44% | 18,150 | 44% | 18,150 | 34% | 23,925 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,183 | 46% | 17,600 | 41% | 19,800 | 31% | 26,100 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,072 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,979 | 64% | 12,500 | 55% | 14,500 | 39% | 20,250 |
| Brighton express | Prospect Park | Church Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,225 | 57% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,757 | 41% | 18,800 | 37% | 20,900 | 28% | 27,550 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,390 | 32% | 20,000 | 29% | 22,000 | 22% | 29,000 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 7,614 | 41% | 18,800 | 36% | 20,900 | 28% | 27,550 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 6,703 | 31% | 21,300 | 29% | 23,100 | 22% | 30,450 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,543 | 60% | 12,500 | 52% | 14,500 | 38% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,966 | 48% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| 4 Av local | Union St | Atlantic Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,186 | 57% | 12,500 | 50% | 14,500 | 37% | 19,650 |
| 4 Av local | Atlantic Av | Union St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,890 | 47% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,746 | 29% | 23,200 | 29% | 23,200 | 21% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 5,164 | 26% | 19,900 | 25% | 20,300 | 18% | 28,350 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,736 | 54% | 12,500 | 46% | 14,500 | 34% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,830 | 47% | 12,500 | 40% | 14,500 | 30% | 19,650 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,645 | 27% | 24,200 | 27% | 24,200 | 21% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,297 | 26% | 24,200 | 26% | 24,200 | 20% | 31,900 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,448 | 74% | 8,680 | 62% | 10,440 | 46% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,459 | 63% | 8,680 | 52% | 10,440 | 39% | 14,148 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,334 | 45% | 14,100 | 38% | 16,500 | 29% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,135 | 64% | 8,000 | 29% | 17,600 | 22% | 23,200 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 6,199 | 57% | 10,840 | 49% | 12,600 | 38% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,262 | 49% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 6,176 | 38% | 16,200 | 35% | 17,400 | 26% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,363 | 30% | 18,050 | 28% | 18,850 | 21% | 25,545 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 6,158 | 54% | 11,300 | 51% | 12,100 | 39% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,556 | 40% | 11,300 | 38% | 12,100 | 29% | 15,950 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,101 | 49% | 12,400 | 44% | 14,000 | 34% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,666 | 79% | 7,200 | 40% | 14,000 | 31% | 18,120 |
| Jamaica local | Hewes St | Marcy Av | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 5,968 | 60% | 10,000 | 51% | 11,600 | 38% | 15,720 |
| Jamaica local | Marcy Av | Hewes St | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,056 | 55% | 7,360 | 44% | 9,280 | 32% | 12,576 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,844 | 35% | 16,500 | 35% | 16,500 | 27% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,206 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,810 | 36% | 16,200 | 33% | 17,400 | 25% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,915 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,707 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,122 | 36% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| Sea Beach | 8 Av | 59 St | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,612 | 45% | 12,400 | 40% | 14,000 | 31% | 18,120 |
| Sea Beach | 59 St | 8 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,675 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,603 | 45% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,307 | 42% | 12,500 | 37% | 14,500 | 26% | 20,250 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,546 | 64% | 8,680 | 53% | 10,440 | 39% | 14,148 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,243 | 71% | 7,360 | 57% | 9,280 | 42% | 12,576 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 5,412 | 43% | 12,540 | 43% | 12,540 | 33% | 16,530 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,660 | 29% | 12,540 | 29% | 12,540 | 22% | 16,530 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 5,260 | 46% | 11,480 | 41% | 12,760 | 30% | 17,292 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,006 | 31% | 12,960 | 29% | 13,920 | 21% | 18,864 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,236 | 46% | 11,300 | 43% | 12,100 | 33% | 15,950 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,243 | 42% | 10,000 | 39% | 11,000 | 29% | 14,500 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,926 | 68% | 7,287 | 54% | 9,188 | 39% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,344 | 60% | 7,287 | 47% | 9,188 | 34% | 12,673 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,881 | 43% | 11,480 | 38% | 12,760 | 28% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,251 | 43% | 10,000 | 37% | 11,600 | 27% | 15,720 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,854 | 42% | 11,480 | 38% | 12,760 | 28% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,965 | 31% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,641 | 101% | 4,600 | 80% | 5,800 | 57% | 8,100 |
| Crosstown | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,461 | 97% | 4,600 | 77% | 5,800 | 55% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,628 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,102 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,975 | 63% | 6,350 | 28% | 14,250 | 21% | 19,185 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,484 | 40% | 8,680 | 19% | 18,400 | 14% | 24,408 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,967 | 54% | 7,360 | 43% | 9,280 | 32% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,582 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,918 | 38% | 10,300 | 32% | 12,100 | 25% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,796 | 32% | 8,800 | 28% | 9,900 | 21% | 13,050 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,916 | 42% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,260 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,642 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,541 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,612 | 90% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,545 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,273 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,846 | 44% | 6,440 | 35% | 8,120 | 26% | 11,004 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 3,133 | 25% | 12,600 | 24% | 13,200 | 18% | 17,400 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,294 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,771 | 60% | 4,600 | 48% | 5,800 | 34% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,334 | 51% | 4,600 | 40% | 5,800 | 29% | 8,100 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,673 | 41% | 6,500 | 35% | 7,700 | 26% | 10,150 |
| Dyre Av | E 180 St | Morris Park | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,040 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,399 | 10% | 23,250 | 9% | 27,050 | 7% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,967 | 9% | 21,600 | 8% | 25,600 | 6% | 34,320 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,272 | 18% | 12,500 | 16% | 14,500 | 11% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,804 | 14% | 12,500 | 12% | 14,500 | 9% | 20,250 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,268 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,232 | 26% | 8,680 | 21% | 10,440 | 16% | 14,148 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 2,022 | 56% | 3,600 | 29% | 7,000 | 22% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,644 | 57% | 2,880 | 29% | 5,600 | 23% | 7,248 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,015 | 11% | 17,800 | 10% | 19,800 | 8% | 26,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,580 | 13% | 11,800 | 12% | 13,200 | 9% | 17,400 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,925 | 10% | 19,900 | 9% | 20,300 | 7% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,845 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,733 | 75% | 2,300 | 60% | 2,900 | 44% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,143 | 50% | 2,300 | 39% | 2,900 | 29% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,344 | 8% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 1,018 | 13% | 8,050 | 10% | 10,150 | 7% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 943 | 9% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 781 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:30 AM to 8:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 743 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 690 | 6% | 10,840 | 5% | 12,600 | 4% | 16,308 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 569 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 511 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 516 | 6% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 253 | 3% | 8,050 | 2% | 10,150 | 2% | 13,755 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 277 | 5% | 5,175 | 4% | 6,525 | 3% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 251 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |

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
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 19,049 | 97% | 19,720 | 97% | 19,720 | 71% | 26,724 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,813 | 94% | 24,360 | 94% | 24,360 | 69% | 33,012 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 17,328 | 98% | 17,600 | 88% | 19,800 | 66% | 26,100 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 20,103 | 84% | 23,900 | 79% | 25,300 | 60% | 33,350 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,789 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 24,170 | 71% | 34,250 | 67% | 36,250 | 49% | 49,125 |
| Crosstown | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,279 | 106% | 4,025 | 84% | 5,075 | 60% | 7,088 |
| Crosstown | Greenpoint Av | 21 St | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,978 | 99% | 4,025 | 78% | 5,075 | 56% | 7,088 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 30,590 | 85% | 36,100 | 81% | 37,700 | 60% | 51,090 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 4:00 PM to 5:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 19,228 | 67% | 28,700 | 60% | 31,900 | 44% | 43,230 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,850 | 94% | 8,360 | 81% | 9,680 | 62% | 12,760 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,424 | 146% | 4,400 | 66% | 9,680 | 50% | 12,760 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 16,505 | 88% | 18,800 | 79% | 20,900 | 60% | 27,550 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 16,668 | 83% | 20,100 | 76% | 22,000 | 57% | 29,000 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 13,596 | 84% | 16,200 | 78% | 17,400 | 58% | 23,580 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 6:00 PM to 7:00 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,733 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 11,590 | 86% | 13,520 | 75% | 15,400 | 58% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,939 | 75% | 11,960 | 64% | 14,000 | 49% | 18,120 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,474 | 77% | 16,200 | 72% | 17,400 | 53% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 11,510 | 71% | 16,200 | 66% | 17,400 | 49% | 23,580 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 7,019 | 80% | 8,800 | 71% | 9,900 | 54% | 13,050 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,041 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 9,840 | 82% | 11,960 | 70% | 14,000 | 54% | 18,120 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,549 | 73% | 10,400 | 60% | 12,600 | 46% | 16,308 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 14,806 | 80% | 18,560 | 66% | 22,400 | 51% | 28,992 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,321 | 76% | 20,120 | 64% | 23,800 | 50% | 30,804 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 15,755 | 78% | 20,130 | 65% | 24,250 | 48% | 32,721 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 11,948 | 69% | 17,330 | 56% | 21,350 | 42% | 28,671 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,956 | 74% | 13,520 | 65% | 15,400 | 50% | 19,932 |
| Broadway express | Canal St | 14 St-Union Sq | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 13,952 | 69% | 20,120 | 59% | 23,800 | 45% | 30,804 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 7,439 | 81% | 9,200 | 64% | 11,600 | 46% | 16,200 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,863 | 75% | 9,200 | 59% | 11,600 | 42% | 16,200 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 5,175 | 80% | 6,440 | 64% | 8,120 | 47% | 11,004 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,448 | 74% | 8,680 | 62% | 10,440 | 46% | 14,148 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 9,237 | 74% | 12,500 | 64% | 14,500 | 46% | 20,250 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,763 | 70% | 12,500 | 60% | 14,500 | 43% | 20,250 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,553 | 64% | 18,150 | 64% | 18,150 | 48% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,979 | 129% | 3,850 | 59% | 8,470 | 45% | 11,165 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,723 | 66% | 25,200 | 63% | 26,400 | 48% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 12,044 | 68% | 17,600 | 61% | 19,800 | 46% | 26,100 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 15,076 | 73% | 20,596 | 63% | 23,826 | 45% | 33,138 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 17,989 | 64% | 27,996 | 61% | 29,626 | 44% | 41,238 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 6,242 | 71% | 8,800 | 63% | 9,900 | 48% | 13,050 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,850 | 64% | 13,900 | 62% | 14,300 | 47% | 18,850 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 15,174 | 73% | 20,790 | 63% | 24,070 | 47% | 32,619 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 12,930 | 52% | 24,880 | 46% | 27,840 | 34% | 37,728 |
| Flushing express | 61 St-Woodside | Junction Blvd | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,603 | 69% | 11,000 | 63% | 12,100 | 48% | 15,950 |
| Flushing express | Junction Blvd | 74 St-Broadway | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 7,412 | 48% | 15,290 | 47% | 15,730 | 36% | 20,735 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 8,957 | 64% | 13,900 | 63% | 14,300 | 48% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,148 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| Culver express | 7 Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 904 | 79% | 1,150 | 62% | 1,450 | 46% | 1,965 |
| Culver express | Jay St-MetroTech | 7 Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 633 | 55% | 1,150 | 44% | 1,450 | 32% | 1,965 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,355 | 68% | 27,187 | 62% | 29,488 | 45% | 41,023 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 14,471 | 64% | 22,446 | 57% | 25,276 | 41% | 35,163 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 14,892 | 74% | 20,130 | 61% | 24,250 | 46% | 32,721 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 13,918 | 74% | 18,850 | 61% | 22,850 | 45% | 30,909 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,777 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| Lexington Av local | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,803 | 66% | 8,800 | 59% | 9,900 | 44% | 13,050 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,744 | 68% | 14,350 | 61% | 15,950 | 45% | 21,615 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,507 | 52% | 14,350 | 47% | 15,950 | 35% | 21,615 |
| 4 Av express | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 12,785 | 74% | 17,280 | 61% | 21,000 | 47% | 27,180 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,863 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| Brighton express | Church Av | Prospect Park | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 7,018 | 76% | 9,200 | 60% | 11,600 | 43% | 16,200 |
| Brighton express | Prospect Park | Church Av | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 5,413 | 67% | 8,050 | 53% | 10,150 | 38% | 14,175 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,243 | 71% | 7,360 | 57% | 9,280 | 42% | 12,576 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,379 | 68% | 6,440 | 54% | 8,120 | 40% | 11,004 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 612 | 122% | 500 | 56% | 1,100 | 42% | 1,450 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 4,080 | 63% | 6,500 | 53% | 7,700 | 40% | 10,150 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 4,372 | 58% | 7,600 | 50% | 8,800 | 38% | 11,600 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,779 | 63% | 7,600 | 54% | 8,800 | 41% | 11,600 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 4:30 AM to 5:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 518 | 104% | 500 | 47% | 1,100 | 36% | 1,450 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,160 | 44% | 13,900 | 43% | 14,300 | 33% | 18,850 |
| Jamaica local | Hewes St | Marcy Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,630 | 65% | 8,680 | 54% | 10,440 | 40% | 14,148 |
| Jamaica local | Marcy Av | Hewes St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,861 | 60% | 6,440 | 48% | 8,120 | 35% | 11,004 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,926 | 68% | 7,287 | 54% | 9,188 | 39% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,823 | 61% | 6,246 | 49% | 7,876 | 35% | 10,863 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 11,174 | 53% | 21,000 | 53% | 21,000 | 41% | 27,180 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 8,906 | 51% | 17,560 | 49% | 18,200 | 38% | 23,556 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,559 | 66% | 16,050 | 53% | 19,950 | 39% | 26,859 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,659 | 57% | 18,850 | 47% | 22,850 | 34% | 30,909 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,878 | 58% | 18,800 | 52% | 20,900 | 39% | 27,550 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,076 | 51% | 27,800 | 49% | 28,600 | 37% | 37,700 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,543 | 60% | 12,500 | 52% | 14,500 | 38% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,966 | 48% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 10,786 | 62% | 17,360 | 52% | 20,880 | 38% | 28,296 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 8,196 | 56% | 14,720 | 44% | 18,560 | 33% | 25,152 |
| 4 Av local | Union St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 6,692 | 62% | 10,850 | 51% | 13,050 | 38% | 17,685 |
| 4 Av local | Atlantic Av | Union St | 5:45 PM to 6:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 5,200 | 57% | 9,200 | 45% | 11,600 | 33% | 15,720 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 556 | 111% | 500 | 51% | 1,100 | 38% | 1,450 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,833 | 50% | 23,900 | 47% | 25,300 | 35% | 33,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 8,447 | 45% | 18,800 | 40% | 20,900 | 31% | 27,550 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,703 | 62% | 17,330 | 50% | 21,350 | 37% | 28,671 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,860 | 59% | 20,130 | 49% | 24,250 | 36% | 32,721 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 6,199 | 57% | 10,840 | 49% | 12,600 | 38% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 5,011 | 54% | 9,280 | 45% | 11,200 | 35% | 14,496 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 6,399 | 59% | 10,850 | 49% | 13,050 | 36% | 17,685 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,830 | 47% | 12,500 | 40% | 14,500 | 30% | 19,650 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 686 | 95% | 720 | 49% | 1,400 | 38% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 554 | 77% | 720 | 40% | 1,400 | 31% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,438 | 67% | 2,160 | 34% | 4,200 | 26% | 5,436 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:15 AM to 6:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,351 | 63% | 2,160 | 32% | 4,200 | 25% | 5,436 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| Brighton local | Parkside Av | Prospect Park | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,418 | 58% | 9,280 | 48% | 11,200 | 37% | 14,496 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,757 | 51% | 9,280 | 42% | 11,200 | 33% | 14,496 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 10,027 | 53% | 18,800 | 48% | 20,900 | 36% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,396 | 51% | 16,400 | 45% | 18,700 | 34% | 24,650 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,771 | 60% | 4,600 | 48% | 5,800 | 34% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,125 | 53% | 4,025 | 42% | 5,075 | 30% | 7,088 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,767 | 53% | 16,400 | 47% | 18,700 | 36% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,737 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 7,959 | 58% | 13,620 | 47% | 17,100 | 35% | 23,022 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,664 | 54% | 17,740 | 45% | 21,300 | 34% | 28,458 |
| Sea Beach | 8 Av | 59 St | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 4,508 | 56% | 8,000 | 46% | 9,800 | 36% | 12,684 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,973 | 50% | 8,000 | 41% | 9,800 | 31% | 12,684 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 5,036 | 52% | 9,700 | 46% | 11,000 | 35% | 14,500 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,362 | 44% | 10,000 | 40% | 11,000 | 30% | 14,500 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 5,384 | 45% | 11,880 | 45% | 11,880 | 34% | 15,660 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 3,592 | 30% | 11,880 | 30% | 11,880 | 23% | 15,660 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,942 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,097 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,802 | 48% | 10,000 | 44% | 11,000 | 33% | 14,500 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,746 | 49% | 7,600 | 43% | 8,800 | 32% | 11,600 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,501 | 54% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,495 | 47% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,992 | 54% | 9,200 | 43% | 11,600 | 31% | 16,200 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,916 | 49% | 8,050 | 39% | 10,150 | 28% | 14,175 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,474 | 54% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,282 | 45% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,967 | 54% | 7,360 | 43% | 9,280 | 32% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 9:00 AM to 10:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,934 | 46% | 6,440 | 36% | 8,120 | 27% | 11,004 |
| Jamaica express | Myrtle Av | Marcy Av | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,483 | 54% | 2,760 | 43% | 3,480 | 31% | 4,716 |
| Jamaica express | Marcy Av | Myrtle Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 4,027 | 46% | 8,680 | 39% | 10,440 | 28% | 14,148 |
| Nassau St | Delancey St-Essex St | Bowery | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,902 | 49% | 10,000 | 42% | 11,600 | 31% | 15,720 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,289 | 45% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,545 | 53% | 6,720 | 42% | 8,400 | 33% | 10,872 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,602 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,753 | 47% | 16,400 | 41% | 18,700 | 31% | 24,650 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,072 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 8,153 | 52% | 15,640 | 41% | 19,720 | 31% | 26,724 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 7,635 | 49% | 15,640 | 39% | 19,720 | 29% | 26,724 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,612 | 90% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:15 PM to 4:15 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,244 | 64% | 3,500 | 29% | 7,700 | 22% | 10,150 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 449 | 50% | 900 | 41% | 1,100 | 31% | 1,450 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,707 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,996 | 44% | 4,500 | 36% | 5,500 | 28% | 7,250 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 6,370 | 48% | 13,146 | 38% | 16,576 | 28% | 23,013 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,414 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 7,597 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,149 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,156 | 44% | 16,400 | 38% | 18,700 | 29% | 24,650 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,170 | 38% | 16,400 | 33% | 18,700 | 25% | 24,650 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,646 | 100% | 1,650 | 38% | 4,350 | 28% | 5,895 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:15 PM to 5:15 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 4,883 | 34% | 14,350 | 31% | 15,950 | 23% | 21,615 |
| Dyre Av | Morris Park | E 180 St | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,481 | 46% | 5,400 | 38% | 6,600 | 29% | 8,700 |
| Dyre Av | E 180 St | Morris Park | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,870 | 35% | 5,400 | 28% | 6,600 | 21% | 8,700 |
| Nostrand Av | Sterling St | President St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 6,859 | 42% | 16,400 | 37% | 18,700 | 28% | 24,650 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 6,703 | 31% | 21,300 | 29% | 23,100 | 22% | 30,450 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,844 | 35% | 16,500 | 35% | 16,500 | 27% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,206 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,273 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,846 | 44% | 6,440 | 35% | 8,120 | 26% | 11,004 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 3,058 | 40% | 7,600 | 35% | 8,800 | 26% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,332 | 36% | 6,500 | 30% | 7,700 | 23% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,451 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,102 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| Concourse local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,928 | 42% | 6,900 | 34% | 8,700 | 24% | 12,150 |
| Concourse local | 145 St | 155 St | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,410 | 59% | 5,760 | 30% | 11,200 | 24% | 14,496 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,431 | 88% | 2,750 | 34% | 7,250 | 25% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,163 | 33% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,395 | 36% | 31,850 | 33% | 34,050 | 25% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,826 | 36% | 30,200 | 33% | 32,600 | 25% | 42,900 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 6:15 AM to 7:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,308 | 87% | 4,950 | 33% | 13,050 | 24% | 18,225 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,610 | 37% | 12,500 | 32% | 14,500 | 23% | 20,250 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,998 | 36% | 5,520 | 29% | 6,960 | 21% | 9,432 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,777 | 32% | 5,520 | 26% | 6,960 | 19% | 9,432 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 2,149 | 33% | 6,500 | 28% | 7,700 | 21% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,294 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,645 | 27% | 24,200 | 27% | 24,200 | 21% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:45 PM to 6:45 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 6 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 6,170 | 27% | 22,990 | 27% | 22,990 | 20% | 30,305 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 569 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 511 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,341 | 61% | 2,200 | 23% | 5,800 | 17% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,426 | 25% | 5,750 | 20% | 7,250 | 14% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,348 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,270 | 14% | 8,800 | 13% | 9,900 | 10% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,405 | 13% | 10,840 | 11% | 12,600 | 9% | 16,308 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 995 | 12% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 968 | 14% | 6,900 | 11% | 8,700 | 8% | 11,790 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 964 | 14% | 6,900 | 11% | 8,700 | 8% | 11,790 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,780 | 11% | 16,200 | 10% | 17,400 | 8% | 23,580 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,845 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 705 | 10% | 6,720 | 8% | 8,400 | 6% | 10,872 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 619 | 8% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 845 | 9% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:00 AM to 8:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 616 | 9% | 6,720 | 7% | 8,400 | 6% | 10,872 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 6:00 AM to 7:00 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 205 | 15% | 1,375 | 6% | 3,625 | 4% | 5,062 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 205 | 6% | 3,450 | 5% | 4,350 | 3% | 6,075 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 516 | 6% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 223 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,933 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 32,824 | 75% | 43,500 | 75% | 43,500 | 56% | 58,950 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 32,470 | 78% | 41,650 | 77% | 42,050 | 57% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,530 | 66% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 13 ![E](/src/mta_od_data/bullets/E.svg) | 27.0 | 27,084 | 71% | 37,950 | 69% | 39,150 | 51% | 53,055 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 24,799 | 60% | 41,650 | 59% | 42,050 | 44% | 56,985 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 24,542 | 59% | 41,650 | 58% | 42,050 | 43% | 56,985 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,813 | 94% | 24,360 | 94% | 24,360 | 69% | 33,012 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 22,600 | 54% | 41,650 | 54% | 42,050 | 40% | 56,985 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,741 | 89% | 24,360 | 89% | 24,360 | 66% | 33,012 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,188 | 87% | 24,360 | 87% | 24,360 | 64% | 33,012 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 20,613 | 82% | 25,200 | 78% | 26,400 | 59% | 34,800 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 19,880 | 95% | 20,880 | 95% | 20,880 | 70% | 28,296 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 19,278 | 73% | 26,500 | 70% | 27,500 | 53% | 36,250 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 19,049 | 97% | 19,720 | 97% | 19,720 | 71% | 26,724 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,794 | 62% | 30,487 | 58% | 32,388 | 42% | 45,073 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,638 | 61% | 30,487 | 58% | 32,388 | 41% | 45,073 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,181 | 65% | 27,996 | 61% | 29,626 | 44% | 41,238 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 17,989 | 64% | 27,996 | 61% | 29,626 | 44% | 41,238 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,711 | 71% | 24,800 | 63% | 28,000 | 49% | 36,240 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,641 | 84% | 20,880 | 84% | 20,880 | 62% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 17,554 | 60% | 29,037 | 57% | 30,938 | 41% | 43,048 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 17,243 | 65% | 26,500 | 63% | 27,500 | 48% | 36,250 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 17,240 | 81% | 21,300 | 75% | 23,100 | 57% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 17,197 | 86% | 20,100 | 78% | 22,000 | 59% | 29,000 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 17,037 | 39% | 43,500 | 39% | 43,500 | 29% | 58,950 |
| Canarsie | Lorimer St | Bedford Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 16,909 | 69% | 24,360 | 69% | 24,360 | 51% | 33,012 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,723 | 66% | 25,200 | 63% | 26,400 | 48% | 34,800 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 16,505 | 88% | 18,800 | 79% | 20,900 | 60% | 27,550 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,482 | 77% | 21,300 | 71% | 23,100 | 54% | 30,450 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,477 | 77% | 21,400 | 71% | 23,100 | 54% | 30,450 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,440 | 62% | 26,500 | 60% | 27,500 | 45% | 36,250 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 8:00 AM to 9:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 16,292 | 68% | 23,900 | 64% | 25,300 | 49% | 33,350 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 16,223 | 58% | 27,996 | 55% | 29,626 | 39% | 41,238 |
| Lexington Av express | Grand Central-42 St | 59 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,149 | 64% | 25,200 | 61% | 26,400 | 46% | 34,800 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 16,125 | 74% | 21,690 | 63% | 25,650 | 47% | 34,533 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 15,981 | 69% | 23,250 | 59% | 27,050 | 44% | 36,345 |
| Lexington Av express | 59 St | Grand Central-42 St | 7:30 AM to 8:30 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 15,884 | 60% | 26,500 | 58% | 27,500 | 44% | 36,250 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,845 | 52% | 30,250 | 52% | 30,250 | 40% | 39,875 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,603 | 62% | 25,200 | 59% | 26,400 | 45% | 34,800 |
| Broadway express | 14 St-Union Sq | Canal St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,553 | 72% | 21,680 | 62% | 25,200 | 48% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 15,553 | 67% | 23,240 | 58% | 26,600 | 45% | 34,428 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,542 | 78% | 20,000 | 71% | 22,000 | 54% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,476 | 49% | 31,460 | 49% | 31,460 | 37% | 41,470 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 15,470 | 66% | 23,560 | 58% | 26,680 | 43% | 36,156 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,343 | 72% | 21,400 | 66% | 23,100 | 50% | 30,450 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,321 | 76% | 20,120 | 64% | 23,800 | 50% | 30,804 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 15,312 | 37% | 41,650 | 36% | 42,050 | 27% | 56,985 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,299 | 71% | 21,680 | 61% | 25,200 | 47% | 32,616 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,208 | 60% | 25,200 | 58% | 26,400 | 44% | 34,800 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 15,174 | 73% | 20,790 | 63% | 24,070 | 47% | 32,619 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,165 | 48% | 31,460 | 48% | 31,460 | 37% | 41,470 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 15,150 | 76% | 19,900 | 75% | 20,300 | 55% | 27,510 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,115 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 15,105 | 70% | 21,690 | 59% | 25,650 | 44% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 15,027 | 52% | 29,040 | 52% | 29,040 | 39% | 38,280 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,896 | 69% | 21,690 | 58% | 25,650 | 43% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,858 | 69% | 21,690 | 58% | 25,650 | 43% | 34,533 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 14,853 | 63% | 23,630 | 55% | 27,150 | 40% | 36,771 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 14,809 | 63% | 23,340 | 55% | 27,100 | 41% | 36,558 |
| 4 Av express | 36 St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 14,746 | 63% | 23,240 | 55% | 26,600 | 43% | 34,428 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,667 | 45% | 32,670 | 45% | 32,670 | 34% | 43,065 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 14,561 | 41% | 35,090 | 41% | 35,090 | 31% | 46,255 |
| Canarsie | Graham Av | Lorimer St | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 14,525 | 60% | 24,360 | 60% | 24,360 | 44% | 33,012 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,518 | 59% | 24,800 | 52% | 28,000 | 40% | 36,240 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,482 | 72% | 20,040 | 60% | 24,200 | 45% | 32,508 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,433 | 46% | 31,460 | 46% | 31,460 | 35% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,395 | 72% | 20,040 | 59% | 24,200 | 44% | 32,508 |
| Broadway-7 Av express | Chambers St | 14 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 14,359 | 76% | 18,800 | 69% | 20,900 | 52% | 27,550 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,076 | 51% | 27,800 | 49% | 28,600 | 37% | 37,700 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 14,049 | 48% | 29,037 | 45% | 30,938 | 33% | 43,048 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 13,961 | 60% | 23,340 | 52% | 27,100 | 38% | 36,558 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,951 | 62% | 22,640 | 55% | 25,520 | 40% | 34,584 |
| Canarsie | Bedford Av | Lorimer St | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 13,938 | 67% | 20,880 | 67% | 20,880 | 49% | 28,296 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,915 | 55% | 25,410 | 55% | 25,410 | 42% | 33,495 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,915 | 55% | 25,410 | 55% | 25,410 | 42% | 33,495 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,837 | 55% | 25,200 | 52% | 26,400 | 40% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 13,790 | 42% | 32,670 | 42% | 32,670 | 32% | 43,065 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,789 | 64% | 21,690 | 54% | 25,650 | 40% | 34,533 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,734 | 63% | 21,710 | 54% | 25,230 | 40% | 34,191 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 13,641 | 42% | 32,670 | 42% | 32,670 | 32% | 43,065 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 13,616 | 59% | 23,200 | 59% | 23,200 | 42% | 32,400 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 13,207 | 46% | 28,580 | 43% | 30,740 | 32% | 41,658 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,141 | 58% | 22,640 | 51% | 25,520 | 38% | 34,584 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,129 | 61% | 21,690 | 51% | 25,650 | 38% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,988 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 12,930 | 52% | 24,880 | 46% | 27,840 | 34% | 37,728 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,870 | 39% | 32,670 | 39% | 32,670 | 30% | 43,065 |
| Broadway-7 Av express | 14 St | Chambers St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,858 | 64% | 20,100 | 58% | 22,000 | 44% | 29,000 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,777 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| Lexington Av express | 86 St | 125 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 12,739 | 53% | 23,900 | 50% | 25,300 | 38% | 33,350 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 12,695 | 45% | 27,996 | 43% | 29,626 | 31% | 41,238 |
| Canarsie | Grand St | Graham Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,677 | 52% | 24,360 | 52% | 24,360 | 38% | 33,012 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,637 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 12,609 | 43% | 29,110 | 41% | 31,030 | 30% | 42,051 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 12,582 | 42% | 30,250 | 42% | 30,250 | 32% | 39,875 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 12,574 | 37% | 33,880 | 37% | 33,880 | 28% | 44,660 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 12,571 | 57% | 22,000 | 57% | 22,000 | 43% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,527 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,514 | 58% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,492 | 58% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,474 | 77% | 16,200 | 72% | 17,400 | 53% | 23,580 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,472 | 57% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,444 | 62% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,338 | 57% | 21,780 | 48% | 25,700 | 36% | 34,746 |
| Canarsie | Montrose Av | Grand St | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,263 | 50% | 24,360 | 50% | 24,360 | 37% | 33,012 |
| Lexington Av local | 59 St | 51 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 12,198 | 55% | 22,000 | 55% | 22,000 | 42% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 12,194 | 36% | 33,880 | 36% | 33,880 | 27% | 44,660 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,185 | 39% | 31,460 | 39% | 31,460 | 29% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 12,059 | 40% | 30,250 | 40% | 30,250 | 30% | 39,875 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,034 | 58% | 20,900 | 58% | 20,900 | 44% | 27,550 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 12,031 | 55% | 21,750 | 55% | 21,750 | 40% | 30,375 |
| Eastern Pkwy express | Nevins St | Borough Hall | 8:15 AM to 9:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,016 | 48% | 25,200 | 46% | 26,400 | 35% | 34,800 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,958 | 47% | 25,200 | 45% | 26,400 | 34% | 34,800 |
| Broadway-7 Av express | 72 St | 96 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,940 | 60% | 20,000 | 54% | 22,000 | 41% | 29,000 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,934 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 11,828 | 45% | 26,500 | 43% | 27,500 | 33% | 36,250 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 11,805 | 60% | 19,720 | 60% | 19,720 | 44% | 26,724 |
| Canarsie | Morgan Av | Montrose Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 11,605 | 48% | 24,360 | 48% | 24,360 | 35% | 33,012 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 11,590 | 86% | 13,520 | 75% | 15,400 | 58% | 19,932 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,528 | 53% | 21,750 | 53% | 21,750 | 39% | 29,475 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 11,510 | 71% | 16,200 | 66% | 17,400 | 49% | 23,580 |
| Flushing local | 69 St | 61 St-Woodside | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,449 | 36% | 31,460 | 36% | 31,460 | 28% | 41,470 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,395 | 36% | 31,850 | 33% | 34,050 | 25% | 44,865 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,343 | 56% | 20,130 | 47% | 24,250 | 35% | 32,721 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,342 | 47% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 11,285 | 45% | 25,200 | 43% | 26,400 | 32% | 34,800 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 11,267 | 70% | 16,200 | 65% | 17,400 | 48% | 23,580 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,244 | 56% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 11,174 | 53% | 21,000 | 53% | 21,000 | 41% | 27,180 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 11,130 | 55% | 20,160 | 48% | 23,200 | 35% | 31,440 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,125 | 44% | 25,200 | 42% | 26,400 | 32% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 11,094 | 44% | 25,200 | 42% | 26,400 | 32% | 34,800 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 11,080 | 48% | 23,030 | 42% | 26,390 | 31% | 35,763 |
| Lexington Av local | Grand Central-42 St | 33 St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 11,078 | 53% | 20,900 | 53% | 20,900 | 40% | 27,550 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 11,063 | 53% | 20,880 | 53% | 20,880 | 39% | 28,296 |
| 53 St | 5 Av/53 St | 7 Av | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 11,063 | 51% | 21,750 | 51% | 21,750 | 38% | 29,475 |
| Fulton St express | Utica Av | Nostrand Av | 7:30 AM to 8:30 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 11,057 | 51% | 21,750 | 51% | 21,750 | 36% | 30,375 |
| Flushing local | 74 St-Broadway | 69 St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 11,036 | 34% | 32,670 | 34% | 32,670 | 26% | 43,065 |
| 53 St | 7 Av | 5 Av/53 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 11,031 | 51% | 21,750 | 51% | 21,750 | 37% | 29,475 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,006 | 47% | 23,340 | 41% | 27,100 | 30% | 36,558 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,874 | 47% | 23,030 | 41% | 26,390 | 30% | 35,763 |
| Canarsie | Jefferson St | Morgan Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 10,854 | 45% | 24,360 | 45% | 24,360 | 33% | 33,012 |
| 6 Av local | 14 St | 23 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 10,827 | 50% | 21,710 | 43% | 25,230 | 32% | 34,191 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,826 | 36% | 30,200 | 33% | 32,600 | 25% | 42,900 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 10,773 | 54% | 19,775 | 48% | 22,475 | 35% | 30,728 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 10,712 | 43% | 25,200 | 41% | 26,400 | 31% | 34,800 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 10,695 | 51% | 21,000 | 51% | 21,000 | 39% | 27,180 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,612 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 10,425 | 31% | 33,500 | 29% | 35,500 | 22% | 46,830 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 10,416 | 48% | 21,710 | 41% | 25,230 | 30% | 34,191 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 10,354 | 47% | 22,000 | 47% | 22,000 | 36% | 29,000 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) | 14.0 | 10,347 | 62% | 16,720 | 61% | 16,940 | 46% | 22,330 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,323 | 76% | 13,520 | 67% | 15,400 | 52% | 19,932 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 8:00 AM to 9:00 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 10,217 | 29% | 35,090 | 29% | 35,090 | 22% | 46,255 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 10,183 | 40% | 25,200 | 39% | 26,400 | 29% | 34,800 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 10,182 | 51% | 19,800 | 51% | 19,800 | 39% | 26,100 |
| Canarsie | 14 St-Union Sq | 6 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 10,069 | 41% | 24,360 | 41% | 24,360 | 30% | 33,012 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 10,027 | 53% | 18,800 | 48% | 20,900 | 36% | 27,550 |
| Canarsie | DeKalb Av | Jefferson St | 7:30 AM to 8:30 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 10,010 | 43% | 23,200 | 43% | 23,200 | 32% | 31,440 |
| Canarsie | Grand St | Montrose Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,003 | 51% | 19,720 | 51% | 19,720 | 37% | 26,724 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,956 | 74% | 13,520 | 65% | 15,400 | 50% | 19,932 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,954 | 60% | 16,500 | 60% | 16,500 | 46% | 21,750 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,942 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| 8 Av express | Chambers St | Canal St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,927 | 46% | 21,750 | 46% | 21,750 | 33% | 30,375 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 9,914 | 47% | 20,880 | 47% | 20,880 | 35% | 28,296 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,885 | 61% | 16,200 | 57% | 17,400 | 42% | 23,580 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,852 | 31% | 31,780 | 29% | 34,100 | 22% | 45,018 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,831 | 53% | 18,700 | 53% | 18,700 | 40% | 24,650 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 9,812 | 44% | 22,500 | 38% | 26,100 | 28% | 35,370 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,811 | 57% | 17,330 | 46% | 21,350 | 34% | 28,671 |
| Fulton St express | Nostrand Av | Utica Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,799 | 45% | 21,750 | 45% | 21,750 | 32% | 30,375 |
| Astoria | Broadway | 36 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 9,789 | 47% | 21,000 | 47% | 21,000 | 36% | 27,180 |
| Lexington Av local | 51 St | 59 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,788 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,757 | 59% | 16,500 | 59% | 16,500 | 45% | 21,750 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 9,749 | 46% | 21,300 | 42% | 23,100 | 32% | 30,450 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,744 | 68% | 14,350 | 61% | 15,950 | 45% | 21,615 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,709 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,664 | 54% | 17,740 | 45% | 21,300 | 34% | 28,458 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,646 | 60% | 16,200 | 55% | 17,400 | 41% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,602 | 67% | 14,350 | 60% | 15,950 | 44% | 21,615 |
| Lexington Av local | 33 St | Grand Central-42 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,526 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 9,524 | 50% | 18,890 | 42% | 22,750 | 31% | 30,483 |
| Fulton St express | Broadway Junction | Utica Av | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,455 | 43% | 21,750 | 43% | 21,750 | 31% | 30,375 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,448 | 34% | 27,996 | 32% | 29,626 | 23% | 40,338 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,395 | 47% | 20,000 | 43% | 22,000 | 32% | 29,000 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 9,335 | 61% | 15,290 | 59% | 15,730 | 45% | 20,735 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 9,323 | 53% | 17,600 | 47% | 19,800 | 36% | 26,100 |
| Canarsie | Montrose Av | Morgan Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,297 | 47% | 19,720 | 47% | 19,720 | 35% | 26,724 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 9,279 | 33% | 28,480 | 30% | 31,200 | 23% | 41,088 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,258 | 56% | 16,500 | 56% | 16,500 | 43% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,236 | 52% | 17,740 | 43% | 21,300 | 32% | 28,458 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 5:15 PM to 6:15 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 9,206 | 39% | 23,900 | 36% | 25,300 | 28% | 33,350 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 9,149 | 52% | 17,600 | 46% | 19,800 | 35% | 26,100 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,125 | 49% | 18,700 | 49% | 18,700 | 37% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,115 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| 8 Av express | Canal St | Chambers St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,109 | 42% | 21,750 | 42% | 21,750 | 30% | 30,375 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 9,092 | 51% | 17,920 | 44% | 20,880 | 32% | 28,296 |
| Broadway local | 57 St-7 Av | 49 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,060 | 28% | 31,850 | 27% | 34,050 | 20% | 44,865 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 9,057 | 43% | 21,000 | 43% | 21,000 | 33% | 27,180 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,052 | 56% | 16,200 | 52% | 17,400 | 38% | 23,580 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 9,049 | 46% | 19,800 | 46% | 19,800 | 35% | 26,100 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,041 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,039 | 32% | 27,996 | 31% | 29,626 | 22% | 40,338 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,001 | 67% | 13,520 | 58% | 15,400 | 45% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,939 | 75% | 11,960 | 64% | 14,000 | 49% | 18,120 |
| Culver local | Smith-9 Sts | Carroll St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,920 | 44% | 20,225 | 40% | 22,475 | 29% | 30,668 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 5:30 PM to 6:30 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 8,916 | 37% | 23,900 | 35% | 25,300 | 27% | 33,350 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 8,906 | 51% | 17,560 | 49% | 18,200 | 38% | 23,556 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,876 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,873 | 50% | 17,600 | 45% | 19,800 | 34% | 26,100 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 8,856 | 38% | 23,200 | 38% | 23,200 | 27% | 32,400 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,850 | 64% | 13,900 | 62% | 14,300 | 47% | 18,850 |
| 8 Av local | 50 St | 42 St-PABT | 5:00 PM to 6:00 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 8,794 | 36% | 24,296 | 33% | 26,726 | 24% | 36,408 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,794 | 40% | 21,750 | 40% | 21,750 | 29% | 30,375 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,681 | 44% | 19,800 | 44% | 19,800 | 33% | 26,100 |
| Fulton St express | Utica Av | Broadway Junction | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 8,671 | 37% | 23,200 | 37% | 23,200 | 27% | 32,400 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,647 | 44% | 19,800 | 44% | 19,800 | 33% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 8,635 | 33% | 26,500 | 31% | 27,500 | 24% | 36,250 |
| Lexington Av local | 28 St | 23 St-Baruch College | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,627 | 41% | 20,900 | 41% | 20,900 | 31% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,626 | 49% | 17,600 | 44% | 19,800 | 33% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 8,623 | 34% | 25,200 | 33% | 26,400 | 25% | 34,800 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,620 | 45% | 18,950 | 40% | 21,750 | 29% | 29,715 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 8,576 | 33% | 26,146 | 30% | 28,176 | 22% | 38,373 |
| Canarsie | Morgan Av | Jefferson St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,572 | 43% | 19,720 | 43% | 19,720 | 32% | 26,724 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,550 | 60% | 14,350 | 54% | 15,950 | 40% | 21,615 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 8,543 | 30% | 28,480 | 27% | 31,200 | 21% | 41,088 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,536 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 8,526 | 40% | 21,300 | 37% | 23,100 | 28% | 30,450 |
| Eastern Pkwy express | Borough Hall | Nevins St | 5:15 PM to 6:15 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 8,512 | 32% | 26,500 | 31% | 27,500 | 23% | 36,250 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,507 | 28% | 30,200 | 26% | 32,600 | 20% | 42,900 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 7:00 AM to 8:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 8,502 | 39% | 21,750 | 39% | 21,750 | 29% | 29,475 |
| Lexington Av local | 68 St-Hunter College | 77 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,485 | 41% | 20,900 | 41% | 20,900 | 31% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,479 | 43% | 19,800 | 43% | 19,800 | 32% | 26,100 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 6:00 PM to 7:00 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 8,398 | 47% | 18,050 | 45% | 18,850 | 33% | 25,545 |
| 8 Av express | 145 St | 125 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,394 | 67% | 12,500 | 58% | 14,500 | 41% | 20,250 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,380 | 51% | 16,500 | 51% | 16,500 | 39% | 21,750 |
| 53 St | 7 Av | 50 St | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 8,363 | 38% | 21,750 | 38% | 21,750 | 28% | 29,475 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,313 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 8,291 | 34% | 24,360 | 34% | 24,360 | 25% | 33,012 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 8:15 AM to 9:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,287 | 66% | 12,500 | 57% | 14,500 | 41% | 20,250 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,271 | 44% | 18,700 | 44% | 18,700 | 34% | 24,650 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 8,242 | 59% | 13,860 | 57% | 14,520 | 43% | 19,140 |
| Broadway local | 49 St | Times Sq-42 St | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,237 | 26% | 31,850 | 24% | 34,050 | 18% | 44,865 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,233 | 38% | 21,750 | 38% | 21,750 | 27% | 30,375 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,207 | 41% | 19,800 | 41% | 19,800 | 31% | 26,100 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,187 | 39% | 20,900 | 39% | 20,900 | 30% | 27,550 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,183 | 46% | 17,600 | 41% | 19,800 | 31% | 26,100 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,175 | 41% | 19,800 | 41% | 19,800 | 31% | 26,100 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 8,155 | 48% | 17,100 | 40% | 20,300 | 29% | 27,750 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,070 | 41% | 19,800 | 41% | 19,800 | 31% | 26,100 |
| Lexington Av local | 23 St-Baruch College | 28 St | 8:15 AM to 9:15 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,064 | 39% | 20,900 | 39% | 20,900 | 29% | 27,550 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,056 | 46% | 17,600 | 41% | 19,800 | 31% | 26,100 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 8,047 | 44% | 18,150 | 44% | 18,150 | 34% | 23,925 |
| Broadway-7 Av local | 79 St | 72 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,019 | 41% | 19,800 | 41% | 19,800 | 31% | 26,100 |
| Broadway-7 Av local | 72 St | 79 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,019 | 49% | 16,500 | 49% | 16,500 | 37% | 21,750 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 8,005 | 28% | 28,480 | 26% | 31,200 | 19% | 41,088 |
| SAS Phase 1 | 86 St | 72 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,001 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,998 | 38% | 20,900 | 38% | 20,900 | 29% | 27,550 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 7,989 | 74% | 10,840 | 63% | 12,600 | 49% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,987 | 48% | 16,500 | 48% | 16,500 | 37% | 21,750 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,981 | 45% | 17,600 | 40% | 19,800 | 31% | 26,100 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,979 | 64% | 12,500 | 55% | 14,500 | 39% | 20,250 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,967 | 38% | 20,800 | 34% | 23,200 | 25% | 31,680 |
| Astoria | 36 Av | Broadway | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,961 | 41% | 19,280 | 41% | 19,600 | 31% | 25,368 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,941 | 48% | 16,500 | 48% | 16,500 | 37% | 21,750 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,914 | 29% | 27,187 | 27% | 29,488 | 20% | 40,183 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 7,894 | 40% | 19,900 | 39% | 20,300 | 29% | 27,510 |
| Canarsie | Jefferson St | DeKalb Av | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,877 | 40% | 19,720 | 40% | 19,720 | 29% | 26,724 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,850 | 94% | 8,360 | 81% | 9,680 | 62% | 12,760 |
| 8 Av local | 14 St | 23 St | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 7,844 | 30% | 26,146 | 28% | 28,176 | 20% | 38,373 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,843 | 28% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 7,798 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| 4 Av express | 59 St | 36 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,798 | 63% | 12,400 | 56% | 14,000 | 43% | 18,120 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,770 | 65% | 11,960 | 56% | 14,000 | 43% | 18,120 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,770 | 36% | 21,300 | 34% | 23,100 | 26% | 30,450 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,757 | 41% | 18,800 | 37% | 20,900 | 28% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,747 | 47% | 16,500 | 41% | 18,700 | 31% | 24,650 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 7,739 | 47% | 16,560 | 37% | 20,880 | 27% | 28,296 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,737 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 5:15 PM to 6:15 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 7,737 | 39% | 19,900 | 38% | 20,300 | 27% | 28,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,710 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,709 | 55% | 13,900 | 54% | 14,300 | 41% | 18,850 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,706 | 55% | 13,900 | 54% | 14,300 | 41% | 18,850 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,676 | 35% | 22,000 | 35% | 22,000 | 26% | 29,000 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 7,614 | 41% | 18,800 | 36% | 20,900 | 28% | 27,550 |
| 8 Av express | 168 St | 145 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,607 | 61% | 12,500 | 52% | 14,500 | 38% | 20,250 |
| Broadway-7 Av local | 79 St | 86 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 7,571 | 43% | 17,600 | 43% | 17,600 | 33% | 23,200 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,543 | 60% | 12,500 | 52% | 14,500 | 38% | 19,650 |
| 8 Av express | 14 St | 34 St-Penn Station | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,509 | 32% | 23,200 | 32% | 23,200 | 23% | 32,400 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,507 | 52% | 14,350 | 47% | 15,950 | 35% | 21,615 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 7,489 | 52% | 14,350 | 47% | 15,950 | 34% | 22,275 |
| Astoria | 30 Av | Broadway | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,475 | 36% | 21,000 | 36% | 21,000 | 28% | 27,180 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 18.0 | 7,444 | 37% | 19,860 | 31% | 23,780 | 23% | 32,226 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,438 | 42% | 17,600 | 38% | 19,800 | 28% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 7,433 | 42% | 17,600 | 42% | 17,600 | 32% | 23,200 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 4:00 PM to 5:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 7,382 | 76% | 9,680 | 68% | 10,890 | 51% | 14,355 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 5:30 AM to 6:30 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,380 | 103% | 7,150 | 47% | 15,730 | 36% | 20,735 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,359 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| Broadway-7 Av local | 28 St | 23 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,359 | 37% | 19,800 | 37% | 19,800 | 28% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,352 | 34% | 21,400 | 32% | 23,100 | 24% | 30,450 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,325 | 88% | 8,360 | 76% | 9,680 | 57% | 12,760 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,300 | 31% | 23,200 | 31% | 23,200 | 23% | 32,400 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 7,207 | 38% | 18,850 | 32% | 22,850 | 24% | 30,369 |
| 4 Av local | Union St | Atlantic Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,186 | 57% | 12,500 | 50% | 14,500 | 37% | 19,650 |
| 8 Av express | 125 St | 145 St | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,182 | 57% | 12,500 | 50% | 14,500 | 35% | 20,250 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,166 | 66% | 10,850 | 55% | 13,050 | 39% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,145 | 43% | 16,500 | 43% | 16,500 | 33% | 21,750 |
| Queens Blvd local | Steinway St | 36 St | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 7,115 | 32% | 22,500 | 27% | 26,100 | 20% | 35,370 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,097 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 7,096 | 46% | 15,337 | 37% | 19,338 | 26% | 26,848 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,072 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| 8 Av local | 23 St | 14 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,070 | 25% | 27,996 | 24% | 29,626 | 18% | 40,338 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,060 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,030 | 43% | 16,500 | 43% | 16,500 | 32% | 21,750 |
| Broadway-7 Av local | 86 St | 79 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,030 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 7:45 AM to 8:45 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 7,020 | 32% | 21,750 | 32% | 21,750 | 24% | 29,475 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 6,998 | 62% | 11,300 | 58% | 12,100 | 44% | 15,950 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,983 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| Fulton St express | Euclid Av | Broadway Junction | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,946 | 32% | 21,750 | 32% | 21,750 | 23% | 30,375 |
| Lexington Av local | 110 St | 103 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,945 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Brighton express | Newkirk Plaza | Church Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,941 | 56% | 12,500 | 48% | 14,500 | 34% | 20,250 |
| Lexington Av local | 77 St | 86 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,929 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,914 | 36% | 18,950 | 32% | 21,750 | 23% | 29,715 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,902 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| Culver local | Carroll St | Smith-9 Sts | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,898 | 38% | 18,375 | 33% | 21,025 | 24% | 28,702 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,870 | 42% | 16,400 | 37% | 18,700 | 28% | 24,650 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,870 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,863 | 75% | 9,200 | 59% | 11,600 | 42% | 16,200 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,823 | 34% | 20,000 | 31% | 22,000 | 24% | 29,000 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,804 | 45% | 15,200 | 44% | 15,400 | 34% | 20,300 |
| Nostrand Av | Winthrop St | Sterling St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,780 | 36% | 18,800 | 32% | 20,900 | 25% | 27,550 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,753 | 54% | 12,400 | 48% | 14,000 | 37% | 18,120 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,746 | 29% | 23,200 | 29% | 23,200 | 21% | 32,400 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 6,741 | 34% | 19,720 | 34% | 19,720 | 25% | 26,724 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,736 | 54% | 12,500 | 46% | 14,500 | 34% | 19,650 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 6,703 | 31% | 21,300 | 29% | 23,100 | 22% | 30,450 |
| Lexington Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,702 | 32% | 20,900 | 32% | 20,900 | 24% | 27,550 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,678 | 33% | 20,100 | 30% | 22,000 | 23% | 29,000 |
| Jerome Av local | 170 St | 167 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,646 | 48% | 13,900 | 46% | 14,300 | 35% | 18,850 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,645 | 27% | 24,200 | 27% | 24,200 | 21% | 31,900 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,599 | 30% | 21,750 | 30% | 21,750 | 22% | 29,475 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 8:15 AM to 9:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,565 | 23% | 27,996 | 22% | 29,626 | 16% | 40,338 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,551 | 37% | 17,600 | 37% | 17,600 | 28% | 23,200 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 6,543 | 32% | 20,500 | 27% | 24,300 | 20% | 32,334 |
| Broadway-7 Av local | 23 St | 18 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,538 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 6,528 | 33% | 19,900 | 32% | 20,300 | 24% | 27,510 |
| 8 Av local | 81 St | 72 St | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,524 | 43% | 15,337 | 34% | 19,338 | 24% | 26,848 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 6,505 | 25% | 26,146 | 23% | 28,176 | 17% | 38,373 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 6,498 | 65% | 10,000 | 59% | 11,000 | 45% | 14,500 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 6,489 | 33% | 19,530 | 28% | 23,490 | 20% | 31,833 |
| Lexington Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,487 | 31% | 20,900 | 31% | 20,900 | 24% | 27,550 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,467 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,448 | 74% | 8,680 | 62% | 10,440 | 46% | 14,148 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,414 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,407 | 36% | 17,600 | 36% | 17,600 | 28% | 23,200 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,390 | 32% | 20,000 | 29% | 22,000 | 22% | 29,000 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,385 | 42% | 15,290 | 41% | 15,730 | 31% | 20,735 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,335 | 32% | 20,000 | 29% | 22,000 | 22% | 29,000 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,334 | 45% | 14,100 | 38% | 16,500 | 29% | 21,750 |
| Queens Blvd local | 36 St | Steinway St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 6,333 | 35% | 17,880 | 29% | 22,040 | 21% | 29,868 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,297 | 26% | 24,200 | 26% | 24,200 | 20% | 31,900 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,271 | 52% | 12,100 | 44% | 14,300 | 33% | 18,850 |
| Queens Blvd local | 46 St | Steinway St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 6,254 | 30% | 20,850 | 25% | 24,650 | 19% | 33,405 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 6,246 | 26% | 24,296 | 23% | 26,726 | 17% | 36,408 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,243 | 38% | 16,500 | 38% | 16,500 | 29% | 21,750 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,240 | 75% | 8,360 | 64% | 9,680 | 49% | 12,760 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 6,240 | 35% | 18,050 | 33% | 18,850 | 24% | 25,545 |
| Broadway local | 23 St | 28 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,227 | 36% | 17,200 | 29% | 21,400 | 22% | 28,404 |
| Brighton express | Prospect Park | Church Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,225 | 57% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 8:15 AM to 9:15 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,214 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 6,199 | 57% | 10,840 | 49% | 12,600 | 38% | 16,308 |
| Lexington Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,180 | 30% | 20,900 | 30% | 20,900 | 22% | 27,550 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 6,176 | 38% | 16,200 | 35% | 17,400 | 26% | 23,580 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,160 | 44% | 13,900 | 43% | 14,300 | 33% | 18,850 |
| Broadway-7 Av local | 23 St | 28 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,158 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 6,158 | 54% | 11,300 | 51% | 12,100 | 39% | 15,950 |
| Lexington Av local | 96 St | 103 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,157 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| Astoria | Broadway | 30 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,129 | 32% | 19,280 | 31% | 19,600 | 24% | 25,368 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,101 | 49% | 12,400 | 44% | 14,000 | 34% | 18,120 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,096 | 44% | 13,900 | 43% | 14,300 | 32% | 18,850 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 6,094 | 19% | 31,460 | 19% | 31,460 | 15% | 41,470 |
| Fulton St express | Broadway Junction | Euclid Av | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,075 | 26% | 23,200 | 26% | 23,200 | 19% | 32,400 |
| 8 Av express | 145 St | 168 St | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,073 | 56% | 10,850 | 47% | 13,050 | 33% | 18,225 |
| SAS Phase 1 | 72 St | 86 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,036 | 50% | 11,960 | 43% | 14,000 | 33% | 18,120 |
| 4 Av local | 4 Av-9 St | Union St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,007 | 48% | 12,500 | 41% | 14,500 | 31% | 19,650 |
| White Plains Rd local | Prospect Av | Intervale Av | 3:15 PM to 4:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,971 | 75% | 8,000 | 34% | 17,600 | 26% | 23,200 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,969 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,969 | 30% | 19,900 | 29% | 20,300 | 22% | 27,510 |
| Jamaica local | Hewes St | Marcy Av | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 5,968 | 60% | 10,000 | 51% | 11,600 | 38% | 15,720 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,966 | 48% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Broadway-7 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,959 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,947 | 26% | 23,200 | 26% | 23,200 | 18% | 32,400 |
| Broadway-7 Av local | 86 St | 96 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,915 | 36% | 16,500 | 36% | 16,500 | 27% | 21,750 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,908 | 31% | 18,950 | 27% | 21,750 | 20% | 29,715 |
| Broadway-7 Av local | 18 St | 14 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,905 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 8:15 AM to 9:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 5,898 | 18% | 32,670 | 18% | 32,670 | 14% | 43,065 |
| 8 Av local | 86 St | 81 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,896 | 41% | 14,296 | 33% | 18,026 | 24% | 25,038 |
| Lexington Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,896 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,891 | 33% | 17,600 | 33% | 17,600 | 25% | 23,200 |
| 4 Av local | Atlantic Av | Union St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,890 | 47% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 3:30 PM to 4:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,872 | 52% | 11,300 | 49% | 12,100 | 37% | 15,950 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,863 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| Queens Blvd local | Steinway St | 46 St | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,844 | 71% | 8,250 | 27% | 21,750 | 20% | 29,475 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,844 | 35% | 16,500 | 35% | 16,500 | 27% | 21,750 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 5,843 | 30% | 19,720 | 30% | 19,720 | 22% | 26,724 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,830 | 47% | 12,500 | 40% | 14,500 | 30% | 19,650 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,810 | 36% | 16,200 | 33% | 17,400 | 25% | 23,580 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,805 | 47% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,800 | 21% | 27,996 | 20% | 29,626 | 14% | 40,338 |
| Broadway-7 Av local | Houston St | Canal St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,778 | 29% | 19,800 | 29% | 19,800 | 22% | 26,100 |
| Nostrand Av | Church Av | Winthrop St | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 5,769 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Broadway local | 23 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,752 | 30% | 19,220 | 25% | 22,900 | 19% | 30,522 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 7:30 AM to 8:30 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,732 | 46% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| 4 Av local | Prospect Av | 4 Av-9 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 5,731 | 48% | 11,970 | 40% | 14,450 | 29% | 19,497 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,730 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,729 | 46% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 5,717 | 34% | 16,720 | 34% | 16,940 | 26% | 22,330 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,707 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Flushing express | Junction Blvd | Mets-Willets Point | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 5,697 | 37% | 15,290 | 36% | 15,730 | 27% | 20,735 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,684 | 33% | 17,100 | 28% | 20,300 | 20% | 27,750 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,680 | 32% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Brighton local | Church Av | Parkside Av | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,677 | 46% | 12,400 | 41% | 14,000 | 31% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,666 | 79% | 7,200 | 40% | 14,000 | 31% | 18,120 |
| Nostrand Av | Sterling St | Winthrop St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 5,666 | 28% | 20,000 | 26% | 22,000 | 20% | 29,000 |
| Flushing local | 61 St-Woodside | 69 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,645 | 68% | 8,360 | 58% | 9,680 | 44% | 12,760 |
| Flushing local | 69 St | 74 St-Broadway | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,645 | 68% | 8,360 | 58% | 9,680 | 44% | 12,760 |
| Sea Beach | 8 Av | 59 St | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,612 | 45% | 12,400 | 40% | 14,000 | 31% | 18,120 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,610 | 30% | 18,700 | 30% | 18,700 | 23% | 24,650 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,603 | 45% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| Queens Blvd local | 46 St | Northern Blvd | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,602 | 68% | 8,250 | 26% | 21,750 | 19% | 29,475 |
| Broadway local | 28 St | 23 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 5,593 | 27% | 20,500 | 23% | 24,300 | 17% | 32,334 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,546 | 64% | 8,680 | 53% | 10,440 | 39% | 14,148 |
| 4 Av local | 45 St | 36 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,544 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| Broadway-7 Av local | 18 St | 23 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,537 | 34% | 16,500 | 34% | 16,500 | 25% | 21,750 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,525 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Brighton express | Kings Hwy | Newkirk Plaza | 7:15 AM to 8:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,508 | 51% | 10,850 | 42% | 13,050 | 30% | 18,225 |
| White Plains Rd local | Intervale Av | Simpson St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,502 | 42% | 13,000 | 36% | 15,400 | 27% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,497 | 36% | 15,200 | 36% | 15,400 | 27% | 20,300 |
| Queens Blvd local | Northern Blvd | 65 St | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,496 | 67% | 8,250 | 25% | 21,750 | 19% | 29,475 |
| Lexington Av local | Bleecker St | Astor Pl | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,485 | 26% | 20,900 | 26% | 20,900 | 20% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,467 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,459 | 63% | 8,680 | 52% | 10,440 | 39% | 14,148 |
| Queens Blvd local | Northern Blvd | 46 St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 5,453 | 26% | 20,850 | 22% | 24,650 | 16% | 33,405 |
| Brighton express | Church Av | Newkirk Plaza | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,450 | 50% | 10,850 | 42% | 13,050 | 30% | 18,225 |
| Jerome Av local | 167 St | 170 St | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,417 | 48% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 5,412 | 43% | 12,540 | 43% | 12,540 | 33% | 16,530 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,373 | 65% | 8,250 | 25% | 21,750 | 18% | 29,475 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,370 | 43% | 12,400 | 38% | 14,000 | 30% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,368 | 35% | 15,200 | 35% | 15,400 | 26% | 20,300 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,366 | 62% | 8,680 | 51% | 10,440 | 38% | 14,148 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,363 | 30% | 18,050 | 28% | 18,850 | 21% | 25,545 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 5:30 PM to 6:30 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,318 | 28% | 18,900 | 25% | 20,900 | 19% | 27,550 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,307 | 42% | 12,500 | 37% | 14,500 | 26% | 20,250 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,306 | 27% | 20,000 | 24% | 22,000 | 18% | 29,000 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 5,303 | 41% | 12,960 | 38% | 13,920 | 28% | 18,864 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,262 | 49% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| Lexington Av local | 110 St | 116 St | 5:00 PM to 6:00 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,260 | 25% | 20,900 | 25% | 20,900 | 19% | 27,550 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 5,260 | 46% | 11,480 | 41% | 12,760 | 30% | 17,292 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 5,249 | 23% | 22,500 | 20% | 26,100 | 15% | 35,370 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,247 | 63% | 8,360 | 54% | 9,680 | 41% | 12,760 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,243 | 71% | 7,360 | 57% | 9,280 | 42% | 12,576 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,236 | 46% | 11,300 | 43% | 12,100 | 33% | 15,950 |
| Canarsie | 6 Av | 8 Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 5,226 | 21% | 24,360 | 21% | 24,360 | 16% | 33,012 |
| 8 Av local | 72 St | 81 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 5,214 | 40% | 13,146 | 31% | 16,576 | 23% | 23,013 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,206 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,200 | 42% | 12,400 | 37% | 14,000 | 29% | 18,120 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,187 | 60% | 8,680 | 50% | 10,440 | 37% | 14,148 |
| White Plains Rd local | Freeman St | 174 St | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,185 | 37% | 14,100 | 31% | 16,500 | 24% | 21,750 |
| Broadway-7 Av local | 14 St | 18 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,173 | 31% | 16,500 | 31% | 16,500 | 24% | 21,750 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 5,164 | 26% | 19,900 | 25% | 20,300 | 18% | 28,350 |
| Broadway local | 14 St-Union Sq | 23 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,158 | 29% | 17,570 | 24% | 21,450 | 18% | 28,557 |
| White Plains Rd local | Simpson St | Freeman St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,149 | 40% | 13,000 | 33% | 15,400 | 25% | 20,300 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,147 | 26% | 19,900 | 25% | 20,300 | 19% | 27,510 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,137 | 59% | 8,680 | 49% | 10,440 | 36% | 14,148 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,135 | 64% | 8,000 | 29% | 17,600 | 22% | 23,200 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,124 | 47% | 10,840 | 41% | 12,600 | 31% | 16,308 |
| 4 Av local | 25 St | Prospect Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,071 | 41% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,043 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Nassau St | Bowery | Canal St | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 5,043 | 39% | 12,960 | 36% | 13,920 | 27% | 18,864 |
| Jerome Av local | Burnside Av | 176 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,030 | 36% | 13,900 | 35% | 14,300 | 27% | 18,850 |
| 4 Av local | Union St | 4 Av-9 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,028 | 46% | 10,850 | 39% | 13,050 | 28% | 17,685 |
| 8 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,004 | 35% | 14,296 | 28% | 18,026 | 20% | 25,038 |
| Brighton local | Parkside Av | Church Av | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,990 | 69% | 7,200 | 36% | 14,000 | 28% | 18,120 |
| Canarsie | 8 Av | 6 Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,985 | 25% | 19,720 | 25% | 19,720 | 19% | 26,724 |
| Queens Blvd local | 65 St | Northern Blvd | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,965 | 23% | 21,180 | 20% | 24,940 | 15% | 33,798 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,931 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| Broadway-7 Av local | Canal St | Franklin St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,928 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,926 | 68% | 7,287 | 54% | 9,188 | 39% | 12,673 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,925 | 25% | 19,900 | 24% | 20,300 | 17% | 28,350 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,923 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| Lexington Av local | Astor Pl | Bleecker St | 5:00 PM to 6:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 4,918 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| Astoria | Astoria Blvd | 30 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,917 | 23% | 21,000 | 23% | 21,000 | 18% | 27,180 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,915 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,902 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,897 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Canarsie | Wilson Av | Halsey St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,888 | 26% | 18,560 | 26% | 18,560 | 19% | 25,152 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,881 | 43% | 11,480 | 38% | 12,760 | 28% | 17,292 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,878 | 26% | 18,950 | 22% | 21,750 | 16% | 29,715 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,867 | 20% | 24,296 | 18% | 26,726 | 13% | 36,408 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,854 | 42% | 11,480 | 38% | 12,760 | 28% | 17,292 |
| Lexington Av local | 116 St | 125 St | 4:30 PM to 5:30 PM | 9 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 17.0 | 4,838 | 26% | 18,700 | 26% | 18,700 | 20% | 24,650 |
| Jerome Av local | 170 St | Mt Eden Av | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,826 | 43% | 11,300 | 40% | 12,100 | 30% | 15,950 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,823 | 26% | 18,850 | 21% | 22,850 | 16% | 30,369 |
| Nostrand Av | Winthrop St | Church Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 4,783 | 24% | 20,000 | 22% | 22,000 | 16% | 29,000 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,779 | 63% | 7,600 | 54% | 8,800 | 41% | 11,600 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 4,776 | 34% | 14,100 | 29% | 16,500 | 22% | 21,750 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,753 | 24% | 19,720 | 24% | 19,720 | 18% | 26,724 |
| 4 Av local | 36 St | 45 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,751 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,750 | 44% | 10,840 | 38% | 12,600 | 29% | 16,308 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:45 PM to 6:45 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 4,748 | 38% | 12,500 | 33% | 14,500 | 23% | 20,250 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,740 | 44% | 10,850 | 36% | 13,050 | 27% | 17,685 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 7:15 AM to 8:15 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,738 | 36% | 13,100 | 33% | 14,300 | 25% | 18,850 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,720 | 65% | 7,287 | 51% | 9,188 | 37% | 12,673 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,712 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,712 | 22% | 21,180 | 19% | 24,940 | 14% | 33,798 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,711 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| 4 Av local | 36 St | 25 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,706 | 39% | 11,970 | 33% | 14,450 | 24% | 19,497 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:45 PM to 6:45 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,675 | 27% | 17,600 | 27% | 17,600 | 20% | 23,200 |
| Sea Beach | 59 St | 8 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,675 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| 8 Av local | 81 St | 86 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,668 | 36% | 13,146 | 28% | 16,576 | 20% | 23,013 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,654 | 26% | 17,600 | 24% | 19,800 | 18% | 26,100 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,641 | 101% | 4,600 | 80% | 5,800 | 57% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,637 | 33% | 13,900 | 32% | 14,300 | 25% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,630 | 37% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,628 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,623 | 25% | 18,850 | 20% | 22,850 | 15% | 30,369 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,623 | 53% | 8,680 | 44% | 10,440 | 33% | 14,148 |
| Jamaica local | Gates Av | Kosciuszko St | 7:45 AM to 8:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,619 | 36% | 12,960 | 33% | 13,920 | 24% | 18,864 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,618 | 46% | 10,000 | 42% | 11,000 | 32% | 14,500 |
| Pelham express | Parkchester | Hunts Point Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,603 | 41% | 11,300 | 38% | 12,100 | 29% | 15,950 |
| Broadway-7 Av local | Canal St | Houston St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,597 | 28% | 16,500 | 28% | 16,500 | 21% | 21,750 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:00 AM to 8:00 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,592 | 21% | 21,750 | 21% | 21,750 | 15% | 30,375 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,582 | 46% | 10,000 | 39% | 11,600 | 29% | 15,720 |
| White Plains Rd local | Prospect Av | Jackson Av | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,579 | 37% | 12,400 | 32% | 14,300 | 24% | 18,850 |
| White Plains Rd local | Simpson St | Intervale Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,574 | 30% | 15,300 | 26% | 17,600 | 20% | 23,200 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,571 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,556 | 40% | 11,300 | 38% | 12,100 | 29% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,555 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Nostrand Av | Beverly Rd | Church Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 4,541 | 24% | 18,800 | 22% | 20,900 | 16% | 27,550 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,519 | 36% | 12,400 | 32% | 14,000 | 25% | 18,120 |
| 4 Av local | 53 St | 45 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,488 | 37% | 11,970 | 31% | 14,450 | 23% | 19,497 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,484 | 21% | 21,750 | 21% | 21,750 | 15% | 30,375 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,481 | 39% | 11,480 | 35% | 12,760 | 26% | 17,292 |
| 4 Av local | Prospect Av | 25 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,463 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Crosstown | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,461 | 97% | 4,600 | 77% | 5,800 | 55% | 8,100 |
| 8 Av express | 145 St | 125 St | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,457 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| 8 Av local | 103 St | 96 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,452 | 31% | 14,296 | 25% | 18,026 | 18% | 25,038 |
| Brighton local | Beverley Rd | Church Av | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,431 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,424 | 60% | 7,360 | 48% | 9,280 | 35% | 12,576 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 4,422 | 23% | 19,530 | 19% | 23,490 | 14% | 31,833 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,421 | 25% | 17,600 | 25% | 17,600 | 19% | 23,200 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,385 | 22% | 19,720 | 22% | 19,720 | 16% | 26,724 |
| Crosstown | 21 St | Court Sq | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,366 | 95% | 4,600 | 75% | 5,800 | 54% | 8,100 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 4,363 | 26% | 16,525 | 22% | 19,575 | 16% | 26,738 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,358 | 31% | 13,900 | 30% | 14,300 | 23% | 18,850 |
| 8 Av local | Spring St | Canal St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,355 | 16% | 27,996 | 15% | 29,626 | 11% | 40,338 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,344 | 60% | 7,287 | 47% | 9,188 | 34% | 12,673 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,294 | 34% | 12,500 | 30% | 14,500 | 21% | 20,250 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,292 | 24% | 18,050 | 23% | 18,850 | 17% | 25,545 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,284 | 40% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| White Plains Rd local | Intervale Av | Prospect Av | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,268 | 34% | 12,400 | 30% | 14,300 | 23% | 18,850 |
| Crosstown | Clinton-Washington Avs | Fulton St | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 4,257 | 78% | 5,425 | 65% | 6,525 | 47% | 9,112 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,253 | 37% | 11,480 | 33% | 12,760 | 25% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,251 | 43% | 10,000 | 37% | 11,600 | 27% | 15,720 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,243 | 42% | 10,000 | 39% | 11,000 | 29% | 14,500 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 4,235 | 20% | 20,800 | 18% | 23,200 | 13% | 31,680 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,228 | 23% | 18,560 | 23% | 18,560 | 17% | 25,152 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,224 | 34% | 12,400 | 30% | 14,000 | 23% | 18,120 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,223 | 23% | 18,050 | 22% | 18,850 | 17% | 25,545 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,220 | 42% | 10,000 | 38% | 11,000 | 29% | 14,500 |
| 4 Av local | 25 St | 36 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,219 | 34% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 6:15 PM to 7:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,194 | 47% | 9,000 | 21% | 19,800 | 16% | 26,100 |
| Crosstown | Greenpoint Av | Nassau Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,188 | 91% | 4,600 | 72% | 5,800 | 52% | 8,100 |
| Brighton local | Church Av | Beverley Rd | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,174 | 58% | 7,200 | 30% | 14,000 | 23% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,161 | 30% | 13,900 | 29% | 14,300 | 22% | 18,850 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,143 | 32% | 13,000 | 27% | 15,400 | 20% | 20,300 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,136 | 90% | 4,600 | 71% | 5,800 | 51% | 8,100 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 4,134 | 23% | 18,000 | 21% | 19,800 | 16% | 26,100 |
| Crosstown | Court Sq | 21 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,130 | 103% | 4,025 | 81% | 5,075 | 58% | 7,088 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,122 | 36% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:45 PM to 6:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,109 | 19% | 21,750 | 19% | 21,750 | 14% | 30,375 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,102 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,098 | 89% | 4,600 | 71% | 5,800 | 51% | 8,100 |
| Crosstown | Broadway | Metropolitan Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,085 | 89% | 4,600 | 70% | 5,800 | 50% | 8,100 |
| 8 Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 4,080 | 29% | 14,187 | 23% | 17,888 | 16% | 24,823 |
| 8 Av local | 110 St | 103 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,078 | 29% | 14,296 | 23% | 18,026 | 16% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,067 | 47% | 8,680 | 39% | 10,440 | 29% | 14,148 |
| Broadway-7 Av local | Franklin St | Chambers St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,062 | 21% | 19,800 | 21% | 19,800 | 16% | 26,100 |
| Jamaica local | Marcy Av | Hewes St | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,056 | 55% | 7,360 | 44% | 9,280 | 32% | 12,576 |
| Crosstown | Classon Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 4,011 | 74% | 5,425 | 61% | 6,525 | 44% | 9,112 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,006 | 31% | 12,960 | 29% | 13,920 | 21% | 18,864 |
| 4 Av local | 45 St | 53 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,005 | 32% | 12,500 | 28% | 14,500 | 20% | 19,650 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,996 | 35% | 11,480 | 31% | 12,760 | 23% | 17,292 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,995 | 32% | 12,400 | 29% | 14,000 | 22% | 18,120 |
| Crosstown | Nassau Av | Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,994 | 87% | 4,600 | 69% | 5,800 | 49% | 8,100 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,975 | 63% | 6,350 | 28% | 14,250 | 21% | 19,185 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,967 | 54% | 7,360 | 43% | 9,280 | 32% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,965 | 31% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| Nassau St | Canal St | Bowery | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,953 | 30% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| Astoria | 30 Av | Astoria Blvd | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 3,942 | 20% | 19,280 | 20% | 19,600 | 16% | 25,368 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,935 | 22% | 17,800 | 20% | 19,800 | 15% | 26,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,918 | 38% | 10,300 | 32% | 12,100 | 25% | 15,950 |
| 4 Av local | 59 St | 53 St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,918 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Pelham express | Hunts Point Av | Parkchester | 4:45 PM to 5:45 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 3,917 | 45% | 8,800 | 40% | 9,900 | 30% | 13,050 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,916 | 42% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,909 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,909 | 22% | 18,050 | 21% | 18,850 | 15% | 25,545 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,908 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,894 | 30% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,892 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Flushing local | 111 St | 103 St-Corona Plaza | 4:30 PM to 5:30 PM | 26 ![7](/src/mta_od_data/bullets/7.svg) | 26.0 | 3,891 | 12% | 31,460 | 12% | 31,460 | 9% | 41,470 |
| Crosstown | Nassau Av | Greenpoint Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,880 | 84% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| Sea Beach | 18 Av | New Utrecht Av | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,876 | 31% | 12,400 | 28% | 14,000 | 21% | 18,120 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,868 | 84% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,864 | 61% | 6,350 | 27% | 14,250 | 20% | 19,185 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,862 | 84% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| White Plains Rd local | Freeman St | Simpson St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,854 | 27% | 14,100 | 23% | 16,500 | 18% | 21,750 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,853 | 53% | 7,287 | 42% | 9,188 | 30% | 12,673 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,832 | 21% | 18,050 | 20% | 18,850 | 15% | 25,545 |
| Jamaica local | Hewes St | Lorimer St | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,814 | 52% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| Canarsie | Atlantic Av | Broadway Junction | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,807 | 19% | 19,720 | 19% | 19,720 | 14% | 26,724 |
| Canarsie | Halsey St | Wilson Av | 4:30 PM to 5:30 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,807 | 21% | 18,560 | 21% | 18,560 | 15% | 25,152 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,803 | 27% | 13,900 | 27% | 14,300 | 20% | 18,850 |
| Jamaica local | Halsey St | Gates Av | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,791 | 33% | 11,480 | 30% | 12,760 | 22% | 17,292 |
| Crosstown | Flushing Av | Broadway | 8:30 AM to 9:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,775 | 70% | 5,425 | 58% | 6,525 | 41% | 9,112 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 6:15 PM to 7:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,771 | 42% | 9,000 | 19% | 19,800 | 14% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,768 | 21% | 17,600 | 21% | 17,600 | 16% | 23,200 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,760 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Jerome Av local | Fordham Rd | 183 St | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,750 | 27% | 13,900 | 26% | 14,300 | 20% | 18,850 |
| Broadway local | Prince St | 8 St-NYU | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,747 | 20% | 18,850 | 16% | 22,850 | 12% | 30,369 |
| Crosstown | Metropolitan Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,746 | 81% | 4,600 | 65% | 5,800 | 46% | 8,100 |
| Broadway-7 Av local | Franklin St | Canal St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,741 | 23% | 16,500 | 23% | 16,500 | 17% | 21,750 |
| Brighton local | Beverley Rd | Cortelyou Rd | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,729 | 30% | 12,400 | 27% | 14,000 | 21% | 18,120 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,729 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,721 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Broadway local | 8 St-NYU | Prince St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 3,717 | 18% | 20,500 | 15% | 24,300 | 11% | 32,334 |
| Jamaica local | Lorimer St | Flushing Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,710 | 94% | 3,960 | 36% | 10,440 | 26% | 14,148 |
| Crosstown | Metropolitan Av | Broadway | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,707 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,696 | 80% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Nassau St | Canal St | Chambers St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,692 | 32% | 11,480 | 29% | 12,760 | 21% | 17,292 |
| 8 Av express | 125 St | 145 St | 3:30 PM to 4:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,681 | 40% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| Flushing local | Mets-Willets Point | 111 St | 4:45 PM to 5:45 PM | 19 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 3,674 | 16% | 22,990 | 16% | 22,990 | 12% | 30,305 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,673 | 32% | 11,480 | 29% | 12,760 | 21% | 17,292 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,672 | 20% | 18,375 | 17% | 21,025 | 13% | 28,702 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:45 PM to 6:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,671 | 17% | 21,750 | 17% | 21,750 | 12% | 30,375 |
| Queens Blvd local | 36 St | Queens Plaza | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,666 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| Jerome Av local | Burnside Av | 183 St | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,662 | 32% | 11,300 | 30% | 12,100 | 23% | 15,950 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,660 | 29% | 12,540 | 29% | 12,540 | 22% | 16,530 |
| White Plains Rd local | 174 St | Freeman St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,654 | 26% | 14,100 | 22% | 16,500 | 17% | 21,750 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,642 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,618 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,617 | 90% | 4,025 | 71% | 5,075 | 51% | 7,088 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,612 | 90% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| Jamaica local | Flushing Av | Myrtle Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,601 | 91% | 3,960 | 34% | 10,440 | 25% | 14,148 |
| Sea Beach | New Utrecht Av | 18 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,601 | 33% | 10,840 | 29% | 12,600 | 22% | 16,308 |
| Nostrand Av | Church Av | Beverly Rd | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 3,591 | 19% | 18,800 | 17% | 20,900 | 13% | 27,550 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 3,585 | 19% | 18,800 | 17% | 20,900 | 13% | 27,550 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,582 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,567 | 31% | 11,480 | 28% | 12,760 | 21% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,562 | 27% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| 4 Av local | 53 St | 59 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,562 | 28% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 7:45 AM to 8:45 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,553 | 65% | 5,425 | 54% | 6,525 | 39% | 9,112 |
| 8 Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,552 | 25% | 14,296 | 20% | 18,026 | 14% | 25,038 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,545 | 20% | 17,600 | 20% | 17,600 | 15% | 23,200 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,541 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Culver local | Ditmas Av | Church Av | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 3,519 | 22% | 16,200 | 20% | 17,400 | 15% | 23,580 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:00 PM to 6:00 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 3,516 | 25% | 14,350 | 22% | 15,950 | 16% | 22,275 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,514 | 76% | 4,600 | 61% | 5,800 | 43% | 8,100 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,513 | 76% | 4,600 | 61% | 5,800 | 43% | 8,100 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,512 | 76% | 4,600 | 61% | 5,800 | 43% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,500 | 28% | 12,500 | 24% | 14,500 | 18% | 19,650 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,490 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,486 | 18% | 19,720 | 18% | 19,720 | 13% | 26,724 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,484 | 40% | 8,680 | 19% | 18,400 | 14% | 24,408 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 6:45 PM to 7:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 2 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 3,484 | 51% | 6,860 | 25% | 14,100 | 19% | 18,546 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 3,461 | 90% | 3,850 | 34% | 10,150 | 25% | 13,755 |
| Canarsie | Sutter Av | Atlantic Av | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,460 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,453 | 30% | 11,480 | 27% | 12,760 | 20% | 17,292 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,432 | 24% | 14,100 | 21% | 16,500 | 16% | 21,750 |
| 8 Av local | 96 St | 103 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,424 | 26% | 13,146 | 21% | 16,576 | 15% | 23,013 |
| Jamaica local | Chauncey St | Halsey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,419 | 26% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Pelham local | Cypress Av | Brook Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,410 | 85% | 4,000 | 39% | 8,800 | 29% | 11,600 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,409 | 22% | 15,300 | 19% | 17,600 | 15% | 23,200 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,404 | 47% | 7,287 | 37% | 9,188 | 27% | 12,673 |
| Broadway local | Rector St | Cortlandt St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,401 | 18% | 19,220 | 15% | 22,900 | 11% | 30,522 |
| Canarsie | Livonia Av | Sutter Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,367 | 17% | 19,720 | 17% | 19,720 | 13% | 26,724 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 3,366 | 38% | 8,800 | 15% | 23,200 | 11% | 31,440 |
| Lexington Av local | Spring St | Bleecker St | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 3,356 | 17% | 19,800 | 17% | 19,800 | 13% | 26,100 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 3,351 | 17% | 19,530 | 14% | 23,490 | 11% | 31,833 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,351 | 27% | 12,400 | 24% | 14,000 | 18% | 18,120 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,347 | 18% | 18,560 | 18% | 18,560 | 13% | 25,152 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,346 | 84% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Concourse local | 167 St | 170 St | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,337 | 42% | 7,960 | 20% | 17,000 | 15% | 22,596 |
| 8 Av local | 125 St | 135 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,336 | 23% | 14,296 | 19% | 18,026 | 13% | 25,038 |
| Pelham local | Longwood Av | E 149 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,336 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Broadway local | Whitehall St-South Ferry | Rector St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,333 | 17% | 19,220 | 15% | 22,900 | 11% | 30,522 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,332 | 19% | 17,800 | 17% | 19,800 | 13% | 26,100 |
| Flushing local | 111 St | Mets-Willets Point | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,331 | 47% | 7,150 | 39% | 8,470 | 30% | 11,165 |
| Sea Beach | 20 Av | 18 Av | 7:00 AM to 8:00 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,318 | 27% | 12,400 | 24% | 14,000 | 18% | 18,120 |
| Concourse local | 155 St | 145 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,315 | 41% | 8,050 | 33% | 10,150 | 23% | 14,175 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,286 | 25% | 13,255 | 20% | 16,713 | 14% | 23,227 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,273 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Jamaica local | Kosciuszko St | Gates Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,268 | 33% | 10,000 | 28% | 11,600 | 21% | 15,720 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,260 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Jamaica local | Broadway Junction | Chauncey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,250 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Jerome Av local | 183 St | Fordham Rd | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,248 | 29% | 11,300 | 27% | 12,100 | 20% | 15,950 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,240 | 81% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,233 | 81% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Broadway local | Rector St | Whitehall St-South Ferry | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,229 | 17% | 19,220 | 14% | 22,900 | 11% | 30,522 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,213 | 31% | 10,300 | 27% | 12,100 | 20% | 15,950 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 3,208 | 16% | 19,900 | 16% | 20,300 | 12% | 27,510 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,205 | 28% | 11,480 | 25% | 12,760 | 19% | 17,292 |
| Broadway-7 Av local | Chambers St | Franklin St | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 3,201 | 17% | 18,700 | 17% | 18,700 | 13% | 24,650 |
| 8 Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,195 | 22% | 14,296 | 18% | 18,026 | 13% | 25,038 |
| Sea Beach | Bay Pkwy | 20 Av | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,191 | 26% | 12,400 | 23% | 14,000 | 18% | 18,120 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,183 | 19% | 16,500 | 19% | 16,500 | 15% | 21,750 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,155 | 24% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,155 | 25% | 12,400 | 23% | 14,000 | 17% | 18,120 |
| Broadway local | Cortlandt St | Rector St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,148 | 16% | 19,220 | 14% | 22,900 | 10% | 30,522 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 3,139 | 21% | 15,200 | 20% | 15,400 | 15% | 20,300 |
| Culver local | 18 Av | Ditmas Av | 7:45 AM to 8:45 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 3,138 | 19% | 16,200 | 18% | 17,400 | 13% | 23,580 |
| 8 Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,136 | 22% | 14,296 | 17% | 18,026 | 13% | 25,038 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 3,133 | 25% | 12,600 | 24% | 13,200 | 18% | 17,400 |
| Sea Beach | 18 Av | 20 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,131 | 29% | 10,840 | 25% | 12,600 | 19% | 16,308 |
| Broadway local | City Hall | Canal St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 3,123 | 16% | 20,130 | 13% | 24,250 | 10% | 32,181 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,120 | 29% | 10,840 | 25% | 12,600 | 19% | 16,308 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,119 | 23% | 13,600 | 20% | 15,400 | 15% | 20,300 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 3,119 | 19% | 16,200 | 18% | 17,400 | 13% | 23,580 |
| 8 Av local | Canal St | Chambers St | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,110 | 43% | 7,287 | 34% | 9,188 | 25% | 12,673 |
| Queens Blvd local | 169 St | Parsons Blvd | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 3,104 | 19% | 16,200 | 18% | 17,400 | 13% | 23,580 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,080 | 27% | 11,500 | 23% | 13,200 | 18% | 17,400 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,077 | 68% | 4,500 | 31% | 9,900 | 24% | 13,050 |
| Brighton express | Sheepshead Bay | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 3,073 | 25% | 12,500 | 21% | 14,500 | 15% | 20,250 |
| Brighton local | Avenue H | Newkirk Plaza | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,068 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,043 | 23% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,026 | 18% | 16,600 | 17% | 17,600 | 13% | 23,200 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 5:45 PM to 6:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,009 | 41% | 7,287 | 33% | 9,188 | 24% | 12,673 |
| Fulton St local | Nostrand Av | Franklin Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,004 | 41% | 7,287 | 33% | 9,188 | 24% | 12,673 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 6:00 PM to 7:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 3,000 | 39% | 7,600 | 34% | 8,800 | 26% | 11,600 |
| Broadway local | City Hall | Cortlandt St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,997 | 16% | 19,220 | 13% | 22,900 | 10% | 30,522 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,992 | 34% | 8,680 | 29% | 10,440 | 21% | 14,148 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,970 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| Culver local | Fort Hamilton Pkwy | Church Av | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 2,967 | 16% | 18,950 | 14% | 21,750 | 10% | 29,715 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,966 | 21% | 13,900 | 21% | 14,300 | 16% | 18,850 |
| Brighton local | Newkirk Plaza | Avenue H | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,965 | 24% | 12,400 | 21% | 14,000 | 16% | 18,120 |
| Broadway local | Prince St | Canal St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,960 | 15% | 19,220 | 13% | 22,900 | 10% | 30,522 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,942 | 16% | 18,800 | 14% | 20,900 | 11% | 27,550 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 7:45 AM to 8:45 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,941 | 33% | 8,800 | 30% | 9,900 | 23% | 13,050 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 2,936 | 36% | 8,250 | 14% | 21,750 | 10% | 29,475 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,934 | 21% | 13,900 | 21% | 14,300 | 16% | 18,850 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,932 | 73% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| Canarsie | Broadway Junction | Atlantic Av | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,918 | 16% | 18,560 | 16% | 18,560 | 12% | 25,152 |
| Myrtle Av | Knickerbocker Av | Central Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,909 | 34% | 8,680 | 28% | 10,440 | 21% | 14,148 |
| Broadway local | Canal St | City Hall | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,907 | 14% | 20,500 | 12% | 24,300 | 9% | 32,334 |
| SAS Phase 1 | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,904 | 21% | 13,520 | 19% | 15,400 | 15% | 19,932 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,885 | 25% | 11,480 | 23% | 12,760 | 17% | 17,292 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,884 | 38% | 7,600 | 33% | 8,800 | 25% | 11,600 |
| Brighton local | Avenue J | Avenue H | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,858 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,857 | 23% | 12,500 | 20% | 14,500 | 14% | 20,250 |
| Brighton local | Avenue H | Avenue J | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,856 | 40% | 7,200 | 20% | 14,000 | 16% | 18,120 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,846 | 44% | 6,440 | 35% | 8,120 | 26% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,829 | 26% | 10,840 | 22% | 12,600 | 17% | 16,308 |
| Jamaica local | Gates Av | Halsey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,814 | 25% | 11,480 | 22% | 12,760 | 16% | 17,292 |
| Broadway local | Cortlandt St | City Hall | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,809 | 14% | 20,500 | 12% | 24,300 | 9% | 32,334 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,805 | 22% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,796 | 32% | 8,800 | 28% | 9,900 | 21% | 13,050 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 5:15 AM to 6:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 2,796 | 48% | 5,800 | 22% | 12,800 | 16% | 17,160 |
| Brighton local | Avenue U | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,783 | 22% | 12,400 | 20% | 14,000 | 15% | 18,120 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,771 | 60% | 4,600 | 48% | 5,800 | 34% | 8,100 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,755 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Concourse express | Fordham Rd | Tremont Av | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,752 | 34% | 8,000 | 28% | 9,800 | 22% | 12,684 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,752 | 38% | 7,287 | 30% | 9,188 | 22% | 12,673 |
| Nassau St | Chambers St | Fulton St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,749 | 24% | 11,480 | 22% | 12,760 | 16% | 17,292 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 7:45 AM to 8:45 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,746 | 13% | 21,000 | 13% | 21,000 | 10% | 27,180 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 2,738 | 33% | 8,250 | 13% | 21,750 | 9% | 29,475 |
| Canarsie | Atlantic Av | Sutter Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,730 | 14% | 19,720 | 14% | 19,720 | 10% | 26,724 |
| Nassau St | Chambers St | Canal St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,724 | 24% | 11,480 | 21% | 12,760 | 16% | 17,292 |
| 8 Av local | 110 St | 116 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,721 | 19% | 14,296 | 15% | 18,026 | 11% | 25,038 |
| White Plains Rd local | Burke Av | Allerton Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,699 | 16% | 16,700 | 14% | 18,700 | 11% | 24,650 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,690 | 14% | 19,800 | 14% | 19,800 | 10% | 26,100 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 2,682 | 13% | 19,900 | 13% | 20,300 | 10% | 27,510 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,673 | 41% | 6,500 | 35% | 7,700 | 26% | 10,150 |
| Broadway local | Canal St | Prince St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,672 | 14% | 18,480 | 12% | 22,800 | 9% | 30,216 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:30 AM to 8:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 2,669 | 13% | 20,000 | 12% | 22,000 | 9% | 29,000 |
| Sea Beach | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,653 | 24% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,635 | 18% | 14,350 | 17% | 15,950 | 12% | 21,615 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,606 | 31% | 8,500 | 26% | 9,900 | 20% | 13,050 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,601 | 25% | 10,300 | 21% | 12,100 | 16% | 15,950 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,600 | 20% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,593 | 58% | 4,500 | 26% | 9,900 | 20% | 13,050 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,581 | 40% | 6,440 | 32% | 8,120 | 23% | 11,004 |
| Lexington Av local | Bleecker St | Spring St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,581 | 12% | 20,900 | 12% | 20,900 | 9% | 27,550 |
| Canarsie | Sutter Av | Livonia Av | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,576 | 14% | 18,560 | 14% | 18,560 | 10% | 25,152 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,575 | 16% | 16,200 | 15% | 17,400 | 11% | 23,580 |
| 8 Av local | Chambers St | Canal St | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,574 | 35% | 7,287 | 28% | 9,188 | 20% | 12,673 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 5:00 PM to 6:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,573 | 23% | 11,300 | 21% | 12,100 | 16% | 15,950 |
| Culver local | Bay Pkwy | Avenue I | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,557 | 18% | 14,350 | 16% | 15,950 | 12% | 21,615 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,545 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| 8 Av local | 135 St | 145 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,541 | 32% | 8,050 | 25% | 10,150 | 18% | 14,175 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,526 | 22% | 11,480 | 20% | 12,760 | 15% | 17,292 |
| Myrtle Av | Forest Av | Seneca Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,524 | 34% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Brighton local | Avenue J | Avenue M | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,523 | 35% | 7,200 | 18% | 14,000 | 14% | 18,120 |
| Brighton local | Avenue M | Avenue J | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,522 | 23% | 10,840 | 20% | 12,600 | 15% | 16,308 |
| Concourse express | Tremont Av | Fordham Rd | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,520 | 23% | 10,840 | 20% | 12,600 | 15% | 16,308 |
| Culver local | Church Av | Ditmas Av | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,509 | 15% | 16,200 | 14% | 17,400 | 11% | 23,580 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,507 | 34% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Concourse local | 170 St | 174-175 Sts | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,507 | 37% | 6,690 | 18% | 14,150 | 13% | 18,759 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,505 | 14% | 17,800 | 13% | 19,800 | 10% | 26,100 |
| Queens Blvd local | Jamaica-179 St | 169 St | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,504 | 14% | 18,050 | 13% | 18,850 | 10% | 25,545 |
| Lexington Av local | Canal St | Spring St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,497 | 12% | 20,900 | 12% | 20,900 | 9% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,494 | 15% | 16,500 | 15% | 16,500 | 11% | 21,750 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,489 | 28% | 8,800 | 25% | 9,900 | 19% | 13,050 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 7:30 AM to 8:30 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 2,472 | 25% | 9,700 | 22% | 11,000 | 17% | 14,500 |
| Fulton St local | Franklin Av | Nostrand Av | 6:15 PM to 7:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,471 | 71% | 3,485 | 27% | 9,188 | 20% | 12,673 |
| Concourse local | 170 St | 167 St | 4:00 PM to 5:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 2,452 | 12% | 20,450 | 10% | 24,150 | 8% | 32,295 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 2,451 | 20% | 12,400 | 17% | 14,300 | 13% | 18,850 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 2,451 | 14% | 17,330 | 11% | 21,350 | 9% | 28,671 |
| 8 Av local | 116 St | 125 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,443 | 17% | 14,296 | 14% | 18,026 | 10% | 25,038 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,442 | 22% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| 8 Av local | 145 St | 135 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,434 | 30% | 8,050 | 24% | 10,150 | 17% | 14,175 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,432 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,431 | 88% | 2,750 | 34% | 7,250 | 25% | 9,825 |
| Myrtle Av | Central Av | Knickerbocker Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,421 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Jamaica local | Halsey St | Chauncey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,420 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,414 | 28% | 8,680 | 23% | 10,440 | 17% | 14,148 |
| Concourse local | 174-175 Sts | Tremont Av | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,409 | 34% | 7,070 | 15% | 15,650 | 11% | 20,997 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:45 PM to 6:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,404 | 33% | 7,287 | 26% | 9,188 | 19% | 12,673 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,399 | 10% | 23,250 | 9% | 27,050 | 7% | 36,345 |
| Fulton St local | Ralph Av | Utica Av | 7:30 AM to 8:30 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,395 | 33% | 7,287 | 26% | 9,188 | 19% | 12,673 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,388 | 12% | 19,280 | 12% | 19,600 | 9% | 25,368 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 2,386 | 22% | 10,850 | 18% | 13,050 | 13% | 18,225 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,382 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,355 | 14% | 16,500 | 14% | 16,500 | 11% | 21,750 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,342 | 22% | 10,850 | 18% | 13,050 | 13% | 18,225 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,334 | 51% | 4,600 | 40% | 5,800 | 29% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,330 | 21% | 10,850 | 18% | 13,050 | 13% | 17,685 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,316 | 27% | 8,500 | 23% | 9,900 | 18% | 13,050 |
| Jamaica local | Chauncey St | Broadway Junction | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,301 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,299 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,294 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Nassau St | Fulton St | Chambers St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,273 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,272 | 18% | 12,500 | 16% | 14,500 | 11% | 20,250 |
| Sea Beach | Kings Hwy | Bay Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,270 | 18% | 12,400 | 16% | 14,000 | 13% | 18,120 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,268 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Culver local | Ditmas Av | 18 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,265 | 14% | 16,200 | 13% | 17,400 | 10% | 23,580 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,262 | 17% | 12,960 | 16% | 13,920 | 12% | 18,864 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 8:00 PM to 9:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 2,244 | 37% | 6,050 | 14% | 15,950 | 10% | 21,615 |
| Pelham local | Brook Av | Cypress Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,239 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| SAS Phase 1 | 86 St | 96 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,235 | 17% | 13,520 | 15% | 15,400 | 11% | 19,932 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,232 | 18% | 12,500 | 15% | 14,500 | 11% | 20,250 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,232 | 26% | 8,680 | 21% | 10,440 | 16% | 14,148 |
| Queens Blvd local | 169 St | Jamaica-179 St | 4:30 PM to 5:30 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,228 | 14% | 16,200 | 13% | 17,400 | 9% | 23,580 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,218 | 16% | 13,900 | 16% | 14,300 | 12% | 18,850 |
| Concourse local | 174-175 Sts | 170 St | 5:15 AM to 6:15 AM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,211 | 35% | 6,350 | 16% | 14,250 | 12% | 19,185 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 6:15 PM to 7:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,182 | 63% | 3,485 | 24% | 9,188 | 17% | 12,673 |
| Brighton local | Kings Hwy | Avenue M | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,169 | 17% | 12,400 | 15% | 14,000 | 12% | 18,120 |
| Canarsie | East 105 St | New Lots Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,164 | 12% | 18,560 | 12% | 18,560 | 9% | 25,152 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,164 | 12% | 18,800 | 10% | 20,900 | 8% | 27,550 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,162 | 17% | 12,960 | 16% | 13,920 | 11% | 18,864 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,161 | 17% | 12,500 | 15% | 14,500 | 11% | 20,250 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,153 | 15% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Dyre Av | Pelham Pkwy | Morris Park | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,150 | 33% | 6,500 | 28% | 7,700 | 21% | 10,150 |
| Myrtle Av | Seneca Av | Forest Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,144 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,141 | 17% | 12,500 | 15% | 14,500 | 11% | 19,650 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,120 | 19% | 11,300 | 18% | 12,100 | 13% | 15,950 |
| Culver local | 18 Av | Avenue I | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 2,120 | 12% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,112 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,101 | 47% | 4,500 | 21% | 9,900 | 16% | 13,050 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,100 | 78% | 2,698 | 30% | 7,113 | 21% | 9,910 |
| Concourse local | Tremont Av | 174-175 Sts | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,092 | 26% | 8,130 | 12% | 16,950 | 9% | 22,383 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,091 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| White Plains Rd local | Allerton Av | Burke Av | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 2,085 | 17% | 12,400 | 15% | 14,300 | 11% | 18,850 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,073 | 17% | 12,500 | 14% | 14,500 | 10% | 20,250 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 7:30 AM to 8:30 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,068 | 19% | 10,840 | 16% | 12,600 | 13% | 16,308 |
| Brighton local | Kings Hwy | Avenue U | 5:45 PM to 6:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,064 | 19% | 10,840 | 16% | 12,600 | 13% | 16,308 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,055 | 20% | 10,300 | 17% | 12,100 | 13% | 15,950 |
| Culver local | Avenue I | Bay Pkwy | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 2,051 | 11% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,050 | 27% | 7,600 | 23% | 8,800 | 18% | 11,600 |
| Dyre Av | E 180 St | Morris Park | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,040 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Brighton local | Avenue M | Kings Hwy | 6:15 PM to 7:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,026 | 31% | 6,480 | 16% | 12,600 | 12% | 16,308 |
| Canarsie | Livonia Av | New Lots Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,024 | 10% | 19,720 | 10% | 19,720 | 8% | 26,724 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 2,022 | 56% | 3,600 | 29% | 7,000 | 22% | 9,060 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,015 | 11% | 17,800 | 10% | 19,800 | 8% | 26,100 |
| Culver local | Bay Pkwy | Avenue N | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,970 | 11% | 18,050 | 10% | 18,850 | 8% | 25,545 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,967 | 9% | 21,600 | 8% | 25,600 | 6% | 34,320 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 1,961 | 9% | 22,500 | 8% | 26,100 | 6% | 35,370 |
| Brighton local | Neck Rd | Avenue U | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,954 | 16% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| Concourse local | Tremont Av | 182-183 Sts | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 1,952 | 28% | 7,070 | 12% | 15,650 | 9% | 20,997 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,925 | 10% | 19,900 | 9% | 20,300 | 7% | 27,510 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 7:00 AM to 8:00 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 1,924 | 15% | 12,600 | 15% | 13,200 | 11% | 17,400 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 3:30 PM to 4:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,915 | 26% | 7,287 | 21% | 9,188 | 15% | 12,673 |
| Sea Beach | Bay Pkwy | Kings Hwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,912 | 18% | 10,840 | 15% | 12,600 | 12% | 16,308 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 5:15 PM to 6:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,870 | 11% | 17,330 | 9% | 21,350 | 7% | 28,671 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 1,848 | 15% | 12,400 | 13% | 14,300 | 10% | 18,850 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,845 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| Fulton St local | Rockaway Av | Ralph Av | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,844 | 68% | 2,698 | 26% | 7,113 | 19% | 9,910 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,832 | 16% | 11,300 | 15% | 12,100 | 11% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:45 PM to 6:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,819 | 17% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| Concourse local | 182-183 Sts | Fordham Rd | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,808 | 23% | 7,960 | 11% | 17,000 | 8% | 22,596 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,804 | 14% | 12,500 | 12% | 14,500 | 9% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,804 | 14% | 12,500 | 12% | 14,500 | 9% | 20,250 |
| Pelham local | Longwood Av | Hunts Point Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,785 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,781 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,780 | 27% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,778 | 16% | 10,850 | 14% | 13,050 | 10% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,777 | 10% | 17,600 | 10% | 17,600 | 8% | 23,200 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,770 | 47% | 3,798 | 18% | 10,013 | 13% | 13,960 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 7:15 AM to 8:15 AM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,768 | 14% | 12,960 | 13% | 13,920 | 9% | 18,864 |
| Pelham local | E 149 St | Longwood Av | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,764 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,745 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 1,744 | 9% | 18,700 | 9% | 18,700 | 7% | 24,650 |
| Culver local | Kings Hwy | Avenue P | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,733 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,733 | 75% | 2,300 | 60% | 2,900 | 44% | 3,930 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,717 | 23% | 7,360 | 19% | 9,280 | 14% | 12,576 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,693 | 22% | 7,600 | 19% | 8,800 | 15% | 11,600 |
| Brighton local | Avenue U | Neck Rd | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,671 | 15% | 10,840 | 13% | 12,600 | 10% | 16,308 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,666 | 15% | 11,300 | 14% | 12,100 | 10% | 15,950 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,666 | 76% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 6:45 AM to 7:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,665 | 13% | 12,500 | 11% | 14,500 | 8% | 20,250 |
| Concourse local | 182-183 Sts | Tremont Av | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,657 | 19% | 8,510 | 9% | 18,450 | 7% | 24,621 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,646 | 29% | 5,750 | 23% | 7,250 | 16% | 10,125 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,644 | 57% | 2,880 | 29% | 5,600 | 23% | 7,248 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,642 | 75% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Fulton St local | Utica Av | Ralph Av | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,641 | 23% | 7,287 | 18% | 9,188 | 13% | 12,673 |
| Canarsie | New Lots Av | East 105 St | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,632 | 9% | 18,560 | 9% | 18,560 | 6% | 25,152 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,627 | 25% | 6,500 | 21% | 7,700 | 16% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,625 | 16% | 10,300 | 13% | 12,100 | 10% | 15,950 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,615 | 10% | 16,500 | 9% | 18,700 | 7% | 24,650 |
| Pelham local | Parkchester | St Lawrence Av | 3:15 PM to 4:15 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 1,599 | 17% | 9,500 | 8% | 20,900 | 6% | 27,550 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,586 | 72% | 2,200 | 27% | 5,800 | 20% | 8,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,580 | 13% | 11,800 | 12% | 13,200 | 9% | 17,400 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,577 | 15% | 10,850 | 12% | 13,050 | 9% | 18,225 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,571 | 11% | 14,900 | 8% | 18,500 | 6% | 24,834 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,562 | 21% | 7,600 | 18% | 8,800 | 13% | 11,600 |
| Pelham local | Whitlock Av | Elder Av | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,554 | 20% | 7,600 | 18% | 8,800 | 13% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,554 | 18% | 8,800 | 16% | 9,900 | 12% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,540 | 12% | 12,400 | 11% | 14,000 | 8% | 18,120 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,527 | 57% | 2,698 | 21% | 7,113 | 15% | 9,910 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,519 | 21% | 7,360 | 16% | 9,280 | 12% | 12,576 |
| Culver local | Avenue N | Avenue P | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,509 | 11% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,502 | 19% | 8,050 | 15% | 10,150 | 11% | 14,175 |
| Lexington Av local | Spring St | Canal St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 1,472 | 7% | 20,900 | 7% | 20,900 | 5% | 27,550 |
| Concourse local | Fordham Rd | 182-183 Sts | 3:45 PM to 4:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 1,464 | 8% | 18,890 | 6% | 22,750 | 5% | 30,483 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 1,460 | 11% | 13,900 | 10% | 14,300 | 8% | 18,850 |
| Culver express | Church Av | 7 Av | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,439 | 63% | 2,300 | 50% | 2,900 | 37% | 3,930 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,437 | 13% | 11,300 | 12% | 12,100 | 9% | 15,950 |
| Fulton St local | Euclid Av | Shepherd Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,403 | 52% | 2,698 | 20% | 7,113 | 14% | 9,910 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,403 | 20% | 6,900 | 16% | 8,700 | 12% | 12,150 |
| 8 Av local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,385 | 22% | 6,246 | 18% | 7,876 | 13% | 10,863 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,380 | 13% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,377 | 8% | 17,330 | 6% | 21,350 | 5% | 28,671 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,375 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,369 | 36% | 3,850 | 13% | 10,150 | 10% | 14,175 |
| Nassau St | Fulton St | Broad St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,353 | 12% | 11,480 | 11% | 12,760 | 8% | 17,292 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 1,348 | 8% | 17,880 | 6% | 22,040 | 5% | 29,868 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,344 | 8% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,342 | 7% | 18,560 | 7% | 18,560 | 5% | 25,152 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,337 | 12% | 11,300 | 11% | 12,100 | 8% | 15,950 |
| Fulton St local | Ralph Av | Rockaway Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,334 | 35% | 3,798 | 13% | 10,013 | 10% | 13,960 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 7:15 AM to 8:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,332 | 7% | 18,000 | 7% | 19,800 | 5% | 26,100 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,310 | 10% | 12,960 | 9% | 13,920 | 7% | 18,864 |
| Pelham local | St Lawrence Av | Parkchester | 8:00 AM to 9:00 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 1,294 | 8% | 16,500 | 8% | 16,500 | 6% | 21,750 |
| Sea Beach | Avenue U | Kings Hwy | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,294 | 12% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,287 | 12% | 10,600 | 11% | 12,100 | 8% | 15,950 |
| Nassau St | Broad St | Fulton St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,283 | 11% | 11,480 | 10% | 12,760 | 7% | 17,292 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,276 | 12% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Culver local | Avenue P | Kings Hwy | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,276 | 9% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,267 | 17% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,266 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,263 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,252 | 14% | 8,800 | 13% | 9,900 | 10% | 13,050 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,247 | 15% | 8,050 | 12% | 10,150 | 9% | 14,175 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,241 | 11% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,231 | 11% | 10,850 | 9% | 13,050 | 7% | 18,225 |
| Pelham local | Elder Av | Morrison Av-Soundview | 7:45 AM to 8:45 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 1,225 | 8% | 15,200 | 8% | 15,400 | 6% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,221 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,210 | 12% | 10,300 | 10% | 12,100 | 8% | 15,950 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 7:00 AM to 8:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,205 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Fulton St local | Broadway Junction | Liberty Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,178 | 31% | 3,850 | 12% | 10,150 | 8% | 14,175 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,162 | 17% | 6,900 | 13% | 8,700 | 10% | 12,150 |
| 8 Av local | 145 St | 135 St | 4:30 PM to 5:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,154 | 12% | 9,696 | 9% | 12,226 | 7% | 16,938 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 7:45 AM to 8:45 AM | 13 ![6](/src/mta_od_data/bullets/6.svg) | 13.0 | 1,153 | 8% | 13,900 | 8% | 14,300 | 6% | 18,850 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,143 | 50% | 2,300 | 39% | 2,900 | 29% | 3,930 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,137 | 33% | 3,450 | 26% | 4,350 | 19% | 5,895 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,130 | 29% | 3,850 | 11% | 10,150 | 8% | 14,175 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,129 | 20% | 5,520 | 16% | 6,960 | 12% | 9,432 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,128 | 18% | 6,246 | 14% | 7,876 | 10% | 10,863 |
| Brighton local | Neck Rd | Sheepshead Bay | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,124 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,109 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,094 | 9% | 12,500 | 8% | 14,500 | 5% | 20,250 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,088 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,030 | 14% | 7,600 | 12% | 8,800 | 9% | 11,600 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,026 | 37% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,024 | 9% | 10,840 | 8% | 12,600 | 6% | 16,308 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 1,018 | 13% | 8,050 | 10% | 10,150 | 7% | 13,755 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 994 | 14% | 6,900 | 11% | 8,700 | 8% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 993 | 17% | 5,750 | 14% | 7,250 | 10% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 970 | 7% | 13,600 | 6% | 15,400 | 5% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 7:00 AM to 8:00 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 965 | 10% | 10,000 | 9% | 11,000 | 7% | 14,500 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 943 | 9% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 940 | 14% | 6,900 | 11% | 8,700 | 8% | 12,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 936 | 6% | 16,700 | 5% | 18,700 | 4% | 24,650 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 930 | 24% | 3,798 | 9% | 10,013 | 7% | 13,960 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 927 | 10% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 907 | 11% | 8,050 | 9% | 10,150 | 6% | 14,175 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 907 | 7% | 12,500 | 6% | 14,500 | 5% | 19,650 |
| Dyre Av | Gun Hill Rd | Baychester Av | 5:30 PM to 6:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 904 | 14% | 6,500 | 12% | 7,700 | 9% | 10,150 |
| 8 Av local | 145 St | 155 St | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 904 | 14% | 6,246 | 11% | 7,876 | 8% | 10,863 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 894 | 5% | 19,800 | 5% | 19,800 | 3% | 26,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 894 | 11% | 8,500 | 9% | 9,900 | 7% | 13,050 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 883 | 8% | 11,300 | 7% | 12,100 | 6% | 15,950 |
| Fulton St local | Shepherd Av | Euclid Av | 11:45 PM to 12:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 879 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 876 | 32% | 2,698 | 12% | 7,113 | 9% | 9,910 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:30 AM to 8:30 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 873 | 9% | 10,000 | 8% | 11,000 | 6% | 14,500 |
| Culver express | 7 Av | Church Av | 5:15 PM to 6:15 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 861 | 37% | 2,300 | 30% | 2,900 | 22% | 3,930 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 856 | 32% | 2,698 | 12% | 7,113 | 9% | 9,910 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 846 | 12% | 6,900 | 10% | 8,700 | 7% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 839 | 10% | 8,050 | 8% | 10,150 | 6% | 14,175 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 832 | 24% | 3,450 | 19% | 4,350 | 14% | 5,895 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 823 | 5% | 16,500 | 5% | 16,500 | 4% | 21,750 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 7:00 AM to 8:00 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 9.0 | 795 | 7% | 10,850 | 6% | 13,050 | 4% | 17,685 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 791 | 11% | 6,900 | 9% | 8,700 | 7% | 12,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 790 | 8% | 10,300 | 7% | 12,100 | 5% | 15,950 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 784 | 10% | 8,050 | 8% | 10,150 | 6% | 13,755 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 782 | 7% | 11,300 | 6% | 12,100 | 5% | 15,950 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 781 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Sea Beach | 86 St | Avenue U | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 775 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Sea Beach | Avenue U | 86 St | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 770 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 754 | 12% | 6,500 | 10% | 7,700 | 7% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 753 | 9% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 748 | 6% | 12,500 | 5% | 14,500 | 4% | 19,650 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:30 AM to 8:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 743 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 707 | 11% | 6,246 | 9% | 7,876 | 7% | 10,863 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 707 | 6% | 11,300 | 6% | 12,100 | 4% | 15,950 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 690 | 6% | 10,840 | 5% | 12,600 | 4% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 679 | 12% | 5,750 | 9% | 7,250 | 7% | 10,125 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 670 | 7% | 10,000 | 6% | 11,000 | 5% | 14,500 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 658 | 5% | 13,600 | 4% | 15,400 | 3% | 20,300 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 652 | 9% | 7,360 | 7% | 9,280 | 5% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 651 | 8% | 8,000 | 7% | 9,800 | 5% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 634 | 7% | 9,280 | 6% | 11,200 | 4% | 14,496 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 633 | 28% | 2,300 | 22% | 2,900 | 16% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 633 | 7% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 8:30 AM to 9:30 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 616 | 3% | 20,900 | 3% | 20,900 | 2% | 27,550 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 5:30 PM to 6:30 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 590 | 5% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 571 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 569 | 6% | 9,400 | 5% | 11,000 | 4% | 14,500 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 569 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 569 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 567 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:30 PM to 6:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 566 | 10% | 5,750 | 8% | 7,250 | 6% | 10,125 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 566 | 8% | 7,360 | 6% | 9,280 | 4% | 12,576 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 538 | 5% | 10,000 | 5% | 11,000 | 4% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 536 | 7% | 8,050 | 5% | 10,150 | 4% | 14,175 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 532 | 7% | 8,050 | 5% | 10,150 | 4% | 13,755 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 529 | 8% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 5:45 PM to 6:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 523 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 516 | 6% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 511 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 510 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 495 | 29% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 476 | 21% | 2,300 | 16% | 2,900 | 12% | 3,930 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 472 | 6% | 7,600 | 5% | 8,800 | 4% | 11,600 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 451 | 27% | 1,680 | 21% | 2,100 | 17% | 2,718 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 429 | 5% | 8,050 | 4% | 10,150 | 3% | 13,755 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:30 PM to 6:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 422 | 7% | 5,750 | 6% | 7,250 | 4% | 10,125 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 377 | 3% | 10,840 | 3% | 12,600 | 2% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 359 | 4% | 8,800 | 4% | 9,900 | 3% | 13,050 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 347 | 3% | 10,000 | 3% | 11,000 | 2% | 14,500 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 277 | 5% | 5,175 | 4% | 6,525 | 3% | 9,112 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 253 | 3% | 8,050 | 2% | 10,150 | 2% | 13,755 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 251 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 5:30 PM to 6:30 PM | 2 ![5](/src/mta_od_data/bullets/5.svg) | 2.0 | 251 | 14% | 1,800 | 11% | 2,200 | 9% | 2,900 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 176 | 3% | 5,175 | 3% | 6,525 | 2% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 7:00 AM to 8:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 152 | 2% | 6,325 | 2% | 7,975 | 1% | 11,138 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 141 | 3% | 5,175 | 2% | 6,525 | 2% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 107 | 2% | 5,750 | 1% | 7,250 | 1% | 10,125 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 96 | 2% | 5,175 | 1% | 6,525 | 1% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 63 | 1% | 5,175 | 1% | 6,525 | 1% | 9,112 |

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
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 19,049 | 97% | 19,720 | 97% | 19,720 | 71% | 26,724 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 19,880 | 95% | 20,880 | 95% | 20,880 | 70% | 28,296 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 22,813 | 94% | 24,360 | 94% | 24,360 | 69% | 33,012 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 21,622 | 93% | 23,200 | 93% | 23,200 | 69% | 31,440 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 17,328 | 98% | 17,600 | 88% | 19,800 | 66% | 26,100 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,188 | 87% | 24,360 | 87% | 24,360 | 64% | 33,012 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,789 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,000 | 86% | 19,720 | 86% | 19,720 | 64% | 26,724 |
| Crosstown | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,279 | 106% | 4,025 | 84% | 5,075 | 60% | 7,088 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 30,818 | 85% | 36,100 | 82% | 37,700 | 60% | 51,090 |
| Crosstown | Court Sq | 21 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 4,130 | 103% | 4,025 | 81% | 5,075 | 58% | 7,088 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 30,590 | 85% | 36,100 | 81% | 37,700 | 60% | 51,090 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,850 | 94% | 8,360 | 81% | 9,680 | 62% | 12,760 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 20,103 | 84% | 23,900 | 79% | 25,300 | 60% | 33,350 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 16,505 | 88% | 18,800 | 79% | 20,900 | 60% | 27,550 |
| Crosstown | Greenpoint Av | 21 St | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,978 | 99% | 4,025 | 78% | 5,075 | 56% | 7,088 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 17,197 | 86% | 20,100 | 78% | 22,000 | 59% | 29,000 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 13,596 | 84% | 16,200 | 78% | 17,400 | 58% | 23,580 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 6,571 | 92% | 7,150 | 78% | 8,470 | 59% | 11,165 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 16,668 | 83% | 20,100 | 76% | 22,000 | 57% | 29,000 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,325 | 88% | 8,360 | 76% | 9,680 | 57% | 12,760 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,825 | 95% | 4,025 | 75% | 5,075 | 54% | 7,088 |
| Crosstown | 21 St | Court Sq | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,366 | 95% | 4,600 | 75% | 5,800 | 54% | 8,100 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 11,590 | 86% | 13,520 | 75% | 15,400 | 58% | 19,932 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,804 | 95% | 4,025 | 75% | 5,075 | 54% | 7,088 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,704 | 92% | 4,025 | 73% | 5,075 | 52% | 7,088 |
| Crosstown | Greenpoint Av | Nassau Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,188 | 91% | 4,600 | 72% | 5,800 | 52% | 8,100 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,798 | 79% | 20,100 | 72% | 22,000 | 54% | 29,000 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,474 | 77% | 16,200 | 72% | 17,400 | 53% | 23,580 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,477 | 77% | 21,400 | 71% | 23,100 | 54% | 30,450 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,617 | 90% | 4,025 | 71% | 5,075 | 51% | 7,088 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 7,019 | 80% | 8,800 | 71% | 9,900 | 54% | 13,050 |
| Canarsie | Lorimer St | Bedford Av | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 16,394 | 71% | 23,200 | 71% | 23,200 | 52% | 31,440 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,542 | 78% | 20,000 | 71% | 22,000 | 54% | 29,000 |
| Crosstown | Broadway | Metropolitan Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,085 | 89% | 4,600 | 70% | 5,800 | 50% | 8,100 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 9,840 | 82% | 11,960 | 70% | 14,000 | 54% | 18,120 |
| Crosstown | Metropolitan Av | Nassau Av | 5:15 PM to 6:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 3,039 | 88% | 3,450 | 70% | 4,350 | 50% | 6,075 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 25,120 | 73% | 34,250 | 69% | 36,250 | 51% | 49,125 |
| Crosstown | Nassau Av | Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,994 | 87% | 4,600 | 69% | 5,800 | 49% | 8,100 |
| Broadway-7 Av express | Chambers St | 14 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 14,359 | 76% | 18,800 | 69% | 20,900 | 52% | 27,550 |
| Canarsie | Bedford Av | Lorimer St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 13,480 | 68% | 19,720 | 68% | 19,720 | 50% | 26,724 |
| Crosstown | Flushing Av | Broadway | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,425 | 85% | 4,025 | 67% | 5,075 | 48% | 7,088 |
| Crosstown | Nassau Av | Greenpoint Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,880 | 84% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| Crosstown | Metropolitan Av | Broadway | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,389 | 84% | 4,025 | 67% | 5,075 | 48% | 7,088 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,868 | 84% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 24,170 | 71% | 34,250 | 67% | 36,250 | 49% | 49,125 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,343 | 72% | 21,400 | 66% | 23,100 | 50% | 30,450 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,424 | 146% | 4,400 | 66% | 9,680 | 50% | 12,760 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,358 | 83% | 4,025 | 66% | 5,075 | 47% | 7,088 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 11,510 | 71% | 16,200 | 66% | 17,400 | 49% | 23,580 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 14,806 | 80% | 18,560 | 66% | 22,400 | 51% | 28,992 |
| Crosstown | Clinton-Washington Avs | Fulton St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,810 | 83% | 4,600 | 66% | 5,800 | 47% | 8,100 |
| Lexington Av express | Grand Central-42 St | 59 St | 5:15 PM to 6:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 15,883 | 70% | 22,600 | 66% | 24,200 | 50% | 31,900 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 15,755 | 78% | 20,130 | 65% | 24,250 | 48% | 32,721 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 11,267 | 70% | 16,200 | 65% | 17,400 | 48% | 23,580 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,956 | 74% | 13,520 | 65% | 15,400 | 50% | 19,932 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,240 | 75% | 8,360 | 64% | 9,680 | 49% | 12,760 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 8:00 AM to 9:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 16,292 | 68% | 23,900 | 64% | 25,300 | 49% | 33,350 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,321 | 76% | 20,120 | 64% | 23,800 | 50% | 30,804 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,729 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 7,439 | 81% | 9,200 | 64% | 11,600 | 46% | 16,200 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,939 | 75% | 11,960 | 64% | 14,000 | 49% | 18,120 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 5,175 | 80% | 6,440 | 64% | 8,120 | 47% | 11,004 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,696 | 80% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 9,237 | 74% | 12,500 | 64% | 14,500 | 46% | 20,250 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,553 | 64% | 18,150 | 64% | 18,150 | 48% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 12,288 | 63% | 19,360 | 63% | 19,360 | 48% | 25,520 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 7,989 | 74% | 10,840 | 63% | 12,600 | 49% | 16,308 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,723 | 66% | 25,200 | 63% | 26,400 | 48% | 34,800 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,129 | 139% | 4,400 | 63% | 9,680 | 48% | 12,760 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 15,076 | 73% | 20,596 | 63% | 23,826 | 45% | 33,138 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 6,242 | 71% | 8,800 | 63% | 9,900 | 48% | 13,050 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 15,174 | 73% | 20,790 | 63% | 24,070 | 47% | 32,619 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 14,966 | 74% | 20,120 | 63% | 23,800 | 49% | 30,804 |
| Flushing express | 61 St-Woodside | Junction Blvd | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,603 | 69% | 11,000 | 63% | 12,100 | 48% | 15,950 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 17,243 | 65% | 26,500 | 63% | 27,500 | 48% | 36,250 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 8,957 | 64% | 13,900 | 63% | 14,300 | 48% | 18,850 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 6:00 PM to 7:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 11,019 | 72% | 15,300 | 63% | 17,600 | 47% | 23,200 |
| Culver express | 7 Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 904 | 79% | 1,150 | 62% | 1,450 | 46% | 1,965 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,355 | 68% | 27,187 | 62% | 29,488 | 45% | 41,023 |
| Broadway express | 14 St-Union Sq | Canal St | 5:00 PM to 6:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 13,902 | 75% | 18,560 | 62% | 22,400 | 48% | 28,992 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,850 | 64% | 13,900 | 62% | 14,300 | 47% | 18,850 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,448 | 74% | 8,680 | 62% | 10,440 | 46% | 14,148 |
| Crosstown | Classon Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 4,011 | 74% | 5,425 | 61% | 6,525 | 44% | 9,112 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 12,292 | 77% | 15,920 | 61% | 20,000 | 45% | 27,072 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 14,892 | 74% | 20,130 | 61% | 24,250 | 46% | 32,721 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,181 | 65% | 27,996 | 61% | 29,626 | 44% | 41,238 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,098 | 61% | 18,150 | 61% | 18,150 | 46% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,098 | 61% | 18,150 | 61% | 18,150 | 46% | 23,925 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,777 | 61% | 20,900 | 61% | 20,900 | 46% | 27,550 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,744 | 68% | 14,350 | 61% | 15,950 | 45% | 21,615 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 13,918 | 74% | 18,850 | 61% | 22,850 | 45% | 30,909 |
| 4 Av express | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 12,785 | 74% | 17,280 | 61% | 21,000 | 47% | 27,180 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 13,907 | 74% | 18,850 | 61% | 22,850 | 45% | 30,909 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 12,044 | 68% | 17,600 | 61% | 19,800 | 46% | 26,100 |
| Lexington Av express | 86 St | 59 St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,044 | 64% | 25,200 | 61% | 26,400 | 46% | 34,800 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 17,989 | 64% | 27,996 | 61% | 29,626 | 44% | 41,238 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,514 | 76% | 4,600 | 61% | 5,800 | 43% | 8,100 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,513 | 76% | 4,600 | 61% | 5,800 | 43% | 8,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 4:15 PM to 5:15 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 13,922 | 61% | 22,990 | 61% | 22,990 | 46% | 30,305 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,982 | 68% | 17,600 | 61% | 19,800 | 46% | 26,100 |
| Brighton express | Church Av | Prospect Park | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 7,018 | 76% | 9,200 | 60% | 11,600 | 43% | 16,200 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,887 | 73% | 10,850 | 60% | 13,050 | 43% | 18,225 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,763 | 70% | 12,500 | 60% | 14,500 | 43% | 20,250 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 4:00 PM to 5:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 19,228 | 67% | 28,700 | 60% | 31,900 | 44% | 43,230 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,602 | 67% | 14,350 | 60% | 15,950 | 44% | 21,615 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:30 PM to 6:30 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 27.0 | 23,501 | 62% | 37,950 | 60% | 39,150 | 44% | 53,055 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,549 | 73% | 10,400 | 60% | 12,600 | 46% | 16,308 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 11,805 | 60% | 19,720 | 60% | 19,720 | 44% | 26,724 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,482 | 72% | 20,040 | 60% | 24,200 | 45% | 32,508 |
| Canarsie | Graham Av | Lorimer St | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 13,837 | 60% | 23,200 | 60% | 23,200 | 44% | 31,440 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 14,340 | 69% | 20,790 | 60% | 24,070 | 44% | 32,619 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,395 | 72% | 20,040 | 59% | 24,200 | 44% | 32,508 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 5,887 | 67% | 8,800 | 59% | 9,900 | 45% | 13,050 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,863 | 75% | 9,200 | 59% | 11,600 | 42% | 16,200 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 6,498 | 65% | 10,000 | 59% | 11,000 | 45% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 9,382 | 65% | 14,350 | 59% | 15,950 | 43% | 21,615 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,979 | 129% | 3,850 | 59% | 8,470 | 45% | 11,165 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,807 | 74% | 9,200 | 59% | 11,600 | 42% | 16,200 |
| Broadway express | Canal St | 14 St-Union Sq | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 13,952 | 69% | 20,120 | 59% | 23,800 | 45% | 30,804 |
| Lexington Av local | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,803 | 66% | 8,800 | 59% | 9,900 | 44% | 13,050 |
| Broadway-7 Av express | 14 St | Chambers St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,858 | 64% | 20,100 | 58% | 22,000 | 44% | 29,000 |
| Flushing local | 61 St-Woodside | 69 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,645 | 68% | 8,360 | 58% | 9,680 | 44% | 12,760 |
| Flushing local | 69 St | 74 St-Broadway | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,645 | 68% | 8,360 | 58% | 9,680 | 44% | 12,760 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,411 | 128% | 5,000 | 58% | 11,000 | 44% | 14,500 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 14,025 | 70% | 20,040 | 58% | 24,200 | 43% | 32,508 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,356 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,897 | 127% | 3,850 | 58% | 8,470 | 44% | 11,165 |
| Lexington Av express | 59 St | Grand Central-42 St | 7:30 AM to 8:30 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 15,884 | 60% | 26,500 | 58% | 27,500 | 44% | 36,250 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,589 | 127% | 4,400 | 58% | 9,680 | 44% | 12,760 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,184 | 64% | 14,350 | 58% | 15,950 | 42% | 21,615 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,034 | 58% | 20,900 | 58% | 20,900 | 44% | 27,550 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,670 | 64% | 8,800 | 57% | 9,900 | 43% | 13,050 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 14,471 | 64% | 22,446 | 57% | 25,276 | 41% | 35,163 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,640 | 72% | 9,200 | 57% | 11,600 | 41% | 16,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 8,181 | 59% | 13,900 | 57% | 14,300 | 43% | 18,850 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,636 | 72% | 9,200 | 57% | 11,600 | 41% | 16,200 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 12,571 | 57% | 22,000 | 57% | 22,000 | 43% | 29,000 |
| Lexington Av express | 86 St | 125 St | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 11,908 | 63% | 18,900 | 57% | 20,900 | 43% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,818 | 125% | 3,850 | 57% | 8,470 | 43% | 11,165 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,243 | 71% | 7,360 | 57% | 9,280 | 42% | 12,576 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,534 | 71% | 9,200 | 56% | 11,600 | 40% | 16,200 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:45 PM to 6:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 20,307 | 59% | 34,250 | 56% | 36,250 | 41% | 49,125 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 11,948 | 69% | 17,330 | 56% | 21,350 | 42% | 28,671 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 6:00 PM to 7:00 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,733 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,406 | 123% | 4,400 | 56% | 9,680 | 42% | 12,760 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,709 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| Broadway-7 Av express | 72 St | 96 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 11,643 | 62% | 18,800 | 56% | 20,900 | 42% | 27,550 |
| 4 Av express | 59 St | 36 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,798 | 63% | 12,400 | 56% | 14,000 | 43% | 18,120 |
| Fulton St express | Utica Av | Nostrand Av | 7:00 AM to 8:00 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 9,687 | 60% | 16,200 | 56% | 17,400 | 40% | 24,300 |
| Fulton St express | Nostrand Av | Utica Av | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,458 | 70% | 9,200 | 56% | 11,600 | 40% | 16,200 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 612 | 122% | 500 | 56% | 1,100 | 42% | 1,450 |
| Lexington Av local | 59 St | 51 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 11,004 | 56% | 19,800 | 56% | 19,800 | 42% | 26,100 |
| 8 Av express | 34 St-Penn Station | 14 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,445 | 70% | 9,200 | 56% | 11,600 | 40% | 16,200 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,770 | 65% | 11,960 | 56% | 14,000 | 43% | 18,120 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,711 | 122% | 5,500 | 55% | 12,100 | 42% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,148 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,819 | 61% | 14,350 | 55% | 15,950 | 41% | 21,615 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 14,637 | 62% | 23,487 | 55% | 26,588 | 40% | 36,973 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,319 | 121% | 4,400 | 55% | 9,680 | 42% | 12,760 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,041 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,951 | 62% | 22,640 | 55% | 25,520 | 40% | 34,584 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 14,809 | 63% | 23,340 | 55% | 27,100 | 41% | 36,558 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,734 | 63% | 21,710 | 54% | 25,230 | 40% | 34,191 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,779 | 63% | 7,600 | 54% | 8,800 | 41% | 11,600 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,247 | 63% | 8,360 | 54% | 9,680 | 41% | 12,760 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 7,151 | 57% | 12,600 | 54% | 13,200 | 41% | 17,400 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,584 | 119% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| 8 Av express | 125 St | 145 St | 5:45 PM to 6:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 5,491 | 68% | 8,050 | 54% | 10,150 | 39% | 14,175 |
| 8 Av express | 168 St | 145 St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,053 | 65% | 10,850 | 54% | 13,050 | 39% | 18,225 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,379 | 68% | 6,440 | 54% | 8,120 | 40% | 11,004 |
| Jamaica local | Hewes St | Marcy Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,630 | 65% | 8,680 | 54% | 10,440 | 40% | 14,148 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,709 | 55% | 13,900 | 54% | 14,300 | 41% | 18,850 |
| Canarsie | Grand St | Graham Av | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 9,357 | 54% | 17,400 | 54% | 17,400 | 40% | 23,580 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,926 | 68% | 7,287 | 54% | 9,188 | 39% | 12,673 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,550 | 60% | 14,350 | 54% | 15,950 | 40% | 21,615 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 7,054 | 56% | 12,600 | 53% | 13,200 | 41% | 17,400 |
| 53 St | 5 Av/53 St | 7 Av | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 10,831 | 54% | 19,900 | 53% | 20,300 | 39% | 27,510 |
| Flushing local | 69 St | 61 St-Woodside | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,518 | 117% | 3,850 | 53% | 8,470 | 40% | 11,165 |
| Brighton express | Prospect Park | Church Av | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 5,413 | 67% | 8,050 | 53% | 10,150 | 38% | 14,175 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 11,174 | 53% | 21,000 | 53% | 21,000 | 41% | 27,180 |
| Brighton express | Newkirk Plaza | Church Av | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 6,164 | 67% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| Lexington Av local | Grand Central-42 St | 33 St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 11,078 | 53% | 20,900 | 53% | 20,900 | 40% | 27,550 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 4,080 | 63% | 6,500 | 53% | 7,700 | 40% | 10,150 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 11,063 | 53% | 20,880 | 53% | 20,880 | 39% | 28,296 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,559 | 66% | 16,050 | 53% | 19,950 | 39% | 26,859 |
| Flushing local | 74 St-Broadway | 69 St | 4:45 AM to 5:45 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,836 | 116% | 3,300 | 53% | 7,260 | 40% | 9,570 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:45 AM to 9:45 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,403 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Canarsie | Montrose Av | Grand St | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 9,160 | 53% | 17,400 | 53% | 17,400 | 39% | 23,580 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,949 | 60% | 23,240 | 52% | 26,600 | 41% | 34,428 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 8,352 | 58% | 14,350 | 52% | 15,950 | 39% | 21,615 |
| Culver express | Church Av | 7 Av | 7:30 AM to 8:30 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 759 | 66% | 1,150 | 52% | 1,450 | 39% | 1,965 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,863 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,444 | 62% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,878 | 58% | 18,800 | 52% | 20,900 | 39% | 27,550 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,543 | 60% | 12,500 | 52% | 14,500 | 38% | 19,650 |
| SAS Phase 1 | 86 St | 72 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,001 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| 53 St | 7 Av | 5 Av/53 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 9,776 | 54% | 18,050 | 52% | 18,850 | 38% | 25,545 |
| Broadway-7 Av local | 72 St | 79 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,705 | 114% | 5,000 | 52% | 11,000 | 39% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,756 | 114% | 3,300 | 52% | 7,260 | 39% | 9,570 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:00 AM to 9:00 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,668 | 52% | 18,700 | 52% | 18,700 | 39% | 24,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 10,786 | 62% | 17,360 | 52% | 20,880 | 38% | 28,296 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 13,961 | 60% | 23,340 | 52% | 27,100 | 38% | 36,558 |
| 8 Av express | Chambers St | Canal St | 5:30 PM to 6:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 5,228 | 65% | 8,050 | 52% | 10,150 | 37% | 14,175 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,532 | 113% | 4,000 | 52% | 8,800 | 39% | 11,600 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,141 | 58% | 22,640 | 51% | 25,520 | 38% | 34,584 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,707 | 62% | 10,850 | 51% | 13,050 | 37% | 18,225 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,366 | 62% | 8,680 | 51% | 10,440 | 38% | 14,148 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,720 | 65% | 7,287 | 51% | 9,188 | 37% | 12,673 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,027 | 63% | 8,000 | 51% | 9,800 | 40% | 12,684 |
| 4 Av local | Union St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 6,692 | 62% | 10,850 | 51% | 13,050 | 38% | 17,685 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,717 | 113% | 3,300 | 51% | 7,260 | 39% | 9,570 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 10,180 | 63% | 16,180 | 51% | 19,900 | 38% | 26,646 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 10,695 | 51% | 21,000 | 51% | 21,000 | 39% | 27,180 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 7,831 | 52% | 15,200 | 51% | 15,400 | 39% | 20,300 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,612 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| Canarsie | Grand St | Montrose Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,003 | 51% | 19,720 | 51% | 19,720 | 37% | 26,724 |
| Fulton St express | Utica Av | Broadway Junction | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,599 | 61% | 10,850 | 51% | 13,050 | 36% | 18,225 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 556 | 111% | 500 | 51% | 1,100 | 38% | 1,450 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 11,596 | 50% | 22,990 | 50% | 22,990 | 38% | 30,305 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 12,806 | 57% | 22,640 | 50% | 25,520 | 37% | 34,584 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 11,437 | 62% | 18,480 | 50% | 22,800 | 37% | 30,696 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,703 | 62% | 17,330 | 50% | 21,350 | 37% | 28,671 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 12,112 | 60% | 20,130 | 50% | 24,250 | 37% | 32,721 |
| Canarsie | Morgan Av | Montrose Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 9,229 | 50% | 18,560 | 50% | 18,560 | 37% | 25,152 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,187 | 60% | 8,680 | 50% | 10,440 | 37% | 14,148 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 4,372 | 58% | 7,600 | 50% | 8,800 | 38% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,898 | 56% | 8,800 | 49% | 9,900 | 38% | 13,050 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,076 | 51% | 27,800 | 49% | 28,600 | 37% | 37,700 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,137 | 59% | 8,680 | 49% | 10,440 | 36% | 14,148 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 6,199 | 57% | 10,840 | 49% | 12,600 | 38% | 16,308 |
| Broadway-7 Av local | 79 St | 86 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,398 | 108% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Fulton St express | Broadway Junction | Utica Av | 6:30 AM to 7:30 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 7,821 | 55% | 14,350 | 49% | 15,950 | 35% | 22,275 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 6,399 | 59% | 10,850 | 49% | 13,050 | 36% | 17,685 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 4:30 PM to 5:30 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 12,454 | 49% | 25,410 | 49% | 25,410 | 37% | 33,495 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 686 | 95% | 720 | 49% | 1,400 | 38% | 1,812 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,007 | 50% | 13,900 | 49% | 14,300 | 37% | 18,850 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 8,906 | 51% | 17,560 | 49% | 18,200 | 38% | 23,556 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,860 | 59% | 20,130 | 49% | 24,250 | 36% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,968 | 62% | 6,440 | 49% | 8,120 | 36% | 11,004 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 7:45 AM to 8:45 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,662 | 62% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,823 | 61% | 6,246 | 49% | 7,876 | 35% | 10,863 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 8:30 AM to 9:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,270 | 56% | 7,600 | 49% | 8,800 | 37% | 11,600 |
| Culver local | Carroll St | Bergen St | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 10,549 | 56% | 18,950 | 49% | 21,750 | 36% | 29,715 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 9,381 | 48% | 19,360 | 48% | 19,360 | 37% | 25,520 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| Brighton local | Parkside Av | Prospect Park | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,418 | 58% | 9,280 | 48% | 11,200 | 37% | 14,496 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| Brighton express | Church Av | Newkirk Plaza | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,871 | 61% | 8,050 | 48% | 10,150 | 34% | 14,175 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,334 | 50% | 12,600 | 48% | 13,200 | 36% | 17,400 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 10,027 | 53% | 18,800 | 48% | 20,900 | 36% | 27,550 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,771 | 60% | 4,600 | 48% | 5,800 | 34% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 7,352 | 48% | 15,200 | 48% | 15,400 | 36% | 20,300 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 3:00 PM to 4:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,290 | 105% | 6,000 | 48% | 13,200 | 36% | 17,400 |
| Canarsie | Jefferson St | Morgan Av | 6:45 AM to 7:45 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 7,735 | 49% | 15,920 | 48% | 16,240 | 35% | 22,008 |
| Jamaica local | Marcy Av | Hewes St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,861 | 60% | 6,440 | 48% | 8,120 | 35% | 11,004 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 9,914 | 47% | 20,880 | 47% | 20,880 | 35% | 28,296 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,731 | 104% | 5,500 | 47% | 12,100 | 36% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,791 | 47% | 16,500 | 47% | 16,500 | 36% | 21,750 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 2,053 | 124% | 1,650 | 47% | 4,350 | 35% | 5,895 |
| 8 Av express | 145 St | 168 St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,471 | 59% | 9,200 | 47% | 11,600 | 34% | 16,200 |
| Canarsie | Montrose Av | Morgan Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,297 | 47% | 19,720 | 47% | 19,720 | 35% | 26,724 |
| Flushing express | Junction Blvd | 74 St-Broadway | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 7,412 | 48% | 15,290 | 47% | 15,730 | 36% | 20,735 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 4:30 AM to 5:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 518 | 104% | 500 | 47% | 1,100 | 36% | 1,450 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 9,323 | 53% | 17,600 | 47% | 19,800 | 36% | 26,100 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 10,354 | 47% | 22,000 | 47% | 22,000 | 36% | 29,000 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,507 | 52% | 14,350 | 47% | 15,950 | 35% | 21,615 |
| Lexington Av local | 68 St-Hunter College | 77 St | 6:00 AM to 7:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 3,104 | 103% | 3,000 | 47% | 6,600 | 36% | 8,700 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,767 | 53% | 16,400 | 47% | 18,700 | 36% | 24,650 |
| Jerome Av local | 167 St | 170 St | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 4,640 | 103% | 4,500 | 47% | 9,900 | 36% | 13,050 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 8,523 | 49% | 17,560 | 47% | 18,200 | 36% | 23,556 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:00 PM to 5:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 8,237 | 54% | 15,300 | 47% | 17,600 | 36% | 23,200 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,343 | 56% | 20,130 | 47% | 24,250 | 35% | 32,721 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,833 | 50% | 23,900 | 47% | 25,300 | 35% | 33,350 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,659 | 57% | 18,850 | 47% | 22,850 | 34% | 30,909 |
| Astoria | Broadway | 36 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 9,789 | 47% | 21,000 | 47% | 21,000 | 36% | 27,180 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,659 | 48% | 13,900 | 47% | 14,300 | 35% | 18,850 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 7,959 | 58% | 13,620 | 47% | 17,100 | 35% | 23,022 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 11,770 | 49% | 23,900 | 47% | 25,300 | 35% | 33,350 |
| Jerome Av local | 170 St | 167 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,646 | 48% | 13,900 | 46% | 14,300 | 35% | 18,850 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 12,930 | 52% | 24,880 | 46% | 27,840 | 34% | 37,728 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 9,149 | 52% | 17,600 | 46% | 19,800 | 35% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,099 | 48% | 12,600 | 46% | 13,200 | 35% | 17,400 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 7:30 AM to 8:30 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,681 | 58% | 8,050 | 46% | 10,150 | 33% | 14,175 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,868 | 58% | 6,720 | 46% | 8,400 | 36% | 10,872 |
| Broadway-7 Av local | 86 St | 96 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,064 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Sea Beach | 8 Av | 59 St | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 4,508 | 56% | 8,000 | 46% | 9,800 | 36% | 12,684 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 5,036 | 52% | 9,700 | 46% | 11,000 | 35% | 14,500 |
| Canarsie | DeKalb Av | Jefferson St | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,017 | 46% | 19,720 | 46% | 19,720 | 34% | 26,724 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 9,049 | 46% | 19,800 | 46% | 19,800 | 35% | 26,100 |
| Pelham express | Parkchester | Hunts Point Av | 5:30 AM to 6:30 AM | 2 ![6X](/src/mta_od_data/bullets/6X.svg) | 2.0 | 1,004 | 100% | 1,000 | 46% | 2,200 | 35% | 2,900 |
| Lexington Av local | 33 St | Grand Central-42 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,526 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,585 | 57% | 6,246 | 46% | 7,876 | 33% | 10,863 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 8:45 AM to 9:45 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,502 | 51% | 22,446 | 46% | 25,276 | 33% | 35,163 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,664 | 54% | 17,740 | 45% | 21,300 | 34% | 28,458 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 6:45 AM to 7:45 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,991 | 50% | 10,000 | 45% | 11,000 | 34% | 14,500 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 5,384 | 45% | 11,880 | 45% | 11,880 | 34% | 15,660 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 10,966 | 49% | 22,600 | 45% | 24,200 | 34% | 31,900 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,942 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,396 | 51% | 16,400 | 45% | 18,700 | 34% | 24,650 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,342 | 47% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| 4 Av local | Atlantic Av | Union St | 5:45 PM to 6:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 5,200 | 57% | 9,200 | 45% | 11,600 | 33% | 15,720 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,873 | 50% | 17,600 | 45% | 19,800 | 34% | 26,100 |
| Jamaica local | Hewes St | Lorimer St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,635 | 56% | 6,440 | 45% | 8,120 | 33% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 5,011 | 54% | 9,280 | 45% | 11,200 | 35% | 14,496 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 8,903 | 55% | 16,180 | 45% | 19,900 | 33% | 26,646 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,359 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 7:00 AM to 8:00 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,860 | 45% | 15,200 | 45% | 15,400 | 34% | 20,300 |
| Lexington Av local | 28 St | 23 St-Baruch College | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,292 | 44% | 18,700 | 44% | 18,700 | 34% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,385 | 50% | 8,800 | 44% | 9,900 | 34% | 13,050 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,623 | 53% | 8,680 | 44% | 10,440 | 33% | 14,148 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 16,053 | 47% | 34,250 | 44% | 36,250 | 33% | 49,125 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,271 | 44% | 18,700 | 44% | 18,700 | 34% | 24,650 |
| Pelham express | Parkchester | Hunts Point Av | 5:45 AM to 6:45 AM | 3 ![6X](/src/mta_od_data/bullets/6X.svg) | 3.0 | 1,459 | 97% | 1,500 | 44% | 3,300 | 34% | 4,350 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 8,196 | 56% | 14,720 | 44% | 18,560 | 33% | 25,152 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,563 | 51% | 10,840 | 44% | 12,600 | 34% | 16,308 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,295 | 45% | 13,900 | 44% | 14,300 | 33% | 18,850 |
| 8 Av express | Canal St | Chambers St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 7,640 | 47% | 16,200 | 44% | 17,400 | 31% | 24,300 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,681 | 44% | 19,800 | 44% | 19,800 | 33% | 26,100 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 5:45 PM to 6:45 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 10,409 | 51% | 20,596 | 44% | 23,826 | 31% | 33,138 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,547 | 55% | 6,440 | 44% | 8,120 | 32% | 11,004 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,802 | 48% | 10,000 | 44% | 11,000 | 33% | 14,500 |
| Culver express | Jay St-MetroTech | 7 Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 633 | 55% | 1,150 | 44% | 1,450 | 32% | 1,965 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,626 | 49% | 17,600 | 44% | 19,800 | 33% | 26,100 |
| Broadway-7 Av local | 79 St | 72 St | 9:00 AM to 10:00 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,741 | 46% | 12,600 | 43% | 13,200 | 33% | 17,400 |
| Canarsie | Morgan Av | Jefferson St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,572 | 43% | 19,720 | 43% | 19,720 | 32% | 26,724 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 7:45 AM to 8:45 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 10,437 | 46% | 22,600 | 43% | 24,200 | 33% | 31,900 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 4,226 | 53% | 8,000 | 43% | 9,800 | 33% | 12,684 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,501 | 54% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| SAS Phase 1 | 72 St | 86 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,036 | 50% | 11,960 | 43% | 14,000 | 33% | 18,120 |
| Brighton local | Church Av | Parkside Av | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,828 | 52% | 9,280 | 43% | 11,200 | 33% | 14,496 |
| 4 Av local | 4 Av-9 St | Union St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,623 | 52% | 10,850 | 43% | 13,050 | 32% | 17,685 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,160 | 44% | 13,900 | 43% | 14,300 | 33% | 18,850 |
| Brighton express | Kings Hwy | Newkirk Plaza | 8:00 AM to 9:00 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,995 | 54% | 9,200 | 43% | 11,600 | 31% | 16,200 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,992 | 54% | 9,200 | 43% | 11,600 | 31% | 16,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 9:00 AM to 10:00 AM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 9,884 | 43% | 22,990 | 43% | 22,990 | 33% | 30,305 |
| Jerome Av local | 170 St | Mt Eden Av | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 4,252 | 94% | 4,500 | 43% | 9,900 | 33% | 13,050 |
| 6 Av local | 14 St | 23 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 10,827 | 50% | 21,710 | 43% | 25,230 | 32% | 34,191 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:15 AM to 9:15 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,840 | 45% | 23,900 | 43% | 25,300 | 33% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 3:45 PM to 4:45 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 8,808 | 43% | 20,570 | 43% | 20,570 | 32% | 27,115 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,474 | 54% | 6,440 | 43% | 8,120 | 32% | 11,004 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,967 | 54% | 7,360 | 43% | 9,280 | 32% | 12,576 |
| Broadway-7 Av local | 28 St | 23 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,637 | 94% | 6,000 | 43% | 13,200 | 32% | 17,400 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 10,790 | 45% | 23,900 | 43% | 25,300 | 32% | 33,350 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,096 | 44% | 13,900 | 43% | 14,300 | 32% | 18,850 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 7:45 AM to 8:45 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 7,885 | 53% | 14,900 | 43% | 18,500 | 32% | 24,834 |
| Jamaica express | Myrtle Av | Marcy Av | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,483 | 54% | 2,760 | 43% | 3,480 | 31% | 4,716 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,623 | 45% | 12,600 | 43% | 13,200 | 32% | 17,400 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,746 | 49% | 7,600 | 43% | 8,800 | 32% | 11,600 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 3:45 PM to 4:45 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 8,756 | 43% | 20,570 | 43% | 20,570 | 32% | 27,115 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,757 | 51% | 9,280 | 42% | 11,200 | 33% | 14,496 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,983 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 6:45 AM to 7:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,922 | 53% | 7,360 | 42% | 9,280 | 31% | 12,576 |
| Nassau St | Delancey St-Essex St | Bowery | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,902 | 49% | 10,000 | 42% | 11,600 | 31% | 15,720 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,545 | 53% | 6,720 | 42% | 8,400 | 33% | 10,872 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 11,080 | 48% | 23,030 | 42% | 26,390 | 31% | 35,763 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,618 | 46% | 10,000 | 42% | 11,000 | 32% | 14,500 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,125 | 53% | 4,025 | 42% | 5,075 | 30% | 7,088 |
| White Plains Rd local | Jackson Av | Prospect Av | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 4,146 | 49% | 8,500 | 42% | 9,900 | 32% | 13,050 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 8,272 | 47% | 17,600 | 42% | 19,800 | 32% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 4:30 PM to 5:30 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 21.0 | 10,612 | 42% | 25,410 | 42% | 25,410 | 32% | 33,495 |
| 4 Av local | Prospect Av | 4 Av-9 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,447 | 50% | 10,850 | 42% | 13,050 | 31% | 17,685 |
| 4 Av local | 45 St | 36 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,429 | 50% | 10,850 | 42% | 13,050 | 31% | 17,685 |
| Nassau St | Bowery | Canal St | 8:30 AM to 9:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 4,336 | 50% | 8,680 | 42% | 10,440 | 31% | 14,148 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 7:00 AM to 8:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,651 | 50% | 9,280 | 42% | 11,200 | 32% | 14,496 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,753 | 47% | 16,400 | 41% | 18,700 | 31% | 24,650 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,747 | 47% | 16,500 | 41% | 18,700 | 31% | 24,650 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 8,153 | 52% | 15,640 | 41% | 19,720 | 31% | 26,724 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,364 | 91% | 1,500 | 41% | 3,300 | 31% | 4,350 |
| Canarsie | 14 St-Union Sq | 6 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 10,069 | 41% | 24,360 | 41% | 24,360 | 30% | 33,012 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,183 | 46% | 17,600 | 41% | 19,800 | 31% | 26,100 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,175 | 41% | 19,800 | 41% | 19,800 | 31% | 26,100 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 10,416 | 48% | 21,710 | 41% | 25,230 | 30% | 34,191 |
| Flushing express | Junction Blvd | Mets-Willets Point | 5:00 PM to 6:00 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 11.0 | 5,493 | 44% | 12,430 | 41% | 13,310 | 31% | 17,545 |
| Jamaica local | Kosciuszko St | Myrtle Av | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,824 | 52% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,874 | 47% | 23,030 | 41% | 26,390 | 30% | 35,763 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,966 | 48% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:00 PM to 6:00 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,578 | 52% | 6,900 | 41% | 8,700 | 29% | 12,150 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,612 | 90% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,591 | 49% | 9,280 | 41% | 11,200 | 32% | 14,496 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:45 PM to 6:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 11,521 | 45% | 25,410 | 41% | 28,130 | 30% | 38,121 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,955 | 44% | 11,300 | 41% | 12,100 | 31% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,583 | 49% | 9,280 | 41% | 11,200 | 32% | 14,496 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 8:45 AM to 9:45 AM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,448 | 46% | 9,680 | 41% | 10,890 | 31% | 14,355 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 449 | 50% | 900 | 41% | 1,100 | 31% | 1,450 |
| Lexington Av local | 23 St-Baruch College | 28 St | 8:00 AM to 9:00 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,625 | 41% | 18,700 | 41% | 18,700 | 31% | 24,650 |
| Jamaica local | Lorimer St | Flushing Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,301 | 51% | 6,440 | 41% | 8,120 | 30% | 11,004 |
| Astoria | 36 Av | Broadway | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,961 | 41% | 19,280 | 41% | 19,600 | 31% | 25,368 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,006 | 47% | 23,340 | 41% | 27,100 | 30% | 36,558 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,546 | 49% | 9,280 | 41% | 11,200 | 31% | 14,496 |
| Jamaica local | Flushing Av | Myrtle Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,296 | 51% | 6,440 | 41% | 8,120 | 30% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,018 | 46% | 8,800 | 41% | 9,900 | 31% | 13,050 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,973 | 50% | 8,000 | 41% | 9,800 | 31% | 12,684 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 8,447 | 45% | 18,800 | 40% | 20,900 | 31% | 27,550 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,097 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,981 | 45% | 17,600 | 40% | 19,800 | 31% | 26,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,830 | 47% | 12,500 | 40% | 14,500 | 30% | 19,650 |
| Canarsie | Jefferson St | DeKalb Av | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 7,460 | 40% | 18,560 | 40% | 18,560 | 30% | 25,152 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 8,155 | 48% | 17,100 | 40% | 20,300 | 29% | 27,750 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,730 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Pelham express | Hunts Point Av | Parkchester | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,526 | 46% | 7,600 | 40% | 8,800 | 30% | 11,600 |
| 53 St | 7 Av | 50 St | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 6,963 | 43% | 16,200 | 40% | 17,400 | 30% | 23,580 |
| Lexington Av local | 28 St | 33 St | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,913 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| Culver local | Smith-9 Sts | Carroll St | 8:15 AM to 9:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,392 | 47% | 17,925 | 40% | 21,025 | 29% | 28,762 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,707 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,906 | 49% | 8,000 | 40% | 9,800 | 31% | 12,684 |
| Broadway-7 Av local | 23 St | 28 St | 4:00 PM to 5:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,810 | 43% | 11,300 | 40% | 12,100 | 30% | 15,950 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,362 | 44% | 10,000 | 40% | 11,000 | 30% | 14,500 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,620 | 45% | 18,950 | 40% | 21,750 | 29% | 29,715 |
| Broadway-7 Av local | 86 St | 79 St | 7:15 AM to 8:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,663 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 554 | 77% | 720 | 40% | 1,400 | 31% | 1,812 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 6:30 AM to 7:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,746 | 50% | 5,520 | 39% | 6,960 | 29% | 9,432 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,575 | 50% | 9,200 | 39% | 11,600 | 29% | 15,720 |
| Flushing local | 111 St | Mets-Willets Point | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,331 | 47% | 7,150 | 39% | 8,470 | 30% | 11,165 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,870 | 44% | 8,800 | 39% | 9,900 | 30% | 13,050 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,737 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 7,894 | 40% | 19,900 | 39% | 20,300 | 29% | 27,510 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,849 | 41% | 14,440 | 39% | 15,080 | 29% | 20,436 |
| Pelham local | Cypress Av | Brook Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,410 | 85% | 4,000 | 39% | 8,800 | 29% | 11,600 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 7,635 | 49% | 15,640 | 39% | 19,720 | 29% | 26,724 |
| White Plains Rd local | Prospect Av | Intervale Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,671 | 45% | 10,300 | 39% | 12,100 | 29% | 15,950 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,916 | 49% | 8,050 | 39% | 10,150 | 28% | 14,175 |
| Jamaica express | Marcy Av | Myrtle Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 4,027 | 46% | 8,680 | 39% | 10,440 | 28% | 14,148 |
| 4 Av local | Union St | 4 Av-9 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,028 | 46% | 10,850 | 39% | 13,050 | 28% | 17,685 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,959 | 85% | 3,500 | 38% | 7,700 | 29% | 10,150 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 6,370 | 48% | 13,146 | 38% | 16,576 | 28% | 23,013 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 7,597 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,220 | 42% | 10,000 | 38% | 11,000 | 29% | 14,500 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,156 | 44% | 16,400 | 38% | 18,700 | 29% | 24,650 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,998 | 38% | 20,900 | 38% | 20,900 | 29% | 27,550 |
| Fulton St express | Broadway Junction | Euclid Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,435 | 48% | 9,200 | 38% | 11,600 | 27% | 16,200 |
| Brighton local | Parkside Av | Church Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,811 | 44% | 10,840 | 38% | 12,600 | 30% | 16,308 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,346 | 84% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,257 | 46% | 9,280 | 38% | 11,200 | 29% | 14,496 |
| Broadway-7 Av local | 23 St | 18 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,016 | 84% | 6,000 | 38% | 13,200 | 29% | 17,400 |
| Pelham local | Longwood Av | E 149 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,336 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,646 | 100% | 1,650 | 38% | 4,350 | 28% | 5,895 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 23.0 | 12,619 | 41% | 30,550 | 38% | 33,350 | 28% | 45,195 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,406 | 39% | 13,900 | 38% | 14,300 | 29% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,704 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 2,192 | 100% | 2,200 | 38% | 5,800 | 27% | 8,100 |
| Fulton St express | Euclid Av | Broadway Junction | 5:30 AM to 6:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,733 | 99% | 2,750 | 38% | 7,250 | 27% | 10,125 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,559 | 40% | 11,300 | 38% | 12,100 | 29% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,219 | 45% | 9,280 | 38% | 11,200 | 29% | 14,496 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,495 | 47% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,492 | 47% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Dyre Av | Morris Park | E 180 St | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,481 | 46% | 5,400 | 38% | 6,600 | 29% | 8,700 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,438 | 42% | 17,600 | 38% | 19,800 | 28% | 26,100 |
| 4 Av local | 36 St | 45 St | 4:30 PM to 5:30 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 3,810 | 47% | 8,050 | 38% | 10,150 | 28% | 13,755 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,712 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,711 | 43% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,793 | 41% | 18,800 | 37% | 20,900 | 28% | 27,550 |
| White Plains Rd local | Intervale Av | Simpson St | 4:00 PM to 5:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,905 | 43% | 11,500 | 37% | 13,200 | 28% | 17,400 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,755 | 41% | 18,800 | 37% | 20,900 | 28% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,657 | 42% | 8,800 | 37% | 9,900 | 28% | 13,050 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,994 | 46% | 6,440 | 37% | 8,120 | 27% | 11,004 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,240 | 81% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| 4 Av local | 25 St | Prospect Av | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,803 | 44% | 10,850 | 37% | 13,050 | 27% | 17,685 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,870 | 42% | 16,400 | 37% | 18,700 | 28% | 24,650 |
| Jamaica local | Gates Av | Kosciuszko St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,833 | 44% | 8,680 | 37% | 10,440 | 27% | 14,148 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 6,388 | 39% | 16,200 | 37% | 17,400 | 27% | 23,580 |
| Nostrand Av | Sterling St | President St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 6,859 | 42% | 16,400 | 37% | 18,700 | 28% | 24,650 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,996 | 44% | 4,500 | 36% | 5,500 | 28% | 7,250 |
| 8 Av local | Canal St | Chambers St | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,851 | 46% | 6,246 | 36% | 7,876 | 26% | 10,863 |
| Lexington Av local | 77 St | 86 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,365 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 9:00 AM to 10:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,934 | 46% | 6,440 | 36% | 8,120 | 27% | 11,004 |
| White Plains Rd local | Prospect Av | Jackson Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,968 | 41% | 9,700 | 36% | 11,000 | 27% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,697 | 43% | 10,850 | 36% | 13,050 | 27% | 17,685 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:45 AM to 8:45 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 5,660 | 37% | 15,290 | 36% | 15,730 | 27% | 20,735 |
| Broadway-7 Av local | 96 St | 86 St | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,538 | 36% | 15,200 | 36% | 15,400 | 27% | 20,300 |
| 4 Av local | 53 St | 45 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,158 | 45% | 9,200 | 36% | 11,600 | 26% | 15,720 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,006 | 43% | 9,280 | 36% | 11,200 | 28% | 14,496 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,072 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 5:15 AM to 6:15 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,453 | 78% | 4,400 | 36% | 9,680 | 27% | 12,760 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 5,792 | 36% | 15,920 | 36% | 16,240 | 26% | 22,008 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,060 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| 4 Av local | Prospect Av | 25 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,135 | 45% | 9,200 | 36% | 11,600 | 26% | 15,720 |
| Astoria | 30 Av | Broadway | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,475 | 36% | 21,000 | 36% | 21,000 | 28% | 27,180 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,160 | 41% | 12,500 | 36% | 14,500 | 26% | 19,650 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,414 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,289 | 45% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,844 | 35% | 16,500 | 35% | 16,500 | 27% | 21,750 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,282 | 45% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,722 | 42% | 6,500 | 35% | 7,700 | 27% | 10,150 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 6,608 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| 8 Av local | 81 St | 72 St | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 5,847 | 44% | 13,146 | 35% | 16,576 | 25% | 23,013 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,273 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,273 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Jamaica local | Myrtle Av | Kosciuszko St | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,861 | 93% | 3,080 | 35% | 8,120 | 26% | 11,004 |
| Jerome Av local | Burnside Av | 176 St | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 4,643 | 37% | 12,600 | 35% | 13,200 | 27% | 17,400 |
| Brighton local | Beverley Rd | Church Av | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,431 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Fulton St local | Nostrand Av | Franklin Av | 8:45 AM to 9:45 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,769 | 44% | 6,246 | 35% | 7,876 | 25% | 10,863 |
| Broadway-7 Av local | 18 St | 23 St | 4:00 PM to 5:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,635 | 37% | 12,600 | 35% | 13,200 | 27% | 17,400 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,846 | 44% | 6,440 | 35% | 8,120 | 26% | 11,004 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,920 | 42% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Lexington Av local | 86 St | 96 St | 6:15 AM to 7:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,692 | 77% | 3,500 | 35% | 7,700 | 27% | 10,150 |
| Nassau St | Canal St | Bowery | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,242 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,676 | 35% | 22,000 | 35% | 22,000 | 26% | 29,000 |
| Broadway-7 Av local | 18 St | 14 St | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,982 | 77% | 6,500 | 35% | 14,300 | 26% | 18,850 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 3,058 | 40% | 7,600 | 35% | 8,800 | 26% | 11,600 |
| 8 Av express | 125 St | 145 St | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,403 | 68% | 5,040 | 35% | 9,800 | 27% | 12,684 |
| 4 Av local | 36 St | 25 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,517 | 42% | 10,850 | 35% | 13,050 | 26% | 17,685 |
| White Plains Rd local | Simpson St | Freeman St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,560 | 41% | 11,200 | 35% | 13,200 | 26% | 17,400 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,587 | 38% | 20,100 | 34% | 22,000 | 26% | 29,000 |
| 8 Av local | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 8,716 | 39% | 22,446 | 34% | 25,276 | 25% | 34,443 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,823 | 39% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,789 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,967 | 38% | 20,800 | 34% | 23,200 | 25% | 31,680 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,438 | 67% | 2,160 | 34% | 4,200 | 26% | 5,436 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,451 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 3,461 | 90% | 3,850 | 34% | 10,150 | 25% | 13,755 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,899 | 36% | 16,200 | 34% | 17,400 | 25% | 23,580 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,422 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,746 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 1,470 | 89% | 1,650 | 34% | 4,350 | 24% | 6,075 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,456 | 35% | 12,600 | 34% | 13,200 | 26% | 17,400 |
| 4 Av local | 25 St | 36 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,906 | 42% | 9,200 | 34% | 11,600 | 25% | 15,720 |
| Concourse local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,928 | 42% | 6,900 | 34% | 8,700 | 24% | 12,150 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 7,395 | 41% | 17,880 | 34% | 22,040 | 25% | 29,868 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,431 | 88% | 2,750 | 34% | 7,250 | 25% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,422 | 35% | 12,600 | 34% | 13,200 | 25% | 17,400 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,824 | 36% | 16,200 | 33% | 17,400 | 25% | 23,580 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,395 | 36% | 31,850 | 33% | 34,050 | 25% | 44,865 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,810 | 36% | 16,200 | 33% | 17,400 | 25% | 23,580 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,932 | 73% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,864 | 42% | 9,200 | 33% | 11,600 | 24% | 16,200 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,622 | 42% | 6,246 | 33% | 7,876 | 24% | 10,863 |
| Jerome Av local | Burnside Av | 183 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,662 | 37% | 10,000 | 33% | 11,000 | 25% | 14,500 |
| Lexington Av local | 110 St | 103 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,945 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,826 | 36% | 30,200 | 33% | 32,600 | 25% | 42,900 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,174 | 38% | 16,400 | 33% | 18,700 | 25% | 24,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 6:15 AM to 7:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,308 | 87% | 4,950 | 33% | 13,050 | 24% | 18,225 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,170 | 38% | 16,400 | 33% | 18,700 | 25% | 24,650 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,676 | 42% | 6,440 | 33% | 8,120 | 24% | 11,004 |
| White Plains Rd local | Intervale Av | Prospect Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,614 | 37% | 9,700 | 33% | 11,000 | 25% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,676 | 40% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| Culver local | Carroll St | Smith-9 Sts | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,898 | 38% | 18,375 | 33% | 21,025 | 24% | 28,702 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,884 | 38% | 7,600 | 33% | 8,800 | 25% | 11,600 |
| 8 Av local | 86 St | 81 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,896 | 41% | 14,296 | 33% | 18,026 | 24% | 25,038 |
| Jamaica local | Halsey St | Gates Av | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,414 | 39% | 8,680 | 33% | 10,440 | 24% | 14,148 |
| Nostrand Av | Winthrop St | Sterling St | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,471 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Sea Beach | 18 Av | New Utrecht Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,653 | 39% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 8:00 AM to 9:00 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 6,084 | 33% | 18,700 | 33% | 18,700 | 25% | 24,650 |
| Brighton local | Church Av | Beverley Rd | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,629 | 39% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| White Plains Rd local | Freeman St | 174 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,277 | 38% | 11,200 | 32% | 13,200 | 25% | 17,400 |
| 4 Av local | 45 St | 53 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,757 | 41% | 9,200 | 32% | 11,600 | 24% | 15,720 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:15 AM to 6:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,351 | 63% | 2,160 | 32% | 4,200 | 25% | 5,436 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,859 | 84% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,968 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Lexington Av local | 96 St | 103 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 5,265 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,448 | 34% | 27,996 | 32% | 29,626 | 23% | 40,338 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 8,983 | 34% | 26,146 | 32% | 28,176 | 23% | 38,373 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,772 | 40% | 6,900 | 32% | 8,700 | 23% | 12,150 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,586 | 40% | 6,440 | 32% | 8,120 | 23% | 11,004 |
| Broadway-7 Av local | 14 St | 18 St | 4:00 PM to 5:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,201 | 33% | 12,600 | 32% | 13,200 | 24% | 17,400 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 7 ![R](/src/mta_od_data/bullets/R.svg) | 14.0 | 5,809 | 40% | 14,490 | 32% | 18,270 | 23% | 24,759 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,610 | 37% | 12,500 | 32% | 14,500 | 23% | 20,250 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,581 | 40% | 6,440 | 32% | 8,120 | 23% | 11,004 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,914 | 36% | 18,950 | 32% | 21,750 | 23% | 29,715 |
| Fulton St local | Ralph Av | Utica Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,843 | 84% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,799 | 40% | 17,200 | 32% | 21,400 | 24% | 28,404 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,528 | 34% | 16,200 | 32% | 17,400 | 23% | 23,580 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,998 | 37% | 10,840 | 32% | 12,600 | 25% | 16,308 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 5:45 PM to 6:45 PM | 16 ![6](/src/mta_od_data/bullets/6.svg) | 16.0 | 5,572 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,478 | 35% | 10,000 | 32% | 11,000 | 24% | 14,500 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,778 | 37% | 7,600 | 32% | 8,800 | 24% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,087 | 39% | 8,000 | 31% | 9,800 | 24% | 12,684 |
| Queens Blvd local | Steinway St | 36 St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 6,571 | 40% | 16,560 | 31% | 20,880 | 23% | 28,296 |
| 8 Av local | 72 St | 81 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 5,214 | 40% | 13,146 | 31% | 16,576 | 23% | 23,013 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,509 | 38% | 9,280 | 31% | 11,200 | 24% | 14,496 |
| White Plains Rd local | Simpson St | Intervale Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,446 | 36% | 9,700 | 31% | 11,000 | 24% | 14,500 |
| Astoria | Broadway | 30 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,129 | 32% | 19,280 | 31% | 19,600 | 24% | 25,368 |
| Queens Blvd local | 36 St | Queens Plaza | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 3.0 | 1,359 | 82% | 1,650 | 31% | 4,350 | 23% | 5,895 |
| Lexington Av local | 103 St | 110 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 5,141 | 31% | 16,500 | 31% | 16,500 | 24% | 21,750 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,166 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,077 | 68% | 4,500 | 31% | 9,900 | 24% | 13,050 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 8:00 AM to 9:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,734 | 36% | 7,600 | 31% | 8,800 | 24% | 11,600 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,149 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| Lexington Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,487 | 31% | 20,900 | 31% | 20,900 | 24% | 27,550 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 5,017 | 32% | 15,920 | 31% | 16,240 | 23% | 22,008 |
| Culver express | 7 Av | Church Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 445 | 39% | 1,150 | 31% | 1,450 | 23% | 1,965 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:15 PM to 5:15 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 4,883 | 34% | 14,350 | 31% | 15,950 | 23% | 21,615 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,358 | 31% | 13,900 | 30% | 14,300 | 23% | 18,850 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,472 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Concourse local | 145 St | 155 St | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,410 | 59% | 5,760 | 30% | 11,200 | 24% | 14,496 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 8,576 | 33% | 26,146 | 30% | 28,176 | 22% | 38,373 |
| Fulton St local | Rockaway Av | Ralph Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,765 | 80% | 2,200 | 30% | 5,800 | 22% | 8,100 |
| Nassau St | Canal St | Chambers St | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,529 | 35% | 10,000 | 30% | 11,600 | 22% | 15,720 |
| Myrtle Av | Knickerbocker Av | Central Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,819 | 38% | 7,360 | 30% | 9,280 | 22% | 12,576 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,678 | 33% | 20,100 | 30% | 22,000 | 23% | 29,000 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,332 | 36% | 6,500 | 30% | 7,700 | 23% | 10,150 |
| Lexington Av local | 125 St | 116 St | 5:00 AM to 6:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 1,997 | 67% | 3,000 | 30% | 6,600 | 23% | 8,700 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 3,592 | 30% | 11,880 | 30% | 11,880 | 23% | 15,660 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,969 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Fulton St local | Franklin Av | Nostrand Av | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,373 | 38% | 6,246 | 30% | 7,876 | 22% | 10,863 |
| 8 Av local | Chambers St | Canal St | 9:00 AM to 10:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,371 | 38% | 6,246 | 30% | 7,876 | 22% | 10,863 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,973 | 32% | 12,600 | 30% | 13,200 | 23% | 17,400 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,312 | 36% | 6,500 | 30% | 7,700 | 23% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,034 | 79% | 3,850 | 30% | 10,150 | 21% | 14,175 |
| Broadway-7 Av local | Houston St | Canal St | 8:00 AM to 9:00 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 5,585 | 30% | 18,700 | 30% | 18,700 | 23% | 24,650 |
| Brighton local | Beverley Rd | Cortelyou Rd | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,926 | 37% | 8,000 | 30% | 9,800 | 23% | 12,684 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 9,730 | 32% | 30,200 | 30% | 32,600 | 23% | 42,900 |
| Dyre Av | Pelham Pkwy | Morris Park | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,968 | 36% | 5,400 | 30% | 6,600 | 23% | 8,700 |
| Myrtle Av | Central Av | Knickerbocker Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,421 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,336 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 9,279 | 33% | 28,480 | 30% | 31,200 | 23% | 41,088 |
| Jamaica local | Kosciuszko St | Gates Av | 6:15 PM to 7:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,758 | 78% | 3,520 | 30% | 9,280 | 22% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,409 | 37% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Sea Beach | New Utrecht Av | 18 Av | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,904 | 36% | 8,000 | 30% | 9,800 | 23% | 12,684 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,906 | 35% | 11,200 | 30% | 13,200 | 22% | 17,400 |
| Queens Blvd local | 36 St | Steinway St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 6,167 | 37% | 16,560 | 30% | 20,880 | 22% | 28,296 |
| Jerome Av local | 183 St | Fordham Rd | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,246 | 32% | 10,000 | 30% | 11,000 | 22% | 14,500 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,385 | 37% | 6,440 | 29% | 8,120 | 22% | 11,004 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 10,425 | 31% | 33,500 | 29% | 35,500 | 22% | 46,830 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 7,460 | 32% | 23,255 | 29% | 25,413 | 22% | 34,597 |
| Concourse express | Fordham Rd | Tremont Av | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,462 | 37% | 6,720 | 29% | 8,400 | 23% | 10,872 |
| Nostrand Av | Church Av | Winthrop St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,479 | 33% | 16,400 | 29% | 18,700 | 22% | 24,650 |
| 8 Av local | 14 St | 23 St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 7,382 | 33% | 22,446 | 29% | 25,276 | 21% | 34,443 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,566 | 34% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:15 PM to 4:15 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,244 | 64% | 3,500 | 29% | 7,700 | 22% | 10,150 |
| Flushing local | 111 St | 103 St-Corona Plaza | 8:45 AM to 9:45 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,819 | 34% | 8,360 | 29% | 9,680 | 22% | 12,760 |
| Lexington Av local | 110 St | 116 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,124 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Broadway local | 23 St | 28 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,227 | 36% | 17,200 | 29% | 21,400 | 22% | 28,404 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,219 | 77% | 5,500 | 29% | 14,500 | 21% | 19,650 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 6,703 | 31% | 21,300 | 29% | 23,100 | 22% | 30,450 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,006 | 76% | 1,320 | 29% | 3,480 | 21% | 4,716 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,932 | 36% | 8,050 | 29% | 10,150 | 21% | 14,175 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,273 | 36% | 6,246 | 29% | 7,876 | 21% | 10,863 |
| Sea Beach | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,227 | 35% | 9,280 | 29% | 11,200 | 22% | 14,496 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,799 | 34% | 11,200 | 29% | 13,200 | 22% | 17,400 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,666 | 76% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,163 | 33% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,998 | 36% | 5,520 | 29% | 6,960 | 21% | 9,432 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,680 | 32% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,520 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 4:15 PM to 5:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,719 | 34% | 10,850 | 29% | 13,050 | 20% | 18,225 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,496 | 33% | 7,600 | 28% | 8,800 | 22% | 11,600 |
| Dyre Av | E 180 St | Morris Park | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,870 | 35% | 5,400 | 28% | 6,600 | 21% | 8,700 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,642 | 75% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,102 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| White Plains Rd local | Freeman St | Simpson St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,731 | 32% | 11,500 | 28% | 13,200 | 21% | 17,400 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,282 | 32% | 16,400 | 28% | 18,700 | 21% | 24,650 |
| 8 Av local | 81 St | 86 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,668 | 36% | 13,146 | 28% | 16,576 | 20% | 23,013 |
| Lexington Av local | Bleecker St | Astor Pl | 5:30 PM to 6:30 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,241 | 28% | 18,700 | 28% | 18,700 | 21% | 24,650 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,684 | 33% | 17,100 | 28% | 20,300 | 20% | 27,750 |
| Queens Blvd local | 46 St | Steinway St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,352 | 74% | 3,190 | 28% | 8,410 | 21% | 11,397 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 7:00 PM to 8:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,738 | 54% | 5,040 | 28% | 9,800 | 22% | 12,684 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,430 | 74% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 2,149 | 33% | 6,500 | 28% | 7,700 | 21% | 10,150 |
| Broadway-7 Av local | Canal St | Houston St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,597 | 28% | 16,500 | 28% | 16,500 | 21% | 21,750 |
| Queens Blvd local | Steinway St | 46 St | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 5,640 | 73% | 7,700 | 28% | 20,300 | 21% | 27,510 |
| 8 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,004 | 35% | 14,296 | 28% | 18,026 | 20% | 25,038 |
| 4 Av local | 59 St | 53 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,612 | 33% | 10,850 | 28% | 13,050 | 20% | 17,685 |
| Lexington Av local | 116 St | 125 St | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 4,565 | 28% | 16,500 | 28% | 16,500 | 21% | 21,750 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:30 AM to 9:30 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 6,297 | 34% | 18,480 | 28% | 22,800 | 21% | 30,216 |
| 4 Av local | 53 St | 59 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,202 | 35% | 9,200 | 28% | 11,600 | 20% | 15,720 |
| Jamaica local | Chauncey St | Halsey St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,877 | 33% | 8,680 | 28% | 10,440 | 20% | 14,148 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,210 | 61% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,645 | 27% | 24,200 | 27% | 24,200 | 21% | 31,900 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 8,543 | 30% | 28,480 | 27% | 31,200 | 21% | 41,088 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,586 | 72% | 2,200 | 27% | 5,800 | 20% | 8,100 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 5:45 PM to 6:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,105 | 31% | 16,400 | 27% | 18,700 | 21% | 24,650 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,897 | 34% | 5,520 | 27% | 6,960 | 20% | 9,432 |
| Myrtle Av | Forest Av | Seneca Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,524 | 34% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 7:00 AM to 8:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,367 | 34% | 6,900 | 27% | 8,700 | 19% | 12,150 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,080 | 31% | 16,400 | 27% | 18,700 | 21% | 24,650 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,908 | 31% | 18,950 | 27% | 21,750 | 20% | 29,715 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 569 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,507 | 34% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 391 | 71% | 550 | 27% | 1,450 | 20% | 1,965 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,909 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Queens Blvd local | Northern Blvd | 46 St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,655 | 71% | 3,740 | 27% | 9,860 | 20% | 13,362 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,115 | 34% | 6,246 | 27% | 7,876 | 19% | 10,863 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:45 PM to 6:45 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 6 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 6,170 | 27% | 22,990 | 27% | 22,990 | 20% | 30,305 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,493 | 32% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,995 | 32% | 9,280 | 27% | 11,200 | 21% | 14,496 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 5:15 AM to 6:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 2,939 | 59% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,476 | 34% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 3,220 | 28% | 11,300 | 27% | 12,100 | 20% | 15,950 |
| Broadway local | 57 St-7 Av | 49 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,060 | 28% | 31,850 | 27% | 34,050 | 20% | 44,865 |
| Queens Blvd local | 46 St | Northern Blvd | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 5,399 | 70% | 7,700 | 27% | 20,300 | 20% | 27,510 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,602 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,459 | 33% | 7,360 | 26% | 9,280 | 20% | 12,576 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,843 | 28% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| Myrtle Av | Seneca Av | Forest Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,144 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,029 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Canarsie | Wilson Av | Halsey St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,888 | 26% | 18,560 | 26% | 18,560 | 19% | 25,152 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 4,198 | 29% | 14,350 | 26% | 15,950 | 19% | 21,615 |
| Broadway local | 23 St | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,644 | 32% | 17,570 | 26% | 21,450 | 20% | 28,557 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,893 | 29% | 10,000 | 26% | 11,000 | 20% | 14,500 |
| White Plains Rd local | 174 St | Freeman St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,471 | 30% | 11,500 | 26% | 13,200 | 20% | 17,400 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,135 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,206 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| Jerome Av local | Fordham Rd | 183 St | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,750 | 27% | 13,900 | 26% | 14,300 | 20% | 18,850 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,593 | 58% | 4,500 | 26% | 9,900 | 20% | 13,050 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,464 | 51% | 2,880 | 26% | 5,600 | 20% | 7,248 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,137 | 33% | 3,450 | 26% | 4,350 | 19% | 5,895 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,507 | 28% | 30,200 | 26% | 32,600 | 20% | 42,900 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,294 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,402 | 31% | 10,850 | 26% | 13,050 | 19% | 17,685 |
| 8 Av local | 135 St | 145 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,264 | 33% | 6,900 | 26% | 8,700 | 19% | 12,150 |
| Jamaica local | Broadway Junction | Chauncey St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,716 | 31% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| Lexington Av local | Astor Pl | Bleecker St | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 4,857 | 26% | 18,700 | 26% | 18,700 | 20% | 24,650 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,095 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Sea Beach | 18 Av | 20 Av | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,524 | 32% | 8,000 | 26% | 9,800 | 20% | 12,684 |
| Nostrand Av | Sterling St | Winthrop St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 5,666 | 28% | 20,000 | 26% | 22,000 | 20% | 29,000 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,524 | 32% | 8,000 | 26% | 9,800 | 20% | 12,684 |
| Queens Blvd local | 65 St | Northern Blvd | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,534 | 68% | 3,740 | 26% | 9,860 | 19% | 13,362 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 8,005 | 28% | 28,480 | 26% | 31,200 | 19% | 41,088 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,229 | 68% | 3,300 | 26% | 8,700 | 18% | 12,150 |
| Broadway local | 28 St | 23 St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 5 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 5,136 | 31% | 16,450 | 26% | 20,050 | 19% | 26,745 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 4:15 PM to 5:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,335 | 31% | 10,850 | 26% | 13,050 | 18% | 18,225 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,777 | 32% | 5,520 | 26% | 6,960 | 19% | 9,432 |
| Queens Blvd local | Northern Blvd | 65 St | 10:30 PM to 11:30 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) 7 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,167 | 67% | 7,700 | 25% | 20,300 | 19% | 27,510 |
| Pelham local | Brook Av | Cypress Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,239 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 4,463 | 29% | 15,200 | 25% | 17,600 | 19% | 23,200 |
| Canarsie | 8 Av | 6 Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,985 | 25% | 19,720 | 25% | 19,720 | 19% | 26,724 |
| White Plains Rd local | Bronx Park East | E 180 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,501 | 28% | 8,800 | 25% | 9,900 | 19% | 13,050 |
| Broadway-7 Av local | Canal St | Franklin St | 8:00 AM to 9:00 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 4,724 | 25% | 18,700 | 25% | 18,700 | 19% | 24,650 |
| 8 Av local | 103 St | 96 St | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,185 | 32% | 13,146 | 25% | 16,576 | 18% | 23,013 |
| Nassau St | Chambers St | Canal St | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 2,044 | 32% | 6,440 | 25% | 8,120 | 19% | 11,004 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,211 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| Broadway local | 49 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,203 | 27% | 30,060 | 25% | 32,700 | 19% | 43,206 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,472 | 66% | 3,740 | 25% | 9,860 | 19% | 13,362 |
| Brighton local | Avenue H | Newkirk Plaza | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,800 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,920 | 30% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:30 PM to 11:30 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) 7 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,059 | 66% | 7,700 | 25% | 20,300 | 18% | 27,510 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,741 | 27% | 10,000 | 25% | 11,000 | 19% | 14,500 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 5:45 PM to 6:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 523 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,723 | 31% | 5,520 | 25% | 6,960 | 18% | 9,432 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 3,726 | 26% | 14,440 | 25% | 15,080 | 18% | 20,436 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,894 | 29% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 6,207 | 28% | 22,446 | 25% | 25,276 | 18% | 34,443 |
| 8 Av local | 145 St | 135 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,134 | 31% | 6,900 | 25% | 8,700 | 18% | 12,150 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,707 | 31% | 5,520 | 25% | 6,960 | 18% | 9,432 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,402 | 30% | 8,000 | 25% | 9,800 | 19% | 12,684 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,219 | 28% | 11,500 | 24% | 13,200 | 18% | 17,400 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 511 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,884 | 27% | 14,350 | 24% | 15,950 | 18% | 21,615 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 510 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,753 | 24% | 19,720 | 24% | 19,720 | 18% | 26,724 |
| Broadway local | 14 St-Union Sq | 23 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,158 | 29% | 17,570 | 24% | 21,450 | 18% | 28,557 |
| 8 Av local | 23 St | 14 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,070 | 25% | 27,996 | 24% | 29,626 | 18% | 40,338 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 346 | 30% | 1,150 | 24% | 1,450 | 18% | 1,965 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,934 | 30% | 6,440 | 24% | 8,120 | 18% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,209 | 30% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Jamaica local | Gates Av | Halsey St | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,209 | 30% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Brighton local | Avenue J | Avenue H | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,660 | 29% | 9,280 | 24% | 11,200 | 18% | 14,496 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 495 | 29% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,323 | 26% | 8,800 | 23% | 9,900 | 18% | 13,050 |
| Astoria | Astoria Blvd | 30 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,917 | 23% | 21,000 | 23% | 21,000 | 18% | 27,180 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,732 | 26% | 14,350 | 23% | 15,950 | 17% | 21,615 |
| Concourse local | 167 St | 170 St | 7:15 PM to 8:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,293 | 45% | 5,040 | 23% | 9,800 | 18% | 12,684 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,390 | 27% | 12,500 | 23% | 14,500 | 17% | 20,250 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 6,246 | 26% | 24,296 | 23% | 26,726 | 17% | 36,408 |
| Sea Beach | Bay Pkwy | 20 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 2,609 | 28% | 9,280 | 23% | 11,200 | 18% | 14,496 |
| 8 Av local | 86 St | 96 St | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,849 | 29% | 13,146 | 23% | 16,576 | 17% | 23,013 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,530 | 28% | 5,400 | 23% | 6,600 | 18% | 8,700 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 11:00 PM to 12:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 2,547 | 51% | 5,000 | 23% | 11,000 | 18% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,341 | 61% | 2,200 | 23% | 5,800 | 17% | 8,100 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,780 | 27% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 4:30 PM to 5:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,288 | 26% | 8,800 | 23% | 9,900 | 18% | 13,050 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 8:00 AM to 9:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 4,808 | 29% | 16,560 | 23% | 20,880 | 17% | 28,296 |
| 8 Av local | 110 St | 103 St | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,816 | 29% | 13,146 | 23% | 16,576 | 17% | 23,013 |
| White Plains Rd local | Allerton Av | Burke Av | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,772 | 27% | 6,500 | 23% | 7,700 | 17% | 10,150 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,600 | 29% | 5,520 | 23% | 6,960 | 17% | 9,432 |
| Brighton local | Newkirk Plaza | Avenue H | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,892 | 27% | 10,840 | 23% | 12,600 | 18% | 16,308 |
| Concourse local | 170 St | 167 St | 4:30 AM to 5:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 961 | 44% | 2,160 | 23% | 4,200 | 18% | 5,436 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 11:00 PM to 12:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) 4 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,258 | 50% | 4,500 | 23% | 9,900 | 17% | 13,050 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,228 | 23% | 18,560 | 23% | 18,560 | 17% | 25,152 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,646 | 29% | 5,750 | 23% | 7,250 | 16% | 10,125 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,997 | 24% | 12,600 | 23% | 13,200 | 17% | 17,400 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,317 | 60% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,995 | 26% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Nassau St | Chambers St | Fulton St | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,630 | 26% | 10,000 | 23% | 11,600 | 17% | 15,720 |
| Broadway-7 Av local | Franklin St | Canal St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,741 | 23% | 16,500 | 23% | 16,500 | 17% | 21,750 |
| Brighton express | Sheepshead Bay | Kings Hwy | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,294 | 28% | 8,050 | 23% | 10,150 | 16% | 14,175 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,878 | 26% | 18,950 | 22% | 21,750 | 16% | 29,715 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,300 | 59% | 2,200 | 22% | 5,800 | 16% | 8,100 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,556 | 28% | 5,520 | 22% | 6,960 | 17% | 9,432 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,617 | 59% | 2,750 | 22% | 7,250 | 16% | 10,125 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 4,363 | 26% | 16,525 | 22% | 19,575 | 16% | 26,738 |
| Canarsie | 6 Av | 8 Av | 8:45 AM to 9:45 AM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 4,642 | 22% | 20,880 | 22% | 20,880 | 16% | 28,296 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 8:30 AM to 9:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,684 | 26% | 10,300 | 22% | 12,100 | 17% | 15,950 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 8:15 AM to 9:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,565 | 23% | 27,996 | 22% | 29,626 | 16% | 40,338 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,555 | 28% | 9,200 | 22% | 11,600 | 16% | 16,200 |
| Nostrand Av | Beverly Rd | Church Av | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 4,352 | 25% | 17,600 | 22% | 19,800 | 17% | 26,100 |
| Nostrand Av | Winthrop St | Church Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 4,575 | 24% | 18,800 | 22% | 20,900 | 17% | 27,550 |
| Canarsie | Halsey St | Wilson Av | 4:00 PM to 5:00 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,555 | 22% | 15,920 | 22% | 16,240 | 16% | 22,008 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) 3 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,129 | 42% | 5,040 | 22% | 9,800 | 17% | 12,684 |
| Pelham local | E 149 St | Longwood Av | 3:30 PM to 4:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,671 | 26% | 6,500 | 22% | 7,700 | 16% | 10,150 |
| Jamaica local | Halsey St | Chauncey St | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,763 | 27% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Flushing local | Mets-Willets Point | 111 St | 2:45 PM to 3:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 3,132 | 47% | 6,600 | 22% | 14,520 | 16% | 19,140 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,659 | 26% | 6,500 | 22% | 7,700 | 16% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,844 | 23% | 12,600 | 22% | 13,200 | 16% | 17,400 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 3,741 | 23% | 16,200 | 22% | 17,400 | 16% | 23,580 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 4,233 | 27% | 15,640 | 21% | 19,720 | 16% | 26,724 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 451 | 27% | 1,680 | 21% | 2,100 | 17% | 2,718 |
| Brighton local | Avenue H | Avenue J | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,700 | 25% | 10,840 | 21% | 12,600 | 17% | 16,308 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,168 | 27% | 8,050 | 21% | 10,150 | 15% | 14,175 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,787 | 26% | 10,850 | 21% | 13,050 | 16% | 17,685 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,238 | 56% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Jamaica local | Chauncey St | Broadway Junction | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,731 | 27% | 6,440 | 21% | 8,120 | 16% | 11,004 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,101 | 47% | 4,500 | 21% | 9,900 | 16% | 13,050 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 6:30 AM to 7:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 1,723 | 27% | 6,440 | 21% | 8,120 | 16% | 11,004 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 9:15 AM to 10:15 AM | 7 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 4,227 | 48% | 8,890 | 21% | 19,950 | 16% | 26,439 |
| Nassau St | Fulton St | Chambers St | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 1,962 | 27% | 7,360 | 21% | 9,280 | 16% | 12,576 |
| Brighton local | Avenue U | Kings Hwy | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,366 | 25% | 9,280 | 21% | 11,200 | 16% | 14,496 |
| Concourse express | Tremont Av | Fordham Rd | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,069 | 26% | 8,000 | 21% | 9,800 | 16% | 12,684 |
| Astoria | 30 Av | Astoria Blvd | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 13.0 | 3,834 | 22% | 17,560 | 21% | 18,200 | 16% | 23,556 |
| Sea Beach | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,653 | 24% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Broadway-7 Av local | Franklin St | Chambers St | 8:00 AM to 9:00 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 3,933 | 21% | 18,700 | 21% | 18,700 | 16% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,075 | 24% | 8,800 | 21% | 9,900 | 16% | 13,050 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:45 PM to 5:45 PM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,607 | 25% | 6,500 | 21% | 7,700 | 16% | 10,150 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,320 | 23% | 14,350 | 21% | 15,950 | 15% | 21,615 |
| Fulton St local | Euclid Av | Shepherd Av | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,207 | 55% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Fulton St local | Utica Av | Ralph Av | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,634 | 26% | 6,246 | 21% | 7,876 | 15% | 10,863 |
| Culver local | Ditmas Av | Church Av | 7:45 AM to 8:45 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 3,306 | 23% | 14,350 | 21% | 15,950 | 15% | 21,615 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 2,736 | 22% | 12,600 | 21% | 13,200 | 16% | 17,400 |
| Broadway local | 8 St-NYU | Prince St | 11:30 PM to 12:30 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,314 | 40% | 5,760 | 21% | 11,200 | 16% | 14,496 |
| 8 Av local | 96 St | 103 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,424 | 26% | 13,146 | 21% | 16,576 | 15% | 23,013 |
| Concourse local | 170 St | 174-175 Sts | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,734 | 40% | 4,320 | 21% | 8,400 | 16% | 10,872 |
| Broadway-7 Av local | Chambers St | Franklin St | 7:15 AM to 8:15 AM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,496 | 22% | 11,300 | 21% | 12,100 | 16% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 6:00 PM to 7:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,283 | 25% | 9,280 | 20% | 11,200 | 16% | 14,496 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 3:45 PM to 4:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 3,062 | 21% | 14,440 | 20% | 15,080 | 15% | 20,436 |
| Pelham local | Longwood Av | Hunts Point Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,785 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,783 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,781 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:30 AM to 6:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 703 | 53% | 1,320 | 20% | 3,480 | 15% | 4,716 |
| Concourse local | 174-175 Sts | 170 St | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,122 | 39% | 2,880 | 20% | 5,600 | 15% | 7,248 |
| Canarsie | Atlantic Av | Broadway Junction | 7:30 AM to 8:30 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,718 | 20% | 18,560 | 20% | 18,560 | 15% | 25,152 |
| Brighton local | Avenue M | Avenue J | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,522 | 23% | 10,840 | 20% | 12,600 | 15% | 16,308 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,760 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 287 | 52% | 550 | 20% | 1,450 | 15% | 1,965 |
| Broadway local | Prince St | 8 St-NYU | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) 3 ![N](/src/mta_od_data/bullets/N.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,223 | 40% | 5,590 | 20% | 11,250 | 15% | 14,649 |
| 8 Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,552 | 25% | 14,296 | 20% | 18,026 | 14% | 25,038 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,426 | 25% | 5,750 | 20% | 7,250 | 14% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,426 | 25% | 5,750 | 20% | 7,250 | 14% | 10,125 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,286 | 25% | 13,255 | 20% | 16,713 | 14% | 23,227 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,800 | 21% | 27,996 | 20% | 29,626 | 14% | 40,338 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,507 | 23% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,135 | 25% | 4,600 | 20% | 5,800 | 14% | 8,100 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,706 | 21% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 6,094 | 19% | 31,460 | 19% | 31,460 | 15% | 41,470 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,183 | 19% | 16,500 | 19% | 16,500 | 15% | 21,750 |
| 8 Av local | 125 St | 135 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,192 | 24% | 13,146 | 19% | 16,576 | 14% | 23,013 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,114 | 24% | 4,600 | 19% | 5,800 | 14% | 8,100 |
| Brighton local | Avenue J | Avenue M | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,880 | 23% | 8,000 | 19% | 9,800 | 15% | 12,684 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 832 | 24% | 3,450 | 19% | 4,350 | 14% | 5,895 |
| Concourse local | 174-175 Sts | Tremont Av | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,868 | 37% | 5,040 | 19% | 9,800 | 15% | 12,684 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:15 AM to 6:15 AM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 1,931 | 50% | 3,850 | 19% | 10,150 | 14% | 13,755 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,464 | 23% | 6,500 | 19% | 7,700 | 14% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 7:00 AM to 8:00 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,203 | 24% | 9,200 | 19% | 11,600 | 14% | 15,720 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,375 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 4:15 PM to 5:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,493 | 24% | 6,246 | 19% | 7,876 | 14% | 10,863 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,499 | 21% | 11,800 | 19% | 13,200 | 14% | 17,400 |
| SAS Phase 1 | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,904 | 21% | 13,520 | 19% | 15,400 | 15% | 19,932 |
| 8 Av local | 103 St | 110 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,120 | 24% | 13,146 | 19% | 16,576 | 14% | 23,013 |
| Canarsie | Sutter Av | Atlantic Av | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,046 | 19% | 15,920 | 19% | 16,240 | 14% | 22,008 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,086 | 49% | 2,200 | 19% | 5,800 | 13% | 8,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 8:30 AM to 9:30 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 5,420 | 19% | 29,040 | 19% | 29,040 | 14% | 38,280 |
| Brighton local | Kings Hwy | Avenue M | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,305 | 36% | 3,600 | 19% | 7,000 | 14% | 9,060 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,074 | 49% | 2,200 | 19% | 5,800 | 13% | 8,100 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,717 | 23% | 7,360 | 19% | 9,280 | 14% | 12,576 |
| Culver local | 18 Av | Ditmas Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,946 | 21% | 14,350 | 18% | 15,950 | 14% | 21,615 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,623 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Concourse local | Tremont Av | 174-175 Sts | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,030 | 36% | 2,880 | 18% | 5,600 | 14% | 7,248 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 4,235 | 20% | 20,800 | 18% | 23,200 | 13% | 31,680 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,867 | 20% | 24,296 | 18% | 26,726 | 13% | 36,408 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,105 | 23% | 9,200 | 18% | 11,600 | 13% | 16,200 |
| Pelham local | Whitlock Av | Elder Av | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,395 | 21% | 6,500 | 18% | 7,700 | 14% | 10,150 |
| Brighton local | Kings Hwy | Avenue U | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,026 | 22% | 9,280 | 18% | 11,200 | 14% | 14,496 |
| White Plains Rd local | Burke Av | Allerton Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,789 | 20% | 8,800 | 18% | 9,900 | 14% | 13,050 |
| Pelham local | Parkchester | St Lawrence Av | 5:00 AM to 6:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,579 | 39% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| 8 Av local | 125 St | 116 St | 7:30 AM to 8:30 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 2,970 | 23% | 13,146 | 18% | 16,576 | 13% | 23,013 |
| Queens Blvd local | 169 St | Parsons Blvd | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 3,104 | 19% | 16,200 | 18% | 17,400 | 13% | 23,580 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 6:15 PM to 7:15 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 981 | 39% | 2,500 | 18% | 5,500 | 14% | 7,250 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 3,529 | 20% | 17,600 | 18% | 19,800 | 14% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,994 | 21% | 9,280 | 18% | 11,200 | 14% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 4:45 PM to 5:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,151 | 19% | 11,300 | 18% | 12,100 | 13% | 15,950 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,562 | 21% | 7,600 | 18% | 8,800 | 13% | 11,600 |
| 8 Av local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,385 | 22% | 6,246 | 18% | 7,876 | 13% | 10,863 |
| Nostrand Av | Church Av | Beverly Rd | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,083 | 20% | 15,200 | 18% | 17,600 | 13% | 23,200 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,672 | 20% | 18,375 | 17% | 21,025 | 13% | 28,702 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 253 | 22% | 1,150 | 17% | 1,450 | 13% | 1,965 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 6:30 AM to 7:30 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 1,516 | 22% | 6,900 | 17% | 8,700 | 13% | 11,790 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,409 | 22% | 6,440 | 17% | 8,120 | 13% | 11,004 |
| Brighton local | Avenue M | Kings Hwy | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,941 | 21% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Canarsie | Livonia Av | Sutter Av | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 2,802 | 18% | 15,920 | 17% | 16,240 | 13% | 22,008 |
| Queens Blvd local | Parsons Blvd | 169 St | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,742 | 19% | 14,350 | 17% | 15,950 | 13% | 21,615 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 994 | 22% | 4,600 | 17% | 5,800 | 12% | 8,100 |
| Lexington Av local | Spring St | Bleecker St | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 3,356 | 17% | 19,800 | 17% | 19,800 | 13% | 26,100 |
| Sea Beach | Kings Hwy | Bay Pkwy | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,898 | 20% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,962 | 21% | 9,200 | 17% | 11,600 | 12% | 16,200 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 1,956 | 21% | 9,200 | 17% | 11,600 | 12% | 15,720 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,292 | 20% | 6,500 | 17% | 7,700 | 13% | 10,150 |
| Canarsie | Broadway Junction | Atlantic Av | 3:45 PM to 4:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,503 | 17% | 14,440 | 17% | 15,080 | 12% | 20,436 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 4:30 PM to 5:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 1,643 | 19% | 8,800 | 17% | 9,900 | 13% | 13,050 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,635 | 18% | 14,350 | 17% | 15,950 | 12% | 21,615 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,266 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 953 | 21% | 4,600 | 16% | 5,800 | 12% | 8,100 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,180 | 43% | 2,750 | 16% | 7,250 | 12% | 10,125 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,129 | 20% | 5,520 | 16% | 6,960 | 12% | 9,432 |
| Canarsie | Atlantic Av | Sutter Av | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,438 | 17% | 14,440 | 16% | 15,080 | 12% | 20,436 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,235 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Culver local | Bay Pkwy | Avenue I | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,557 | 18% | 14,350 | 16% | 15,950 | 12% | 21,615 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,582 | 18% | 8,800 | 16% | 9,900 | 12% | 13,050 |
| Fulton St local | Ralph Av | Rockaway Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,140 | 41% | 2,750 | 16% | 7,250 | 11% | 10,125 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,218 | 16% | 13,900 | 16% | 14,300 | 12% | 18,850 |
| SAS Phase 1 | 86 St | 96 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,953 | 19% | 10,400 | 16% | 12,600 | 12% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 897 | 20% | 4,600 | 15% | 5,800 | 11% | 8,100 |
| Broadway local | Whitehall St-South Ferry | Rector St | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,311 | 19% | 17,570 | 15% | 21,450 | 12% | 28,557 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,111 | 40% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,348 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 887 | 40% | 2,200 | 15% | 5,800 | 11% | 8,100 |
| 8 Av local | Spring St | Canal St | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 4,307 | 16% | 26,146 | 15% | 28,176 | 11% | 38,373 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,344 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| Brighton local | Neck Rd | Avenue U | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,706 | 18% | 9,280 | 15% | 11,200 | 12% | 14,496 |
| Sea Beach | Bay Pkwy | Kings Hwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,912 | 18% | 10,840 | 15% | 12,600 | 12% | 16,308 |
| Concourse local | Tremont Av | 182-183 Sts | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,487 | 30% | 5,040 | 15% | 9,800 | 12% | 12,684 |
| Broadway local | Rector St | Cortlandt St | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,229 | 18% | 17,570 | 15% | 21,450 | 11% | 28,557 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:00 PM to 11:00 PM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 2,833 | 40% | 7,150 | 15% | 18,850 | 11% | 25,545 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 5:45 AM to 6:45 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 1,045 | 40% | 2,640 | 15% | 6,960 | 11% | 9,432 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,682 | 18% | 9,280 | 15% | 11,200 | 12% | 14,496 |
| Canarsie | Sutter Av | Livonia Av | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,088 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,755 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,575 | 16% | 16,200 | 15% | 17,400 | 11% | 23,580 |
| Concourse local | 182-183 Sts | Tremont Av | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 824 | 29% | 2,880 | 15% | 5,600 | 11% | 7,248 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 8:00 AM to 9:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 17.0 | 3,280 | 18% | 18,210 | 15% | 22,330 | 11% | 30,261 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,063 | 39% | 2,750 | 15% | 7,250 | 10% | 10,125 |
| Culver local | Church Av | Ditmas Av | 5:15 PM to 6:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,328 | 16% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,267 | 17% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,534 | 17% | 15,200 | 14% | 17,600 | 11% | 23,200 |
| 8 Av local | 145 St | 155 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 831 | 38% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Culver local | Fort Hamilton Pkwy | Church Av | 4:30 PM to 5:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 2,805 | 17% | 16,525 | 14% | 19,575 | 10% | 26,738 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,128 | 18% | 6,246 | 14% | 7,876 | 10% | 10,863 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,355 | 14% | 16,500 | 14% | 16,500 | 11% | 21,750 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 821 | 37% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,026 | 37% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Broadway local | Rector St | Whitehall St-South Ferry | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,229 | 17% | 19,220 | 14% | 22,900 | 11% | 30,522 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 7:45 AM to 8:45 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,156 | 14% | 15,200 | 14% | 15,400 | 11% | 20,300 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,740 | 14% | 19,280 | 14% | 19,600 | 11% | 25,368 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 809 | 37% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Queens Blvd local | Jamaica-179 St | 169 St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,221 | 15% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,666 | 15% | 11,300 | 14% | 12,100 | 10% | 15,950 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 2,593 | 14% | 18,050 | 14% | 18,850 | 10% | 25,545 |
| Broadway local | Cortlandt St | Rector St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,148 | 16% | 19,220 | 14% | 22,900 | 10% | 30,522 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 993 | 17% | 5,750 | 14% | 7,250 | 10% | 10,125 |
| Lexington Av local | Canal St | Spring St | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 901 | 30% | 3,000 | 14% | 6,600 | 10% | 8,700 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,581 | 17% | 9,200 | 14% | 11,600 | 10% | 16,200 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,041 | 16% | 6,500 | 14% | 7,700 | 10% | 10,150 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 2,936 | 36% | 8,250 | 14% | 21,750 | 10% | 29,475 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,153 | 15% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Broadway local | City Hall | Canal St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,877 | 17% | 17,200 | 13% | 21,400 | 10% | 28,404 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,026 | 16% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 1,120 | 35% | 3,190 | 13% | 8,410 | 10% | 11,397 |
| Brighton local | Avenue U | Neck Rd | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,304 | 16% | 8,000 | 13% | 9,800 | 10% | 12,684 |
| Culver local | Ditmas Av | 18 Av | 4:15 PM to 5:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,734 | 16% | 10,850 | 13% | 13,050 | 10% | 17,685 |
| Concourse local | 182-183 Sts | Fordham Rd | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,296 | 26% | 5,040 | 13% | 9,800 | 10% | 12,684 |
| Broadway local | Prince St | Canal St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,833 | 16% | 17,570 | 13% | 21,450 | 10% | 28,557 |
| Broadway local | Canal St | City Hall | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,818 | 16% | 17,570 | 13% | 21,450 | 10% | 28,557 |
| Broadway local | City Hall | Cortlandt St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,997 | 16% | 19,220 | 13% | 22,900 | 10% | 30,522 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,151 | 15% | 7,600 | 13% | 8,800 | 10% | 11,600 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,410 | 16% | 14,900 | 13% | 18,500 | 10% | 24,834 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,568 | 15% | 17,600 | 13% | 19,800 | 10% | 26,100 |
| Fulton St local | Broadway Junction | Liberty Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 938 | 34% | 2,750 | 13% | 7,250 | 9% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 746 | 34% | 2,200 | 13% | 5,800 | 9% | 8,100 |
| Queens Blvd local | 169 St | Jamaica-179 St | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,049 | 14% | 14,350 | 13% | 15,950 | 9% | 21,615 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,270 | 14% | 8,800 | 13% | 9,900 | 10% | 13,050 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 736 | 16% | 4,600 | 13% | 5,800 | 9% | 8,100 |
| 8 Av local | 145 St | 135 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 995 | 16% | 6,246 | 13% | 7,876 | 9% | 10,863 |
| Lexington Av local | Bleecker St | Spring St | 9:30 AM to 10:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 2,083 | 28% | 7,500 | 13% | 16,500 | 10% | 21,750 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 2,738 | 33% | 8,250 | 13% | 21,750 | 9% | 29,475 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,229 | 33% | 3,740 | 12% | 9,860 | 9% | 13,362 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 2,249 | 13% | 17,560 | 12% | 18,200 | 10% | 23,556 |
| Broadway local | Cortlandt St | City Hall | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,624 | 15% | 17,570 | 12% | 21,450 | 9% | 28,557 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 705 | 15% | 4,600 | 12% | 5,800 | 9% | 8,100 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,067 | 27% | 4,000 | 12% | 8,800 | 9% | 11,600 |
| Broadway local | Canal St | Prince St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,591 | 15% | 17,200 | 12% | 21,400 | 9% | 28,404 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 6:00 PM to 7:00 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 133 | 15% | 900 | 12% | 1,100 | 9% | 1,450 |
| Pelham local | Elder Av | Morrison Av-Soundview | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,057 | 14% | 7,600 | 12% | 8,800 | 9% | 11,600 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 791 | 26% | 3,000 | 12% | 6,600 | 9% | 8,700 |
| Concourse local | Fordham Rd | 182-183 Sts | 4:15 AM to 5:15 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 501 | 23% | 2,160 | 12% | 4,200 | 9% | 5,436 |
| Dyre Av | Gun Hill Rd | Baychester Av | 5:30 PM to 6:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 904 | 14% | 6,500 | 12% | 7,700 | 9% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,030 | 14% | 7,600 | 12% | 8,800 | 9% | 11,600 |
| Canarsie | Livonia Av | New Lots Av | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,630 | 13% | 12,960 | 12% | 13,920 | 9% | 18,864 |
| Canarsie | East 105 St | New Lots Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,164 | 12% | 18,560 | 12% | 18,560 | 9% | 25,152 |
| Culver local | 18 Av | Avenue I | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,017 | 12% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 666 | 30% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Sea Beach | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,282 | 14% | 9,280 | 11% | 11,200 | 9% | 14,496 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:45 PM to 12:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 995 | 30% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,256 | 13% | 10,000 | 11% | 11,000 | 9% | 14,500 |
| Fulton St local | Van Siclen Av | Shepherd Av | 5:15 AM to 6:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 488 | 30% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 983 | 13% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,405 | 13% | 10,840 | 11% | 12,600 | 9% | 16,308 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 968 | 14% | 6,900 | 11% | 8,700 | 8% | 11,790 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 979 | 13% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| Nassau St | Fulton St | Broad St | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 1,285 | 13% | 10,000 | 11% | 11,600 | 8% | 15,720 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 964 | 14% | 6,900 | 11% | 8,700 | 8% | 11,790 |
| Fulton St local | Shepherd Av | Euclid Av | 5:15 AM to 6:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 482 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Culver local | Avenue I | Bay Pkwy | 5:30 PM to 6:30 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,763 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| Nassau St | Broad St | Fulton St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 1,275 | 13% | 10,000 | 11% | 11,600 | 8% | 15,720 |
| Culver local | Kings Hwy | Avenue P | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,733 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,054 | 12% | 8,800 | 11% | 9,900 | 8% | 13,050 |
| Brighton local | Neck Rd | Sheepshead Bay | 7:15 AM to 8:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 889 | 13% | 6,720 | 11% | 8,400 | 8% | 10,872 |
| Culver local | Bay Pkwy | Avenue N | 5:45 PM to 6:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,672 | 12% | 14,350 | 10% | 15,950 | 8% | 21,615 |
| Pelham local | St Lawrence Av | Parkchester | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 916 | 12% | 7,600 | 10% | 8,800 | 8% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,367 | 11% | 12,600 | 10% | 13,200 | 8% | 17,400 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,164 | 12% | 18,800 | 10% | 20,900 | 8% | 27,550 |
| Sea Beach | Kings Hwy | Avenue U | 5:45 PM to 6:45 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 1,009 | 13% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 595 | 27% | 2,200 | 10% | 5,800 | 7% | 8,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 790 | 12% | 6,500 | 10% | 7,700 | 8% | 10,150 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,780 | 11% | 16,200 | 10% | 17,400 | 8% | 23,580 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:00 PM to 6:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 741 | 13% | 5,750 | 10% | 7,250 | 7% | 10,125 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 7:00 AM to 8:00 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,185 | 13% | 9,200 | 10% | 11,600 | 7% | 16,200 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 995 | 12% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,276 | 12% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 587 | 13% | 4,600 | 10% | 5,800 | 7% | 8,100 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 847 | 20% | 4,320 | 10% | 8,400 | 8% | 10,872 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 980 | 12% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 754 | 12% | 6,500 | 10% | 7,700 | 7% | 10,150 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 8:00 AM to 9:00 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,690 | 10% | 17,600 | 10% | 17,600 | 7% | 23,200 |
| Culver local | Avenue N | Avenue P | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,509 | 11% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Canarsie | New Lots Av | East 105 St | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 1,516 | 10% | 15,920 | 9% | 16,240 | 7% | 22,008 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,175 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 2,249 | 11% | 20,040 | 9% | 24,200 | 7% | 32,508 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 6:45 AM to 7:45 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 897 | 10% | 8,800 | 9% | 9,900 | 7% | 13,050 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 894 | 11% | 8,500 | 9% | 9,900 | 7% | 13,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 7:45 AM to 8:45 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) | 7.0 | 917 | 11% | 8,050 | 9% | 10,150 | 7% | 13,755 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 707 | 11% | 6,246 | 9% | 7,876 | 7% | 10,863 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 518 | 11% | 4,600 | 9% | 5,800 | 6% | 8,100 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 7:15 AM to 8:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 734 | 11% | 6,720 | 9% | 8,400 | 7% | 10,872 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 759 | 11% | 6,900 | 9% | 8,700 | 6% | 11,790 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 1,482 | 11% | 13,620 | 9% | 17,100 | 6% | 23,022 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,849 | 11% | 17,330 | 9% | 21,350 | 6% | 28,671 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:15 AM to 8:15 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 840 | 10% | 8,800 | 8% | 9,900 | 6% | 13,050 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,845 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 827 | 10% | 8,000 | 8% | 9,800 | 7% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 705 | 10% | 6,720 | 8% | 8,400 | 6% | 10,872 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 714 | 9% | 7,600 | 8% | 8,800 | 6% | 11,600 |
| Culver local | Avenue P | Kings Hwy | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,276 | 9% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,013 | 9% | 10,850 | 8% | 13,050 | 6% | 18,225 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 1,158 | 8% | 14,440 | 8% | 15,080 | 6% | 20,436 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 6:45 AM to 7:45 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 835 | 8% | 10,000 | 8% | 11,000 | 6% | 14,500 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 845 | 9% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 656 | 9% | 7,600 | 7% | 8,800 | 6% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 430 | 20% | 2,200 | 7% | 5,800 | 5% | 8,100 |
| Lexington Av local | Spring St | Canal St | 5:30 PM to 6:30 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 1,376 | 7% | 18,700 | 7% | 18,700 | 6% | 24,650 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:00 AM to 8:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 616 | 9% | 6,720 | 7% | 8,400 | 6% | 10,872 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 8:15 AM to 9:15 AM | 6 ![6X](/src/mta_od_data/bullets/6X.svg) | 6.0 | 481 | 9% | 5,400 | 7% | 6,600 | 6% | 8,700 |
| Sea Beach | 86 St | Avenue U | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 712 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 577 | 9% | 6,440 | 7% | 8,120 | 5% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 8:00 AM to 9:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 585 | 9% | 6,720 | 7% | 8,400 | 5% | 10,872 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 584 | 14% | 4,320 | 7% | 8,400 | 5% | 10,872 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 529 | 8% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 896 | 8% | 10,850 | 7% | 13,050 | 5% | 17,685 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 603 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 7:30 AM to 8:30 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 687 | 9% | 8,050 | 7% | 10,150 | 5% | 13,755 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 595 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 390 | 8% | 4,600 | 7% | 5,800 | 5% | 8,100 |
| Sea Beach | Avenue U | 86 St | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 750 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 581 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:45 PM to 5:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 705 | 7% | 10,000 | 6% | 11,000 | 5% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 624 | 8% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 515 | 8% | 6,440 | 6% | 8,120 | 5% | 11,004 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 619 | 8% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 547 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 818 | 6% | 12,600 | 6% | 13,200 | 5% | 17,400 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 5:15 PM to 6:15 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 5.0 | 446 | 8% | 5,750 | 6% | 7,250 | 5% | 9,825 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 6:00 AM to 7:00 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 205 | 15% | 1,375 | 6% | 3,625 | 4% | 5,062 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 1:00 AM to 2:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 3 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 371 | 12% | 3,000 | 6% | 6,600 | 4% | 8,700 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 643 | 7% | 9,200 | 6% | 11,600 | 4% | 15,720 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:00 AM to 8:00 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 423 | 7% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 461 | 7% | 6,720 | 5% | 8,400 | 4% | 10,872 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 540 | 6% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 633 | 7% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 530 | 6% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 7:45 AM to 8:45 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 438 | 7% | 6,720 | 5% | 8,400 | 4% | 10,872 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 7:15 AM to 8:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 507 | 6% | 8,000 | 5% | 9,800 | 4% | 12,684 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 205 | 6% | 3,450 | 5% | 4,350 | 3% | 6,075 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 516 | 6% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 381 | 6% | 6,900 | 4% | 8,700 | 3% | 11,790 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 356 | 5% | 7,600 | 4% | 8,800 | 3% | 11,600 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 171 | 5% | 3,450 | 4% | 4,350 | 3% | 5,895 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 8:15 AM to 9:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 323 | 5% | 6,720 | 4% | 8,400 | 3% | 10,872 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 102 | 9% | 1,100 | 4% | 2,900 | 3% | 4,050 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 307 | 4% | 7,600 | 3% | 8,800 | 3% | 11,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 91 | 4% | 2,300 | 3% | 2,900 | 2% | 4,050 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 223 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 66 | 6% | 1,100 | 2% | 2,900 | 2% | 4,050 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 99 | 3% | 3,450 | 2% | 4,350 | 2% | 5,895 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 57 | 2% | 2,300 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 37 | 2% | 1,725 | 2% | 2,175 | 1% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 41 | 2% | 2,300 | 1% | 2,900 | 1% | 4,050 |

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
| ![L](/src/mta_od_data/bullets/L.svg) | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 62% | 45% | 62% | 45% | 46% | 33% | 54% | 29% |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 60% | 47% | 76% | 59% | 43% | 34% | 61% | 47% |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) | 58% | 28% | 59% | 29% | 43% | 21% | 51% | 26% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 56% | 40% | 66% | 47% | 44% | 31% | 49% | 32% |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) | 55% | 31% | 60% | 34% | 42% | 24% | 48% | 28% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:45 AM to 8:45 AM | ![E](/src/mta_od_data/bullets/E.svg) | 53% | 41% | 53% | 41% | 39% | 30% | 45% | 28% |
| ![4](/src/mta_od_data/bullets/4.svg) | 7:30 AM to 8:30 AM | ![4](/src/mta_od_data/bullets/4.svg) | 51% | 37% | 53% | 38% | 39% | 28% | 48% | 35% |
| ![5](/src/mta_od_data/bullets/5.svg) | 7:30 AM to 8:30 AM | ![5](/src/mta_od_data/bullets/5.svg) | 51% | 34% | 53% | 36% | 38% | 26% | 49% | 34% |
| ![B](/src/mta_od_data/bullets/B.svg) | 8:00 AM to 9:00 AM | ![B](/src/mta_od_data/bullets/B.svg) | 50% | 30% | 60% | 36% | 36% | 21% | 43% | 26% |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:00 PM to 6:00 PM | ![3](/src/mta_od_data/bullets/3.svg) | 50% | 24% | 54% | 27% | 38% | 18% | 45% | 27% |
| ![N](/src/mta_od_data/bullets/N.svg) | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) | 49% | 32% | 56% | 36% | 38% | 24% | 43% | 28% |
| ![7](/src/mta_od_data/bullets/7.svg) | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 48% | 40% | 49% | 41% | 37% | 31% | 40% | 27% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 48% | 43% | 48% | 43% | 36% | 33% | 40% | 30% |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:00 AM to 9:00 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 44% | 33% | 46% | 34% | 34% | 25% | 40% | 27% |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 44% | 28% | 54% | 35% | 33% | 21% | 40% | 23% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | ![W](/src/mta_od_data/bullets/W.svg) | 43% | 32% | 44% | 33% | 33% | 24% | 37% | 21% |
| ![A](/src/mta_od_data/bullets/A.svg) | 8:00 AM to 9:00 AM | ![A](/src/mta_od_data/bullets/A.svg) | 42% | 28% | 42% | 29% | 30% | 20% | 44% | 29% |
| ![1](/src/mta_od_data/bullets/1.svg) | 8:00 AM to 9:00 AM | ![1](/src/mta_od_data/bullets/1.svg) | 39% | 33% | 39% | 33% | 30% | 25% | 37% | 30% |
| ![D](/src/mta_od_data/bullets/D.svg) | 7:45 AM to 8:45 AM | ![D](/src/mta_od_data/bullets/D.svg) | 39% | 28% | 45% | 33% | 30% | 22% | 37% | 26% |
| ![J](/src/mta_od_data/bullets/J.svg) | 7:00 AM to 8:00 AM | ![J](/src/mta_od_data/bullets/J.svg) | 36% | 31% | 45% | 39% | 26% | 23% | 30% | 22% |
| ![C](/src/mta_od_data/bullets/C.svg) | 5:30 PM to 6:30 PM | ![C](/src/mta_od_data/bullets/C.svg) | 34% | 23% | 43% | 29% | 25% | 17% | 29% | 20% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:45 AM to 8:45 AM | ![Z](/src/mta_od_data/bullets/Z.svg) | 33% | 30% | 38% | 35% | 25% | 22% | 33% | 30% |
| ![R](/src/mta_od_data/bullets/R.svg) | 8:00 AM to 9:00 AM | ![R](/src/mta_od_data/bullets/R.svg) | 32% | 21% | 38% | 25% | 24% | 15% | 28% | 18% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 24% | 23% | 30% | 29% | 19% | 18% | 23% | 22% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5:30 AM to 6:30 AM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5% | 4% | 13% | 9% | 3% | 3% | 4% | 2% |
| **All, each in its peak hour** | | | 48% | 32% | 52% | 35% | 36% | 24% | 44% | 28% |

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
| Broadway-7 Av express | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 73% | 67% | 79% | 73% | 55% | 51% | 63% | 54% |
| Crosstown | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 67% | 65% | 85% | 81% | 48% | 46% | 68% | 66% |
| Broadway express | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 64% | 60% | 74% | 69% | 49% | 46% | 54% | 47% |
| Lexington Av express | 7:45 AM to 8:45 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 63% | 58% | 66% | 60% | 48% | 44% | 62% | 53% |
| SAS Phase 1 | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 62% | 49% | 71% | 55% | 48% | 38% | 52% | 36% |
| Canarsie | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 62% | 45% | 62% | 45% | 46% | 33% | 54% | 29% |
| 63 St | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 61% | 54% | 72% | 65% | 46% | 41% | 52% | 37% |
| Queens Blvd express | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 61% | 52% | 61% | 52% | 45% | 39% | 54% | 36% |
| Manhattan Bridge | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 60% | 56% | 68% | 64% | 45% | 42% | 52% | 38% |
| 4 Av express | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 58% | 57% | 67% | 66% | 45% | 44% | 52% | 42% |
| 6 Av local | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 58% | 55% | 66% | 63% | 43% | 41% | 48% | 40% |
| 6 Av express | 8:00 AM to 9:00 AM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 57% | 53% | 67% | 62% | 42% | 39% | 50% | 43% |
| Culver express | 7:00 AM to 8:00 AM | ![FX](/src/mta_od_data/bullets/FX.svg) | 56% | 55% | 71% | 70% | 41% | 41% | 56% | 55% |
| 6 Av, other tracks | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) ![M](/src/mta_od_data/bullets/M.svg) | 54% | 49% | 62% | 56% | 40% | 36% | 48% | 41% |
| 8 Av express | 8:15 AM to 9:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 54% | 50% | 62% | 58% | 39% | 37% | 44% | 33% |
| Flushing express | 5:00 PM to 6:00 PM | ![7X](/src/mta_od_data/bullets/7X.svg) | 53% | 49% | 56% | 52% | 40% | 37% | 53% | 49% |
| 8 Av, other tracks | 5:15 PM to 6:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 51% | 30% | 55% | 33% | 37% | 22% | 44% | 27% |
| Brighton, other tracks | 7:30 AM to 8:30 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 50% | 37% | 58% | 43% | 37% | 28% | 43% | 26% |
| Flushing local | 7:00 AM to 8:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 50% | 39% | 51% | 40% | 38% | 29% | 40% | 21% |
| Lexington Av, other tracks | 8:00 AM to 9:00 AM | ![5](/src/mta_od_data/bullets/5.svg) ![4](/src/mta_od_data/bullets/4.svg) | 50% | 42% | 52% | 44% | 38% | 32% | 45% | 34% |
| Fulton St express | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) | 49% | 44% | 49% | 44% | 35% | 31% | 45% | 35% |
| Broadway, other tracks | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 48% | 32% | 51% | 35% | 37% | 24% | 42% | 26% |
| 42 St Shuttle | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 48% | 43% | 48% | 43% | 36% | 33% | 40% | 30% |
| Lexington Av local | 8:15 AM to 9:15 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 48% | 37% | 48% | 37% | 36% | 28% | 43% | 31% |
| Flushing, other tracks | 5:15 PM to 6:15 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 48% | 40% | 48% | 40% | 36% | 30% | 40% | 28% |
| Jerome Av local | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 47% | 37% | 49% | 39% | 36% | 28% | 42% | 31% |
| Pelham express | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) | 47% | 45% | 51% | 48% | 36% | 34% | 47% | 45% |
| Astoria | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 47% | 40% | 47% | 40% | 36% | 31% | 42% | 22% |
| Broadway-7 Av local | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 46% | 42% | 46% | 42% | 35% | 32% | 42% | 37% |
| Eastern Pkwy express | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 45% | 40% | 48% | 42% | 34% | 30% | 40% | 24% |
| Brighton express | 7:15 AM to 8:15 AM | ![B](/src/mta_od_data/bullets/B.svg) | 44% | 39% | 53% | 47% | 31% | 28% | 39% | 28% |
| Jamaica local | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 43% | 38% | 53% | 47% | 32% | 28% | 37% | 20% |
| Lenox Av | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 43% | 32% | 46% | 35% | 33% | 24% | 36% | 23% |
| White Plains Rd express | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 43% | 40% | 44% | 41% | 32% | 30% | 43% | 40% |
| Jamaica, other tracks | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 41% | 32% | 48% | 38% | 30% | 23% | 35% | 23% |
| Jamaica express | 7:30 AM to 8:30 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 40% | 38% | 45% | 43% | 30% | 28% | 40% | 38% |
| 4 Av, other tracks | 8:00 AM to 9:00 AM | ![R](/src/mta_od_data/bullets/R.svg) | 40% | 30% | 47% | 36% | 30% | 23% | 34% | 20% |
| Broadway-7 Av, other tracks | 5:00 PM to 6:00 PM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 40% | 33% | 41% | 34% | 30% | 25% | 36% | 27% |
| West End | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 40% | 31% | 45% | 35% | 31% | 24% | 34% | 21% |
| Eastern Pkwy, other tracks | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 39% | 33% | 44% | 37% | 30% | 25% | 32% | 20% |
| Pelham, other tracks | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) ![6](/src/mta_od_data/bullets/6.svg) | 39% | 28% | 40% | 28% | 30% | 21% | 35% | 21% |
| Fulton St, other tracks | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 39% | 29% | 41% | 30% | 28% | 21% | 35% | 22% |
| Culver local | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 39% | 28% | 43% | 32% | 29% | 20% | 32% | 16% |
| 4 Av local | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 39% | 37% | 45% | 43% | 29% | 27% | 34% | 28% |
| White Plains Rd, other tracks | 7:15 AM to 8:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 39% | 23% | 40% | 24% | 29% | 17% | 35% | 21% |
| Fulton St local | 8:00 AM to 9:00 AM | ![C](/src/mta_od_data/bullets/C.svg) | 36% | 25% | 46% | 32% | 26% | 18% | 31% | 17% |
| Concourse express | 7:30 AM to 8:30 AM | ![D](/src/mta_od_data/bullets/D.svg) | 35% | 32% | 43% | 39% | 27% | 25% | 35% | 32% |
| Eastern Pkwy local | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 35% | 32% | 40% | 37% | 27% | 25% | 31% | 19% |
| Pelham local | 5:15 AM to 6:15 AM | ![6](/src/mta_od_data/bullets/6.svg) | 35% | 33% | 78% | 72% | 27% | 25% | 32% | 25% |
| Queens Blvd, other tracks | 7:00 AM to 8:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg) | 35% | 31% | 38% | 34% | 26% | 23% | 31% | 24% |
| White Plains Rd local | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 33% | 32% | 39% | 37% | 25% | 24% | 27% | 21% |
| Nostrand Av | 7:30 AM to 8:30 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 30% | 24% | 33% | 27% | 23% | 18% | 26% | 15% |
| Sea Beach | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) | 30% | 22% | 33% | 24% | 23% | 17% | 26% | 17% |
| Myrtle Av | 7:15 AM to 8:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 30% | 24% | 37% | 31% | 22% | 18% | 26% | 16% |
| Brighton local | 7:15 AM to 8:15 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 29% | 24% | 33% | 27% | 22% | 18% | 25% | 19% |
| Dyre Av | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 29% | 23% | 35% | 28% | 22% | 18% | 24% | 17% |
| 8 Av local | 8:00 AM to 9:00 AM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![B](/src/mta_od_data/bullets/B.svg) | 28% | 22% | 32% | 26% | 20% | 16% | 24% | 17% |
| Broadway local | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg) ![N](/src/mta_od_data/bullets/N.svg) | 27% | 20% | 29% | 23% | 21% | 16% | 24% | 17% |
| Queens Blvd local | 7:15 AM to 8:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 26% | 21% | 29% | 23% | 19% | 15% | 23% | 16% |
| Nassau St | 5:00 PM to 6:00 PM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 25% | 22% | 28% | 24% | 19% | 16% | 22% | 16% |
| Concourse local | 3:00 PM to 4:00 PM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 25% | 16% | 50% | 33% | 20% | 12% | 22% | 14% |
| Franklin Av Shuttle | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 24% | 23% | 30% | 29% | 19% | 18% | 23% | 22% |
| Culver, other tracks | 7:30 AM to 8:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 22% | 13% | 28% | 17% | 16% | 10% | 22% | 11% |
| Rockaway | 7:00 AM to 8:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 14% | 10% | 16% | 12% | 10% | 7% | 12% | 9% |
| Concourse, other tracks | 5:30 PM to 6:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 6% | 5% | 6% | 6% | 4% | 4% | 5% | 4% |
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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,933 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,188 | 87% | 24,360 | 87% | 24,360 | 64% | 33,012 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,638 | 61% | 30,487 | 58% | 32,388 | 41% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,711 | 71% | 24,800 | 63% | 28,000 | 49% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,115 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,076 | 51% | 27,800 | 49% | 28,600 | 37% | 37,700 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,129 | 61% | 21,690 | 51% | 25,650 | 38% | 34,533 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 11,285 | 45% | 25,200 | 43% | 26,400 | 32% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 11,130 | 55% | 20,160 | 48% | 23,200 | 35% | 31,440 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,942 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,052 | 56% | 16,200 | 52% | 17,400 | 38% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,876 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,546 | 64% | 8,680 | 53% | 10,440 | 39% | 14,148 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,236 | 46% | 11,300 | 43% | 12,100 | 33% | 15,950 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,897 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,916 | 42% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,545 | 20% | 17,600 | 20% | 17,600 | 15% | 23,200 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,484 | 40% | 8,680 | 19% | 18,400 | 14% | 24,408 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 338.0 | 218,149 | 52% | 420,637 | 51% | 427,518 | 38% | 571,422 |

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
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,188 | 87% | 24,360 | 87% | 24,360 | 64% | 33,012 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,789 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 14,806 | 80% | 18,560 | 66% | 22,400 | 51% | 28,992 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,355 | 68% | 27,187 | 62% | 29,488 | 45% | 41,023 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,819 | 61% | 14,350 | 55% | 15,950 | 41% | 21,615 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,379 | 68% | 6,440 | 54% | 8,120 | 40% | 11,004 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,559 | 66% | 16,050 | 53% | 19,950 | 39% | 26,859 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:45 AM to 9:45 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,403 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 10,786 | 62% | 17,360 | 52% | 20,880 | 38% | 28,296 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,076 | 51% | 27,800 | 49% | 28,600 | 37% | 37,700 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,767 | 53% | 16,400 | 47% | 18,700 | 36% | 24,650 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,942 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,802 | 48% | 10,000 | 44% | 11,000 | 33% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:15 AM to 9:15 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,840 | 45% | 23,900 | 43% | 25,300 | 33% | 33,350 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,545 | 53% | 6,720 | 42% | 8,400 | 33% | 10,872 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,422 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,772 | 40% | 6,900 | 32% | 8,700 | 23% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,741 | 27% | 10,000 | 25% | 11,000 | 19% | 14,500 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 314.0 | 211,296 | 54% | 389,416 | 53% | 397,566 | 40% | 531,552 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,530 | 66% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,641 | 84% | 20,880 | 84% | 20,880 | 62% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 17,554 | 60% | 29,037 | 57% | 30,938 | 41% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,321 | 76% | 20,120 | 64% | 23,800 | 50% | 30,804 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,165 | 48% | 31,460 | 48% | 31,460 | 37% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,244 | 56% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,125 | 44% | 25,200 | 42% | 26,400 | 32% | 34,800 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,709 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 9,092 | 51% | 17,920 | 44% | 20,880 | 32% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 8,635 | 33% | 26,500 | 31% | 27,500 | 24% | 36,250 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,737 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,097 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,243 | 71% | 7,360 | 57% | 9,280 | 42% | 12,576 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,243 | 42% | 10,000 | 39% | 11,000 | 29% | 14,500 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,864 | 61% | 6,350 | 27% | 14,250 | 20% | 19,185 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,760 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,260 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,966 | 21% | 13,900 | 21% | 14,300 | 16% | 18,850 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 322.0 | 192,041 | 48% | 399,047 | 47% | 406,388 | 35% | 542,997 |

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
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,000 | 86% | 19,720 | 86% | 19,720 | 64% | 26,724 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 24,170 | 71% | 34,250 | 67% | 36,250 | 49% | 49,125 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,321 | 76% | 20,120 | 64% | 23,800 | 50% | 30,804 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 14,471 | 64% | 22,446 | 57% | 25,276 | 41% | 35,163 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,243 | 71% | 7,360 | 57% | 9,280 | 42% | 12,576 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,709 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,878 | 58% | 18,800 | 52% | 20,900 | 39% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 11,596 | 50% | 22,990 | 50% | 22,990 | 38% | 30,305 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,659 | 57% | 18,850 | 47% | 22,850 | 34% | 30,909 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 8,196 | 56% | 14,720 | 44% | 18,560 | 33% | 25,152 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,746 | 49% | 7,600 | 43% | 8,800 | 32% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,097 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,737 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 6,608 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,336 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,493 | 32% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,602 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,844 | 23% | 12,600 | 22% | 13,200 | 16% | 17,400 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 322.0 | 192,041 | 48% | 399,047 | 47% | 406,388 | 35% | 542,997 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,933 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,188 | 87% | 24,360 | 87% | 24,360 | 64% | 33,012 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 18,638 | 61% | 30,487 | 58% | 32,388 | 41% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,711 | 71% | 24,800 | 63% | 28,000 | 49% | 36,240 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 17,240 | 81% | 21,300 | 75% | 23,100 | 57% | 30,450 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,440 | 62% | 26,500 | 60% | 27,500 | 45% | 36,250 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,115 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 14,853 | 63% | 23,630 | 55% | 27,150 | 40% | 36,771 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,129 | 61% | 21,690 | 51% | 25,650 | 38% | 34,533 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,034 | 58% | 20,900 | 58% | 20,900 | 44% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 11,285 | 45% | 25,200 | 43% | 26,400 | 32% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 11,130 | 55% | 20,160 | 48% | 23,200 | 35% | 31,440 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,323 | 76% | 13,520 | 67% | 15,400 | 52% | 19,932 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,052 | 56% | 16,200 | 52% | 17,400 | 38% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,876 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,647 | 44% | 19,800 | 44% | 19,800 | 33% | 26,100 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 7,096 | 46% | 15,337 | 37% | 19,338 | 26% | 26,848 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,897 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,618 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 378.0 | 265,769 | 56% | 476,540 | 55% | 478,944 | 42% | 640,379 |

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
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,188 | 87% | 24,360 | 87% | 24,360 | 64% | 33,012 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,789 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 16,668 | 83% | 20,100 | 76% | 22,000 | 57% | 29,000 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 9,840 | 82% | 11,960 | 70% | 14,000 | 54% | 18,120 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 14,806 | 80% | 18,560 | 66% | 22,400 | 51% | 28,992 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 18,355 | 68% | 27,187 | 62% | 29,488 | 45% | 41,023 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 12,292 | 77% | 15,920 | 61% | 20,000 | 45% | 27,072 |
| Lexington Av express | 86 St | 59 St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,044 | 64% | 25,200 | 61% | 26,400 | 46% | 34,800 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,034 | 58% | 20,900 | 58% | 20,900 | 44% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,819 | 61% | 14,350 | 55% | 15,950 | 41% | 21,615 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,559 | 66% | 16,050 | 53% | 19,950 | 39% | 26,859 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:45 AM to 9:45 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,403 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 10,786 | 62% | 17,360 | 52% | 20,880 | 38% | 28,296 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,731 | 104% | 5,500 | 47% | 12,100 | 36% | 15,950 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,767 | 53% | 16,400 | 47% | 18,700 | 36% | 24,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:15 AM to 9:15 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,840 | 45% | 23,900 | 43% | 25,300 | 33% | 33,350 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 6,370 | 48% | 13,146 | 38% | 16,576 | 28% | 23,013 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,492 | 47% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,422 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 361.0 | 260,561 | 57% | 454,070 | 57% | 457,194 | 43% | 611,472 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,530 | 66% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,641 | 84% | 20,880 | 84% | 20,880 | 62% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 17,554 | 60% | 29,037 | 57% | 30,938 | 41% | 43,048 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,542 | 78% | 20,000 | 71% | 22,000 | 54% | 29,000 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,321 | 76% | 20,120 | 64% | 23,800 | 50% | 30,804 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,208 | 60% | 25,200 | 58% | 26,400 | 44% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,165 | 48% | 31,460 | 48% | 31,460 | 37% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,338 | 57% | 21,780 | 48% | 25,700 | 36% | 34,746 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,244 | 56% | 20,130 | 46% | 24,250 | 34% | 32,721 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,709 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,125 | 49% | 18,700 | 49% | 18,700 | 37% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,115 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 9,092 | 51% | 17,920 | 44% | 20,880 | 32% | 28,296 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,001 | 67% | 13,520 | 58% | 15,400 | 45% | 19,932 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 8,635 | 33% | 26,500 | 31% | 27,500 | 24% | 36,250 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,737 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,414 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,067 | 47% | 8,680 | 39% | 10,440 | 29% | 14,148 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,760 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 356.0 | 234,632 | 52% | 448,810 | 52% | 451,214 | 39% | 603,254 |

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
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,000 | 86% | 19,720 | 86% | 19,720 | 64% | 26,724 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,542 | 78% | 20,000 | 71% | 22,000 | 54% | 29,000 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 24,170 | 71% | 34,250 | 67% | 36,250 | 49% | 49,125 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 15,321 | 76% | 20,120 | 64% | 23,800 | 50% | 30,804 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,982 | 68% | 17,600 | 61% | 19,800 | 46% | 26,100 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,549 | 73% | 10,400 | 60% | 12,600 | 46% | 16,308 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,411 | 128% | 5,000 | 58% | 11,000 | 44% | 14,500 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,670 | 64% | 8,800 | 57% | 9,900 | 43% | 13,050 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 14,471 | 64% | 22,446 | 57% | 25,276 | 41% | 35,163 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,709 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 11,596 | 50% | 22,990 | 50% | 22,990 | 38% | 30,305 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 11,437 | 62% | 18,480 | 50% | 22,800 | 37% | 30,696 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,659 | 57% | 18,850 | 47% | 22,850 | 34% | 30,909 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 8,196 | 56% | 14,720 | 44% | 18,560 | 33% | 25,152 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,547 | 55% | 6,440 | 44% | 8,120 | 32% | 11,004 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,737 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,414 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 6,608 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,493 | 32% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 356.0 | 234,632 | 52% | 448,810 | 52% | 451,214 | 39% | 603,254 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 34,933 | 84% | 41,650 | 83% | 42,050 | 61% | 56,985 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 20,613 | 82% | 25,200 | 78% | 26,400 | 59% | 34,800 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 17,240 | 81% | 21,300 | 75% | 23,100 | 57% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 17,197 | 86% | 20,100 | 78% | 22,000 | 59% | 29,000 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,440 | 62% | 26,500 | 60% | 27,500 | 45% | 36,250 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 15,981 | 69% | 23,250 | 59% | 27,050 | 44% | 36,345 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,115 | 48% | 31,460 | 48% | 31,460 | 36% | 41,470 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 14,853 | 63% | 23,630 | 55% | 27,150 | 40% | 36,771 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,518 | 59% | 24,800 | 52% | 28,000 | 40% | 36,240 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,034 | 58% | 20,900 | 58% | 20,900 | 44% | 27,550 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 11,080 | 48% | 23,030 | 42% | 26,390 | 31% | 35,763 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,323 | 76% | 13,520 | 67% | 15,400 | 52% | 19,932 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,647 | 44% | 19,800 | 44% | 19,800 | 33% | 26,100 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,187 | 39% | 20,900 | 39% | 20,900 | 30% | 27,550 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,914 | 29% | 27,187 | 27% | 29,488 | 20% | 40,183 |
| 8 Av express | 14 St | 34 St-Penn Station | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,509 | 32% | 23,200 | 32% | 23,200 | 23% | 32,400 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 7,207 | 38% | 18,850 | 32% | 22,850 | 24% | 30,369 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 7,096 | 46% | 15,337 | 37% | 19,338 | 26% | 26,848 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,030 | 43% | 16,500 | 43% | 16,500 | 32% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,618 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 394.0 | 247,427 | 49% | 500,440 | 49% | 501,164 | 37% | 668,629 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 32,789 | 91% | 36,100 | 87% | 37,700 | 64% | 51,090 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 20,103 | 84% | 23,900 | 79% | 25,300 | 60% | 33,350 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 17,197 | 86% | 20,100 | 78% | 22,000 | 59% | 29,000 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 16,668 | 83% | 20,100 | 76% | 22,000 | 57% | 29,000 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 9,840 | 82% | 11,960 | 70% | 14,000 | 54% | 18,120 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 12,292 | 77% | 15,920 | 61% | 20,000 | 45% | 27,072 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 14,892 | 74% | 20,130 | 61% | 24,250 | 46% | 32,721 |
| Lexington Av express | 86 St | 59 St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 16,044 | 64% | 25,200 | 61% | 26,400 | 46% | 34,800 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,034 | 58% | 20,900 | 58% | 20,900 | 44% | 27,550 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,640 | 72% | 9,200 | 57% | 11,600 | 41% | 16,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:45 AM to 9:45 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,403 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,949 | 60% | 23,240 | 52% | 26,600 | 41% | 34,428 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 16,383 | 52% | 31,600 | 48% | 34,000 | 37% | 44,712 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,731 | 104% | 5,500 | 47% | 12,100 | 36% | 15,950 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,295 | 45% | 13,900 | 44% | 14,300 | 33% | 18,850 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 11,080 | 48% | 23,030 | 42% | 26,390 | 31% | 35,763 |
| Lexington Av local | 28 St | 33 St | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,913 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 6,370 | 48% | 13,146 | 38% | 16,576 | 28% | 23,013 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,492 | 47% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,799 | 40% | 17,200 | 32% | 21,400 | 24% | 28,404 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 7,460 | 32% | 23,255 | 29% | 25,413 | 22% | 34,597 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 391.0 | 246,163 | 50% | 495,895 | 50% | 496,257 | 37% | 662,294 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 27,530 | 66% | 41,650 | 65% | 42,050 | 48% | 56,985 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 19,278 | 73% | 26,500 | 70% | 27,500 | 53% | 36,250 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,482 | 77% | 21,300 | 71% | 23,100 | 54% | 30,450 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,542 | 78% | 20,000 | 71% | 22,000 | 54% | 29,000 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,299 | 71% | 21,680 | 61% | 25,200 | 47% | 32,616 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,208 | 60% | 25,200 | 58% | 26,400 | 44% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 15,165 | 48% | 31,460 | 48% | 31,460 | 37% | 41,470 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,896 | 69% | 21,690 | 58% | 25,650 | 43% | 34,533 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,734 | 63% | 21,710 | 54% | 25,230 | 40% | 34,191 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,338 | 57% | 21,780 | 48% | 25,700 | 36% | 34,746 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 10,354 | 47% | 22,000 | 47% | 22,000 | 36% | 29,000 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,125 | 49% | 18,700 | 49% | 18,700 | 37% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,115 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,001 | 67% | 13,520 | 58% | 15,400 | 45% | 19,932 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,794 | 40% | 21,750 | 40% | 21,750 | 29% | 30,375 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,536 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,843 | 28% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 6,543 | 32% | 20,500 | 27% | 24,300 | 20% | 32,334 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,414 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,067 | 47% | 8,680 | 39% | 10,440 | 29% | 14,148 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 378.0 | 237,865 | 50% | 478,825 | 50% | 479,912 | 37% | 640,549 |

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
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 17,328 | 98% | 17,600 | 88% | 19,800 | 66% | 26,100 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,798 | 79% | 20,100 | 72% | 22,000 | 54% | 29,000 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,542 | 78% | 20,000 | 71% | 22,000 | 54% | 29,000 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 24,170 | 71% | 34,250 | 67% | 36,250 | 49% | 49,125 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 14,966 | 74% | 20,120 | 63% | 23,800 | 49% | 30,804 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 13,918 | 74% | 18,850 | 61% | 22,850 | 45% | 30,909 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,982 | 68% | 17,600 | 61% | 19,800 | 46% | 26,100 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,549 | 73% | 10,400 | 60% | 12,600 | 46% | 16,308 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,411 | 128% | 5,000 | 58% | 11,000 | 44% | 14,500 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,670 | 64% | 8,800 | 57% | 9,900 | 43% | 13,050 |
| 8 Av express | 34 St-Penn Station | 14 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,445 | 70% | 9,200 | 56% | 11,600 | 40% | 16,200 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,734 | 63% | 21,710 | 54% | 25,230 | 40% | 34,191 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 11,596 | 50% | 22,990 | 50% | 22,990 | 38% | 30,305 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 11,437 | 62% | 18,480 | 50% | 22,800 | 37% | 30,696 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,007 | 50% | 13,900 | 49% | 14,300 | 37% | 18,850 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 14,430 | 54% | 26,760 | 48% | 29,800 | 37% | 39,276 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 10,354 | 47% | 22,000 | 47% | 22,000 | 36% | 29,000 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,547 | 55% | 6,440 | 44% | 8,120 | 32% | 11,004 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,414 | 45% | 14,296 | 36% | 18,026 | 26% | 25,038 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:30 AM to 9:30 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 6,297 | 34% | 18,480 | 28% | 22,800 | 21% | 30,216 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,843 | 28% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 368.0 | 237,440 | 51% | 466,145 | 51% | 467,232 | 38% | 623,385 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
