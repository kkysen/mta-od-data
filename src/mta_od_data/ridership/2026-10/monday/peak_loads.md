# Peak Loads on Mondays

[Highest](../peak_loads.md) | [Weekday](../weekday/peak_loads.md) | **Monday** | [Tuesday](../tuesday/peak_loads.md) | [Wednesday](../wednesday/peak_loads.md) | [Thursday](../thursday/peak_loads.md) | [Friday](../friday/peak_loads.md) | [Weekend](../weekend/peak_loads.md) | [Saturday](../saturday/peak_loads.md) | [Sunday](../sunday/peak_loads.md)

Riders, including fare evaders, are for an average Monday, based on 4 Mondays, all counted as 2026-10-19, as `raptor assign-range` routes them.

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
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 16,718 | 69% | 24,360 | 69% | 24,360 | 51% | 33,012 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 15,936 | 76% | 20,880 | 76% | 20,880 | 56% | 28,296 |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 16,396 | 75% | 21,750 | 75% | 21,750 | 56% | 29,475 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,975 | 55% | 21,750 | 55% | 21,750 | 41% | 29,475 |
| ![7](/src/mta_od_data/bullets/7.svg) | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 14,184 | 47% | 30,250 | 47% | 30,250 | 36% | 39,875 |
| ![7](/src/mta_od_data/bullets/7.svg) | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,262 | 38% | 32,670 | 38% | 32,670 | 28% | 43,065 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 13,459 | 62% | 21,750 | 62% | 21,750 | 46% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 11,466 | 53% | 21,750 | 53% | 21,750 | 39% | 29,475 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 11,250 | 52% | 21,750 | 52% | 21,750 | 37% | 30,375 |
| ![A](/src/mta_od_data/bullets/A.svg) | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 11,074 | 48% | 23,200 | 48% | 23,200 | 34% | 32,400 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,191 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,505 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 9,265 | 67% | 13,900 | 65% | 14,300 | 49% | 18,850 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 8,768 | 70% | 12,600 | 66% | 13,200 | 50% | 17,400 |
| ![1](/src/mta_od_data/bullets/1.svg) | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,565 | 52% | 16,500 | 52% | 16,500 | 39% | 21,750 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 7,943 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 8,236 | 65% | 12,600 | 62% | 13,200 | 47% | 17,400 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 7,880 | 79% | 10,000 | 72% | 11,000 | 54% | 14,500 |
| ![2](/src/mta_od_data/bullets/2.svg) | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 8,047 | 64% | 12,600 | 61% | 13,200 | 46% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 7,061 | 71% | 10,000 | 64% | 11,000 | 49% | 14,500 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,959 | 64% | 12,400 | 57% | 14,000 | 44% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,465 | 60% | 12,400 | 53% | 14,000 | 41% | 18,120 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 7,235 | 67% | 10,850 | 55% | 13,050 | 40% | 18,225 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,954 | 56% | 12,500 | 48% | 14,500 | 34% | 20,250 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 6,869 | 61% | 11,300 | 57% | 12,100 | 43% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 5,666 | 57% | 10,000 | 52% | 11,000 | 39% | 14,500 |
| ![N](/src/mta_od_data/bullets/N.svg) | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,583 | 61% | 10,840 | 52% | 12,600 | 40% | 16,308 |
| ![N](/src/mta_od_data/bullets/N.svg) | Canal St | Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,044 | 56% | 10,840 | 48% | 12,600 | 37% | 16,308 |
| ![D](/src/mta_od_data/bullets/D.svg) | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,211 | 50% | 12,400 | 44% | 14,000 | 34% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,759 | 46% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,710 | 46% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,979 | 40% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:30 PM to 6:30 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 5,182 | 65% | 8,000 | 53% | 9,800 | 41% | 12,684 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 5,149 | 55% | 9,280 | 46% | 11,200 | 36% | 14,496 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,890 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,742 | 55% | 8,680 | 45% | 10,440 | 34% | 14,148 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,127 | 33% | 12,540 | 33% | 12,540 | 25% | 16,530 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,805 | 22% | 12,540 | 22% | 12,540 | 17% | 16,530 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,834 | 83% | 4,600 | 66% | 5,800 | 47% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,439 | 75% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| ![C](/src/mta_od_data/bullets/C.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,751 | 51% | 7,287 | 41% | 9,188 | 30% | 12,673 |
| ![C](/src/mta_od_data/bullets/C.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 9:15 AM to 10:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,649 | 105% | 3,485 | 40% | 9,188 | 29% | 12,673 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,177 | 43% | 7,360 | 34% | 9,280 | 25% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Van Siclen Av | Alabama Av | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,053 | 47% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,178 | 39% | 5,520 | 31% | 6,960 | 23% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 1,913 | 35% | 5,520 | 27% | 6,960 | 20% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 480 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 416 | 25% | 1,680 | 20% | 2,100 | 15% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 139 | 13% | 1,100 | 5% | 2,900 | 3% | 4,050 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 136 | 6% | 2,300 | 5% | 2,900 | 3% | 4,050 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 14,383 | 89% | 16,200 | 83% | 17,400 | 61% | 23,580 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/53 St | Court Sq-23 St | 6:00 PM to 7:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,400 | 66% | 14,350 | 59% | 15,950 | 43% | 21,615 |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,200 | 77% | 19,720 | 77% | 19,720 | 57% | 26,724 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 16,718 | 69% | 24,360 | 69% | 24,360 | 51% | 33,012 |
| ![7](/src/mta_od_data/bullets/7.svg) | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,353 | 88% | 8,360 | 76% | 9,680 | 58% | 12,760 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,084 | 138% | 4,400 | 63% | 9,680 | 48% | 12,760 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 4:30 AM to 5:30 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 1,100 | 200% | 550 | 76% | 1,450 | 56% | 1,965 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 5:00 AM to 6:00 AM | 4 ![E](/src/mta_od_data/bullets/E.svg) | 4.0 | 3,655 | 166% | 2,200 | 63% | 5,800 | 47% | 7,860 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 10,709 | 59% | 18,050 | 57% | 18,850 | 42% | 25,545 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 5,816 | 89% | 6,500 | 76% | 7,700 | 57% | 10,150 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 8,135 | 72% | 11,300 | 67% | 12,100 | 51% | 15,950 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 7,221 | 82% | 8,800 | 73% | 9,900 | 55% | 13,050 |
| ![4](/src/mta_od_data/bullets/4.svg) | 51 St | 59 St | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 743 | 149% | 500 | 68% | 1,100 | 51% | 1,450 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 7,346 | 73% | 10,000 | 67% | 11,000 | 51% | 14,500 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,530 | 88% | 4,025 | 70% | 5,075 | 50% | 7,088 |
| ![G](/src/mta_od_data/bullets/G.svg) | Fulton St | Clinton-Washington Avs | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,137 | 78% | 4,025 | 62% | 5,075 | 44% | 7,088 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 6,625 | 75% | 8,800 | 67% | 9,900 | 51% | 13,050 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 8,018 | 71% | 11,300 | 66% | 12,100 | 50% | 15,950 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 7,844 | 72% | 10,840 | 62% | 12,600 | 48% | 16,308 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 6,171 | 66% | 9,280 | 55% | 11,200 | 43% | 14,496 |
| ![N](/src/mta_od_data/bullets/N.svg) | Lexington Av/59 St | Queensboro Plaza | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 4,846 | 72% | 6,720 | 58% | 8,400 | 45% | 10,872 |
| ![N](/src/mta_od_data/bullets/N.svg) | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,543 | 60% | 9,280 | 49% | 11,200 | 38% | 14,496 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 5,685 | 65% | 8,800 | 57% | 9,900 | 44% | 13,050 |
| ![3](/src/mta_od_data/bullets/3.svg) | Times Sq-42 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 4,615 | 61% | 7,600 | 52% | 8,800 | 40% | 11,600 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 5,618 | 64% | 8,800 | 57% | 9,900 | 43% | 13,050 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,439 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| ![A](/src/mta_od_data/bullets/A.svg) | 125 St | 59 St-Columbus Circle | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 5,720 | 71% | 8,050 | 56% | 10,150 | 40% | 14,175 |
| ![A](/src/mta_od_data/bullets/A.svg) | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 5,427 | 67% | 8,050 | 53% | 10,150 | 38% | 14,175 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:45 PM to 6:45 PM | 6 ![W](/src/mta_od_data/bullets/W.svg) | 6.0 | 4,721 | 70% | 6,720 | 56% | 8,400 | 43% | 10,872 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 5,149 | 55% | 9,280 | 46% | 11,200 | 36% | 14,496 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 7,235 | 67% | 10,850 | 55% | 13,050 | 40% | 18,225 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 5,413 | 67% | 8,050 | 53% | 10,150 | 38% | 14,175 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,181 | 59% | 8,800 | 52% | 9,900 | 40% | 13,050 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,191 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 5,005 | 63% | 8,000 | 51% | 9,800 | 39% | 12,684 |
| ![D](/src/mta_od_data/bullets/D.svg) | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,682 | 55% | 6,720 | 44% | 8,400 | 34% | 10,872 |
| ![M](/src/mta_od_data/bullets/M.svg) | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,141 | 64% | 6,440 | 51% | 8,120 | 38% | 11,004 |
| ![M](/src/mta_od_data/bullets/M.svg) | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,587 | 62% | 7,360 | 49% | 9,280 | 36% | 12,576 |
| ![C](/src/mta_od_data/bullets/C.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,238 | 52% | 6,246 | 41% | 7,876 | 30% | 10,863 |
| ![C](/src/mta_od_data/bullets/C.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,751 | 51% | 7,287 | 41% | 9,188 | 30% | 12,673 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Van Siclen Av | Alabama Av | 6:45 AM to 7:45 AM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 476 | 52% | 920 | 41% | 1,160 | 30% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Alabama Av | Van Siclen Av | 4:30 PM to 5:30 PM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 401 | 44% | 920 | 35% | 1,160 | 25% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | 7:15 AM to 8:15 AM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,161 | 42% | 2,760 | 33% | 3,480 | 25% | 4,716 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | 5:30 PM to 6:30 PM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,103 | 40% | 2,760 | 32% | 3,480 | 23% | 4,716 |
| ![J](/src/mta_od_data/bullets/J.svg) | Gates Av | Kosciuszko St | 8:00 AM to 9:00 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 923 | 50% | 1,840 | 40% | 2,320 | 29% | 3,144 |
| ![J](/src/mta_od_data/bullets/J.svg) | Van Siclen Av | Alabama Av | 7:00 AM to 8:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,773 | 48% | 3,680 | 38% | 4,640 | 28% | 6,288 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,869 | 45% | 6,440 | 35% | 8,120 | 26% | 11,004 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,710 | 46% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | Union St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,340 | 47% | 9,200 | 37% | 11,600 | 28% | 15,720 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,092 | 34% | 11,880 | 34% | 11,880 | 26% | 15,660 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,704 | 23% | 11,880 | 23% | 11,880 | 17% | 15,660 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 480 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 416 | 25% | 1,680 | 20% | 2,100 | 15% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 5:45 AM to 6:45 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 109 | 13% | 825 | 5% | 2,175 | 4% | 3,038 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 136 | 6% | 2,300 | 5% | 2,900 | 3% | 4,050 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 28,580 | 69% | 41,650 | 68% | 42,050 | 50% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 23,316 | 56% | 41,650 | 55% | 42,050 | 41% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 27,518 | 63% | 43,500 | 63% | 43,500 | 47% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 21,100 | 51% | 41,650 | 50% | 42,050 | 37% | 56,985 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 16,718 | 69% | 24,360 | 69% | 24,360 | 51% | 33,012 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 15,936 | 76% | 20,880 | 76% | 20,880 | 56% | 28,296 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 16,483 | 65% | 25,200 | 62% | 26,400 | 47% | 34,800 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 15,377 | 64% | 23,900 | 61% | 25,300 | 46% | 33,350 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 14,385 | 51% | 27,996 | 49% | 29,626 | 35% | 41,238 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 14,217 | 47% | 30,487 | 44% | 32,388 | 32% | 45,073 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 14,184 | 47% | 30,250 | 47% | 30,250 | 36% | 39,875 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,262 | 38% | 32,670 | 38% | 32,670 | 28% | 43,065 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,013 | 57% | 24,800 | 50% | 28,000 | 39% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,935 | 60% | 21,680 | 51% | 25,200 | 40% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 13,913 | 46% | 30,487 | 43% | 32,388 | 31% | 45,073 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,642 | 47% | 29,037 | 44% | 30,938 | 32% | 43,048 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 13,405 | 63% | 21,300 | 58% | 23,100 | 44% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 12,932 | 64% | 20,100 | 59% | 22,000 | 45% | 29,000 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,337 | 53% | 25,200 | 51% | 26,400 | 38% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,394 | 45% | 25,200 | 43% | 26,400 | 33% | 34,800 |
| Broadway express | 14 St-Union Sq | Canal St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,078 | 60% | 21,680 | 52% | 25,200 | 40% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 12,251 | 53% | 23,240 | 46% | 26,600 | 36% | 34,428 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,692 | 59% | 21,690 | 49% | 25,650 | 37% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 12,465 | 53% | 23,340 | 46% | 27,100 | 34% | 36,558 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 12,536 | 54% | 23,250 | 46% | 27,050 | 34% | 36,345 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,399 | 57% | 21,690 | 48% | 25,650 | 36% | 34,533 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 12,323 | 52% | 23,560 | 46% | 26,680 | 34% | 36,156 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 10,527 | 36% | 29,110 | 34% | 31,030 | 25% | 42,051 |
| 4 Av express | 36 St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 12,219 | 53% | 23,240 | 46% | 26,600 | 35% | 34,428 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,844 | 54% | 20,120 | 46% | 23,800 | 35% | 30,804 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 12,141 | 61% | 19,900 | 60% | 20,300 | 44% | 27,510 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,593 | 44% | 21,750 | 44% | 21,750 | 33% | 29,475 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,044 | 43% | 27,800 | 42% | 28,600 | 32% | 37,700 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,796 | 39% | 25,200 | 37% | 26,400 | 28% | 34,800 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,887 | 50% | 23,630 | 44% | 27,150 | 32% | 36,771 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,459 | 48% | 21,780 | 41% | 25,700 | 30% | 34,746 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 11,074 | 48% | 23,200 | 48% | 23,200 | 34% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,097 | 46% | 21,750 | 46% | 21,750 | 33% | 30,375 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,516 | 48% | 21,690 | 41% | 25,650 | 30% | 34,533 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,565 | 48% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,191 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,505 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,055 | 46% | 21,690 | 39% | 25,650 | 29% | 34,533 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,866 | 45% | 21,690 | 38% | 25,650 | 29% | 34,533 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,821 | 61% | 16,200 | 56% | 17,400 | 42% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,691 | 54% | 16,200 | 50% | 17,400 | 37% | 23,580 |
| Flushing local | 69 St | 61 St-Woodside | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 9,728 | 31% | 31,460 | 31% | 31,460 | 23% | 41,470 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,353 | 88% | 8,360 | 76% | 9,680 | 58% | 12,760 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,470 | 38% | 25,200 | 36% | 26,400 | 27% | 34,800 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 8,475 | 34% | 25,200 | 32% | 26,400 | 24% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 9,417 | 37% | 25,200 | 36% | 26,400 | 27% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 8,260 | 41% | 20,000 | 38% | 22,000 | 28% | 29,000 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,816 | 28% | 31,850 | 26% | 34,050 | 20% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,673 | 29% | 30,200 | 27% | 32,600 | 20% | 42,900 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,565 | 52% | 16,500 | 52% | 16,500 | 39% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 7,943 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,455 | 42% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,336 | 41% | 17,920 | 35% | 20,880 | 26% | 28,296 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,396 | 62% | 13,520 | 55% | 15,400 | 42% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,870 | 57% | 11,960 | 49% | 14,000 | 38% | 18,120 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,389 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,367 | 35% | 21,000 | 35% | 21,000 | 27% | 27,180 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 8,383 | 42% | 19,775 | 37% | 22,475 | 27% | 30,728 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,636 | 39% | 17,100 | 33% | 20,300 | 24% | 27,750 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,378 | 38% | 22,000 | 38% | 22,000 | 29% | 29,000 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,339 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 8,322 | 37% | 22,500 | 32% | 26,100 | 24% | 35,370 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 6,877 | 42% | 16,560 | 33% | 20,880 | 24% | 28,296 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,105 | 43% | 18,890 | 36% | 22,750 | 27% | 30,483 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,004 | 46% | 17,330 | 37% | 21,350 | 28% | 28,671 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,810 | 47% | 16,500 | 47% | 16,500 | 36% | 21,750 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,333 | 44% | 16,500 | 44% | 16,500 | 34% | 21,750 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,668 | 27% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | 5:00 PM to 6:00 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 7,012 | 29% | 24,296 | 26% | 26,726 | 19% | 36,408 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,615 | 55% | 13,900 | 53% | 14,300 | 40% | 18,850 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 6,274 | 56% | 11,300 | 52% | 12,100 | 39% | 15,950 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,539 | 56% | 13,520 | 49% | 15,400 | 38% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,922 | 51% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 7,526 | 40% | 18,900 | 36% | 20,900 | 27% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,419 | 37% | 20,000 | 34% | 22,000 | 26% | 29,000 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 7,520 | 54% | 13,860 | 52% | 14,520 | 39% | 19,140 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 6,806 | 37% | 18,150 | 37% | 18,150 | 28% | 23,925 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,992 | 33% | 21,300 | 30% | 23,100 | 23% | 30,450 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,814 | 29% | 20,000 | 26% | 22,000 | 20% | 29,000 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 6,530 | 35% | 18,800 | 31% | 20,900 | 24% | 27,550 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,981 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,414 | 51% | 12,500 | 44% | 14,500 | 32% | 20,250 |
| Brighton express | Prospect Park | Church Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,359 | 49% | 10,850 | 41% | 13,050 | 29% | 18,225 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,065 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 5,265 | 26% | 20,000 | 24% | 22,000 | 18% | 29,000 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,029 | 32% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 5,526 | 26% | 21,300 | 24% | 23,100 | 18% | 30,450 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,988 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,496 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,738 | 24% | 24,200 | 24% | 24,200 | 18% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,711 | 24% | 24,200 | 24% | 24,200 | 18% | 31,900 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,710 | 46% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,824 | 39% | 12,500 | 33% | 14,500 | 25% | 19,650 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,654 | 40% | 14,100 | 34% | 16,500 | 26% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,587 | 57% | 8,000 | 26% | 17,600 | 20% | 23,200 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,546 | 24% | 23,200 | 24% | 23,200 | 17% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,510 | 23% | 19,900 | 22% | 20,300 | 16% | 28,350 |
| 4 Av local | Union St | Atlantic Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,427 | 43% | 12,500 | 37% | 14,500 | 28% | 19,650 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,979 | 40% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,324 | 33% | 16,200 | 31% | 17,400 | 23% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,818 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,162 | 46% | 11,300 | 43% | 12,100 | 32% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,949 | 35% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,141 | 47% | 10,840 | 41% | 12,600 | 32% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,610 | 43% | 10,840 | 37% | 12,600 | 28% | 16,308 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,037 | 40% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,575 | 37% | 12,500 | 32% | 14,500 | 23% | 19,650 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,999 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,395 | 24% | 18,050 | 23% | 18,850 | 17% | 25,545 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,920 | 40% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,908 | 68% | 7,200 | 35% | 14,000 | 27% | 18,120 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,890 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,433 | 51% | 8,680 | 42% | 10,440 | 31% | 14,148 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,742 | 55% | 8,680 | 45% | 10,440 | 34% | 14,148 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,587 | 62% | 7,360 | 49% | 9,280 | 36% | 12,576 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,709 | 34% | 13,900 | 33% | 14,300 | 25% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,597 | 32% | 11,300 | 30% | 12,100 | 23% | 15,950 |
| Jamaica local | Hewes St | Marcy Av | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 4,599 | 46% | 10,000 | 40% | 11,600 | 29% | 15,720 |
| Jamaica local | Marcy Av | Hewes St | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,353 | 46% | 7,360 | 36% | 9,280 | 27% | 12,576 |
| Sea Beach | 8 Av | 59 St | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 4,558 | 32% | 14,120 | 30% | 15,400 | 23% | 19,932 |
| Sea Beach | 59 St | 8 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,142 | 38% | 10,840 | 33% | 12,600 | 25% | 16,308 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,496 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,742 | 37% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,436 | 35% | 12,500 | 31% | 14,500 | 22% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,348 | 35% | 12,500 | 30% | 14,500 | 21% | 20,250 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,414 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,794 | 19% | 19,800 | 19% | 19,800 | 15% | 26,100 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,248 | 37% | 11,480 | 33% | 12,760 | 25% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,507 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,127 | 33% | 12,540 | 33% | 12,540 | 25% | 16,530 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,805 | 22% | 12,540 | 22% | 12,540 | 17% | 16,530 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,901 | 34% | 11,480 | 31% | 12,760 | 23% | 17,292 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,153 | 24% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,859 | 34% | 11,480 | 30% | 12,760 | 22% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,513 | 35% | 10,000 | 30% | 11,600 | 22% | 15,720 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,834 | 83% | 4,600 | 66% | 5,800 | 47% | 8,100 |
| Crosstown | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,439 | 75% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,815 | 31% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,631 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,580 | 56% | 6,350 | 25% | 14,250 | 19% | 19,185 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,095 | 36% | 8,680 | 17% | 18,400 | 13% | 24,408 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,488 | 48% | 7,287 | 38% | 9,188 | 28% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,400 | 47% | 7,287 | 37% | 9,188 | 27% | 12,673 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,336 | 36% | 9,280 | 30% | 11,200 | 23% | 14,496 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,849 | 26% | 10,840 | 23% | 12,600 | 17% | 16,308 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,323 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,921 | 34% | 8,680 | 28% | 10,440 | 21% | 14,148 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,265 | 32% | 10,300 | 27% | 12,100 | 20% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,417 | 27% | 8,800 | 24% | 9,900 | 19% | 13,050 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,198 | 80% | 4,000 | 36% | 8,800 | 28% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,264 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 4:15 PM to 5:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,159 | 43% | 7,360 | 34% | 9,280 | 25% | 12,576 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,022 | 35% | 8,680 | 29% | 10,440 | 21% | 14,148 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,640 | 36% | 7,360 | 28% | 9,280 | 21% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,348 | 59% | 3,960 | 22% | 10,440 | 17% | 14,148 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 2,595 | 21% | 12,600 | 20% | 13,200 | 15% | 17,400 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,999 | 26% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,363 | 51% | 4,600 | 41% | 5,800 | 29% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,921 | 42% | 4,600 | 33% | 5,800 | 24% | 8,100 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,196 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| Dyre Av | E 180 St | Morris Park | 4:15 PM to 5:15 PM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,750 | 20% | 8,800 | 18% | 9,900 | 13% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,046 | 9% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,827 | 8% | 21,600 | 7% | 25,600 | 5% | 34,320 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,028 | 23% | 8,680 | 19% | 10,440 | 14% | 14,148 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,965 | 27% | 7,360 | 21% | 9,280 | 16% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,841 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,540 | 12% | 12,500 | 11% | 14,500 | 8% | 20,250 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,732 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,500 | 52% | 2,880 | 27% | 5,600 | 21% | 7,248 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,700 | 10% | 17,800 | 9% | 19,800 | 7% | 26,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,413 | 12% | 11,800 | 11% | 13,200 | 8% | 17,400 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,445 | 7% | 19,900 | 7% | 20,300 | 5% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,363 | 6% | 21,750 | 6% | 21,750 | 5% | 29,475 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,392 | 61% | 2,300 | 48% | 2,900 | 35% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 938 | 41% | 2,300 | 32% | 2,900 | 24% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,128 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 915 | 11% | 8,050 | 9% | 10,150 | 7% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 833 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 725 | 8% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:30 AM to 8:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 625 | 8% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:15 PM to 5:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 572 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 480 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 416 | 25% | 1,680 | 20% | 2,100 | 15% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 437 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 8:15 AM to 9:15 AM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 253 | 3% | 9,200 | 2% | 11,600 | 2% | 15,720 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 222 | 4% | 5,175 | 3% | 6,525 | 2% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 218 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |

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
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,200 | 77% | 19,720 | 77% | 19,720 | 57% | 26,724 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 16,718 | 69% | 24,360 | 69% | 24,360 | 51% | 33,012 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,353 | 88% | 8,360 | 76% | 9,680 | 58% | 12,760 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,084 | 138% | 4,400 | 63% | 9,680 | 48% | 12,760 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 13,695 | 83% | 16,500 | 73% | 18,700 | 56% | 24,650 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 16,220 | 68% | 23,900 | 64% | 25,300 | 49% | 33,350 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 26,620 | 74% | 36,100 | 71% | 37,700 | 52% | 51,090 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 20,527 | 60% | 34,250 | 57% | 36,250 | 42% | 49,125 |
| Crosstown | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,530 | 88% | 4,025 | 70% | 5,075 | 50% | 7,088 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,137 | 78% | 4,025 | 62% | 5,075 | 44% | 7,088 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 25,318 | 70% | 36,100 | 67% | 37,700 | 50% | 51,090 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 4:00 PM to 5:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 17,204 | 60% | 28,700 | 54% | 31,900 | 40% | 43,230 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 10,906 | 67% | 16,200 | 63% | 17,400 | 46% | 23,580 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 6:00 PM to 7:00 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,179 | 50% | 16,200 | 47% | 17,400 | 35% | 23,580 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 12,772 | 68% | 18,800 | 61% | 20,900 | 46% | 27,550 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,954 | 64% | 20,100 | 59% | 22,000 | 45% | 29,000 |
| Flushing express | 61 St-Woodside | Junction Blvd | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,009 | 64% | 11,000 | 58% | 12,100 | 44% | 15,950 |
| Flushing express | Junction Blvd | 74 St-Broadway | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 6,312 | 41% | 15,290 | 40% | 15,730 | 30% | 20,735 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 10,479 | 58% | 18,150 | 58% | 18,150 | 44% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,714 | 122% | 3,850 | 56% | 8,470 | 42% | 11,165 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 5,618 | 64% | 8,800 | 57% | 9,900 | 43% | 13,050 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,937 | 99% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 5,606 | 64% | 8,800 | 57% | 9,900 | 43% | 13,050 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,615 | 55% | 13,900 | 53% | 14,300 | 40% | 18,850 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,821 | 61% | 16,200 | 56% | 17,400 | 42% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,691 | 54% | 16,200 | 50% | 17,400 | 37% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,852 | 56% | 13,900 | 55% | 14,300 | 42% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,439 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,396 | 62% | 13,520 | 55% | 15,400 | 42% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,870 | 57% | 11,960 | 49% | 14,000 | 38% | 18,120 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,883 | 64% | 20,120 | 54% | 23,800 | 42% | 30,804 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 11,683 | 63% | 18,560 | 52% | 22,400 | 40% | 28,992 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,143 | 67% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,419 | 59% | 12,500 | 51% | 14,500 | 37% | 20,250 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,102 | 66% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,523 | 60% | 9,200 | 48% | 11,600 | 34% | 16,200 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,616 | 61% | 10,840 | 53% | 12,600 | 41% | 16,308 |
| Broadway express | Canal St | 14 St-Union Sq | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 11,036 | 55% | 20,120 | 46% | 23,800 | 36% | 30,804 |
| Lexington Av local | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,181 | 59% | 8,800 | 52% | 9,900 | 40% | 13,050 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,191 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| 4 Av express | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 10,815 | 63% | 17,280 | 51% | 21,000 | 40% | 27,180 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,147 | 55% | 9,280 | 46% | 11,200 | 36% | 14,496 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,194 | 60% | 11,960 | 51% | 14,000 | 40% | 18,120 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,835 | 56% | 10,400 | 46% | 12,600 | 36% | 16,308 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 12,461 | 62% | 20,130 | 51% | 24,250 | 38% | 32,721 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,286 | 59% | 17,330 | 48% | 21,350 | 36% | 28,671 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,141 | 64% | 6,440 | 51% | 8,120 | 38% | 11,004 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,890 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,337 | 53% | 25,200 | 51% | 26,400 | 38% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 9,986 | 57% | 17,600 | 50% | 19,800 | 38% | 26,100 |
| Culver express | 7 Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 727 | 63% | 1,150 | 50% | 1,450 | 37% | 1,965 |
| Culver express | Jay St-MetroTech | 7 Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 519 | 45% | 1,150 | 36% | 1,450 | 26% | 1,965 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 11,386 | 60% | 18,850 | 50% | 22,850 | 37% | 30,909 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,624 | 58% | 20,130 | 48% | 24,250 | 36% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,587 | 62% | 7,360 | 49% | 9,280 | 36% | 12,576 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,760 | 58% | 6,440 | 46% | 8,120 | 34% | 11,004 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 11,848 | 57% | 20,790 | 49% | 24,070 | 36% | 32,619 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:00 AM to 9:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,230 | 43% | 21,710 | 37% | 25,230 | 27% | 34,191 |
| Brighton express | Church Av | Prospect Park | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 5,689 | 62% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| Brighton express | Prospect Park | Church Av | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,714 | 59% | 8,050 | 46% | 10,150 | 33% | 14,175 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,294 | 57% | 7,600 | 49% | 8,800 | 37% | 11,600 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 4:30 AM to 5:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 487 | 97% | 500 | 44% | 1,100 | 34% | 1,450 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:00 AM to 8:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,871 | 39% | 12,600 | 37% | 13,200 | 28% | 17,400 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 14,385 | 51% | 27,996 | 49% | 29,626 | 35% | 41,238 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 11,465 | 56% | 20,596 | 48% | 23,826 | 35% | 33,138 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 526 | 105% | 500 | 48% | 1,100 | 36% | 1,450 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 3,457 | 53% | 6,500 | 45% | 7,700 | 34% | 10,150 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,840 | 51% | 7,600 | 44% | 8,800 | 33% | 11,600 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 9,734 | 52% | 18,800 | 47% | 20,900 | 35% | 27,550 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,044 | 43% | 27,800 | 42% | 28,600 | 32% | 37,700 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 13,632 | 50% | 27,187 | 46% | 29,488 | 33% | 41,023 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,370 | 51% | 22,446 | 45% | 25,276 | 32% | 35,163 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,344 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,896 | 41% | 14,350 | 37% | 15,950 | 27% | 21,615 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 643 | 89% | 720 | 46% | 1,400 | 35% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 461 | 64% | 720 | 33% | 1,400 | 25% | 1,812 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:15 AM to 6:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,240 | 57% | 2,160 | 30% | 4,200 | 23% | 5,436 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,209 | 56% | 2,160 | 29% | 4,200 | 22% | 5,436 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 480 | 96% | 500 | 44% | 1,100 | 33% | 1,450 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 9,346 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,055 | 38% | 18,800 | 34% | 20,900 | 26% | 27,550 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 8,528 | 53% | 16,050 | 43% | 19,950 | 32% | 26,859 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,565 | 48% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 8:30 AM to 9:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,766 | 51% | 9,280 | 43% | 11,200 | 33% | 14,496 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,381 | 47% | 9,280 | 39% | 11,200 | 30% | 14,496 |
| Jamaica local | Hewes St | Marcy Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,322 | 50% | 8,680 | 41% | 10,440 | 31% | 14,148 |
| Jamaica local | Marcy Av | Hewes St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,186 | 49% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,884 | 49% | 20,130 | 41% | 24,250 | 30% | 32,721 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,600 | 50% | 17,330 | 40% | 21,350 | 30% | 28,671 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,363 | 51% | 4,600 | 41% | 5,800 | 29% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,904 | 47% | 4,025 | 38% | 5,075 | 27% | 7,088 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 4,479 | 46% | 9,700 | 41% | 11,000 | 31% | 14,500 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,691 | 37% | 10,000 | 34% | 11,000 | 25% | 14,500 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,278 | 41% | 17,560 | 40% | 18,200 | 31% | 23,556 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,389 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| Brighton local | Parkside Av | Prospect Park | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,440 | 48% | 9,280 | 40% | 11,200 | 31% | 14,496 |
| Brighton local | Prospect Park | Parkside Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,194 | 45% | 9,280 | 37% | 11,200 | 29% | 14,496 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,710 | 46% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,824 | 39% | 12,500 | 33% | 14,500 | 25% | 19,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,165 | 47% | 17,360 | 39% | 20,880 | 29% | 28,296 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 6,676 | 45% | 14,720 | 36% | 18,560 | 27% | 25,152 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,869 | 86% | 4,500 | 39% | 9,900 | 30% | 13,050 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,339 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| 4 Av local | Union St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,061 | 47% | 10,850 | 39% | 13,050 | 29% | 17,685 |
| 4 Av local | Atlantic Av | Union St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,340 | 47% | 9,200 | 37% | 11,600 | 28% | 15,720 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,015 | 48% | 6,246 | 38% | 7,876 | 28% | 10,863 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,488 | 48% | 7,287 | 38% | 9,188 | 28% | 12,673 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 6,532 | 48% | 13,620 | 38% | 17,100 | 28% | 23,022 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,032 | 45% | 17,740 | 38% | 21,300 | 28% | 28,458 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,353 | 44% | 7,600 | 38% | 8,800 | 29% | 11,600 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,136 | 41% | 10,000 | 38% | 11,000 | 29% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,053 | 47% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,041 | 41% | 7,360 | 33% | 9,280 | 24% | 12,576 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,050 | 47% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,898 | 39% | 7,360 | 31% | 9,280 | 23% | 12,576 |
| Sea Beach | 8 Av | 59 St | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,625 | 45% | 8,000 | 37% | 9,800 | 29% | 12,684 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,492 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,827 | 42% | 16,400 | 37% | 18,700 | 28% | 24,650 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,659 | 41% | 16,400 | 36% | 18,700 | 27% | 24,650 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,198 | 80% | 4,000 | 36% | 8,800 | 28% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,264 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 396 | 44% | 900 | 36% | 1,100 | 27% | 1,450 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,709 | 34% | 13,900 | 33% | 14,300 | 25% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,743 | 39% | 4,500 | 32% | 5,500 | 24% | 7,250 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,696 | 43% | 10,850 | 36% | 13,050 | 27% | 17,685 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,575 | 37% | 12,500 | 32% | 14,500 | 23% | 19,650 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,017 | 45% | 6,720 | 36% | 8,400 | 28% | 10,872 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,319 | 29% | 8,000 | 24% | 9,800 | 18% | 12,684 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,323 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 9:00 AM to 10:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,468 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 6,906 | 44% | 15,640 | 35% | 19,720 | 26% | 26,724 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 6,768 | 43% | 15,640 | 34% | 19,720 | 25% | 26,724 |
| Jamaica express | Myrtle Av | Marcy Av | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,211 | 44% | 2,760 | 35% | 3,480 | 26% | 4,716 |
| Jamaica express | Marcy Av | Myrtle Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,346 | 39% | 8,680 | 32% | 10,440 | 24% | 14,148 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,092 | 34% | 11,880 | 34% | 11,880 | 26% | 15,660 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,704 | 23% | 11,880 | 23% | 11,880 | 17% | 15,660 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,498 | 91% | 1,650 | 34% | 4,350 | 25% | 5,895 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:15 PM to 5:15 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 4,409 | 31% | 14,350 | 28% | 15,950 | 20% | 21,615 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,967 | 43% | 9,200 | 34% | 11,600 | 24% | 16,200 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,270 | 41% | 8,050 | 32% | 10,150 | 23% | 14,175 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,385 | 39% | 16,400 | 34% | 18,700 | 26% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,981 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,967 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,434 | 33% | 16,400 | 29% | 18,700 | 22% | 24,650 |
| Nassau St | Delancey St-Essex St | Bowery | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,662 | 37% | 10,000 | 32% | 11,600 | 23% | 15,720 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,557 | 35% | 7,360 | 28% | 9,280 | 20% | 12,576 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,226 | 81% | 2,750 | 31% | 7,250 | 23% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,707 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,065 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,082 | 29% | 17,600 | 26% | 19,800 | 19% | 26,100 |
| Dyre Av | Morris Park | E 180 St | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,017 | 37% | 5,400 | 31% | 6,600 | 23% | 8,700 |
| Dyre Av | E 180 St | Morris Park | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,577 | 29% | 5,400 | 24% | 6,600 | 18% | 8,700 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,713 | 35% | 16,400 | 31% | 18,700 | 23% | 24,650 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,348 | 36% | 6,500 | 30% | 7,700 | 23% | 10,150 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,964 | 38% | 13,146 | 30% | 16,576 | 22% | 23,013 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,283 | 37% | 14,296 | 29% | 18,026 | 21% | 25,038 |
| Nostrand Av | Sterling St | President St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,527 | 34% | 16,400 | 30% | 18,700 | 22% | 24,650 |
| Nostrand Av | President St | Sterling St | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,596 | 53% | 3,000 | 24% | 6,600 | 18% | 8,700 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,558 | 34% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,998 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,950 | 77% | 3,850 | 29% | 10,150 | 21% | 14,175 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,244 | 35% | 9,200 | 28% | 11,600 | 20% | 16,200 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,342 | 36% | 6,440 | 29% | 8,120 | 21% | 11,004 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,640 | 36% | 7,360 | 28% | 9,280 | 21% | 12,576 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,675 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,631 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Concourse local | 155 St | 145 St | 4:30 AM to 5:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 1,180 | 55% | 2,160 | 28% | 4,200 | 22% | 5,436 |
| Concourse local | 145 St | 155 St | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,042 | 53% | 5,760 | 27% | 11,200 | 21% | 14,496 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,414 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,785 | 43% | 6,500 | 19% | 14,300 | 15% | 18,850 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,673 | 29% | 30,200 | 27% | 32,600 | 20% | 42,900 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,816 | 28% | 31,850 | 26% | 34,050 | 20% | 44,865 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 5:45 AM to 6:45 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 595 | 68% | 880 | 26% | 2,320 | 19% | 3,144 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:00 AM to 7:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,154 | 66% | 1,760 | 25% | 4,640 | 18% | 6,288 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,586 | 29% | 5,520 | 23% | 6,960 | 17% | 9,432 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 4:00 PM to 5:00 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 5,063 | 25% | 20,570 | 25% | 20,570 | 19% | 27,115 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:15 AM to 9:15 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 18.0 | 5,189 | 24% | 21,780 | 24% | 21,780 | 18% | 28,710 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,821 | 28% | 6,500 | 24% | 7,700 | 18% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,999 | 26% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 480 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 416 | 25% | 1,680 | 20% | 2,100 | 15% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,141 | 52% | 2,200 | 20% | 5,800 | 14% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,280 | 22% | 5,750 | 18% | 7,250 | 13% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,201 | 16% | 7,600 | 14% | 8,800 | 10% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,104 | 13% | 8,800 | 11% | 9,900 | 8% | 13,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 881 | 13% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 870 | 13% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,103 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 914 | 11% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,367 | 8% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,363 | 6% | 21,750 | 6% | 21,750 | 5% | 29,475 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 582 | 9% | 6,720 | 7% | 8,400 | 5% | 10,872 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 554 | 7% | 8,000 | 6% | 9,800 | 4% | 12,684 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 749 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 725 | 8% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 139 | 13% | 1,100 | 5% | 2,900 | 3% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 186 | 5% | 3,450 | 4% | 4,350 | 3% | 6,075 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 437 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 202 | 3% | 6,900 | 2% | 8,700 | 2% | 11,790 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 28,580 | 69% | 41,650 | 68% | 42,050 | 50% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 27,518 | 63% | 43,500 | 63% | 43,500 | 47% | 58,950 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 26,898 | 65% | 41,650 | 64% | 42,050 | 47% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 23,316 | 56% | 41,650 | 55% | 42,050 | 41% | 56,985 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 13 ![E](/src/mta_od_data/bullets/E.svg) | 27.0 | 21,684 | 57% | 37,950 | 55% | 39,150 | 41% | 53,055 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 21,369 | 49% | 43,500 | 49% | 43,500 | 36% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 21,100 | 51% | 41,650 | 50% | 42,050 | 37% | 56,985 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 18,940 | 45% | 41,650 | 45% | 42,050 | 33% | 56,985 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 16,718 | 69% | 24,360 | 69% | 24,360 | 51% | 33,012 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 16,483 | 65% | 25,200 | 62% | 26,400 | 47% | 34,800 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 16,048 | 66% | 24,360 | 66% | 24,360 | 49% | 33,012 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 15,936 | 76% | 20,880 | 76% | 20,880 | 56% | 28,296 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 15,636 | 64% | 24,360 | 64% | 24,360 | 47% | 33,012 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 15,377 | 64% | 23,900 | 61% | 25,300 | 46% | 33,350 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,200 | 77% | 19,720 | 77% | 19,720 | 57% | 26,724 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 14,684 | 55% | 26,500 | 53% | 27,500 | 41% | 36,250 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 14,385 | 51% | 27,996 | 49% | 29,626 | 35% | 41,238 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 14,369 | 33% | 43,500 | 33% | 43,500 | 24% | 58,950 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 14,347 | 69% | 20,880 | 69% | 20,880 | 51% | 28,296 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 14,217 | 47% | 30,487 | 44% | 32,388 | 32% | 45,073 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 14,184 | 47% | 30,250 | 47% | 30,250 | 36% | 39,875 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,013 | 57% | 24,800 | 50% | 28,000 | 39% | 36,240 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 13,913 | 46% | 30,487 | 43% | 32,388 | 31% | 45,073 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,757 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 13,712 | 52% | 26,500 | 50% | 27,500 | 38% | 36,250 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,642 | 47% | 29,037 | 44% | 30,938 | 32% | 43,048 |
| Lexington Av express | Grand Central-42 St | 59 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,597 | 54% | 25,200 | 52% | 26,400 | 39% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 13,450 | 46% | 29,040 | 46% | 29,040 | 35% | 38,280 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 13,405 | 63% | 21,300 | 58% | 23,100 | 44% | 30,450 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 13,401 | 48% | 27,996 | 45% | 29,626 | 32% | 41,238 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,337 | 53% | 25,200 | 51% | 26,400 | 38% | 34,800 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 4:45 PM to 5:45 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 28.0 | 13,187 | 33% | 39,800 | 32% | 40,600 | 24% | 55,020 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,170 | 52% | 25,200 | 50% | 26,400 | 38% | 34,800 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 8:00 AM to 9:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 13,091 | 55% | 23,900 | 52% | 25,300 | 39% | 33,350 |
| Broadway express | 14 St-Union Sq | Canal St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,078 | 60% | 21,680 | 52% | 25,200 | 40% | 32,616 |
| Lexington Av express | 59 St | Grand Central-42 St | 7:30 AM to 8:30 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 12,956 | 49% | 26,500 | 47% | 27,500 | 36% | 36,250 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,935 | 60% | 21,680 | 51% | 25,200 | 40% | 32,616 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 12,932 | 64% | 20,100 | 59% | 22,000 | 45% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,830 | 64% | 20,000 | 58% | 22,000 | 44% | 29,000 |
| Canarsie | Lorimer St | Bedford Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,809 | 53% | 24,360 | 53% | 24,360 | 39% | 33,012 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,734 | 64% | 20,000 | 58% | 22,000 | 44% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,722 | 40% | 31,460 | 40% | 31,460 | 31% | 41,470 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,700 | 59% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,692 | 59% | 21,690 | 49% | 25,650 | 37% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 12,617 | 50% | 25,410 | 50% | 25,410 | 38% | 33,495 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 12,617 | 50% | 25,410 | 50% | 25,410 | 38% | 33,495 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 12,536 | 54% | 23,250 | 46% | 27,050 | 34% | 36,345 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 12,536 | 45% | 27,996 | 42% | 29,626 | 30% | 41,238 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 12,465 | 53% | 23,340 | 46% | 27,100 | 34% | 36,558 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 12,429 | 58% | 21,400 | 54% | 23,100 | 41% | 30,450 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,399 | 57% | 21,690 | 48% | 25,650 | 36% | 34,533 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 12,323 | 52% | 23,560 | 46% | 26,680 | 34% | 36,156 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 12,295 | 58% | 21,300 | 53% | 23,100 | 40% | 30,450 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,262 | 38% | 32,670 | 38% | 32,670 | 28% | 43,065 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 12,251 | 53% | 23,240 | 46% | 26,600 | 36% | 34,428 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| 4 Av express | 36 St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 12,219 | 53% | 23,240 | 46% | 26,600 | 35% | 34,428 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 12,202 | 57% | 21,400 | 53% | 23,100 | 40% | 30,450 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,182 | 56% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 12,141 | 61% | 19,900 | 60% | 20,300 | 44% | 27,510 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 12,109 | 35% | 35,090 | 35% | 35,090 | 26% | 46,255 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,044 | 43% | 27,800 | 42% | 28,600 | 32% | 37,700 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,887 | 50% | 23,630 | 44% | 27,150 | 32% | 36,771 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,875 | 55% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,861 | 38% | 31,460 | 38% | 31,460 | 29% | 41,470 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 11,848 | 57% | 20,790 | 49% | 24,070 | 36% | 32,619 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,804 | 38% | 31,460 | 38% | 31,460 | 28% | 41,470 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,675 | 54% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| Canarsie | Bedford Av | Lorimer St | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 11,541 | 55% | 20,880 | 55% | 20,880 | 41% | 28,296 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 11,532 | 35% | 32,670 | 35% | 32,670 | 27% | 43,065 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 11,503 | 35% | 32,670 | 35% | 32,670 | 27% | 43,065 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,486 | 46% | 24,800 | 41% | 28,000 | 32% | 36,240 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 11,483 | 38% | 30,250 | 38% | 30,250 | 29% | 39,875 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 11,424 | 57% | 20,040 | 47% | 24,200 | 35% | 32,508 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,420 | 45% | 25,200 | 43% | 26,400 | 33% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,394 | 45% | 25,200 | 43% | 26,400 | 33% | 34,800 |
| Canarsie | Graham Av | Lorimer St | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 11,255 | 46% | 24,360 | 46% | 24,360 | 34% | 33,012 |
| Lexington Av express | 86 St | 125 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 11,197 | 47% | 23,900 | 44% | 25,300 | 34% | 33,350 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 11,184 | 56% | 20,040 | 46% | 24,200 | 34% | 32,508 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 11,074 | 48% | 23,200 | 48% | 23,200 | 34% | 32,400 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,907 | 48% | 22,640 | 43% | 25,520 | 32% | 34,584 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 10,904 | 47% | 23,340 | 40% | 27,100 | 30% | 36,558 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,868 | 50% | 21,710 | 43% | 25,230 | 32% | 34,191 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,844 | 54% | 20,120 | 46% | 23,800 | 35% | 30,804 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,807 | 34% | 31,460 | 34% | 31,460 | 26% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 10,795 | 33% | 32,670 | 33% | 32,670 | 25% | 43,065 |
| Broadway-7 Av express | Chambers St | 14 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 10,762 | 54% | 20,000 | 49% | 22,000 | 37% | 29,000 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 10,759 | 50% | 21,690 | 42% | 25,650 | 31% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,737 | 34% | 31,460 | 34% | 31,460 | 26% | 41,470 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 10,696 | 37% | 28,580 | 35% | 30,740 | 26% | 41,658 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 10,527 | 36% | 29,110 | 34% | 31,030 | 25% | 42,051 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 10,521 | 36% | 29,037 | 34% | 30,938 | 24% | 43,048 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,516 | 48% | 21,690 | 41% | 25,650 | 30% | 34,533 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,459 | 48% | 21,780 | 41% | 25,700 | 30% | 34,746 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,438 | 48% | 21,690 | 41% | 25,650 | 30% | 34,533 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,326 | 46% | 22,640 | 40% | 25,520 | 30% | 34,584 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,201 | 52% | 19,720 | 52% | 19,720 | 38% | 26,724 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,191 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 10,177 | 46% | 22,000 | 46% | 22,000 | 35% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 10,177 | 34% | 30,250 | 34% | 30,250 | 26% | 39,875 |
| Broadway-7 Av express | 72 St | 96 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 10,132 | 51% | 20,000 | 46% | 22,000 | 35% | 29,000 |
| Canarsie | Grand St | Graham Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 10,099 | 41% | 24,360 | 41% | 24,360 | 31% | 33,012 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 21.0 | 10,097 | 41% | 24,880 | 36% | 27,840 | 27% | 37,728 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,097 | 46% | 21,750 | 46% | 21,750 | 33% | 30,375 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,055 | 46% | 21,690 | 39% | 25,650 | 29% | 34,533 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,891 | 35% | 27,996 | 33% | 29,626 | 24% | 41,238 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,866 | 45% | 21,690 | 38% | 25,650 | 29% | 34,533 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,821 | 61% | 16,200 | 56% | 17,400 | 42% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 9,811 | 31% | 31,460 | 31% | 31,460 | 24% | 41,470 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,796 | 39% | 25,200 | 37% | 26,400 | 28% | 34,800 |
| Flushing local | 69 St | 61 St-Woodside | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 9,728 | 31% | 31,460 | 31% | 31,460 | 23% | 41,470 |
| Lexington Av local | 59 St | 51 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 9,696 | 44% | 22,000 | 44% | 22,000 | 33% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 9,693 | 29% | 33,880 | 29% | 33,880 | 22% | 44,660 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 9,680 | 46% | 20,880 | 46% | 20,880 | 34% | 28,296 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,665 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 9,655 | 28% | 33,880 | 28% | 33,880 | 22% | 44,660 |
| Canarsie | Montrose Av | Grand St | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 9,621 | 39% | 24,360 | 39% | 24,360 | 29% | 33,012 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,593 | 44% | 21,750 | 44% | 21,750 | 33% | 29,475 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,565 | 48% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 9,535 | 32% | 30,250 | 32% | 30,250 | 24% | 39,875 |
| Broadway-7 Av express | 14 St | Chambers St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 9,531 | 47% | 20,100 | 43% | 22,000 | 33% | 29,000 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,470 | 38% | 25,200 | 36% | 26,400 | 27% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 9,417 | 37% | 25,200 | 36% | 26,400 | 27% | 34,800 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,367 | 47% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 9,346 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| 53 St | 7 Av | 5 Av/53 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 9,332 | 43% | 21,750 | 43% | 21,750 | 32% | 29,475 |
| Canarsie | Morgan Av | Montrose Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 9,330 | 38% | 24,360 | 38% | 24,360 | 28% | 33,012 |
| Flushing local | 74 St-Broadway | 69 St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 9,311 | 29% | 32,670 | 29% | 32,670 | 22% | 43,065 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,242 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,164 | 38% | 23,900 | 36% | 25,300 | 27% | 33,350 |
| Fulton St express | Utica Av | Nostrand Av | 7:30 AM to 8:30 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,138 | 42% | 21,750 | 42% | 21,750 | 30% | 30,375 |
| 53 St | 5 Av/53 St | 7 Av | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 9,117 | 42% | 21,750 | 42% | 21,750 | 31% | 29,475 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,947 | 55% | 16,200 | 51% | 17,400 | 38% | 23,580 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 8,934 | 58% | 15,290 | 57% | 15,730 | 43% | 20,735 |
| Canarsie | Grand St | Montrose Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,821 | 45% | 19,720 | 45% | 19,720 | 33% | 26,724 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,816 | 28% | 31,850 | 26% | 34,050 | 20% | 44,865 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 8,785 | 38% | 23,340 | 32% | 27,100 | 24% | 36,558 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 8,761 | 42% | 20,900 | 42% | 20,900 | 32% | 27,550 |
| Lexington Av local | Grand Central-42 St | 33 St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 8,745 | 42% | 20,900 | 42% | 20,900 | 32% | 27,550 |
| Canarsie | Jefferson St | Morgan Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 8,693 | 36% | 24,360 | 36% | 24,360 | 26% | 33,012 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,691 | 54% | 16,200 | 50% | 17,400 | 37% | 23,580 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,673 | 29% | 30,200 | 27% | 32,600 | 20% | 42,900 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 8,657 | 34% | 25,200 | 33% | 26,400 | 25% | 34,800 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 21.0 | 8,610 | 35% | 24,880 | 31% | 27,840 | 23% | 37,728 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,565 | 52% | 16,500 | 52% | 16,500 | 39% | 21,750 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,505 | 43% | 19,800 | 43% | 19,800 | 33% | 26,100 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 8,475 | 34% | 25,200 | 32% | 26,400 | 24% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,455 | 42% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 8,402 | 35% | 23,900 | 33% | 25,300 | 25% | 33,350 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,396 | 62% | 13,520 | 55% | 15,400 | 42% | 19,932 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,389 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 8,383 | 42% | 19,775 | 37% | 22,475 | 27% | 30,728 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,378 | 38% | 22,000 | 38% | 22,000 | 29% | 29,000 |
| Fulton St express | Nostrand Av | Utica Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,356 | 38% | 21,750 | 38% | 21,750 | 28% | 30,375 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 5:45 AM to 6:45 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) | 14.0 | 8,339 | 108% | 7,700 | 49% | 16,940 | 37% | 22,330 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 8,322 | 37% | 22,500 | 32% | 26,100 | 24% | 35,370 |
| Canarsie | Montrose Av | Morgan Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,308 | 42% | 19,720 | 42% | 19,720 | 31% | 26,724 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,269 | 36% | 23,030 | 31% | 26,390 | 23% | 35,763 |
| 6 Av local | 14 St | 23 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,261 | 38% | 21,710 | 33% | 25,230 | 24% | 34,191 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,261 | 26% | 31,780 | 24% | 34,100 | 18% | 45,018 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 8,260 | 41% | 20,000 | 38% | 22,000 | 28% | 29,000 |
| Lexington Av local | 51 St | 59 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,205 | 39% | 20,900 | 39% | 20,900 | 30% | 27,550 |
| Canarsie | DeKalb Av | Jefferson St | 7:30 AM to 8:30 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 8,185 | 35% | 23,200 | 35% | 23,200 | 26% | 31,440 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,105 | 43% | 18,890 | 36% | 22,750 | 27% | 30,483 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,026 | 36% | 22,000 | 36% | 22,000 | 28% | 29,000 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,010 | 37% | 21,710 | 32% | 25,230 | 23% | 34,191 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,004 | 46% | 17,330 | 37% | 21,350 | 28% | 28,671 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 7,996 | 24% | 33,500 | 23% | 35,500 | 17% | 46,830 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 7,992 | 38% | 21,000 | 38% | 21,000 | 29% | 27,180 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,992 | 43% | 18,700 | 43% | 18,700 | 32% | 24,650 |
| Fulton St express | Broadway Junction | Utica Av | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,968 | 37% | 21,750 | 37% | 21,750 | 26% | 30,375 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 7,943 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 8:00 AM to 9:00 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 7,865 | 22% | 35,090 | 22% | 35,090 | 17% | 46,255 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,835 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,810 | 47% | 16,500 | 47% | 16,500 | 36% | 21,750 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,795 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| Lexington Av local | 33 St | Grand Central-42 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,746 | 37% | 20,900 | 37% | 20,900 | 28% | 27,550 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 7,740 | 44% | 17,740 | 36% | 21,300 | 27% | 28,458 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 7,713 | 27% | 28,480 | 25% | 31,200 | 19% | 41,088 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 7,692 | 41% | 18,890 | 34% | 22,750 | 25% | 30,483 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,668 | 27% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| Canarsie | Morgan Av | Jefferson St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,652 | 39% | 19,720 | 39% | 19,720 | 29% | 26,724 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,615 | 55% | 13,900 | 53% | 14,300 | 40% | 18,850 |
| 8 Av express | Chambers St | Canal St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,595 | 33% | 23,200 | 33% | 23,200 | 23% | 32,400 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 5:15 PM to 6:15 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 7,575 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 7,559 | 36% | 20,880 | 36% | 20,880 | 27% | 28,296 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,552 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 7,541 | 47% | 16,200 | 43% | 17,400 | 32% | 23,580 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,539 | 56% | 13,520 | 49% | 15,400 | 38% | 19,932 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 7,526 | 40% | 18,900 | 36% | 20,900 | 27% | 27,550 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 7,520 | 54% | 13,860 | 52% | 14,520 | 39% | 19,140 |
| Fulton St express | Utica Av | Broadway Junction | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,491 | 32% | 23,200 | 32% | 23,200 | 23% | 32,400 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 8:00 AM to 9:00 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 7,490 | 49% | 15,200 | 49% | 15,400 | 37% | 20,300 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,419 | 37% | 20,000 | 34% | 22,000 | 26% | 29,000 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,367 | 35% | 21,000 | 35% | 21,000 | 27% | 27,180 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,353 | 88% | 8,360 | 76% | 9,680 | 58% | 12,760 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,344 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 7:00 AM to 8:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 7,341 | 34% | 21,750 | 34% | 21,750 | 25% | 29,475 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,336 | 41% | 17,920 | 35% | 20,880 | 26% | 28,296 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,333 | 44% | 16,500 | 44% | 16,500 | 34% | 21,750 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 5:30 PM to 6:30 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 7,324 | 31% | 23,900 | 29% | 25,300 | 22% | 33,350 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,291 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,278 | 41% | 17,560 | 40% | 18,200 | 31% | 23,556 |
| Astoria | Broadway | 36 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,275 | 35% | 21,000 | 35% | 21,000 | 27% | 27,180 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,267 | 54% | 13,520 | 47% | 15,400 | 36% | 19,932 |
| Canarsie | 14 St-Union Sq | 6 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 7,239 | 30% | 24,360 | 30% | 24,360 | 22% | 33,012 |
| 8 Av express | Canal St | Chambers St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,239 | 33% | 21,750 | 33% | 21,750 | 24% | 30,375 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,236 | 44% | 16,500 | 44% | 16,500 | 33% | 21,750 |
| Lexington Av local | 68 St-Hunter College | 77 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,198 | 34% | 20,900 | 34% | 20,900 | 26% | 27,550 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,161 | 26% | 27,996 | 24% | 29,626 | 18% | 40,338 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,146 | 33% | 21,750 | 33% | 21,750 | 24% | 30,375 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 7,044 | 25% | 28,480 | 23% | 31,200 | 17% | 41,088 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 7,037 | 28% | 25,200 | 27% | 26,400 | 20% | 34,800 |
| Canarsie | Jefferson St | DeKalb Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,016 | 36% | 19,720 | 36% | 19,720 | 26% | 26,724 |
| 8 Av local | 50 St | 42 St-PABT | 5:00 PM to 6:00 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 7,012 | 29% | 24,296 | 26% | 26,726 | 19% | 36,408 |
| Culver local | Smith-9 Sts | Carroll St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 7,007 | 35% | 20,225 | 31% | 22,475 | 23% | 30,668 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,999 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 6,998 | 26% | 26,500 | 25% | 27,500 | 19% | 36,250 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,992 | 33% | 21,300 | 30% | 23,100 | 23% | 30,450 |
| Broadway local | 49 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,973 | 23% | 30,060 | 21% | 32,700 | 16% | 43,206 |
| Eastern Pkwy express | Borough Hall | Nevins St | 5:15 PM to 6:15 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 6,937 | 26% | 26,500 | 25% | 27,500 | 19% | 36,250 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,933 | 43% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 4:00 PM to 5:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 6,933 | 72% | 9,680 | 64% | 10,890 | 48% | 14,355 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,929 | 30% | 23,200 | 30% | 23,200 | 21% | 32,400 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,922 | 51% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Lexington Av local | 28 St | 23 St-Baruch College | 4:45 PM to 5:45 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 6,914 | 35% | 19,800 | 35% | 19,800 | 26% | 26,100 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 4:45 PM to 5:45 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 6,913 | 35% | 19,800 | 35% | 19,800 | 26% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,901 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,897 | 35% | 19,800 | 35% | 19,800 | 26% | 26,100 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 5:30 AM to 6:30 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,889 | 96% | 7,150 | 44% | 15,730 | 33% | 20,735 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,889 | 35% | 19,800 | 35% | 19,800 | 26% | 26,100 |
| Broadway local | 57 St-7 Av | 49 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 6,888 | 22% | 31,850 | 20% | 34,050 | 15% | 44,865 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,880 | 82% | 8,360 | 71% | 9,680 | 54% | 12,760 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 6,877 | 42% | 16,560 | 33% | 20,880 | 24% | 28,296 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,870 | 57% | 11,960 | 49% | 14,000 | 38% | 18,120 |
| 53 St | 7 Av | 50 St | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,851 | 31% | 21,750 | 31% | 21,750 | 23% | 29,475 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 6,820 | 28% | 24,360 | 28% | 24,360 | 21% | 33,012 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,817 | 36% | 18,950 | 31% | 21,750 | 23% | 29,715 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 6,806 | 37% | 18,150 | 37% | 18,150 | 28% | 23,925 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,803 | 39% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 6:00 PM to 7:00 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 6,799 | 38% | 18,050 | 36% | 18,850 | 27% | 25,545 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,789 | 39% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,728 | 22% | 30,200 | 21% | 32,600 | 16% | 42,900 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,704 | 31% | 21,750 | 31% | 21,750 | 22% | 30,375 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,669 | 40% | 16,500 | 40% | 16,500 | 31% | 21,750 |
| 8 Av express | 145 St | 125 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,664 | 53% | 12,500 | 46% | 14,500 | 33% | 20,250 |
| Broadway-7 Av local | 72 St | 79 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,660 | 40% | 16,500 | 40% | 16,500 | 31% | 21,750 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,636 | 39% | 17,100 | 33% | 20,300 | 24% | 27,750 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,626 | 48% | 13,900 | 46% | 14,300 | 35% | 18,850 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,616 | 61% | 10,840 | 53% | 12,600 | 41% | 16,308 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,614 | 48% | 13,900 | 46% | 14,300 | 35% | 18,850 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,603 | 32% | 20,900 | 32% | 20,900 | 24% | 27,550 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 6,599 | 33% | 19,900 | 33% | 20,300 | 24% | 27,510 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,579 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,554 | 31% | 20,900 | 31% | 20,900 | 24% | 27,550 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,553 | 23% | 27,996 | 22% | 29,626 | 16% | 40,338 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 6,530 | 35% | 18,800 | 31% | 20,900 | 24% | 27,550 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 6,499 | 23% | 28,480 | 21% | 31,200 | 16% | 41,088 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 8:15 AM to 9:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,491 | 52% | 12,500 | 45% | 14,500 | 32% | 20,250 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,486 | 30% | 21,300 | 28% | 23,100 | 21% | 30,450 |
| Astoria | 36 Av | Broadway | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,482 | 34% | 19,280 | 33% | 19,600 | 26% | 25,368 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,480 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,470 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,455 | 45% | 14,350 | 40% | 15,950 | 30% | 21,615 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,414 | 51% | 12,500 | 44% | 14,500 | 32% | 20,250 |
| Broadway-7 Av local | 79 St | 86 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,407 | 36% | 17,600 | 36% | 17,600 | 28% | 23,200 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 6,398 | 32% | 19,800 | 32% | 19,800 | 25% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 6,395 | 34% | 18,700 | 34% | 18,700 | 26% | 24,650 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 6,367 | 29% | 22,000 | 29% | 22,000 | 22% | 29,000 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,348 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| 4 Av express | 59 St | 36 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,340 | 51% | 12,400 | 45% | 14,000 | 35% | 18,120 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,339 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| Broadway-7 Av local | 79 St | 72 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,333 | 32% | 19,800 | 32% | 19,800 | 24% | 26,100 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 6,330 | 30% | 20,800 | 27% | 23,200 | 20% | 31,680 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,304 | 32% | 19,800 | 32% | 19,800 | 24% | 26,100 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 7:00 AM to 8:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 6,291 | 32% | 19,530 | 27% | 23,490 | 20% | 31,833 |
| Lexington Av local | 23 St-Baruch College | 28 St | 8:15 AM to 9:15 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,274 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 6,274 | 56% | 11,300 | 52% | 12,100 | 39% | 15,950 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,264 | 32% | 19,800 | 32% | 19,800 | 24% | 26,100 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 5:15 PM to 6:15 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 6,258 | 31% | 19,900 | 31% | 20,300 | 22% | 28,350 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 4:45 PM to 5:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,247 | 29% | 21,750 | 29% | 21,750 | 21% | 30,375 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,206 | 31% | 19,800 | 31% | 19,800 | 24% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,171 | 29% | 21,400 | 27% | 23,100 | 20% | 30,450 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,107 | 37% | 16,500 | 33% | 18,700 | 25% | 24,650 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,102 | 22% | 27,187 | 21% | 29,488 | 15% | 40,183 |
| 8 Av express | 168 St | 145 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,097 | 49% | 12,500 | 42% | 14,500 | 30% | 20,250 |
| 8 Av express | 125 St | 145 St | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,066 | 49% | 12,500 | 42% | 14,500 | 30% | 20,250 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,065 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 6,045 | 31% | 19,720 | 31% | 19,720 | 23% | 26,724 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,029 | 32% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| 8 Av local | 14 St | 23 St | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 6,028 | 23% | 26,146 | 21% | 28,176 | 16% | 38,373 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,023 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| Lexington Av local | 77 St | 86 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,022 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,988 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,981 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,976 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,974 | 50% | 11,960 | 43% | 14,000 | 33% | 18,120 |
| Queens Blvd local | Steinway St | 36 St | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 5,961 | 26% | 22,500 | 23% | 26,100 | 17% | 35,370 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,932 | 39% | 15,200 | 39% | 15,400 | 29% | 20,300 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,923 | 21% | 27,996 | 20% | 29,626 | 15% | 40,338 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,920 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,896 | 41% | 14,350 | 37% | 15,950 | 27% | 21,615 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,890 | 54% | 10,850 | 45% | 13,050 | 32% | 18,225 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,887 | 33% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,882 | 70% | 8,360 | 61% | 9,680 | 46% | 12,760 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,877 | 54% | 10,850 | 45% | 13,050 | 32% | 18,225 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 5,865 | 59% | 10,000 | 53% | 11,000 | 40% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,863 | 36% | 16,500 | 36% | 16,500 | 27% | 21,750 |
| Lexington Av local | 110 St | 103 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,820 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,814 | 29% | 20,000 | 26% | 22,000 | 20% | 29,000 |
| SAS Phase 1 | 86 St | 72 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,809 | 43% | 13,520 | 38% | 15,400 | 29% | 19,932 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 7:45 AM to 8:45 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 5,798 | 27% | 21,750 | 27% | 21,750 | 20% | 29,475 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 5,790 | 30% | 19,530 | 25% | 23,490 | 18% | 31,833 |
| Lexington Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,782 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Fulton St express | Euclid Av | Broadway Junction | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 5,771 | 27% | 21,750 | 27% | 21,750 | 19% | 30,375 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,770 | 27% | 21,750 | 27% | 21,750 | 20% | 29,475 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,743 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,738 | 24% | 24,200 | 24% | 24,200 | 18% | 31,900 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,723 | 29% | 19,900 | 28% | 20,300 | 21% | 27,510 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,722 | 30% | 18,950 | 26% | 21,750 | 19% | 29,715 |
| Jerome Av local | 170 St | 167 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,714 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,711 | 24% | 24,200 | 24% | 24,200 | 18% | 31,900 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,710 | 46% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| Culver local | Carroll St | Smith-9 Sts | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,682 | 31% | 18,375 | 27% | 21,025 | 20% | 28,702 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,681 | 30% | 18,850 | 25% | 22,850 | 19% | 30,369 |
| Broadway-7 Av local | 86 St | 79 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,667 | 29% | 19,800 | 29% | 19,800 | 22% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,659 | 28% | 20,100 | 26% | 22,000 | 20% | 29,000 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,654 | 40% | 14,100 | 34% | 16,500 | 26% | 21,750 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,647 | 24% | 23,200 | 24% | 23,200 | 17% | 32,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,637 | 34% | 16,500 | 34% | 16,500 | 26% | 21,750 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,614 | 46% | 12,100 | 39% | 14,300 | 30% | 18,850 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 5,607 | 37% | 15,290 | 36% | 15,730 | 27% | 20,735 |
| Brighton express | Newkirk Plaza | Church Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 5,599 | 45% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| Astoria | 30 Av | Broadway | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,588 | 27% | 21,000 | 27% | 21,000 | 21% | 27,180 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,546 | 24% | 23,200 | 24% | 23,200 | 17% | 32,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,531 | 31% | 17,600 | 31% | 17,600 | 24% | 23,200 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 5,526 | 26% | 21,300 | 24% | 23,100 | 18% | 30,450 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,523 | 60% | 9,200 | 48% | 11,600 | 34% | 16,200 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,522 | 36% | 15,337 | 29% | 19,338 | 21% | 26,848 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,496 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Lexington Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,493 | 26% | 20,900 | 26% | 20,900 | 20% | 27,550 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,485 | 44% | 12,400 | 39% | 14,000 | 30% | 18,120 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,474 | 27% | 20,000 | 25% | 22,000 | 19% | 29,000 |
| Queens Blvd local | 36 St | Steinway St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 5,469 | 31% | 17,880 | 25% | 22,040 | 18% | 29,868 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,456 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| 4 Av local | Union St | Atlantic Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,427 | 43% | 12,500 | 37% | 14,500 | 28% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,401 | 31% | 17,600 | 31% | 17,600 | 23% | 23,200 |
| Nostrand Av | Winthrop St | Sterling St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 5,388 | 29% | 18,800 | 26% | 20,900 | 20% | 27,550 |
| Lexington Av local | 96 St | 103 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,382 | 26% | 20,900 | 26% | 20,900 | 20% | 27,550 |
| Brighton express | Prospect Park | Church Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,359 | 49% | 10,850 | 41% | 13,050 | 29% | 18,225 |
| 8 Av local | 23 St | 14 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,356 | 19% | 27,996 | 18% | 29,626 | 13% | 40,338 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,324 | 33% | 16,200 | 31% | 17,400 | 23% | 23,580 |
| Queens Blvd local | 46 St | Steinway St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 5,314 | 25% | 20,850 | 22% | 24,650 | 16% | 33,405 |
| Broadway-7 Av local | 28 St | 23 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,301 | 27% | 19,800 | 27% | 19,800 | 20% | 26,100 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 3:30 PM to 4:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,288 | 47% | 11,300 | 44% | 12,100 | 33% | 15,950 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,283 | 37% | 14,296 | 29% | 18,026 | 21% | 25,038 |
| White Plains Rd local | Prospect Av | Intervale Av | 3:15 PM to 4:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,276 | 66% | 8,000 | 30% | 17,600 | 23% | 23,200 |
| Fulton St express | Broadway Junction | Euclid Av | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,269 | 23% | 23,200 | 23% | 23,200 | 16% | 32,400 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 5,265 | 26% | 20,000 | 24% | 22,000 | 18% | 29,000 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,239 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,233 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,227 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Lexington Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,226 | 25% | 20,900 | 25% | 20,900 | 19% | 27,550 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,223 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,207 | 26% | 19,900 | 26% | 20,300 | 19% | 27,510 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,201 | 32% | 16,400 | 28% | 18,700 | 21% | 24,650 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 5,179 | 29% | 18,050 | 27% | 18,850 | 20% | 25,545 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,162 | 46% | 11,300 | 43% | 12,100 | 32% | 15,950 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,147 | 55% | 9,280 | 46% | 11,200 | 36% | 14,496 |
| Lexington Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,146 | 25% | 20,900 | 25% | 20,900 | 19% | 27,550 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,141 | 47% | 10,840 | 41% | 12,600 | 32% | 16,308 |
| Flushing local | 61 St-Woodside | 69 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,141 | 61% | 8,360 | 53% | 9,680 | 40% | 12,760 |
| Flushing local | 69 St | 74 St-Broadway | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,141 | 61% | 8,360 | 53% | 9,680 | 40% | 12,760 |
| 8 Av express | 145 St | 168 St | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,131 | 47% | 10,850 | 39% | 13,050 | 28% | 18,225 |
| Flushing express | Junction Blvd | Mets-Willets Point | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 5,110 | 33% | 15,290 | 32% | 15,730 | 25% | 20,735 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,102 | 31% | 16,500 | 31% | 16,500 | 23% | 21,750 |
| 8 Av local | 81 St | 72 St | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,097 | 33% | 15,337 | 26% | 19,338 | 19% | 26,848 |
| Broadway-7 Av local | 86 St | 96 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,094 | 31% | 16,500 | 31% | 16,500 | 23% | 21,750 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,076 | 31% | 16,500 | 31% | 16,500 | 23% | 21,750 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,037 | 40% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| Queens Blvd local | Steinway St | 46 St | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,020 | 61% | 8,250 | 23% | 21,750 | 17% | 29,475 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,016 | 60% | 8,360 | 52% | 9,680 | 39% | 12,760 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 5,012 | 24% | 20,500 | 21% | 24,300 | 15% | 32,334 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,999 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 4,988 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,987 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,979 | 40% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,967 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| Astoria | Broadway | 30 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 4,964 | 26% | 19,280 | 25% | 19,600 | 20% | 25,368 |
| Broadway local | 23 St | 28 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,927 | 29% | 17,200 | 23% | 21,400 | 17% | 28,404 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,921 | 35% | 13,900 | 34% | 14,300 | 26% | 18,850 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,920 | 40% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,908 | 68% | 7,200 | 35% | 14,000 | 27% | 18,120 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 4,896 | 21% | 23,200 | 21% | 23,200 | 15% | 32,400 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,890 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| White Plains Rd local | Intervale Av | Simpson St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,877 | 38% | 13,000 | 32% | 15,400 | 24% | 20,300 |
| Broadway-7 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,856 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| Jerome Av local | 167 St | 170 St | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,848 | 43% | 11,300 | 40% | 12,100 | 30% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,840 | 28% | 17,600 | 28% | 17,600 | 21% | 23,200 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,837 | 26% | 18,950 | 22% | 21,750 | 16% | 29,715 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,833 | 39% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 4,831 | 29% | 16,720 | 29% | 16,940 | 22% | 22,330 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,829 | 24% | 19,720 | 24% | 19,720 | 18% | 26,724 |
| Queens Blvd local | 46 St | Northern Blvd | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 4,827 | 59% | 8,250 | 22% | 21,750 | 16% | 29,475 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,824 | 39% | 12,500 | 33% | 14,500 | 25% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,820 | 32% | 15,200 | 31% | 15,400 | 24% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 7:30 AM to 8:30 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,820 | 39% | 12,400 | 34% | 14,000 | 27% | 18,120 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,818 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,784 | 39% | 12,400 | 34% | 14,000 | 26% | 18,120 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,770 | 20% | 24,296 | 18% | 26,726 | 13% | 36,408 |
| Queens Blvd local | Northern Blvd | 65 St | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 4,759 | 58% | 8,250 | 22% | 21,750 | 16% | 29,475 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,742 | 55% | 8,680 | 45% | 10,440 | 34% | 14,148 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 4,741 | 25% | 18,700 | 25% | 18,700 | 19% | 24,650 |
| Brighton express | Church Av | Newkirk Plaza | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,725 | 44% | 10,850 | 36% | 13,050 | 26% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,713 | 31% | 15,200 | 31% | 15,400 | 23% | 20,300 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,709 | 34% | 13,900 | 33% | 14,300 | 25% | 18,850 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 8:15 AM to 9:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,707 | 17% | 27,996 | 16% | 29,626 | 12% | 40,338 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 4,704 | 28% | 17,100 | 23% | 20,300 | 17% | 27,750 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 4,693 | 18% | 26,146 | 17% | 28,176 | 12% | 38,373 |
| Queens Blvd local | Northern Blvd | 46 St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 4,684 | 22% | 20,850 | 19% | 24,650 | 14% | 33,405 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,672 | 28% | 16,500 | 28% | 16,500 | 21% | 21,750 |
| 8 Av local | 86 St | 81 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,671 | 33% | 14,296 | 26% | 18,026 | 19% | 25,038 |
| SAS Phase 1 | 72 St | 86 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,668 | 39% | 11,960 | 33% | 14,000 | 26% | 18,120 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 4,666 | 57% | 8,250 | 21% | 21,750 | 16% | 29,475 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,660 | 26% | 17,600 | 24% | 19,800 | 18% | 26,100 |
| Nostrand Av | Sterling St | Winthrop St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 4,660 | 23% | 20,000 | 21% | 22,000 | 16% | 29,000 |
| 4 Av local | 4 Av-9 St | Union St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,653 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| Broadway-7 Av local | 23 St | 18 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,652 | 23% | 19,800 | 23% | 19,800 | 18% | 26,100 |
| Nostrand Av | Church Av | Winthrop St | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 4,620 | 26% | 17,600 | 23% | 19,800 | 18% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,610 | 43% | 10,840 | 37% | 12,600 | 28% | 16,308 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 4,606 | 23% | 20,000 | 21% | 22,000 | 16% | 29,000 |
| Lexington Av local | 110 St | 116 St | 5:00 PM to 6:00 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 4,604 | 22% | 20,900 | 22% | 20,900 | 17% | 27,550 |
| 4 Av local | Prospect Av | 4 Av-9 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,600 | 38% | 11,970 | 32% | 14,450 | 24% | 19,497 |
| Jamaica local | Hewes St | Marcy Av | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 4,599 | 46% | 10,000 | 40% | 11,600 | 29% | 15,720 |
| Brighton local | Church Av | Parkside Av | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,593 | 37% | 12,400 | 33% | 14,000 | 25% | 18,120 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,587 | 62% | 7,360 | 49% | 9,280 | 36% | 12,576 |
| Broadway local | 23 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,587 | 24% | 19,220 | 20% | 22,900 | 15% | 30,522 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,587 | 57% | 8,000 | 26% | 17,600 | 20% | 23,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 4,579 | 15% | 31,460 | 15% | 31,460 | 11% | 41,470 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,575 | 37% | 12,500 | 32% | 14,500 | 23% | 19,650 |
| Broadway-7 Av local | 23 St | 28 St | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,565 | 28% | 16,500 | 28% | 16,500 | 21% | 21,750 |
| White Plains Rd local | Freeman St | 174 St | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 4,564 | 32% | 14,100 | 28% | 16,500 | 21% | 21,750 |
| 4 Av local | 45 St | 36 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,560 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Sea Beach | 8 Av | 59 St | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 4,558 | 32% | 14,120 | 30% | 15,400 | 23% | 19,932 |
| White Plains Rd local | Simpson St | Freeman St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,533 | 35% | 13,000 | 29% | 15,400 | 22% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,526 | 36% | 12,400 | 32% | 14,000 | 25% | 18,120 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 4,513 | 23% | 19,900 | 22% | 20,300 | 16% | 27,510 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,510 | 23% | 19,900 | 22% | 20,300 | 16% | 28,350 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,496 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,481 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,470 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Lexington Av local | Bleecker St | Astor Pl | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 4,465 | 21% | 20,900 | 21% | 20,900 | 16% | 27,550 |
| Brighton express | Kings Hwy | Newkirk Plaza | 7:15 AM to 8:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,459 | 41% | 10,850 | 34% | 13,050 | 24% | 18,225 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,436 | 35% | 12,500 | 31% | 14,500 | 22% | 20,250 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,433 | 51% | 8,680 | 42% | 10,440 | 31% | 14,148 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,414 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 7:00 AM to 8:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 4,404 | 21% | 20,850 | 18% | 24,650 | 13% | 33,405 |
| 4 Av local | Union St | 4 Av-9 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,402 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,395 | 24% | 18,050 | 23% | 18,850 | 17% | 25,545 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 8:15 AM to 9:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 4,366 | 13% | 32,670 | 13% | 32,670 | 10% | 43,065 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,348 | 35% | 12,500 | 30% | 14,500 | 21% | 20,250 |
| Brighton local | Parkside Av | Church Av | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,347 | 35% | 12,400 | 31% | 14,000 | 24% | 18,120 |
| Jerome Av local | Burnside Av | 176 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,341 | 31% | 13,900 | 30% | 14,300 | 23% | 18,850 |
| Broadway local | 28 St | 23 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 4,335 | 21% | 20,500 | 18% | 24,300 | 13% | 32,334 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,333 | 33% | 12,960 | 31% | 13,920 | 23% | 18,864 |
| Jerome Av local | 170 St | Mt Eden Av | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,330 | 38% | 11,300 | 36% | 12,100 | 27% | 15,950 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 5:30 PM to 6:30 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 4,325 | 23% | 18,900 | 21% | 20,900 | 16% | 27,550 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,320 | 25% | 17,600 | 22% | 19,800 | 17% | 26,100 |
| 8 Av local | 72 St | 81 St | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,309 | 33% | 13,146 | 26% | 16,576 | 19% | 23,013 |
| Lexington Av local | 116 St | 125 St | 4:30 PM to 5:30 PM | 9 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 17.0 | 4,295 | 23% | 18,700 | 23% | 18,700 | 17% | 24,650 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,294 | 57% | 7,600 | 49% | 8,800 | 37% | 11,600 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,280 | 15% | 27,996 | 14% | 29,626 | 11% | 40,338 |
| Queens Blvd local | 65 St | Northern Blvd | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,271 | 20% | 21,180 | 17% | 24,940 | 13% | 33,798 |
| Broadway-7 Av local | 18 St | 14 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,252 | 21% | 19,800 | 21% | 19,800 | 16% | 26,100 |
| 4 Av local | 36 St | 45 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,249 | 39% | 10,850 | 33% | 13,050 | 24% | 17,685 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,248 | 37% | 11,480 | 33% | 12,760 | 25% | 17,292 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,245 | 34% | 12,400 | 30% | 14,000 | 23% | 18,120 |
| Lexington Av local | Astor Pl | Bleecker St | 5:00 PM to 6:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 4,216 | 21% | 19,800 | 21% | 19,800 | 16% | 26,100 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 4,188 | 30% | 14,100 | 25% | 16,500 | 19% | 21,750 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,175 | 38% | 10,850 | 32% | 13,050 | 24% | 17,685 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,166 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:45 PM to 6:45 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 4,155 | 33% | 12,500 | 29% | 14,500 | 21% | 20,250 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,149 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,148 | 38% | 10,840 | 33% | 12,600 | 25% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,145 | 38% | 10,840 | 33% | 12,600 | 25% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 7:45 AM to 8:45 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,143 | 25% | 16,500 | 25% | 16,500 | 19% | 21,750 |
| Sea Beach | 59 St | 8 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,142 | 38% | 10,840 | 33% | 12,600 | 25% | 16,308 |
| 4 Av local | 25 St | Prospect Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,135 | 33% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,132 | 41% | 10,000 | 38% | 11,000 | 28% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,129 | 38% | 10,840 | 33% | 12,600 | 25% | 16,308 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,127 | 33% | 12,540 | 33% | 12,540 | 25% | 16,530 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,106 | 22% | 18,950 | 19% | 21,750 | 14% | 29,715 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 5:15 AM to 6:15 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,105 | 62% | 6,600 | 24% | 17,400 | 17% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,093 | 27% | 15,200 | 27% | 15,400 | 20% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,087 | 38% | 10,840 | 32% | 12,600 | 25% | 16,308 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,080 | 21% | 19,900 | 20% | 20,300 | 14% | 28,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,077 | 29% | 13,900 | 29% | 14,300 | 22% | 18,850 |
| Canarsie | Wilson Av | Halsey St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,056 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,056 | 47% | 8,680 | 39% | 10,440 | 29% | 14,148 |
| Broadway-7 Av local | Houston St | Canal St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,056 | 20% | 19,800 | 20% | 19,800 | 16% | 26,100 |
| 8 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,050 | 28% | 14,296 | 22% | 18,026 | 16% | 25,038 |
| 4 Av local | 36 St | 25 St | 5:15 AM to 6:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) 4 ![D](/src/mta_od_data/bullets/D.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 4,045 | 48% | 8,510 | 22% | 18,450 | 17% | 24,321 |
| White Plains Rd local | Prospect Av | Jackson Av | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,042 | 33% | 12,400 | 28% | 14,300 | 21% | 18,850 |
| White Plains Rd local | Simpson St | Intervale Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,041 | 26% | 15,300 | 23% | 17,600 | 17% | 23,200 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,039 | 19% | 21,180 | 16% | 24,940 | 12% | 33,798 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 8:00 AM to 9:00 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,031 | 37% | 10,840 | 32% | 12,600 | 25% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,017 | 37% | 10,840 | 32% | 12,600 | 25% | 16,308 |
| Broadway-7 Av local | 18 St | 23 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,012 | 24% | 16,500 | 24% | 16,500 | 18% | 21,750 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:45 AM to 8:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,992 | 31% | 12,960 | 29% | 13,920 | 21% | 18,864 |
| 4 Av local | Prospect Av | 25 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,978 | 32% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 7:15 AM to 8:15 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 3,971 | 30% | 13,100 | 28% | 14,300 | 21% | 18,850 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,966 | 20% | 19,720 | 20% | 19,720 | 15% | 26,724 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,966 | 35% | 11,480 | 31% | 12,760 | 23% | 17,292 |
| Broadway local | 14 St-Union Sq | 23 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,958 | 23% | 17,200 | 18% | 21,400 | 14% | 28,404 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,950 | 20% | 19,720 | 20% | 19,720 | 15% | 26,724 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,949 | 35% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| Nostrand Av | Winthrop St | Church Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 3,948 | 20% | 20,000 | 18% | 22,000 | 14% | 29,000 |
| Canarsie | 8 Av | 6 Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,939 | 20% | 19,720 | 20% | 19,720 | 15% | 26,724 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,922 | 45% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,901 | 34% | 11,480 | 31% | 12,760 | 23% | 17,292 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,901 | 22% | 17,600 | 20% | 19,800 | 15% | 26,100 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 3,899 | 20% | 19,530 | 17% | 23,490 | 12% | 31,833 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,899 | 18% | 21,750 | 18% | 21,750 | 13% | 30,375 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,881 | 21% | 18,850 | 17% | 22,850 | 13% | 30,369 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,868 | 53% | 7,360 | 42% | 9,280 | 31% | 12,576 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,859 | 34% | 11,480 | 30% | 12,760 | 22% | 17,292 |
| 8 Av local | 81 St | 86 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,847 | 29% | 13,146 | 23% | 16,576 | 17% | 23,013 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,838 | 22% | 17,600 | 19% | 19,800 | 15% | 26,100 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,834 | 83% | 4,600 | 66% | 5,800 | 47% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,815 | 31% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:00 AM to 8:00 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,813 | 18% | 21,750 | 18% | 21,750 | 13% | 30,375 |
| Canarsie | 6 Av | 8 Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 3,811 | 16% | 24,360 | 16% | 24,360 | 12% | 33,012 |
| Pelham express | Parkchester | Hunts Point Av | 6:45 AM to 7:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,809 | 34% | 11,300 | 31% | 12,100 | 24% | 15,950 |
| Jamaica local | Gates Av | Kosciuszko St | 7:45 AM to 8:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,799 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,798 | 35% | 10,840 | 30% | 12,600 | 23% | 16,308 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,794 | 19% | 19,800 | 19% | 19,800 | 15% | 26,100 |
| 4 Av local | 25 St | 36 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,773 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,767 | 38% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| Nassau St | Bowery | Canal St | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,762 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| White Plains Rd local | Intervale Av | Prospect Av | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,759 | 29% | 13,000 | 24% | 15,400 | 19% | 20,300 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,756 | 33% | 11,480 | 29% | 12,760 | 22% | 17,292 |
| Flushing local | 111 St | 103 St-Corona Plaza | 4:30 PM to 5:30 PM | 26 ![7](/src/mta_od_data/bullets/7.svg) | 26.0 | 3,746 | 12% | 31,460 | 12% | 31,460 | 9% | 41,470 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,742 | 37% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,735 | 27% | 13,900 | 26% | 14,300 | 20% | 18,850 |
| Broadway-7 Av local | 14 St | 18 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,731 | 23% | 16,500 | 23% | 16,500 | 17% | 21,750 |
| 8 Av express | 145 St | 125 St | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,725 | 34% | 10,840 | 30% | 12,600 | 23% | 16,308 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,711 | 21% | 18,050 | 20% | 18,850 | 15% | 25,545 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,708 | 30% | 12,400 | 26% | 14,000 | 20% | 18,120 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 3,702 | 15% | 24,296 | 14% | 26,726 | 10% | 36,408 |
| 4 Av local | 53 St | 45 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,692 | 31% | 11,970 | 26% | 14,450 | 19% | 19,497 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,682 | 20% | 18,375 | 18% | 21,025 | 13% | 28,702 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,673 | 18% | 20,800 | 16% | 23,200 | 12% | 31,680 |
| Astoria | Astoria Blvd | 30 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,664 | 17% | 21,000 | 17% | 21,000 | 13% | 27,180 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,658 | 26% | 13,900 | 26% | 14,300 | 19% | 18,850 |
| Broadway-7 Av local | Canal St | Franklin St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,655 | 18% | 19,800 | 18% | 19,800 | 14% | 26,100 |
| 8 Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,649 | 26% | 14,296 | 20% | 18,026 | 15% | 25,038 |
| Brighton local | Church Av | Beverley Rd | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,635 | 50% | 7,200 | 26% | 14,000 | 20% | 18,120 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,633 | 28% | 13,000 | 24% | 15,400 | 18% | 20,300 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,631 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Brighton local | Beverley Rd | Church Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,622 | 33% | 10,840 | 29% | 12,600 | 22% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,614 | 21% | 17,600 | 21% | 17,600 | 16% | 23,200 |
| Nostrand Av | Beverly Rd | Church Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 3,600 | 19% | 18,800 | 17% | 20,900 | 13% | 27,550 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,597 | 32% | 11,300 | 30% | 12,100 | 23% | 15,950 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,580 | 56% | 6,350 | 25% | 14,250 | 19% | 19,185 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,566 | 20% | 18,050 | 19% | 18,850 | 14% | 25,545 |
| Crosstown | Greenpoint Av | Nassau Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,566 | 78% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,562 | 33% | 10,840 | 28% | 12,600 | 22% | 16,308 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:45 PM to 6:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,558 | 16% | 21,750 | 16% | 21,750 | 12% | 30,375 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,549 | 31% | 11,480 | 28% | 12,760 | 21% | 17,292 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 6:15 PM to 7:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,547 | 39% | 9,000 | 18% | 19,800 | 14% | 26,100 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,542 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Flushing local | Mets-Willets Point | 111 St | 4:45 PM to 5:45 PM | 19 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 3,537 | 15% | 22,990 | 15% | 22,990 | 12% | 30,305 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,525 | 19% | 18,850 | 15% | 22,850 | 12% | 30,369 |
| 4 Av local | 45 St | 53 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,519 | 28% | 12,500 | 24% | 14,500 | 18% | 19,650 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,513 | 35% | 10,000 | 30% | 11,600 | 22% | 15,720 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,507 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,490 | 28% | 12,500 | 24% | 14,500 | 18% | 19,650 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,488 | 48% | 7,287 | 38% | 9,188 | 28% | 12,673 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,488 | 55% | 6,350 | 24% | 14,250 | 18% | 19,185 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,482 | 32% | 10,840 | 28% | 12,600 | 21% | 16,308 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,466 | 28% | 12,400 | 25% | 14,000 | 19% | 18,120 |
| Crosstown | Nassau Av | Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,461 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| 8 Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,457 | 24% | 14,187 | 19% | 17,888 | 14% | 24,823 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,453 | 19% | 18,000 | 17% | 19,800 | 13% | 26,100 |
| Canarsie | Halsey St | Wilson Av | 4:30 PM to 5:30 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,451 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Crosstown | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,439 | 75% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,415 | 74% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,400 | 47% | 7,287 | 37% | 9,188 | 27% | 12,673 |
| Crosstown | Court Sq | 21 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,395 | 84% | 4,025 | 67% | 5,075 | 48% | 7,088 |
| White Plains Rd local | Freeman St | Simpson St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,392 | 24% | 14,100 | 21% | 16,500 | 16% | 21,750 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,390 | 47% | 7,287 | 37% | 9,188 | 27% | 12,673 |
| Pelham express | Hunts Point Av | Parkchester | 4:45 PM to 5:45 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 3,385 | 38% | 8,800 | 34% | 9,900 | 26% | 13,050 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,385 | 39% | 8,680 | 32% | 10,440 | 24% | 14,148 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,382 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Brighton local | Beverley Rd | Cortelyou Rd | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,379 | 27% | 12,400 | 24% | 14,000 | 19% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,377 | 24% | 13,900 | 24% | 14,300 | 18% | 18,850 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,358 | 19% | 18,050 | 18% | 18,850 | 13% | 25,545 |
| Jamaica local | Marcy Av | Hewes St | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,353 | 46% | 7,360 | 36% | 9,280 | 27% | 12,576 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,348 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,338 | 27% | 12,400 | 24% | 14,000 | 18% | 18,120 |
| Crosstown | 21 St | Court Sq | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,338 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,336 | 36% | 9,280 | 30% | 11,200 | 23% | 14,496 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,336 | 31% | 10,850 | 26% | 13,050 | 18% | 18,225 |
| 8 Av express | 125 St | 145 St | 3:30 PM to 4:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,335 | 36% | 9,280 | 30% | 11,200 | 23% | 14,496 |
| 8 Av local | 110 St | 103 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,333 | 23% | 14,296 | 18% | 18,026 | 13% | 25,038 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,323 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,320 | 29% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,311 | 19% | 17,800 | 17% | 19,800 | 13% | 26,100 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,289 | 25% | 12,960 | 24% | 13,920 | 17% | 18,864 |
| Jerome Av local | Burnside Av | 183 St | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,281 | 29% | 11,300 | 27% | 12,100 | 21% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,265 | 32% | 10,300 | 27% | 12,100 | 20% | 15,950 |
| Crosstown | Clinton-Washington Avs | Fulton St | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,249 | 60% | 5,425 | 50% | 6,525 | 36% | 9,112 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,247 | 28% | 11,480 | 25% | 12,760 | 19% | 17,292 |
| 4 Av local | 59 St | 53 St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,245 | 26% | 12,500 | 22% | 14,500 | 17% | 19,650 |
| 8 Av local | Spring St | Canal St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 3,236 | 12% | 27,996 | 11% | 29,626 | 8% | 40,338 |
| Astoria | 30 Av | Astoria Blvd | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 3,233 | 17% | 19,280 | 16% | 19,600 | 13% | 25,368 |
| Jerome Av local | Fordham Rd | 183 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,230 | 23% | 13,900 | 23% | 14,300 | 17% | 18,850 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,230 | 18% | 18,050 | 17% | 18,850 | 13% | 25,545 |
| Sea Beach | New Utrecht Av | 18 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,227 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Crosstown | Metropolitan Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,224 | 70% | 4,600 | 56% | 5,800 | 40% | 8,100 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,223 | 70% | 4,600 | 56% | 5,800 | 40% | 8,100 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 6:15 PM to 7:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,222 | 36% | 9,000 | 16% | 19,800 | 12% | 26,100 |
| Crosstown | Broadway | Metropolitan Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,219 | 70% | 4,600 | 55% | 5,800 | 40% | 8,100 |
| Crosstown | Nassau Av | Greenpoint Av | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,217 | 70% | 4,600 | 55% | 5,800 | 40% | 8,100 |
| Flushing local | 111 St | Mets-Willets Point | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,212 | 45% | 7,150 | 38% | 8,470 | 29% | 11,165 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,198 | 80% | 4,000 | 36% | 8,800 | 28% | 11,600 |
| White Plains Rd local | 174 St | Freeman St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,193 | 23% | 14,100 | 19% | 16,500 | 15% | 21,750 |
| Sea Beach | 18 Av | New Utrecht Av | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,190 | 26% | 12,400 | 23% | 14,000 | 18% | 18,120 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,190 | 69% | 4,600 | 55% | 5,800 | 39% | 8,100 |
| Canarsie | Atlantic Av | Broadway Junction | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,187 | 16% | 19,720 | 16% | 19,720 | 12% | 26,724 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,182 | 28% | 11,480 | 25% | 12,760 | 18% | 17,292 |
| Broadway-7 Av local | Canal St | Houston St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,180 | 19% | 16,500 | 19% | 16,500 | 15% | 21,750 |
| Jamaica local | Hewes St | Lorimer St | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,176 | 43% | 7,360 | 34% | 9,280 | 25% | 12,576 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,169 | 15% | 21,750 | 15% | 21,750 | 10% | 30,375 |
| Jamaica local | Halsey St | Gates Av | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,163 | 28% | 11,480 | 25% | 12,760 | 18% | 17,292 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 4:15 PM to 5:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,159 | 43% | 7,360 | 34% | 9,280 | 25% | 12,576 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,156 | 69% | 4,600 | 54% | 5,800 | 39% | 8,100 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,153 | 24% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,146 | 16% | 19,720 | 16% | 19,720 | 12% | 26,724 |
| Crosstown | Metropolitan Av | Broadway | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,144 | 68% | 4,600 | 54% | 5,800 | 39% | 8,100 |
| 4 Av local | 53 St | 59 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,142 | 25% | 12,500 | 22% | 14,500 | 16% | 19,650 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,137 | 17% | 18,375 | 15% | 21,025 | 11% | 28,702 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 3,124 | 43% | 7,240 | 20% | 15,600 | 15% | 20,784 |
| Jamaica local | Lorimer St | Flushing Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,106 | 78% | 3,960 | 30% | 10,440 | 22% | 14,148 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,095 | 36% | 8,680 | 17% | 18,400 | 13% | 24,408 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,089 | 18% | 17,600 | 18% | 17,600 | 13% | 23,200 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,085 | 42% | 7,287 | 34% | 9,188 | 24% | 12,673 |
| Crosstown | Classon Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,085 | 57% | 5,425 | 47% | 6,525 | 34% | 9,112 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,075 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Nassau St | Canal St | Bowery | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,062 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,051 | 66% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| Broadway local | Prince St | 8 St-NYU | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,043 | 16% | 18,850 | 13% | 22,850 | 10% | 30,369 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,041 | 26% | 11,480 | 24% | 12,760 | 18% | 17,292 |
| Pelham local | Cypress Av | Brook Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,039 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| Crosstown | Flushing Av | Broadway | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,038 | 66% | 4,600 | 52% | 5,800 | 38% | 8,100 |
| Jamaica local | Flushing Av | Myrtle Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,038 | 77% | 3,960 | 29% | 10,440 | 21% | 14,148 |
| Queens Blvd local | 36 St | Queens Plaza | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,030 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,029 | 75% | 4,025 | 60% | 5,075 | 43% | 7,088 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:00 PM to 6:00 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 3,023 | 21% | 14,350 | 19% | 15,950 | 14% | 22,275 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,022 | 35% | 8,680 | 29% | 10,440 | 21% | 14,148 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,020 | 66% | 4,600 | 52% | 5,800 | 37% | 8,100 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,017 | 16% | 18,560 | 16% | 18,560 | 12% | 25,152 |
| Pelham local | Longwood Av | E 149 St | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,995 | 67% | 4,500 | 30% | 9,900 | 23% | 13,050 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,994 | 75% | 4,000 | 34% | 8,800 | 26% | 11,600 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,987 | 21% | 14,100 | 18% | 16,500 | 14% | 21,750 |
| Concourse local | 167 St | 170 St | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,986 | 38% | 7,960 | 18% | 17,000 | 13% | 22,596 |
| 8 Av local | 96 St | 103 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 2,981 | 19% | 15,337 | 15% | 19,338 | 11% | 26,848 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,970 | 24% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| Broadway-7 Av local | Franklin St | Chambers St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,967 | 15% | 19,800 | 15% | 19,800 | 11% | 26,100 |
| Culver local | Ditmas Av | Church Av | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,964 | 18% | 16,200 | 17% | 17,400 | 13% | 23,580 |
| Nostrand Av | Church Av | Beverly Rd | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,963 | 16% | 18,800 | 14% | 20,900 | 11% | 27,550 |
| 8 Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,956 | 21% | 14,296 | 16% | 18,026 | 12% | 25,038 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,953 | 19% | 15,300 | 17% | 17,600 | 13% | 23,200 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,945 | 26% | 11,480 | 23% | 12,760 | 17% | 17,292 |
| 8 Av local | 125 St | 135 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,941 | 21% | 14,296 | 16% | 18,026 | 12% | 25,038 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 2,937 | 76% | 3,850 | 29% | 10,150 | 21% | 13,755 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 2,934 | 33% | 8,800 | 13% | 23,200 | 9% | 31,440 |
| Concourse local | 155 St | 145 St | 4:00 PM to 5:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 2,926 | 15% | 18,890 | 13% | 22,750 | 10% | 30,483 |
| Canarsie | Sutter Av | Atlantic Av | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,924 | 16% | 18,560 | 16% | 18,560 | 12% | 25,152 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,921 | 34% | 8,680 | 28% | 10,440 | 21% | 14,148 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,913 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| Jamaica local | Chauncey St | Halsey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,912 | 22% | 12,960 | 21% | 13,920 | 15% | 18,864 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,908 | 73% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,908 | 73% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,900 | 23% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,887 | 23% | 12,400 | 21% | 14,000 | 16% | 18,120 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,886 | 33% | 8,680 | 28% | 10,440 | 20% | 14,148 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,884 | 63% | 4,600 | 50% | 5,800 | 36% | 8,100 |
| Jerome Av local | 183 St | Fordham Rd | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,882 | 26% | 11,300 | 24% | 12,100 | 18% | 15,950 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 2,875 | 15% | 18,800 | 14% | 20,900 | 10% | 27,550 |
| Canarsie | Livonia Av | Sutter Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,856 | 14% | 19,720 | 14% | 19,720 | 11% | 26,724 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,849 | 26% | 10,840 | 23% | 12,600 | 17% | 16,308 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,849 | 23% | 12,500 | 20% | 14,500 | 14% | 19,650 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,826 | 26% | 10,840 | 22% | 12,600 | 17% | 16,308 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,809 | 62% | 4,500 | 28% | 9,900 | 22% | 13,050 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 2,806 | 14% | 19,900 | 14% | 20,300 | 10% | 27,510 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,805 | 22% | 12,540 | 22% | 12,540 | 17% | 16,530 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,798 | 16% | 17,800 | 14% | 19,800 | 11% | 26,100 |
| Sea Beach | 18 Av | 20 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,791 | 26% | 10,840 | 22% | 12,600 | 17% | 16,308 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 7:45 AM to 8:45 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,789 | 51% | 5,425 | 43% | 6,525 | 31% | 9,112 |
| Culver local | 18 Av | Ditmas Av | 7:45 AM to 8:45 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,789 | 17% | 16,200 | 16% | 17,400 | 12% | 23,580 |
| Jamaica local | Broadway Junction | Chauncey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,786 | 21% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Jamaica local | Kosciuszko St | Gates Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,782 | 28% | 10,000 | 24% | 11,600 | 18% | 15,720 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,781 | 22% | 12,400 | 20% | 14,000 | 15% | 18,120 |
| Broadway local | 8 St-NYU | Prince St | 8:45 AM to 9:45 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,776 | 15% | 18,480 | 12% | 22,800 | 9% | 30,216 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,763 | 20% | 13,600 | 18% | 15,400 | 14% | 20,300 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 2,762 | 14% | 19,530 | 12% | 23,490 | 9% | 31,833 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,760 | 21% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Broadway-7 Av local | Franklin St | Canal St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,756 | 17% | 16,500 | 17% | 16,500 | 13% | 21,750 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 2,755 | 21% | 13,255 | 16% | 16,713 | 12% | 23,227 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,751 | 20% | 13,900 | 19% | 14,300 | 15% | 18,850 |
| Brighton local | Newkirk Plaza | Avenue H | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,744 | 22% | 12,400 | 20% | 14,000 | 15% | 18,120 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,742 | 24% | 11,500 | 21% | 13,200 | 16% | 17,400 |
| Lexington Av local | Spring St | Bleecker St | 4:30 PM to 5:30 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,729 | 13% | 20,900 | 13% | 20,900 | 10% | 27,550 |
| Sea Beach | 20 Av | 18 Av | 7:00 AM to 8:00 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 2,728 | 22% | 12,400 | 19% | 14,000 | 15% | 18,120 |
| 8 Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,728 | 19% | 14,296 | 15% | 18,026 | 11% | 25,038 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,727 | 24% | 11,480 | 21% | 12,760 | 16% | 17,292 |
| 8 Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,704 | 19% | 14,296 | 15% | 18,026 | 11% | 25,038 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,702 | 21% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,678 | 67% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,670 | 58% | 4,600 | 46% | 5,800 | 33% | 8,100 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,663 | 16% | 16,600 | 15% | 17,600 | 11% | 23,200 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,640 | 36% | 7,360 | 28% | 9,280 | 21% | 12,576 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,638 | 26% | 10,300 | 22% | 12,100 | 17% | 15,950 |
| Nassau St | Canal St | Chambers St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,637 | 23% | 11,480 | 21% | 12,760 | 15% | 17,292 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,619 | 21% | 12,500 | 18% | 14,500 | 13% | 19,650 |
| Broadway local | Rector St | Whitehall St-South Ferry | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,617 | 14% | 19,220 | 11% | 22,900 | 9% | 30,522 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 6:00 PM to 7:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,596 | 34% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 2,595 | 21% | 12,600 | 20% | 13,200 | 15% | 17,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,591 | 19% | 13,900 | 18% | 14,300 | 14% | 18,850 |
| Culver local | Fort Hamilton Pkwy | Church Av | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 2,588 | 14% | 18,950 | 12% | 21,750 | 9% | 29,715 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 2,574 | 16% | 16,200 | 15% | 17,400 | 11% | 23,580 |
| Brighton local | Avenue H | Newkirk Plaza | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,569 | 24% | 10,840 | 20% | 12,600 | 16% | 16,308 |
| Sea Beach | Bay Pkwy | 20 Av | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,569 | 21% | 12,400 | 18% | 14,000 | 14% | 18,120 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 5:15 AM to 6:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 2,564 | 44% | 5,800 | 20% | 12,800 | 15% | 17,160 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,555 | 35% | 7,287 | 28% | 9,188 | 20% | 12,673 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 2,552 | 31% | 8,250 | 12% | 21,750 | 9% | 29,475 |
| Queens Blvd local | 169 St | Parsons Blvd | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 2,552 | 12% | 21,750 | 12% | 21,750 | 9% | 29,475 |
| Canarsie | Broadway Junction | Atlantic Av | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,548 | 14% | 18,560 | 14% | 18,560 | 10% | 25,152 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,547 | 24% | 10,840 | 20% | 12,600 | 16% | 16,308 |
| Brighton local | Avenue H | Avenue J | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,540 | 35% | 7,200 | 18% | 14,000 | 14% | 18,120 |
| Brighton express | Sheepshead Bay | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,524 | 20% | 12,500 | 17% | 14,500 | 12% | 20,250 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,523 | 15% | 16,500 | 15% | 16,500 | 12% | 21,750 |
| Broadway local | Cortlandt St | Rector St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,523 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,522 | 18% | 13,900 | 18% | 14,300 | 13% | 18,850 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,500 | 33% | 7,600 | 28% | 8,800 | 22% | 11,600 |
| Broadway local | Rector St | Cortlandt St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,492 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Broadway local | Whitehall St-South Ferry | Rector St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,490 | 12% | 20,500 | 10% | 24,300 | 8% | 32,334 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,490 | 19% | 12,960 | 18% | 13,920 | 13% | 18,864 |
| Broadway local | City Hall | Cortlandt St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,473 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Broadway local | Prince St | Canal St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,471 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 5:45 PM to 6:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,459 | 34% | 7,287 | 27% | 9,188 | 19% | 12,673 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,449 | 14% | 17,600 | 14% | 17,600 | 11% | 23,200 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,446 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Jamaica local | Gates Av | Halsey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,435 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Broadway local | Canal St | City Hall | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,423 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,419 | 13% | 18,800 | 12% | 20,900 | 9% | 27,550 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,417 | 27% | 8,800 | 24% | 9,900 | 19% | 13,050 |
| Brighton local | Avenue J | Avenue H | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,403 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 2,398 | 12% | 19,900 | 12% | 20,300 | 9% | 27,510 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,397 | 28% | 8,680 | 23% | 10,440 | 17% | 14,148 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 7:45 AM to 8:45 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,394 | 27% | 8,800 | 24% | 9,900 | 18% | 13,050 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 2,379 | 29% | 8,250 | 11% | 21,750 | 8% | 29,475 |
| Broadway local | City Hall | Canal St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,379 | 12% | 20,130 | 10% | 24,250 | 7% | 32,181 |
| Sea Beach | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,372 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| 8 Av local | 110 St | 116 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,372 | 17% | 14,296 | 13% | 18,026 | 9% | 25,038 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,370 | 53% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Fulton St local | Nostrand Av | Franklin Av | 7:15 AM to 8:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,369 | 33% | 7,287 | 26% | 9,188 | 19% | 12,673 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,363 | 51% | 4,600 | 41% | 5,800 | 29% | 8,100 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,363 | 13% | 18,560 | 13% | 18,560 | 9% | 25,152 |
| Canarsie | Atlantic Av | Sutter Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,362 | 12% | 19,720 | 12% | 19,720 | 9% | 26,724 |
| 8 Av local | Canal St | Chambers St | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,359 | 32% | 7,287 | 26% | 9,188 | 19% | 12,673 |
| Myrtle Av | Myrtle Av | Central Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,348 | 59% | 3,960 | 22% | 10,440 | 17% | 14,148 |
| Concourse express | Fordham Rd | Tremont Av | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,346 | 29% | 8,000 | 24% | 9,800 | 18% | 12,684 |
| Myrtle Av | Knickerbocker Av | Central Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,338 | 27% | 8,680 | 22% | 10,440 | 17% | 14,148 |
| Broadway-7 Av local | Chambers St | Franklin St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,338 | 14% | 16,500 | 14% | 16,500 | 11% | 21,750 |
| Brighton local | Avenue U | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,315 | 19% | 12,400 | 17% | 14,000 | 13% | 18,120 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,312 | 18% | 12,960 | 17% | 13,920 | 12% | 18,864 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,269 | 18% | 12,500 | 16% | 14,500 | 11% | 20,250 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,264 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 5:00 PM to 6:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,262 | 20% | 11,300 | 19% | 12,100 | 14% | 15,950 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,259 | 16% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Canarsie | Sutter Av | Livonia Av | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,257 | 12% | 18,560 | 12% | 18,560 | 9% | 25,152 |
| White Plains Rd local | Burke Av | Allerton Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,254 | 13% | 16,700 | 12% | 18,700 | 9% | 24,650 |
| Brighton local | Avenue J | Avenue M | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,249 | 31% | 7,200 | 16% | 14,000 | 12% | 18,120 |
| 8 Av local | 135 St | 145 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,242 | 28% | 8,050 | 22% | 10,150 | 16% | 14,175 |
| Concourse local | 170 St | 174-175 Sts | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,238 | 33% | 6,690 | 16% | 14,150 | 12% | 18,759 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,226 | 81% | 2,750 | 31% | 7,250 | 23% | 9,825 |
| Concourse local | 170 St | 167 St | 4:00 PM to 5:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 2,225 | 11% | 20,450 | 9% | 24,150 | 7% | 32,295 |
| Culver local | Church Av | Ditmas Av | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,221 | 14% | 16,200 | 13% | 17,400 | 9% | 23,580 |
| Concourse express | Tremont Av | Fordham Rd | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,220 | 20% | 10,840 | 18% | 12,600 | 14% | 16,308 |
| SAS Phase 1 | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,205 | 16% | 13,520 | 14% | 15,400 | 11% | 19,932 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,205 | 14% | 16,200 | 13% | 17,400 | 9% | 23,580 |
| Culver local | Bay Pkwy | Avenue I | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,196 | 15% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,196 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,187 | 20% | 10,840 | 17% | 12,600 | 13% | 16,308 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,177 | 34% | 6,440 | 27% | 8,120 | 20% | 11,004 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 2,174 | 18% | 12,400 | 15% | 14,300 | 12% | 18,850 |
| Concourse local | 174-175 Sts | Tremont Av | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,174 | 31% | 7,070 | 14% | 15,650 | 10% | 20,997 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,166 | 30% | 7,287 | 24% | 9,188 | 17% | 12,673 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 6:15 PM to 7:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,164 | 48% | 4,500 | 22% | 9,900 | 17% | 13,050 |
| Brighton local | Avenue M | Avenue J | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,161 | 20% | 10,840 | 17% | 12,600 | 13% | 16,308 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,155 | 19% | 11,480 | 17% | 12,760 | 12% | 17,292 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,138 | 13% | 16,500 | 13% | 16,500 | 10% | 21,750 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,137 | 21% | 10,300 | 18% | 12,100 | 13% | 15,950 |
| 8 Av local | 116 St | 125 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,136 | 15% | 14,296 | 12% | 18,026 | 9% | 25,038 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:45 PM to 6:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,132 | 29% | 7,287 | 23% | 9,188 | 17% | 12,673 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,132 | 25% | 8,500 | 22% | 9,900 | 16% | 13,050 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:30 AM to 8:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 2,112 | 11% | 20,000 | 10% | 22,000 | 7% | 29,000 |
| Fulton St local | Franklin Av | Nostrand Av | 6:15 PM to 7:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,109 | 61% | 3,485 | 23% | 9,188 | 17% | 12,673 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 2,108 | 19% | 10,850 | 16% | 13,050 | 12% | 18,225 |
| Jamaica local | Halsey St | Chauncey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,105 | 18% | 11,480 | 16% | 12,760 | 12% | 17,292 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,103 | 12% | 17,800 | 11% | 19,800 | 8% | 26,100 |
| Broadway local | Canal St | Prince St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,103 | 11% | 18,480 | 9% | 22,800 | 7% | 30,216 |
| Broadway local | Cortlandt St | City Hall | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,096 | 10% | 20,500 | 9% | 24,300 | 6% | 32,334 |
| Myrtle Av | Central Av | Knickerbocker Av | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,069 | 28% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 2,067 | 12% | 17,330 | 10% | 21,350 | 7% | 28,671 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,061 | 28% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 7:30 AM to 8:30 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 2,047 | 21% | 9,700 | 19% | 11,000 | 14% | 14,500 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,046 | 9% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| 8 Av local | 145 St | 135 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,046 | 25% | 8,050 | 20% | 10,150 | 14% | 14,175 |
| Culver local | Ditmas Av | 18 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,043 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 7:45 AM to 8:45 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,042 | 10% | 21,000 | 10% | 21,000 | 8% | 27,180 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,040 | 18% | 11,480 | 16% | 12,760 | 12% | 17,292 |
| Nassau St | Chambers St | Canal St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,031 | 18% | 11,480 | 16% | 12,760 | 12% | 17,292 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,028 | 23% | 8,680 | 19% | 10,440 | 14% | 14,148 |
| Myrtle Av | Forest Av | Seneca Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,027 | 28% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Concourse local | 174-175 Sts | 170 St | 5:15 AM to 6:15 AM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,025 | 32% | 6,350 | 14% | 14,250 | 11% | 19,185 |
| Queens Blvd local | Jamaica-179 St | 169 St | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,019 | 11% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,010 | 10% | 19,800 | 10% | 19,800 | 8% | 26,100 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,999 | 26% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Jamaica local | Chauncey St | Broadway Junction | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,997 | 17% | 11,480 | 16% | 12,760 | 12% | 17,292 |
| Pelham local | Brook Av | Cypress Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,993 | 26% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,988 | 15% | 12,960 | 14% | 13,920 | 11% | 18,864 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 1,988 | 23% | 8,500 | 20% | 9,900 | 15% | 13,050 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,981 | 18% | 11,300 | 16% | 12,100 | 12% | 15,950 |
| Lexington Av local | Canal St | Spring St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 1,981 | 9% | 20,900 | 9% | 20,900 | 7% | 27,550 |
| Queens Blvd local | 169 St | Jamaica-179 St | 4:30 PM to 5:30 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,976 | 12% | 16,200 | 11% | 17,400 | 8% | 23,580 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,976 | 17% | 11,480 | 15% | 12,760 | 11% | 17,292 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 8:00 PM to 9:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 1,972 | 33% | 6,050 | 12% | 15,950 | 9% | 21,615 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,965 | 27% | 7,360 | 21% | 9,280 | 16% | 12,576 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 1,945 | 18% | 10,850 | 15% | 13,050 | 11% | 17,685 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,942 | 18% | 10,850 | 15% | 13,050 | 11% | 18,225 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 1,937 | 10% | 19,280 | 10% | 19,600 | 8% | 25,368 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,937 | 21% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 1,937 | 22% | 8,680 | 19% | 10,440 | 14% | 14,148 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,921 | 42% | 4,600 | 33% | 5,800 | 24% | 8,100 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 1,919 | 43% | 4,500 | 19% | 9,900 | 15% | 13,050 |
| Culver local | 18 Av | Avenue I | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,918 | 11% | 18,050 | 10% | 18,850 | 8% | 25,545 |
| Fulton St local | Ralph Av | Utica Av | 7:30 AM to 8:30 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,917 | 26% | 7,287 | 21% | 9,188 | 15% | 12,673 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 1,911 | 14% | 13,900 | 13% | 14,300 | 10% | 18,850 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,901 | 15% | 12,960 | 14% | 13,920 | 10% | 18,864 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 1,900 | 12% | 16,500 | 12% | 16,500 | 9% | 21,750 |
| Lexington Av local | Bleecker St | Spring St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 1,896 | 9% | 20,900 | 9% | 20,900 | 7% | 27,550 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,888 | 70% | 2,698 | 27% | 7,113 | 19% | 9,910 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,885 | 15% | 12,500 | 13% | 14,500 | 10% | 19,650 |
| Concourse local | Tremont Av | 174-175 Sts | 5:15 AM to 6:15 AM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,878 | 30% | 6,350 | 13% | 14,250 | 10% | 19,185 |
| Nassau St | Chambers St | Fulton St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,874 | 16% | 11,480 | 15% | 12,760 | 11% | 17,292 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,872 | 25% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Brighton local | Kings Hwy | Avenue U | 5:45 PM to 6:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,869 | 17% | 10,840 | 15% | 12,600 | 11% | 16,308 |
| White Plains Rd local | Allerton Av | Burke Av | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 1,868 | 15% | 12,400 | 13% | 14,300 | 10% | 18,850 |
| Culver local | Avenue I | Bay Pkwy | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,867 | 10% | 18,050 | 10% | 18,850 | 7% | 25,545 |
| Sea Beach | Kings Hwy | Bay Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,856 | 15% | 12,400 | 13% | 14,000 | 10% | 18,120 |
| Canarsie | East 105 St | New Lots Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,856 | 10% | 18,560 | 10% | 18,560 | 7% | 25,152 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 6:15 PM to 7:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,852 | 53% | 3,485 | 20% | 9,188 | 15% | 12,673 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,844 | 14% | 12,960 | 13% | 13,920 | 10% | 18,864 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,844 | 13% | 14,350 | 12% | 15,950 | 9% | 21,615 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,841 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| 8 Av local | Chambers St | Canal St | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,835 | 25% | 7,287 | 20% | 9,188 | 14% | 12,673 |
| Myrtle Av | Seneca Av | Forest Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,828 | 25% | 7,360 | 20% | 9,280 | 15% | 12,576 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,827 | 8% | 21,600 | 7% | 25,600 | 5% | 34,320 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,816 | 24% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Brighton local | Kings Hwy | Avenue M | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,809 | 15% | 12,400 | 13% | 14,000 | 10% | 18,120 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,805 | 14% | 12,500 | 12% | 14,500 | 9% | 20,250 |
| Brighton local | Avenue M | Kings Hwy | 6:15 PM to 7:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,800 | 28% | 6,480 | 14% | 12,600 | 11% | 16,308 |
| Culver local | Bay Pkwy | Avenue N | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,778 | 10% | 18,050 | 9% | 18,850 | 7% | 25,545 |
| Dyre Av | Pelham Pkwy | Morris Park | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,777 | 27% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| Concourse local | Tremont Av | 182-183 Sts | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 1,768 | 25% | 7,070 | 11% | 15,650 | 8% | 20,997 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 1,750 | 9% | 18,800 | 8% | 20,900 | 6% | 27,550 |
| Dyre Av | E 180 St | Morris Park | 4:15 PM to 5:15 PM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,750 | 20% | 8,800 | 18% | 9,900 | 13% | 13,050 |
| Canarsie | Livonia Av | New Lots Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 1,749 | 9% | 19,720 | 9% | 19,720 | 7% | 26,724 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,744 | 14% | 12,500 | 12% | 14,500 | 9% | 20,250 |
| Sea Beach | Bay Pkwy | Kings Hwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,741 | 16% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| SAS Phase 1 | 86 St | 96 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 1,733 | 13% | 13,520 | 11% | 15,400 | 9% | 19,932 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,732 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 3:00 PM to 4:00 PM | 8 ![C](/src/mta_od_data/bullets/C.svg) | 8.0 | 1,730 | 43% | 3,983 | 16% | 10,501 | 12% | 14,483 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,721 | 15% | 11,300 | 14% | 12,100 | 11% | 15,950 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,700 | 10% | 17,800 | 9% | 19,800 | 7% | 26,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,681 | 13% | 12,500 | 12% | 14,500 | 8% | 20,250 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,677 | 16% | 10,300 | 14% | 12,100 | 11% | 15,950 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 1,668 | 13% | 12,400 | 12% | 14,300 | 9% | 18,850 |
| Fulton St local | Rockaway Av | Ralph Av | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,660 | 62% | 2,698 | 23% | 7,113 | 17% | 9,910 |
| Nassau St | Fulton St | Chambers St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,652 | 14% | 11,480 | 13% | 12,760 | 10% | 17,292 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 5:15 PM to 6:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,624 | 9% | 17,330 | 8% | 21,350 | 6% | 28,671 |
| Brighton local | Neck Rd | Avenue U | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,619 | 15% | 10,840 | 13% | 12,600 | 10% | 16,308 |
| Concourse local | 182-183 Sts | Fordham Rd | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,615 | 20% | 7,960 | 10% | 17,000 | 7% | 22,596 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,614 | 15% | 10,840 | 13% | 12,600 | 10% | 16,308 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 1,613 | 7% | 22,500 | 6% | 26,100 | 5% | 35,370 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,607 | 14% | 11,300 | 13% | 12,100 | 10% | 15,950 |
| Pelham local | Longwood Av | Hunts Point Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,606 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Pelham local | E 149 St | Longwood Av | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,587 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 7:00 AM to 8:00 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 1,556 | 12% | 12,600 | 12% | 13,200 | 9% | 17,400 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,545 | 41% | 3,798 | 15% | 10,013 | 11% | 13,960 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,540 | 12% | 12,500 | 11% | 14,500 | 8% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,540 | 12% | 12,500 | 11% | 14,500 | 8% | 20,250 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,529 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 7:15 AM to 8:15 AM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,527 | 12% | 12,960 | 11% | 13,920 | 8% | 18,864 |
| Brighton local | Avenue U | Neck Rd | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,521 | 14% | 10,840 | 12% | 12,600 | 9% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 5:00 PM to 6:00 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 1,521 | 17% | 8,800 | 15% | 9,900 | 12% | 13,050 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,520 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,512 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,500 | 52% | 2,880 | 27% | 5,600 | 21% | 7,248 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,496 | 68% | 2,200 | 26% | 5,800 | 18% | 8,100 |
| Pelham local | Parkchester | St Lawrence Av | 3:00 PM to 4:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 1,486 | 17% | 9,000 | 8% | 19,800 | 6% | 26,100 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,481 | 14% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,480 | 23% | 6,500 | 19% | 7,700 | 15% | 10,150 |
| Culver local | Kings Hwy | Avenue P | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,476 | 10% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Concourse local | 182-183 Sts | Tremont Av | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,472 | 17% | 8,510 | 8% | 18,450 | 6% | 24,621 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,455 | 13% | 11,300 | 12% | 12,100 | 9% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,447 | 8% | 17,600 | 8% | 17,600 | 6% | 23,200 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,445 | 7% | 19,900 | 7% | 20,300 | 5% | 27,510 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,444 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Canarsie | New Lots Av | East 105 St | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,443 | 8% | 18,560 | 8% | 18,560 | 6% | 25,152 |
| Fulton St local | Utica Av | Ralph Av | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,419 | 19% | 7,287 | 15% | 9,188 | 11% | 12,673 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,413 | 12% | 11,800 | 11% | 13,200 | 8% | 17,400 |
| Pelham local | Whitlock Av | Elder Av | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,407 | 19% | 7,600 | 16% | 8,800 | 12% | 11,600 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,393 | 21% | 6,500 | 18% | 7,700 | 14% | 10,150 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,392 | 61% | 2,300 | 48% | 2,900 | 35% | 3,930 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,387 | 51% | 2,698 | 19% | 7,113 | 14% | 9,910 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,387 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,374 | 13% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,372 | 19% | 7,360 | 15% | 9,280 | 11% | 12,576 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,363 | 6% | 21,750 | 6% | 21,750 | 5% | 29,475 |
| Culver local | Avenue N | Avenue P | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,356 | 8% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,355 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 6:45 AM to 7:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,350 | 11% | 12,500 | 9% | 14,500 | 7% | 20,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,350 | 8% | 16,500 | 7% | 18,700 | 5% | 24,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,333 | 15% | 8,800 | 13% | 9,900 | 10% | 13,050 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,315 | 13% | 10,300 | 11% | 12,100 | 8% | 15,950 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,315 | 9% | 14,900 | 7% | 18,500 | 5% | 24,834 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 1,309 | 7% | 18,700 | 7% | 18,700 | 5% | 24,650 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,301 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,295 | 18% | 7,360 | 14% | 9,280 | 10% | 12,576 |
| Fulton St local | Euclid Av | Shepherd Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,272 | 47% | 2,698 | 18% | 7,113 | 13% | 9,910 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 1,256 | 9% | 13,900 | 9% | 14,300 | 7% | 18,850 |
| Concourse local | Fordham Rd | 182-183 Sts | 3:45 PM to 4:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 1,251 | 7% | 18,890 | 5% | 22,750 | 4% | 30,483 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,230 | 18% | 6,900 | 14% | 8,700 | 10% | 12,150 |
| Lexington Av local | Spring St | Canal St | 5:30 PM to 6:30 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 1,223 | 7% | 18,700 | 7% | 18,700 | 5% | 24,650 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,216 | 15% | 8,050 | 12% | 10,150 | 9% | 14,175 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,209 | 11% | 10,850 | 9% | 13,050 | 7% | 18,225 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,207 | 7% | 17,330 | 6% | 21,350 | 4% | 28,671 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,203 | 6% | 18,560 | 6% | 18,560 | 5% | 25,152 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 1,192 | 7% | 17,880 | 5% | 22,040 | 4% | 29,868 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,188 | 31% | 3,850 | 12% | 10,150 | 8% | 14,175 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,181 | 10% | 11,300 | 10% | 12,100 | 7% | 15,950 |
| Culver express | Church Av | 7 Av | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,181 | 51% | 2,300 | 41% | 2,900 | 30% | 3,930 |
| Fulton St local | Ralph Av | Rockaway Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,175 | 31% | 3,798 | 12% | 10,013 | 8% | 13,960 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,169 | 10% | 11,300 | 10% | 12,100 | 7% | 15,950 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,159 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,157 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,153 | 20% | 5,750 | 16% | 7,250 | 11% | 10,125 |
| 8 Av local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,150 | 18% | 6,246 | 15% | 7,876 | 11% | 10,863 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,144 | 9% | 12,960 | 8% | 13,920 | 6% | 18,864 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,141 | 11% | 10,600 | 9% | 12,100 | 7% | 15,950 |
| Culver local | Avenue P | Kings Hwy | 6:00 PM to 7:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,138 | 7% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Pelham local | St Lawrence Av | Parkchester | 8:00 AM to 9:00 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 1,133 | 7% | 16,500 | 7% | 16,500 | 5% | 21,750 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,128 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 7:15 AM to 8:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,110 | 6% | 18,000 | 6% | 19,800 | 4% | 26,100 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,099 | 14% | 7,600 | 12% | 8,800 | 9% | 11,600 |
| Sea Beach | Avenue U | Kings Hwy | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,095 | 10% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,095 | 17% | 6,500 | 14% | 7,700 | 11% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 1,077 | 11% | 9,400 | 10% | 11,000 | 7% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,057 | 9% | 12,400 | 8% | 14,000 | 6% | 18,120 |
| Pelham local | Elder Av | Morrison Av-Soundview | 8:15 AM to 9:15 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 1,054 | 7% | 15,200 | 7% | 15,400 | 5% | 20,300 |
| Brighton local | Neck Rd | Sheepshead Bay | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,047 | 11% | 9,280 | 9% | 11,200 | 7% | 14,496 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,029 | 16% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,026 | 9% | 10,840 | 8% | 12,600 | 6% | 16,308 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,021 | 15% | 6,900 | 12% | 8,700 | 8% | 12,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,018 | 11% | 9,280 | 9% | 11,200 | 7% | 14,496 |
| Fulton St local | Broadway Junction | Liberty Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,016 | 26% | 3,850 | 10% | 10,150 | 7% | 14,175 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,007 | 13% | 8,050 | 10% | 10,150 | 7% | 14,175 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 997 | 9% | 10,850 | 8% | 13,050 | 5% | 18,225 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 8:15 AM to 9:15 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 996 | 7% | 15,200 | 6% | 15,400 | 5% | 20,300 |
| 8 Av local | 145 St | 135 St | 4:30 PM to 5:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 995 | 10% | 9,696 | 8% | 12,226 | 6% | 16,938 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 973 | 25% | 3,850 | 10% | 10,150 | 7% | 14,175 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 972 | 9% | 10,300 | 8% | 12,100 | 6% | 15,950 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 968 | 18% | 5,520 | 14% | 6,960 | 10% | 9,432 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 949 | 28% | 3,450 | 22% | 4,350 | 16% | 5,895 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 949 | 15% | 6,246 | 12% | 7,876 | 9% | 10,863 |
| Nassau St | Fulton St | Broad St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 940 | 8% | 11,480 | 7% | 12,760 | 5% | 17,292 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 938 | 41% | 2,300 | 32% | 2,900 | 24% | 3,930 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 933 | 7% | 12,500 | 6% | 14,500 | 5% | 20,250 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 922 | 9% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 921 | 6% | 16,200 | 5% | 17,400 | 4% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 915 | 11% | 8,050 | 9% | 10,150 | 7% | 13,755 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 902 | 33% | 2,750 | 12% | 7,250 | 9% | 10,125 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 896 | 12% | 7,600 | 10% | 8,800 | 8% | 11,600 |
| Nassau St | Broad St | Fulton St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 887 | 8% | 11,480 | 7% | 12,760 | 5% | 17,292 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 872 | 15% | 5,750 | 12% | 7,250 | 9% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 866 | 10% | 8,800 | 9% | 9,900 | 7% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 861 | 9% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 846 | 15% | 5,750 | 12% | 7,250 | 8% | 10,125 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 833 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 822 | 12% | 6,900 | 9% | 8,700 | 7% | 12,150 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 820 | 30% | 2,698 | 12% | 7,113 | 8% | 9,910 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 817 | 22% | 3,798 | 8% | 10,013 | 6% | 13,960 |
| 8 Av local | 145 St | 155 St | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 807 | 13% | 6,246 | 10% | 7,876 | 7% | 10,863 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 7:00 AM to 8:00 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 807 | 8% | 10,000 | 7% | 11,000 | 6% | 14,500 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 4:45 AM to 5:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 801 | 23% | 3,500 | 10% | 7,700 | 8% | 10,150 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 792 | 29% | 2,698 | 11% | 7,113 | 8% | 9,910 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 791 | 7% | 11,300 | 7% | 12,100 | 5% | 15,950 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 786 | 5% | 16,700 | 4% | 18,700 | 3% | 24,650 |
| Dyre Av | Gun Hill Rd | Baychester Av | 5:30 PM to 6:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 779 | 12% | 6,500 | 10% | 7,700 | 8% | 10,150 |
| Fulton St local | Shepherd Av | Euclid Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 766 | 20% | 3,798 | 8% | 10,013 | 5% | 13,960 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 762 | 8% | 9,400 | 7% | 11,000 | 5% | 14,500 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 752 | 11% | 6,900 | 9% | 8,700 | 6% | 12,150 |
| Culver express | 7 Av | Church Av | 5:15 PM to 6:15 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 742 | 32% | 2,300 | 26% | 2,900 | 19% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 735 | 9% | 8,050 | 7% | 10,150 | 5% | 13,755 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 733 | 6% | 12,500 | 5% | 14,500 | 4% | 19,650 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 725 | 8% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Sea Beach | Avenue U | 86 St | 4:15 PM to 5:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 718 | 7% | 10,840 | 6% | 12,600 | 4% | 16,308 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:30 AM to 8:30 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 717 | 7% | 10,000 | 7% | 11,000 | 5% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 712 | 4% | 16,500 | 4% | 16,500 | 3% | 21,750 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 712 | 9% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 689 | 20% | 3,450 | 16% | 4,350 | 12% | 5,895 |
| Sea Beach | 86 St | Avenue U | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 683 | 7% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 6:30 AM to 7:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 680 | 10% | 6,900 | 8% | 8,700 | 6% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 679 | 10% | 6,900 | 8% | 8,700 | 6% | 12,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 7:00 AM to 8:00 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 9.0 | 670 | 6% | 10,850 | 5% | 13,050 | 4% | 17,685 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 654 | 6% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 644 | 5% | 12,500 | 4% | 14,500 | 3% | 19,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 638 | 6% | 10,300 | 5% | 12,100 | 4% | 15,950 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:30 AM to 8:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 625 | 8% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:45 PM to 5:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 619 | 6% | 10,000 | 6% | 11,000 | 4% | 14,500 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 610 | 9% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 6:30 AM to 7:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 604 | 9% | 6,900 | 7% | 8,700 | 5% | 12,150 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 5:15 PM to 6:15 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 595 | 3% | 19,800 | 3% | 19,800 | 2% | 26,100 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 595 | 10% | 6,246 | 8% | 7,876 | 5% | 10,863 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 589 | 4% | 13,600 | 4% | 15,400 | 3% | 20,300 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 587 | 10% | 5,750 | 8% | 7,250 | 6% | 10,125 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:15 PM to 5:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 572 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 561 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 556 | 6% | 10,000 | 5% | 11,000 | 4% | 14,500 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 553 | 6% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 539 | 7% | 8,000 | 5% | 9,800 | 4% | 12,684 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 532 | 23% | 2,300 | 18% | 2,900 | 14% | 3,930 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 531 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 521 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 517 | 7% | 7,360 | 6% | 9,280 | 4% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 5:30 PM to 6:30 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 512 | 5% | 11,300 | 4% | 12,100 | 3% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 511 | 5% | 9,400 | 5% | 11,000 | 4% | 14,500 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 510 | 6% | 8,050 | 5% | 10,150 | 4% | 13,755 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 493 | 7% | 6,900 | 6% | 8,700 | 4% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 483 | 5% | 9,280 | 4% | 11,200 | 3% | 14,496 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 480 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 471 | 6% | 7,360 | 5% | 9,280 | 4% | 12,576 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 465 | 7% | 6,500 | 6% | 7,700 | 5% | 10,150 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 5:45 PM to 6:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 462 | 28% | 1,680 | 22% | 2,100 | 17% | 2,718 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 461 | 5% | 10,000 | 4% | 11,000 | 3% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 6:30 AM to 7:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 449 | 7% | 6,900 | 5% | 8,700 | 4% | 12,150 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 437 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 420 | 5% | 8,050 | 4% | 10,150 | 3% | 13,755 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 417 | 25% | 1,680 | 20% | 2,100 | 15% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 416 | 25% | 1,680 | 20% | 2,100 | 15% | 2,718 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 405 | 24% | 1,680 | 19% | 2,100 | 15% | 2,718 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 402 | 17% | 2,300 | 14% | 2,900 | 10% | 3,930 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 385 | 5% | 7,600 | 4% | 8,800 | 3% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 371 | 5% | 6,900 | 4% | 8,700 | 3% | 12,150 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 361 | 21% | 1,680 | 17% | 2,100 | 13% | 2,718 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 8:00 AM to 9:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 347 | 4% | 8,000 | 4% | 9,800 | 3% | 12,684 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 5:45 PM to 6:45 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 325 | 3% | 11,300 | 3% | 12,100 | 2% | 15,950 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 278 | 3% | 10,000 | 3% | 11,000 | 2% | 14,500 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 8:15 AM to 9:15 AM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 253 | 3% | 9,200 | 2% | 11,600 | 2% | 15,720 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 5:30 PM to 6:30 PM | 2 ![5](/src/mta_od_data/bullets/5.svg) | 2.0 | 222 | 12% | 1,800 | 10% | 2,200 | 8% | 2,900 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 222 | 4% | 5,175 | 3% | 6,525 | 2% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 218 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 143 | 3% | 5,175 | 2% | 6,525 | 2% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:45 PM to 5:45 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 2 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 120 | 3% | 4,600 | 2% | 5,800 | 1% | 8,100 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 7:00 AM to 8:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 119 | 2% | 6,325 | 1% | 7,975 | 1% | 11,138 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 85 | 1% | 5,750 | 1% | 7,250 | 1% | 10,125 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 82 | 2% | 5,175 | 1% | 6,525 | 1% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 61 | 1% | 5,175 | 1% | 6,525 | 1% | 9,112 |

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
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,200 | 77% | 19,720 | 77% | 19,720 | 57% | 26,724 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 15,936 | 76% | 20,880 | 76% | 20,880 | 56% | 28,296 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,353 | 88% | 8,360 | 76% | 9,680 | 58% | 12,760 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 13,695 | 83% | 16,500 | 73% | 18,700 | 56% | 24,650 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 6,181 | 86% | 7,150 | 73% | 8,470 | 55% | 11,165 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,880 | 82% | 8,360 | 71% | 9,680 | 54% | 12,760 |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 13,936 | 71% | 19,720 | 71% | 19,720 | 52% | 26,724 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 26,620 | 74% | 36,100 | 71% | 37,700 | 52% | 51,090 |
| Crosstown | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,530 | 88% | 4,025 | 70% | 5,075 | 50% | 7,088 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 16,718 | 69% | 24,360 | 69% | 24,360 | 51% | 33,012 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 15,807 | 68% | 23,200 | 68% | 23,200 | 50% | 31,440 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 25,395 | 70% | 36,100 | 67% | 37,700 | 50% | 51,090 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 25,318 | 70% | 36,100 | 67% | 37,700 | 50% | 51,090 |
| Crosstown | Court Sq | 21 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,395 | 84% | 4,025 | 67% | 5,075 | 48% | 7,088 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 15,636 | 64% | 24,360 | 64% | 24,360 | 47% | 33,012 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 16,220 | 68% | 23,900 | 64% | 25,300 | 49% | 33,350 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,084 | 138% | 4,400 | 63% | 9,680 | 48% | 12,760 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 10,906 | 67% | 16,200 | 63% | 17,400 | 46% | 23,580 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,137 | 78% | 4,025 | 62% | 5,075 | 44% | 7,088 |
| Crosstown | Greenpoint Av | Nassau Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,566 | 78% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Crosstown | Broadway | Metropolitan Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,114 | 77% | 4,025 | 61% | 5,075 | 44% | 7,088 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 12,772 | 68% | 18,800 | 61% | 20,900 | 46% | 27,550 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,096 | 77% | 4,025 | 61% | 5,075 | 44% | 7,088 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,882 | 70% | 8,360 | 61% | 9,680 | 46% | 12,760 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,069 | 76% | 4,025 | 60% | 5,075 | 43% | 7,088 |
| Crosstown | Metropolitan Av | Nassau Av | 5:15 PM to 6:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 2,630 | 76% | 3,450 | 60% | 4,350 | 43% | 6,075 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,811 | 132% | 4,400 | 60% | 9,680 | 46% | 12,760 |
| Crosstown | Greenpoint Av | 21 St | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,045 | 76% | 4,025 | 60% | 5,075 | 43% | 7,088 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,029 | 75% | 4,025 | 60% | 5,075 | 43% | 7,088 |
| Crosstown | Nassau Av | Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,461 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,954 | 64% | 20,100 | 59% | 22,000 | 45% | 29,000 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 12,932 | 64% | 20,100 | 59% | 22,000 | 45% | 29,000 |
| Crosstown | Flushing Av | Broadway | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,978 | 74% | 4,025 | 59% | 5,075 | 42% | 7,088 |
| Flushing express | 61 St-Woodside | Junction Blvd | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,009 | 64% | 11,000 | 58% | 12,100 | 44% | 15,950 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,734 | 64% | 20,000 | 58% | 22,000 | 44% | 29,000 |
| Crosstown | Nassau Av | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,936 | 73% | 4,025 | 58% | 5,075 | 41% | 7,088 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 10,479 | 58% | 18,150 | 58% | 18,150 | 44% | 23,925 |
| Crosstown | 21 St | Court Sq | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,338 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 11,121 | 57% | 19,360 | 57% | 19,360 | 44% | 25,520 |
| Canarsie | Bedford Av | Lorimer St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 11,259 | 57% | 19,720 | 57% | 19,720 | 42% | 26,724 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 5,618 | 64% | 8,800 | 57% | 9,900 | 43% | 13,050 |
| Crosstown | Metropolitan Av | Broadway | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,876 | 71% | 4,025 | 57% | 5,075 | 41% | 7,088 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 5,606 | 64% | 8,800 | 57% | 9,900 | 43% | 13,050 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 20,527 | 60% | 34,250 | 57% | 36,250 | 42% | 49,125 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,873 | 71% | 4,025 | 57% | 5,075 | 41% | 7,088 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,821 | 61% | 16,200 | 56% | 17,400 | 42% | 23,580 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,847 | 71% | 4,025 | 56% | 5,075 | 40% | 7,088 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 20,229 | 59% | 34,250 | 56% | 36,250 | 41% | 49,125 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,714 | 122% | 3,850 | 56% | 8,470 | 42% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 10,081 | 56% | 18,150 | 56% | 18,150 | 42% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 10,081 | 56% | 18,150 | 56% | 18,150 | 42% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 4:15 PM to 5:15 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 12,661 | 55% | 22,990 | 55% | 22,990 | 42% | 30,305 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,190 | 69% | 4,600 | 55% | 5,800 | 39% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,852 | 56% | 13,900 | 55% | 14,300 | 42% | 18,850 |
| Lexington Av express | Grand Central-42 St | 59 St | 5:15 PM to 6:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 13,287 | 59% | 22,600 | 55% | 24,200 | 42% | 31,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,288 | 120% | 4,400 | 55% | 9,680 | 41% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,624 | 120% | 3,850 | 55% | 8,470 | 41% | 11,165 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,396 | 62% | 13,520 | 55% | 15,400 | 42% | 19,932 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,156 | 69% | 4,600 | 54% | 5,800 | 39% | 8,100 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,752 | 61% | 17,600 | 54% | 19,800 | 41% | 26,100 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,883 | 64% | 20,120 | 54% | 23,800 | 42% | 30,804 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,571 | 119% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 4:00 PM to 5:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 17,204 | 60% | 28,700 | 54% | 31,900 | 40% | 43,230 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 12,429 | 58% | 21,400 | 54% | 23,100 | 41% | 30,450 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,880 | 118% | 5,000 | 53% | 11,000 | 41% | 14,500 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,747 | 58% | 20,100 | 53% | 22,000 | 41% | 29,000 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 14,684 | 55% | 26,500 | 53% | 27,500 | 41% | 36,250 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 5,865 | 59% | 10,000 | 53% | 11,000 | 40% | 14,500 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,615 | 55% | 13,900 | 53% | 14,300 | 40% | 18,850 |
| Canarsie | Lorimer St | Bedford Av | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 12,341 | 53% | 23,200 | 53% | 23,200 | 39% | 31,440 |
| Flushing local | 61 St-Woodside | 69 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,141 | 61% | 8,360 | 53% | 9,680 | 40% | 12,760 |
| Flushing local | 69 St | 74 St-Broadway | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,141 | 61% | 8,360 | 53% | 9,680 | 40% | 12,760 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,143 | 67% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,126 | 117% | 4,400 | 53% | 9,680 | 40% | 12,760 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 12,202 | 57% | 21,400 | 53% | 23,100 | 40% | 30,450 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,102 | 66% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,616 | 61% | 10,840 | 53% | 12,600 | 41% | 16,308 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,483 | 62% | 20,120 | 52% | 23,800 | 41% | 30,804 |
| Broadway express | 14 St-Union Sq | Canal St | 5:00 PM to 6:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 11,739 | 63% | 18,560 | 52% | 22,400 | 40% | 28,992 |
| Lexington Av local | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,181 | 59% | 8,800 | 52% | 9,900 | 40% | 13,050 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 6:00 PM to 7:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 9,200 | 60% | 15,300 | 52% | 17,600 | 40% | 23,200 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,050 | 115% | 4,400 | 52% | 9,680 | 40% | 12,760 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 11,683 | 63% | 18,560 | 52% | 22,400 | 40% | 28,992 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,020 | 66% | 4,600 | 52% | 5,800 | 37% | 8,100 |
| 53 St | Court Sq-23 St | Queens Plaza | 4:00 PM to 5:00 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) 11 ![E](/src/mta_od_data/bullets/E.svg) | 23.0 | 17,340 | 57% | 30,550 | 52% | 33,350 | 38% | 45,195 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,016 | 60% | 8,360 | 52% | 9,680 | 39% | 12,760 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 8:00 AM to 9:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 13,091 | 55% | 23,900 | 52% | 25,300 | 39% | 33,350 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,201 | 52% | 19,720 | 52% | 19,720 | 38% | 26,724 |
| 4 Av express | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 10,815 | 63% | 17,280 | 51% | 21,000 | 40% | 27,180 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,947 | 55% | 16,200 | 51% | 17,400 | 38% | 23,580 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,194 | 60% | 11,960 | 51% | 14,000 | 40% | 18,120 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 12,461 | 62% | 20,130 | 51% | 24,250 | 38% | 32,721 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,630 | 113% | 5,000 | 51% | 11,000 | 39% | 14,500 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,419 | 59% | 12,500 | 51% | 14,500 | 37% | 20,250 |
| Broadway-7 Av express | Chambers St | 14 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 10,689 | 57% | 18,800 | 51% | 20,900 | 39% | 27,550 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,058 | 57% | 8,800 | 51% | 9,900 | 39% | 13,050 |
| Lexington Av express | 86 St | 59 St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,474 | 53% | 25,200 | 51% | 26,400 | 39% | 34,800 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,141 | 64% | 6,440 | 51% | 8,120 | 38% | 11,004 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,610 | 112% | 5,000 | 51% | 11,000 | 39% | 14,500 |
| Lexington Av express | 86 St | 125 St | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,649 | 56% | 18,900 | 51% | 20,900 | 39% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,315 | 112% | 3,850 | 51% | 8,470 | 39% | 11,165 |
| Flushing local | 69 St | 61 St-Woodside | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,287 | 111% | 3,850 | 51% | 8,470 | 38% | 11,165 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,113 | 111% | 5,500 | 51% | 12,100 | 38% | 15,950 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,337 | 53% | 25,200 | 51% | 26,400 | 38% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 9,986 | 57% | 17,600 | 50% | 19,800 | 38% | 26,100 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,067 | 63% | 15,920 | 50% | 20,000 | 37% | 27,072 |
| Culver express | 7 Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 727 | 63% | 1,150 | 50% | 1,450 | 37% | 1,965 |
| Flushing local | 74 St-Broadway | 69 St | 4:45 AM to 5:45 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,635 | 110% | 3,300 | 50% | 7,260 | 38% | 9,570 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,691 | 54% | 16,200 | 50% | 17,400 | 37% | 23,580 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 11,386 | 60% | 18,850 | 50% | 22,850 | 37% | 30,909 |
| Crosstown | Clinton-Washington Avs | Fulton St | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,249 | 60% | 5,425 | 50% | 6,525 | 36% | 9,112 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 11,347 | 60% | 18,850 | 50% | 22,850 | 37% | 30,909 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,587 | 62% | 7,360 | 49% | 9,280 | 36% | 12,576 |
| Fulton St express | Nostrand Av | Utica Av | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,725 | 62% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| Lexington Av express | 59 St | Grand Central-42 St | 5:30 PM to 6:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 9,761 | 55% | 17,600 | 49% | 19,800 | 37% | 26,100 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 11,848 | 57% | 20,790 | 49% | 24,070 | 36% | 32,619 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,573 | 108% | 3,300 | 49% | 7,260 | 37% | 9,570 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,870 | 57% | 11,960 | 49% | 14,000 | 38% | 18,120 |
| Brighton express | Church Av | Prospect Park | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 5,689 | 62% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,294 | 57% | 7,600 | 49% | 8,800 | 37% | 11,600 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,191 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,357 | 59% | 10,850 | 49% | 13,050 | 35% | 18,225 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,526 | 107% | 3,300 | 49% | 7,260 | 37% | 9,570 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 14,385 | 51% | 27,996 | 49% | 29,626 | 35% | 41,238 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,286 | 59% | 17,330 | 48% | 21,350 | 36% | 28,671 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 11,465 | 56% | 20,596 | 48% | 23,826 | 35% | 33,138 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,483 | 106% | 3,300 | 48% | 7,260 | 36% | 9,570 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,624 | 58% | 20,130 | 48% | 24,250 | 36% | 32,721 |
| Canarsie | Graham Av | Lorimer St | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 7,216 | 50% | 14,440 | 48% | 15,080 | 35% | 20,436 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 526 | 105% | 500 | 48% | 1,100 | 36% | 1,450 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,523 | 60% | 9,200 | 48% | 11,600 | 34% | 16,200 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 7,566 | 53% | 14,350 | 47% | 15,950 | 35% | 21,615 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 11,408 | 55% | 20,790 | 47% | 24,070 | 35% | 32,619 |
| Broadway-7 Av local | 72 St | 79 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,205 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| Crosstown | Classon Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,085 | 57% | 5,425 | 47% | 6,525 | 34% | 9,112 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 3:15 PM to 4:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,714 | 104% | 5,500 | 47% | 12,100 | 36% | 15,950 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 11,424 | 57% | 20,040 | 47% | 24,200 | 35% | 32,508 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,476 | 60% | 9,200 | 47% | 11,600 | 34% | 16,200 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,267 | 54% | 13,520 | 47% | 15,400 | 36% | 19,932 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:45 PM to 6:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 17,101 | 50% | 34,250 | 47% | 36,250 | 35% | 49,125 |
| Fulton St express | Utica Av | Nostrand Av | 6:30 AM to 7:30 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,821 | 55% | 12,500 | 47% | 14,500 | 34% | 20,250 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 6:00 PM to 7:00 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,179 | 50% | 16,200 | 47% | 17,400 | 35% | 23,580 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,009 | 58% | 17,330 | 47% | 21,350 | 35% | 28,671 |
| Broadway-7 Av express | 72 St | 96 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 9,795 | 52% | 18,800 | 47% | 20,900 | 36% | 27,550 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,890 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,711 | 59% | 4,600 | 47% | 5,800 | 33% | 8,100 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,973 | 58% | 17,330 | 47% | 21,350 | 35% | 28,671 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 6,162 | 49% | 12,600 | 47% | 13,200 | 35% | 17,400 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,105 | 103% | 4,000 | 47% | 8,800 | 35% | 11,600 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 9,734 | 52% | 18,800 | 47% | 20,900 | 35% | 27,550 |
| Brighton express | Prospect Park | Church Av | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,714 | 59% | 8,050 | 46% | 10,150 | 33% | 14,175 |
| Broadway express | Canal St | 14 St-Union Sq | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 11,036 | 55% | 20,120 | 46% | 23,800 | 36% | 30,804 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 9,680 | 46% | 20,880 | 46% | 20,880 | 34% | 28,296 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,626 | 48% | 13,900 | 46% | 14,300 | 35% | 18,850 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,835 | 56% | 10,400 | 46% | 12,600 | 36% | 16,308 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,760 | 58% | 6,440 | 46% | 8,120 | 34% | 11,004 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 10,177 | 46% | 22,000 | 46% | 22,000 | 35% | 29,000 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,665 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 13,632 | 50% | 27,187 | 46% | 29,488 | 33% | 41,023 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 11,184 | 56% | 20,040 | 46% | 24,200 | 34% | 32,508 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,345 | 58% | 4,025 | 46% | 5,075 | 33% | 7,088 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,344 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,147 | 55% | 9,280 | 46% | 11,200 | 36% | 14,496 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 643 | 89% | 720 | 46% | 1,400 | 35% | 1,812 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,308 | 58% | 9,200 | 46% | 11,600 | 33% | 16,200 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,291 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,295 | 58% | 9,200 | 46% | 11,600 | 33% | 16,200 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,844 | 54% | 20,120 | 46% | 23,800 | 35% | 30,804 |
| 8 Av express | 125 St | 145 St | 5:45 PM to 6:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,621 | 57% | 8,050 | 46% | 10,150 | 33% | 14,175 |
| Canarsie | Grand St | Graham Av | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 6,837 | 47% | 14,440 | 45% | 15,080 | 33% | 20,436 |
| 4 Av express | 59 St | 36 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,340 | 51% | 12,400 | 45% | 14,000 | 35% | 18,120 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 5:30 PM to 6:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,593 | 57% | 8,050 | 45% | 10,150 | 32% | 14,175 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 13,401 | 48% | 27,996 | 45% | 29,626 | 32% | 41,238 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,439 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,835 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,370 | 51% | 22,446 | 45% | 25,276 | 32% | 35,163 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 3,457 | 53% | 6,500 | 45% | 7,700 | 34% | 10,150 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,937 | 99% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Canarsie | Grand St | Montrose Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,821 | 45% | 19,720 | 45% | 19,720 | 33% | 26,724 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 8,882 | 55% | 16,180 | 45% | 19,900 | 33% | 26,646 |
| Broadway-7 Av local | 79 St | 86 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,905 | 98% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Fulton St express | Utica Av | Broadway Junction | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,806 | 54% | 10,850 | 44% | 13,050 | 32% | 18,225 |
| 8 Av express | 34 St-Penn Station | 14 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,152 | 56% | 9,200 | 44% | 11,600 | 32% | 16,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 8,594 | 44% | 19,360 | 44% | 19,360 | 34% | 25,520 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,073 | 49% | 14,350 | 44% | 15,950 | 33% | 21,615 |
| Lexington Av local | 59 St | 51 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,779 | 44% | 19,800 | 44% | 19,800 | 34% | 26,100 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 4:30 AM to 5:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 487 | 97% | 500 | 44% | 1,100 | 34% | 1,450 |
| Canarsie | Montrose Av | Grand St | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,653 | 44% | 17,400 | 44% | 17,400 | 32% | 23,580 |
| 8 Av express | 168 St | 145 St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,701 | 53% | 10,850 | 44% | 13,050 | 31% | 18,225 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 480 | 96% | 500 | 44% | 1,100 | 33% | 1,450 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:00 AM to 9:00 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,162 | 44% | 18,700 | 44% | 18,700 | 33% | 24,650 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,840 | 51% | 7,600 | 44% | 8,800 | 33% | 11,600 |
| Brighton express | Newkirk Plaza | Church Av | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 5,058 | 55% | 9,200 | 44% | 11,600 | 31% | 16,200 |
| 53 St | 7 Av | 5 Av/53 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 8,204 | 45% | 18,050 | 44% | 18,850 | 32% | 25,545 |
| Broadway-7 Av express | 14 St | Chambers St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 9,531 | 47% | 20,100 | 43% | 22,000 | 33% | 29,000 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,218 | 95% | 5,500 | 43% | 12,100 | 33% | 15,950 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,868 | 50% | 21,710 | 43% | 25,230 | 32% | 34,191 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 11,448 | 49% | 23,487 | 43% | 26,588 | 31% | 36,973 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,207 | 95% | 5,500 | 43% | 12,100 | 33% | 15,950 |
| Culver express | Church Av | 7 Av | 7:30 AM to 8:30 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 624 | 54% | 1,150 | 43% | 1,450 | 32% | 1,965 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,212 | 53% | 8,000 | 43% | 9,800 | 33% | 12,684 |
| 53 St | 5 Av/53 St | 7 Av | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 8,684 | 44% | 19,900 | 43% | 20,300 | 32% | 27,510 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 8,528 | 53% | 16,050 | 43% | 19,950 | 32% | 26,859 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 9,827 | 43% | 22,990 | 43% | 22,990 | 32% | 30,305 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,907 | 48% | 22,640 | 43% | 25,520 | 32% | 34,584 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,974 | 50% | 11,960 | 43% | 14,000 | 33% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,618 | 45% | 12,600 | 43% | 13,200 | 32% | 17,400 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 8:30 AM to 9:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,766 | 51% | 9,280 | 43% | 11,200 | 33% | 14,496 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,850 | 112% | 1,650 | 43% | 4,350 | 31% | 5,895 |
| Lexington Av local | 68 St-Hunter College | 77 St | 6:00 AM to 7:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 2,804 | 93% | 3,000 | 42% | 6,600 | 32% | 8,700 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,442 | 53% | 6,440 | 42% | 8,120 | 31% | 11,004 |
| Jerome Av local | 167 St | 170 St | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 4,186 | 93% | 4,500 | 42% | 9,900 | 32% | 13,050 |
| Fulton St express | Broadway Junction | Utica Av | 6:30 AM to 7:30 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 6,724 | 47% | 14,350 | 42% | 15,950 | 30% | 22,275 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,721 | 47% | 14,350 | 42% | 15,950 | 31% | 21,615 |
| Canarsie | Montrose Av | Morgan Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,308 | 42% | 19,720 | 42% | 19,720 | 31% | 26,724 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,044 | 43% | 27,800 | 42% | 28,600 | 32% | 37,700 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 9,600 | 52% | 18,480 | 42% | 22,800 | 31% | 30,696 |
| Broadway-7 Av local | 86 St | 96 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,626 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 8,761 | 42% | 20,900 | 42% | 20,900 | 32% | 27,550 |
| Lexington Av local | Grand Central-42 St | 33 St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 8,745 | 42% | 20,900 | 42% | 20,900 | 32% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 6,669 | 46% | 14,350 | 42% | 15,950 | 31% | 21,615 |
| Brighton express | Church Av | Newkirk Plaza | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,239 | 53% | 8,050 | 42% | 10,150 | 30% | 14,175 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:00 PM to 5:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 7,349 | 48% | 15,300 | 42% | 17,600 | 32% | 23,200 |
| Canarsie | Morgan Av | Montrose Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 7,750 | 42% | 18,560 | 42% | 18,560 | 31% | 25,152 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,407 | 42% | 15,200 | 42% | 15,400 | 32% | 20,300 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,084 | 50% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,104 | 47% | 8,800 | 41% | 9,900 | 31% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 4:30 PM to 5:30 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 10,533 | 41% | 25,410 | 41% | 25,410 | 31% | 33,495 |
| Jamaica local | Hewes St | Marcy Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,322 | 50% | 8,680 | 41% | 10,440 | 31% | 14,148 |
| 8 Av express | Chambers St | Canal St | 5:30 PM to 6:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,181 | 52% | 8,050 | 41% | 10,150 | 29% | 14,175 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,437 | 43% | 12,600 | 41% | 13,200 | 31% | 17,400 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 9,791 | 49% | 20,120 | 41% | 23,800 | 32% | 30,804 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 8:30 AM to 9:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,617 | 48% | 7,600 | 41% | 8,800 | 31% | 11,600 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,428 | 46% | 22,640 | 41% | 25,520 | 30% | 34,584 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,884 | 49% | 20,130 | 41% | 24,250 | 30% | 32,721 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,363 | 51% | 4,600 | 41% | 5,800 | 29% | 8,100 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 4,479 | 46% | 9,700 | 41% | 11,000 | 31% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,455 | 45% | 14,350 | 40% | 15,950 | 30% | 21,615 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,326 | 46% | 22,640 | 40% | 25,520 | 30% | 34,584 |
| Canarsie | Jefferson St | Morgan Av | 6:45 AM to 7:45 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,565 | 41% | 15,920 | 40% | 16,240 | 30% | 22,008 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,600 | 50% | 17,330 | 40% | 21,350 | 30% | 28,671 |
| Jerome Av local | 170 St | 167 St | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,870 | 43% | 11,300 | 40% | 12,100 | 31% | 15,950 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 10,904 | 47% | 23,340 | 40% | 27,100 | 30% | 36,558 |
| Flushing express | Junction Blvd | 74 St-Broadway | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 6,312 | 41% | 15,290 | 40% | 15,730 | 30% | 20,735 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,654 | 51% | 9,200 | 40% | 11,600 | 29% | 16,200 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,278 | 41% | 17,560 | 40% | 18,200 | 31% | 23,556 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,389 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,166 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| 8 Av express | 145 St | 168 St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,611 | 50% | 9,200 | 40% | 11,600 | 28% | 16,200 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,149 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| Brighton local | Parkside Av | Prospect Park | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,440 | 48% | 9,280 | 40% | 11,200 | 31% | 14,496 |
| Canarsie | Morgan Av | Jefferson St | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,436 | 40% | 15,920 | 40% | 16,240 | 29% | 22,008 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,870 | 48% | 8,000 | 39% | 9,800 | 31% | 12,684 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,565 | 48% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,710 | 46% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| Lexington Av local | 33 St | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,918 | 39% | 17,600 | 39% | 17,600 | 30% | 23,200 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,300 | 49% | 6,720 | 39% | 8,400 | 30% | 10,872 |
| Jamaica local | Marcy Av | Hewes St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,186 | 49% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| Pelham express | Parkchester | Hunts Point Av | 5:30 AM to 6:30 AM | 2 ![6X](/src/mta_od_data/bullets/6X.svg) | 2.0 | 863 | 86% | 1,000 | 39% | 2,200 | 30% | 2,900 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,381 | 47% | 9,280 | 39% | 11,200 | 30% | 14,496 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,165 | 47% | 17,360 | 39% | 20,880 | 29% | 28,296 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,019 | 40% | 15,200 | 39% | 15,400 | 30% | 20,300 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,869 | 86% | 4,500 | 39% | 9,900 | 30% | 13,050 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,056 | 47% | 8,680 | 39% | 10,440 | 29% | 14,148 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 7,517 | 39% | 19,360 | 39% | 19,360 | 29% | 25,520 |
| 4 Av local | Union St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,061 | 47% | 10,850 | 39% | 13,050 | 29% | 17,685 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 4:30 AM to 5:30 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) 1 ![F](/src/mta_od_data/bullets/F.svg) | 2.0 | 1,123 | 102% | 1,100 | 39% | 2,900 | 29% | 3,930 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,384 | 39% | 16,500 | 39% | 16,500 | 29% | 21,750 |
| Jerome Av local | 170 St | Mt Eden Av | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 3,828 | 85% | 4,500 | 39% | 9,900 | 29% | 13,050 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,367 | 47% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 7,469 | 39% | 19,360 | 39% | 19,360 | 29% | 25,520 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 4:45 AM to 5:45 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,259 | 85% | 3,850 | 38% | 8,470 | 29% | 11,165 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,058 | 84% | 6,000 | 38% | 13,200 | 29% | 17,400 |
| Flushing express | Junction Blvd | Mets-Willets Point | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 4,633 | 42% | 11,000 | 38% | 12,100 | 29% | 15,950 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,015 | 48% | 6,246 | 38% | 7,876 | 28% | 10,863 |
| Canarsie | DeKalb Av | Jefferson St | 6:45 AM to 7:45 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,217 | 39% | 15,920 | 38% | 16,240 | 28% | 22,008 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,955 | 40% | 17,560 | 38% | 18,200 | 30% | 23,556 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 6,532 | 48% | 13,620 | 38% | 17,100 | 28% | 23,022 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 7:45 AM to 8:45 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,427 | 48% | 9,200 | 38% | 11,600 | 27% | 16,200 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,195 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,353 | 44% | 7,600 | 38% | 8,800 | 29% | 11,600 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 7,992 | 38% | 21,000 | 38% | 21,000 | 29% | 27,180 |
| 8 Av express | Canal St | Chambers St | 3:15 PM to 4:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,413 | 100% | 4,400 | 38% | 11,600 | 27% | 16,200 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,488 | 48% | 7,287 | 38% | 9,188 | 28% | 12,673 |
| Flushing local | 111 St | Mets-Willets Point | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,212 | 45% | 7,150 | 38% | 8,470 | 29% | 11,165 |
| Pelham express | Parkchester | Hunts Point Av | 5:45 AM to 6:45 AM | 3 ![6X](/src/mta_od_data/bullets/6X.svg) | 3.0 | 1,250 | 83% | 1,500 | 38% | 3,300 | 29% | 4,350 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,705 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,502 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| SAS Phase 1 | 86 St | 72 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,809 | 43% | 13,520 | 38% | 15,400 | 29% | 19,932 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,032 | 45% | 17,740 | 38% | 21,300 | 28% | 28,458 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,053 | 47% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,053 | 47% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,136 | 41% | 10,000 | 38% | 11,000 | 29% | 14,500 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,050 | 47% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,132 | 41% | 10,000 | 38% | 11,000 | 28% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 5:15 AM to 6:15 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,634 | 83% | 4,400 | 38% | 9,680 | 28% | 12,760 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,904 | 47% | 4,025 | 38% | 5,075 | 27% | 7,088 |
| Brighton local | Prospect Park | Parkside Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,194 | 45% | 9,280 | 37% | 11,200 | 29% | 14,496 |
| Culver local | Carroll St | Bergen St | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,142 | 43% | 18,950 | 37% | 21,750 | 27% | 29,715 |
| 4 Av local | Atlantic Av | Union St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,340 | 47% | 9,200 | 37% | 11,600 | 28% | 15,720 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 7,441 | 46% | 16,180 | 37% | 19,900 | 28% | 26,646 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 6:45 AM to 7:45 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,106 | 41% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| Jamaica local | Hewes St | Lorimer St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,030 | 47% | 6,440 | 37% | 8,120 | 28% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,693 | 42% | 8,800 | 37% | 9,900 | 28% | 13,050 |
| White Plains Rd local | Jackson Av | Prospect Av | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 3,692 | 43% | 8,500 | 37% | 9,900 | 28% | 13,050 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,644 | 46% | 8,000 | 37% | 9,800 | 29% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 3:30 PM to 4:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,485 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,071 | 81% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,883 | 81% | 6,000 | 37% | 13,200 | 28% | 17,400 |
| Sea Beach | 8 Av | 59 St | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,625 | 45% | 8,000 | 37% | 9,800 | 29% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,624 | 45% | 8,000 | 37% | 9,800 | 29% | 12,684 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,896 | 41% | 14,350 | 37% | 15,950 | 27% | 21,615 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 7:30 AM to 8:30 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,749 | 47% | 8,050 | 37% | 10,150 | 26% | 14,175 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 9,346 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 6:30 AM to 7:30 AM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,468 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:00 AM to 8:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,871 | 39% | 12,600 | 37% | 13,200 | 28% | 17,400 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,390 | 47% | 7,287 | 37% | 9,188 | 27% | 12,673 |
| Lexington Av local | 28 St | 23 St-Baruch College | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 6,896 | 37% | 18,700 | 37% | 18,700 | 28% | 24,650 |
| Canarsie | Jefferson St | DeKalb Av | 4:15 PM to 5:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,393 | 37% | 17,400 | 37% | 17,400 | 27% | 23,580 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,595 | 45% | 8,000 | 37% | 9,800 | 28% | 12,684 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,239 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,971 | 46% | 6,440 | 37% | 8,120 | 27% | 11,004 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:00 AM to 9:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,230 | 43% | 21,710 | 37% | 25,230 | 27% | 34,191 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 6,841 | 37% | 18,700 | 37% | 18,700 | 28% | 24,650 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,844 | 39% | 22,600 | 37% | 24,200 | 28% | 31,900 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,242 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 9,237 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,827 | 42% | 16,400 | 37% | 18,700 | 28% | 24,650 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,026 | 36% | 22,000 | 36% | 22,000 | 28% | 29,000 |
| Broadway-7 Av local | 79 St | 72 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,011 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 13,208 | 39% | 34,250 | 36% | 36,250 | 27% | 49,125 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,198 | 80% | 4,000 | 36% | 8,800 | 28% | 11,600 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,164 | 38% | 23,900 | 36% | 25,300 | 27% | 33,350 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 7,559 | 36% | 20,880 | 36% | 20,880 | 27% | 28,296 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:00 PM to 6:00 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,144 | 46% | 6,900 | 36% | 8,700 | 26% | 12,150 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 396 | 44% | 900 | 36% | 1,100 | 27% | 1,450 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,339 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,696 | 43% | 10,850 | 36% | 13,050 | 27% | 17,685 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 6,676 | 45% | 14,720 | 36% | 18,560 | 27% | 25,152 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,017 | 45% | 6,720 | 36% | 8,400 | 28% | 10,872 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 3:30 PM to 4:30 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 7,374 | 36% | 20,570 | 36% | 20,570 | 27% | 27,115 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,323 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| Culver express | Jay St-MetroTech | 7 Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 519 | 45% | 1,150 | 36% | 1,450 | 26% | 1,965 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,817 | 45% | 6,246 | 36% | 7,876 | 26% | 10,863 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,492 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| Brighton local | Church Av | Parkside Av | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,989 | 43% | 9,280 | 36% | 11,200 | 28% | 14,496 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,659 | 41% | 16,400 | 36% | 18,700 | 27% | 24,650 |
| Brighton express | Kings Hwy | Newkirk Plaza | 8:00 AM to 9:00 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,127 | 45% | 9,200 | 36% | 11,600 | 25% | 16,200 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 6:30 AM to 7:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,473 | 45% | 5,520 | 36% | 6,960 | 26% | 9,432 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,172 | 78% | 1,500 | 36% | 3,300 | 27% | 4,350 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,999 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 7:45 AM to 8:45 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 6,487 | 44% | 14,900 | 35% | 18,500 | 26% | 24,834 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 6,906 | 44% | 15,640 | 35% | 19,720 | 26% | 26,724 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,046 | 44% | 9,200 | 35% | 11,600 | 26% | 15,720 |
| Pelham express | Hunts Point Av | Parkchester | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,066 | 40% | 7,600 | 35% | 8,800 | 26% | 11,600 |
| Jamaica express | Myrtle Av | Marcy Av | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,211 | 44% | 2,760 | 35% | 3,480 | 26% | 4,716 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,879 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 8:45 AM to 9:45 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 8,777 | 39% | 22,446 | 35% | 25,276 | 25% | 35,163 |
| Astoria | Broadway | 36 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,275 | 35% | 21,000 | 35% | 21,000 | 27% | 27,180 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,092 | 76% | 8,000 | 35% | 17,600 | 26% | 23,200 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,390 | 42% | 8,000 | 35% | 9,800 | 27% | 12,684 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,465 | 39% | 16,400 | 35% | 18,700 | 26% | 24,650 |
| Jamaica local | Kosciuszko St | Myrtle Av | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,208 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Pelham local | Cypress Av | Brook Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,039 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 5:45 PM to 6:45 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 8,209 | 40% | 20,596 | 34% | 23,826 | 25% | 33,138 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,092 | 34% | 11,880 | 34% | 11,880 | 26% | 15,660 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,498 | 91% | 1,650 | 34% | 4,350 | 25% | 5,895 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,651 | 76% | 3,500 | 34% | 7,700 | 26% | 10,150 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,921 | 35% | 13,900 | 34% | 14,300 | 26% | 18,850 |
| 4 Av local | 45 St | 36 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,489 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,405 | 39% | 8,800 | 34% | 9,900 | 26% | 13,050 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,370 | 42% | 8,000 | 34% | 9,800 | 27% | 12,684 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:45 PM to 6:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 9,672 | 38% | 25,410 | 34% | 28,130 | 25% | 38,121 |
| White Plains Rd local | Prospect Av | Intervale Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,154 | 40% | 10,300 | 34% | 12,100 | 26% | 15,950 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 6,768 | 43% | 15,640 | 34% | 19,720 | 25% | 26,724 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,789 | 39% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,767 | 38% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,967 | 43% | 9,200 | 34% | 11,600 | 24% | 16,200 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,385 | 39% | 16,400 | 34% | 18,700 | 26% | 24,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 7:45 AM to 8:45 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,257 | 37% | 22,600 | 34% | 24,200 | 26% | 31,900 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,994 | 75% | 4,000 | 34% | 8,800 | 26% | 11,600 |
| Pelham local | Longwood Av | E 149 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,992 | 75% | 4,000 | 34% | 8,800 | 26% | 11,600 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,970 | 90% | 2,200 | 34% | 5,800 | 24% | 8,100 |
| Jamaica local | Flushing Av | Myrtle Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,754 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 23.0 | 11,308 | 37% | 30,550 | 34% | 33,350 | 25% | 45,195 |
| Jamaica local | Lorimer St | Flushing Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,747 | 43% | 6,440 | 34% | 8,120 | 25% | 11,004 |
| Brighton local | Parkside Av | Church Av | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,315 | 41% | 8,000 | 34% | 9,800 | 26% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,715 | 37% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,055 | 38% | 18,800 | 34% | 20,900 | 26% | 27,550 |
| 4 Av local | Union St | 4 Av-9 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,402 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Broadway-7 Av local | 28 St | 23 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,451 | 74% | 6,000 | 34% | 13,200 | 26% | 17,400 |
| 4 Av local | 36 St | 45 St | 4:30 PM to 5:30 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 3,418 | 42% | 8,050 | 34% | 10,150 | 25% | 13,755 |
| Fulton St express | Broadway Junction | Euclid Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,904 | 42% | 9,200 | 34% | 11,600 | 24% | 16,200 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,691 | 37% | 10,000 | 34% | 11,000 | 25% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,054 | 36% | 11,300 | 34% | 12,100 | 25% | 15,950 |
| Fulton St express | Euclid Av | Broadway Junction | 5:30 AM to 6:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,427 | 88% | 2,750 | 33% | 7,250 | 24% | 10,125 |
| SAS Phase 1 | 72 St | 86 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,668 | 39% | 11,960 | 33% | 14,000 | 26% | 18,120 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 8,421 | 35% | 23,900 | 33% | 25,300 | 25% | 33,350 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,261 | 41% | 8,000 | 33% | 9,800 | 26% | 12,684 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,824 | 39% | 12,500 | 33% | 14,500 | 25% | 19,650 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,700 | 42% | 6,440 | 33% | 8,120 | 25% | 11,004 |
| 4 Av local | Prospect Av | 4 Av-9 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,336 | 40% | 10,850 | 33% | 13,050 | 25% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,252 | 41% | 8,000 | 33% | 9,800 | 26% | 12,684 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,004 | 35% | 14,440 | 33% | 15,080 | 24% | 20,436 |
| 4 Av local | 4 Av-9 St | Union St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,328 | 40% | 10,850 | 33% | 13,050 | 24% | 17,685 |
| Astoria | 36 Av | Broadway | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,482 | 34% | 19,280 | 33% | 19,600 | 26% | 25,368 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,702 | 40% | 9,280 | 33% | 11,200 | 26% | 14,496 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,908 | 73% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,234 | 40% | 8,000 | 33% | 9,800 | 25% | 12,684 |
| White Plains Rd local | Intervale Av | Simpson St | 4:00 PM to 5:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,355 | 38% | 11,500 | 33% | 13,200 | 25% | 17,400 |
| Broadway-7 Av local | 86 St | 79 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,627 | 73% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,709 | 34% | 13,900 | 33% | 14,300 | 25% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,259 | 37% | 8,800 | 33% | 9,900 | 25% | 13,050 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,148 | 38% | 10,840 | 33% | 12,600 | 25% | 16,308 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 461 | 64% | 720 | 33% | 1,400 | 25% | 1,812 |
| Broadway-7 Av local | 23 St | 28 St | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 3,981 | 72% | 5,500 | 33% | 12,100 | 25% | 15,950 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 5:15 AM to 6:15 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,173 | 72% | 4,400 | 33% | 9,680 | 25% | 12,760 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,041 | 41% | 7,360 | 33% | 9,280 | 24% | 12,576 |
| 6 Av local | 14 St | 23 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,261 | 38% | 21,710 | 33% | 25,230 | 24% | 34,191 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,480 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,636 | 39% | 17,100 | 33% | 20,300 | 24% | 27,750 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,031 | 41% | 7,360 | 33% | 9,280 | 24% | 12,576 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,107 | 37% | 16,500 | 33% | 18,700 | 25% | 24,650 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,308 | 72% | 6,000 | 33% | 13,200 | 25% | 17,400 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 5,293 | 33% | 15,920 | 33% | 16,240 | 24% | 22,008 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,584 | 37% | 23,030 | 33% | 26,390 | 24% | 35,763 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 6,599 | 33% | 19,900 | 33% | 20,300 | 24% | 27,510 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 8,785 | 38% | 23,340 | 32% | 27,100 | 24% | 36,558 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 6,398 | 32% | 19,800 | 32% | 19,800 | 25% | 26,100 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,270 | 41% | 8,050 | 32% | 10,150 | 23% | 14,175 |
| Lexington Av local | 77 St | 86 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,667 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| Lexington Av local | 23 St-Baruch College | 28 St | 8:00 AM to 9:00 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 6,007 | 32% | 18,700 | 32% | 18,700 | 24% | 24,650 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,654 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| Jamaica express | Marcy Av | Myrtle Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,346 | 39% | 8,680 | 32% | 10,440 | 24% | 14,148 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,967 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| 4 Av local | Prospect Av | 25 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,687 | 40% | 9,200 | 32% | 11,600 | 23% | 15,720 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,010 | 37% | 21,710 | 32% | 25,230 | 23% | 34,191 |
| Culver local | Smith-9 Sts | Carroll St | 8:15 AM to 9:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,674 | 37% | 17,925 | 32% | 21,025 | 23% | 28,762 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,549 | 38% | 9,280 | 32% | 11,200 | 24% | 14,496 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,743 | 39% | 4,500 | 32% | 5,500 | 24% | 7,250 |
| Lexington Av local | 86 St | 96 St | 6:15 AM to 7:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,437 | 70% | 3,500 | 32% | 7,700 | 24% | 10,150 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,603 | 32% | 20,900 | 32% | 20,900 | 24% | 27,550 |
| Nassau St | Delancey St-Essex St | Bowery | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,662 | 37% | 10,000 | 32% | 11,600 | 23% | 15,720 |
| 53 St | 7 Av | 50 St | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,492 | 34% | 16,200 | 32% | 17,400 | 23% | 23,580 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,575 | 37% | 12,500 | 32% | 14,500 | 23% | 19,650 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,559 | 40% | 6,440 | 32% | 8,120 | 23% | 11,004 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,817 | 36% | 18,950 | 31% | 21,750 | 23% | 29,715 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,269 | 36% | 23,030 | 31% | 26,390 | 23% | 35,763 |
| Flushing express | Mets-Willets Point | Junction Blvd | 9:45 AM to 10:45 AM | 1 ![7X](/src/mta_od_data/bullets/7X.svg) | 1.0 | 378 | 69% | 550 | 31% | 1,210 | 24% | 1,595 |
| White Plains Rd local | Prospect Av | Jackson Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,437 | 35% | 9,700 | 31% | 11,000 | 24% | 14,500 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,898 | 39% | 7,360 | 31% | 9,280 | 23% | 12,576 |
| 8 Av express | 125 St | 145 St | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,058 | 61% | 5,040 | 31% | 9,800 | 24% | 12,684 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,527 | 39% | 6,440 | 31% | 8,120 | 23% | 11,004 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 4:30 PM to 5:30 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,765 | 31% | 15,200 | 31% | 15,400 | 23% | 20,300 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,123 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,426 | 34% | 18,800 | 31% | 20,900 | 23% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,379 | 34% | 10,000 | 31% | 11,000 | 23% | 14,500 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,226 | 81% | 2,750 | 31% | 7,250 | 23% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,038 | 35% | 8,800 | 31% | 9,900 | 23% | 13,050 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,065 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:45 AM to 8:45 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 4,818 | 32% | 15,290 | 31% | 15,730 | 23% | 20,735 |
| Nassau St | Bowery | Canal St | 8:30 AM to 9:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,197 | 37% | 8,680 | 31% | 10,440 | 23% | 14,148 |
| Jerome Av local | Burnside Av | 176 St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 4,043 | 32% | 12,600 | 31% | 13,200 | 23% | 17,400 |
| White Plains Rd local | Simpson St | Freeman St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,040 | 36% | 11,200 | 31% | 13,200 | 23% | 17,400 |
| Fulton St local | Nostrand Av | Franklin Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,774 | 81% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Dyre Av | Morris Park | E 180 St | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,017 | 37% | 5,400 | 31% | 6,600 | 23% | 8,700 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,713 | 35% | 16,400 | 31% | 18,700 | 23% | 24,650 |
| Jamaica local | Gates Av | Kosciuszko St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,186 | 37% | 8,680 | 31% | 10,440 | 23% | 14,148 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,348 | 36% | 6,500 | 30% | 7,700 | 23% | 10,150 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,825 | 38% | 7,360 | 30% | 9,280 | 22% | 12,576 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 1,324 | 80% | 1,650 | 30% | 4,350 | 22% | 6,075 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,678 | 67% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 9:00 AM to 10:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,468 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,386 | 80% | 5,500 | 30% | 14,500 | 22% | 19,650 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,988 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,257 | 32% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,981 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Jamaica local | Myrtle Av | Kosciuszko St | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,450 | 80% | 3,080 | 30% | 8,120 | 22% | 11,004 |
| 4 Av local | 25 St | 36 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,496 | 38% | 9,200 | 30% | 11,600 | 22% | 15,720 |
| 4 Av local | 25 St | Prospect Av | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,924 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,960 | 31% | 12,600 | 30% | 13,200 | 23% | 17,400 |
| Broadway-7 Av local | 96 St | 86 St | 6:45 AM to 7:45 AM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 3,625 | 32% | 11,300 | 30% | 12,100 | 23% | 15,950 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,964 | 38% | 13,146 | 30% | 16,576 | 22% | 23,013 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,947 | 66% | 6,000 | 30% | 13,200 | 23% | 17,400 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,197 | 32% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| 4 Av local | 53 St | 45 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,455 | 38% | 9,200 | 30% | 11,600 | 22% | 15,720 |
| Jerome Av local | Burnside Av | 183 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,273 | 33% | 10,000 | 30% | 11,000 | 23% | 14,500 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,887 | 33% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Canarsie | 14 St-Union Sq | 6 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 7,239 | 30% | 24,360 | 30% | 24,360 | 22% | 33,012 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,408 | 37% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Nostrand Av | Sterling St | President St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,527 | 34% | 16,400 | 30% | 18,700 | 22% | 24,650 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:15 AM to 6:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,240 | 57% | 2,160 | 30% | 4,200 | 23% | 5,436 |
| Broadway-7 Av local | 23 St | 18 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,876 | 65% | 6,000 | 29% | 13,200 | 22% | 17,400 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,283 | 37% | 14,296 | 29% | 18,026 | 21% | 25,038 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,694 | 77% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,259 | 35% | 9,280 | 29% | 11,200 | 22% | 14,496 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,850 | 36% | 8,000 | 29% | 9,800 | 22% | 12,684 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,558 | 34% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,950 | 77% | 3,850 | 29% | 10,150 | 21% | 14,175 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,434 | 33% | 16,400 | 29% | 18,700 | 22% | 24,650 |
| Brighton local | Church Av | Beverley Rd | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,254 | 35% | 9,280 | 29% | 11,200 | 22% | 14,496 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,743 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Queens Blvd local | 36 St | Queens Plaza | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 3.0 | 1,261 | 76% | 1,650 | 29% | 4,350 | 21% | 5,895 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 6,367 | 29% | 22,000 | 29% | 22,000 | 22% | 29,000 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 2,937 | 76% | 3,850 | 29% | 10,150 | 21% | 13,755 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,410 | 33% | 16,500 | 29% | 18,700 | 22% | 24,650 |
| 4 Av local | 45 St | 53 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,352 | 36% | 9,200 | 29% | 11,600 | 21% | 15,720 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,342 | 36% | 6,440 | 29% | 8,120 | 21% | 11,004 |
| White Plains Rd local | Freeman St | 174 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,806 | 34% | 11,200 | 29% | 13,200 | 22% | 17,400 |
| Lexington Av local | 96 St | 103 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 4,751 | 29% | 16,500 | 29% | 16,500 | 22% | 21,750 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,209 | 56% | 2,160 | 29% | 4,200 | 22% | 5,436 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,693 | 32% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Brighton local | Beverley Rd | Church Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,622 | 33% | 10,840 | 29% | 12,600 | 22% | 16,308 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,999 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Fulton St local | Ralph Av | Utica Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,663 | 76% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,208 | 35% | 9,280 | 29% | 11,200 | 22% | 14,496 |
| White Plains Rd local | Intervale Av | Prospect Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,144 | 32% | 9,700 | 29% | 11,000 | 22% | 14,500 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,647 | 32% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| 4 Av local | 36 St | 25 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,714 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,640 | 36% | 7,360 | 28% | 9,280 | 21% | 12,576 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 4,945 | 31% | 16,200 | 28% | 17,400 | 21% | 23,580 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,500 | 33% | 7,600 | 28% | 8,800 | 22% | 11,600 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,809 | 62% | 4,500 | 28% | 9,900 | 22% | 13,050 |
| Broadway-7 Av local | 18 St | 23 St | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 3,430 | 62% | 5,500 | 28% | 12,100 | 22% | 15,950 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,672 | 28% | 16,500 | 28% | 16,500 | 21% | 21,750 |
| Lexington Av local | 110 St | 103 St | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,173 | 62% | 3,500 | 28% | 7,700 | 21% | 10,150 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 6,208 | 35% | 17,880 | 28% | 22,040 | 21% | 29,868 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,675 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| Concourse local | 155 St | 145 St | 4:30 AM to 5:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 1,180 | 55% | 2,160 | 28% | 4,200 | 22% | 5,436 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 7 ![R](/src/mta_od_data/bullets/R.svg) | 14.0 | 5,133 | 35% | 14,490 | 28% | 18,270 | 21% | 24,759 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,465 | 32% | 7,600 | 28% | 8,800 | 21% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,244 | 35% | 9,200 | 28% | 11,600 | 20% | 16,200 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,121 | 34% | 9,280 | 28% | 11,200 | 22% | 14,496 |
| Lexington Av local | 103 St | 110 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 4,594 | 28% | 16,500 | 28% | 16,500 | 21% | 21,750 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,201 | 32% | 16,400 | 28% | 18,700 | 21% | 24,650 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,496 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,248 | 35% | 6,440 | 28% | 8,120 | 20% | 11,004 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:15 PM to 5:15 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 4,409 | 31% | 14,350 | 28% | 15,950 | 20% | 21,615 |
| 8 Av local | 81 St | 72 St | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,572 | 35% | 13,146 | 28% | 16,576 | 20% | 23,013 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,456 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,557 | 35% | 7,360 | 28% | 9,280 | 20% | 12,576 |
| 8 Av local | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 6,963 | 31% | 22,446 | 28% | 25,276 | 20% | 34,443 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 4:30 AM to 5:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 1,153 | 53% | 2,160 | 27% | 4,200 | 21% | 5,436 |
| Fulton St local | Rockaway Av | Ralph Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,591 | 72% | 2,200 | 27% | 5,800 | 20% | 8,100 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,417 | 31% | 17,600 | 27% | 19,800 | 21% | 26,100 |
| Jamaica local | Halsey St | Gates Av | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,856 | 33% | 8,680 | 27% | 10,440 | 20% | 14,148 |
| White Plains Rd local | Simpson St | Intervale Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,003 | 31% | 9,700 | 27% | 11,000 | 21% | 14,500 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 6,330 | 30% | 20,800 | 27% | 23,200 | 20% | 31,680 |
| 8 Av local | Canal St | Chambers St | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,147 | 34% | 6,246 | 27% | 7,876 | 20% | 10,863 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,197 | 60% | 2,000 | 27% | 4,400 | 21% | 5,800 |
| Concourse local | 145 St | 155 St | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,042 | 53% | 5,760 | 27% | 11,200 | 21% | 14,496 |
| Brighton local | Beverley Rd | Cortelyou Rd | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,656 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Broadway-7 Av local | 18 St | 14 St | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,874 | 60% | 6,500 | 27% | 14,300 | 21% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,575 | 28% | 12,600 | 27% | 13,200 | 21% | 17,400 |
| Lexington Av local | 125 St | 116 St | 5:00 AM to 6:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 1,786 | 60% | 3,000 | 27% | 6,600 | 21% | 8,700 |
| Culver local | Carroll St | Smith-9 Sts | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,682 | 31% | 18,375 | 27% | 21,025 | 20% | 28,702 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,128 | 34% | 6,246 | 27% | 7,876 | 20% | 10,863 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,040 | 31% | 16,400 | 27% | 18,700 | 20% | 24,650 |
| Sea Beach | New Utrecht Av | 18 Av | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,634 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,177 | 34% | 6,440 | 27% | 8,120 | 20% | 11,004 |
| Lexington Av local | 116 St | 110 St | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,062 | 59% | 3,500 | 27% | 7,700 | 20% | 10,150 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,414 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Queens Blvd local | Steinway St | 36 St | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,560 | 71% | 3,630 | 27% | 9,570 | 20% | 12,969 |
| Culver express | 7 Av | Church Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 388 | 34% | 1,150 | 27% | 1,450 | 20% | 1,965 |
| Nassau St | Canal St | Bowery | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,481 | 34% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,166 | 34% | 6,440 | 27% | 8,120 | 20% | 11,004 |
| Astoria | 30 Av | Broadway | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,588 | 27% | 21,000 | 27% | 21,000 | 21% | 27,180 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,673 | 29% | 30,200 | 27% | 32,600 | 20% | 42,900 |
| Broadway-7 Av local | 14 St | 18 St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,924 | 58% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,977 | 52% | 5,760 | 27% | 11,200 | 21% | 14,496 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,854 | 70% | 5,500 | 27% | 14,500 | 20% | 19,650 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,485 | 31% | 11,200 | 26% | 13,200 | 20% | 17,400 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,062 | 33% | 9,200 | 26% | 11,600 | 19% | 16,200 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,143 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 918 | 70% | 1,320 | 26% | 3,480 | 19% | 4,716 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 5:45 PM to 6:45 PM | 16 ![6](/src/mta_od_data/bullets/6.svg) | 16.0 | 4,643 | 26% | 17,600 | 26% | 17,600 | 20% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,610 | 30% | 8,800 | 26% | 9,900 | 20% | 13,050 |
| Nostrand Av | Winthrop St | Sterling St | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,218 | 30% | 17,600 | 26% | 19,800 | 20% | 26,100 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,722 | 30% | 18,950 | 26% | 21,750 | 19% | 29,715 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 5:30 PM to 6:30 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 4,903 | 26% | 18,700 | 26% | 18,700 | 20% | 24,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,659 | 69% | 3,850 | 26% | 10,150 | 19% | 14,175 |
| Flushing local | 111 St | 103 St-Corona Plaza | 8:45 AM to 9:45 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,536 | 30% | 8,360 | 26% | 9,680 | 20% | 12,760 |
| Jerome Av local | 183 St | Fordham Rd | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 2,878 | 29% | 10,000 | 26% | 11,000 | 20% | 14,500 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,735 | 27% | 13,900 | 26% | 14,300 | 20% | 18,850 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,149 | 57% | 2,000 | 26% | 4,400 | 20% | 5,800 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,295 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,512 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| 8 Av local | 72 St | 81 St | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,309 | 33% | 13,146 | 26% | 16,576 | 19% | 23,013 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,998 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| 8 Av local | 86 St | 81 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,671 | 33% | 14,296 | 26% | 18,026 | 19% | 25,038 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,816 | 28% | 31,850 | 26% | 34,050 | 20% | 44,865 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 8:15 AM to 9:15 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 4,203 | 26% | 15,920 | 26% | 16,240 | 19% | 22,008 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,668 | 27% | 27,996 | 26% | 29,626 | 19% | 40,338 |
| Queens Blvd local | 46 St | Steinway St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,174 | 68% | 3,190 | 26% | 8,410 | 19% | 11,397 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,990 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,095 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,496 | 68% | 2,200 | 26% | 5,800 | 18% | 8,100 |
| Lexington Av local | 110 St | 116 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 4,539 | 26% | 17,600 | 26% | 17,600 | 20% | 23,200 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,250 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Sea Beach | 18 Av | New Utrecht Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 2,883 | 31% | 9,280 | 26% | 11,200 | 20% | 14,496 |
| Queens Blvd local | 36 St | Steinway St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 5,373 | 32% | 16,560 | 26% | 20,880 | 19% | 28,296 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,264 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,659 | 28% | 20,100 | 26% | 22,000 | 20% | 29,000 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,390 | 30% | 11,200 | 26% | 13,200 | 19% | 17,400 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,082 | 29% | 17,600 | 26% | 19,800 | 19% | 26,100 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 5:45 AM to 6:45 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 595 | 68% | 880 | 26% | 2,320 | 19% | 3,144 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,707 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Jamaica local | Kosciuszko St | Gates Av | 6:15 PM to 7:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,371 | 67% | 3,520 | 26% | 9,280 | 19% | 12,576 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,008 | 32% | 6,246 | 25% | 7,876 | 18% | 10,863 |
| Astoria | Broadway | 30 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 4,964 | 26% | 19,280 | 25% | 19,600 | 20% | 25,368 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,718 | 29% | 16,400 | 25% | 18,700 | 19% | 24,650 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,987 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| Fulton St local | Franklin Av | Nostrand Av | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,979 | 32% | 6,246 | 25% | 7,876 | 18% | 10,863 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,104 | 55% | 2,000 | 25% | 4,400 | 19% | 5,800 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,274 | 30% | 10,850 | 25% | 13,050 | 19% | 17,685 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 6,337 | 28% | 22,446 | 25% | 25,276 | 18% | 34,443 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 4:15 PM to 5:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,270 | 30% | 10,850 | 25% | 13,050 | 18% | 18,225 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,631 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,444 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Queens Blvd local | Northern Blvd | 46 St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,453 | 66% | 3,740 | 25% | 9,860 | 18% | 13,362 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,323 | 31% | 17,200 | 25% | 21,400 | 19% | 28,404 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:00 AM to 7:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,154 | 66% | 1,760 | 25% | 4,640 | 18% | 6,288 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,106 | 27% | 30,200 | 25% | 32,600 | 19% | 42,900 |
| Concourse express | Fordham Rd | Tremont Av | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,086 | 31% | 6,720 | 25% | 8,400 | 19% | 10,872 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 4:30 AM to 5:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 1,042 | 48% | 2,160 | 25% | 4,200 | 19% | 5,436 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 5:15 AM to 6:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,450 | 54% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 7,713 | 27% | 28,480 | 25% | 31,200 | 19% | 41,088 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 857 | 65% | 1,320 | 25% | 3,480 | 18% | 4,716 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 7:00 PM to 8:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,413 | 48% | 5,040 | 25% | 9,800 | 19% | 12,684 |
| Lexington Av local | 116 St | 125 St | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 4,061 | 25% | 16,500 | 25% | 16,500 | 19% | 21,750 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,141 | 65% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 4:00 PM to 5:00 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 5,063 | 25% | 20,570 | 25% | 20,570 | 19% | 27,115 |
| 4 Av local | 53 St | 59 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,847 | 31% | 9,200 | 25% | 11,600 | 18% | 15,720 |
| White Plains Rd local | Freeman St | Simpson St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,236 | 28% | 11,500 | 25% | 13,200 | 19% | 17,400 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,272 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Myrtle Av | Knickerbocker Av | Central Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,266 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Dyre Av | Pelham Pkwy | Morris Park | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,610 | 30% | 5,400 | 24% | 6,600 | 19% | 8,700 |
| Myrtle Av | Central Av | Knickerbocker Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,980 | 31% | 6,440 | 24% | 8,120 | 18% | 11,004 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,356 | 47% | 2,880 | 24% | 5,600 | 19% | 7,248 |
| Nostrand Av | President St | Sterling St | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,596 | 53% | 3,000 | 24% | 6,600 | 18% | 8,700 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,452 | 30% | 8,050 | 24% | 10,150 | 17% | 14,175 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 5:15 AM to 6:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 2,650 | 53% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,945 | 30% | 6,440 | 24% | 8,120 | 18% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,898 | 26% | 11,300 | 24% | 12,100 | 18% | 15,950 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,370 | 53% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Dyre Av | E 180 St | Morris Park | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,577 | 29% | 5,400 | 24% | 6,600 | 18% | 8,700 |
| Queens Blvd local | Steinway St | 46 St | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 4,849 | 63% | 7,700 | 24% | 20,300 | 18% | 27,510 |
| Queens Blvd local | 65 St | Northern Blvd | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,350 | 63% | 3,740 | 24% | 9,860 | 18% | 13,362 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:15 AM to 9:15 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 18.0 | 5,189 | 24% | 21,780 | 24% | 21,780 | 18% | 28,710 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,445 | 27% | 16,400 | 24% | 18,700 | 18% | 24,650 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,319 | 29% | 8,000 | 24% | 9,800 | 18% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,650 | 29% | 9,280 | 24% | 11,200 | 18% | 14,496 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,821 | 28% | 6,500 | 24% | 7,700 | 18% | 10,150 |
| Nostrand Av | Church Av | Winthrop St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 4,417 | 27% | 16,400 | 24% | 18,700 | 18% | 24,650 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,311 | 29% | 8,000 | 24% | 9,800 | 18% | 12,684 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,660 | 26% | 17,600 | 24% | 19,800 | 18% | 26,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,066 | 27% | 7,600 | 23% | 8,800 | 18% | 11,600 |
| Jamaica local | Chauncey St | Halsey St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,449 | 28% | 8,680 | 23% | 10,440 | 17% | 14,148 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,057 | 28% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,174 | 30% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,729 | 26% | 14,350 | 23% | 15,950 | 17% | 21,615 |
| Sea Beach | 18 Av | 20 Av | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,286 | 29% | 8,000 | 23% | 9,800 | 18% | 12,684 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,291 | 61% | 3,740 | 23% | 9,860 | 17% | 13,362 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,276 | 28% | 8,000 | 23% | 9,800 | 18% | 12,684 |
| 8 Av local | 81 St | 86 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,847 | 29% | 13,146 | 23% | 16,576 | 17% | 23,013 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 6,536 | 25% | 26,146 | 23% | 28,176 | 17% | 38,373 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 4,704 | 28% | 17,100 | 23% | 20,300 | 17% | 27,750 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,780 | 27% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 5,829 | 26% | 22,446 | 23% | 25,276 | 17% | 34,443 |
| Lexington Av local | Bleecker St | Astor Pl | 5:30 PM to 6:30 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 4,309 | 23% | 18,700 | 23% | 18,700 | 17% | 24,650 |
| Broadway local | 23 St | 28 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,927 | 29% | 17,200 | 23% | 21,400 | 17% | 28,404 |
| 4 Av local | 59 St | 53 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,000 | 28% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| Sea Beach | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 2,573 | 28% | 9,280 | 23% | 11,200 | 18% | 14,496 |
| Queens Blvd local | 46 St | Northern Blvd | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 4,654 | 60% | 7,700 | 23% | 20,300 | 17% | 27,510 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 480 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,586 | 29% | 5,520 | 23% | 6,960 | 17% | 9,432 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,704 | 23% | 11,880 | 23% | 11,880 | 17% | 15,660 |
| White Plains Rd local | 174 St | Freeman St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,004 | 26% | 11,500 | 23% | 13,200 | 17% | 17,400 |
| 8 Av local | 14 St | 23 St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 5,751 | 26% | 22,446 | 23% | 25,276 | 17% | 34,443 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,999 | 26% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Pelham local | Brook Av | Cypress Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,993 | 26% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 328 | 60% | 550 | 23% | 1,450 | 17% | 1,965 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 3,412 | 24% | 14,440 | 23% | 15,080 | 17% | 20,436 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,966 | 60% | 3,300 | 23% | 8,700 | 16% | 12,150 |
| Jerome Av local | Fordham Rd | 183 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,230 | 23% | 13,900 | 23% | 14,300 | 17% | 18,850 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 7,044 | 25% | 28,480 | 23% | 31,200 | 17% | 41,088 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 7,996 | 24% | 33,500 | 23% | 35,500 | 17% | 46,830 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 6:00 PM to 7:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,204 | 26% | 16,400 | 22% | 18,700 | 17% | 24,650 |
| 8 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,050 | 28% | 14,296 | 22% | 18,026 | 16% | 25,038 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 4:15 PM to 5:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,931 | 27% | 10,850 | 22% | 13,050 | 16% | 18,225 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,767 | 28% | 6,246 | 22% | 7,876 | 16% | 10,863 |
| Myrtle Av | Seneca Av | Forest Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,818 | 28% | 6,440 | 22% | 8,120 | 17% | 11,004 |
| Jamaica local | Broadway Junction | Chauncey St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,332 | 27% | 8,680 | 22% | 10,440 | 16% | 14,148 |
| 8 Av local | 135 St | 145 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 1,942 | 28% | 6,900 | 22% | 8,700 | 16% | 12,150 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,811 | 28% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 776 | 59% | 1,320 | 22% | 3,480 | 16% | 4,716 |
| White Plains Rd local | Bronx Park East | E 180 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,204 | 25% | 8,800 | 22% | 9,900 | 17% | 13,050 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,837 | 26% | 18,950 | 22% | 21,750 | 16% | 29,715 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,061 | 28% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Queens Blvd local | Northern Blvd | 65 St | 10:30 PM to 11:30 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) 7 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 4,491 | 58% | 7,700 | 22% | 20,300 | 16% | 27,510 |
| Jamaica local | Gates Av | Halsey St | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,050 | 28% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,701 | 26% | 6,500 | 22% | 7,700 | 17% | 10,150 |
| 8 Av local | Chambers St | Canal St | 9:15 AM to 10:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,739 | 58% | 2,987 | 22% | 7,876 | 16% | 10,863 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 5:45 PM to 6:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 462 | 28% | 1,680 | 22% | 2,100 | 17% | 2,718 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,692 | 26% | 6,500 | 22% | 7,700 | 17% | 10,150 |
| Lexington Av local | Astor Pl | Bleecker St | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 4,094 | 22% | 18,700 | 22% | 18,700 | 17% | 24,650 |
| Canarsie | Wilson Av | Halsey St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,056 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,520 | 28% | 5,520 | 22% | 6,960 | 16% | 9,432 |
| Myrtle Av | Forest Av | Seneca Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,027 | 28% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 949 | 28% | 3,450 | 22% | 4,350 | 16% | 5,895 |
| Nassau St | Canal St | Chambers St | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,518 | 25% | 10,000 | 22% | 11,600 | 16% | 15,720 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,147 | 24% | 8,800 | 22% | 9,900 | 16% | 13,050 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:30 PM to 11:30 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) 7 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 4,398 | 57% | 7,700 | 22% | 20,300 | 16% | 27,510 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,896 | 25% | 7,600 | 22% | 8,800 | 16% | 11,600 |
| Brighton local | Avenue H | Newkirk Plaza | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,205 | 42% | 2,880 | 22% | 5,600 | 17% | 7,248 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,807 | 26% | 10,850 | 22% | 13,050 | 16% | 17,685 |
| Broadway local | 49 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,973 | 23% | 30,060 | 21% | 32,700 | 16% | 43,206 |
| Concourse local | 170 St | 167 St | 4:30 AM to 5:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 895 | 41% | 2,160 | 21% | 4,200 | 16% | 5,436 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,234 | 56% | 2,200 | 21% | 5,800 | 16% | 7,860 |
| Nostrand Av | Sterling St | Winthrop St | 3:45 PM to 4:45 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) | 14.0 | 3,276 | 25% | 13,000 | 21% | 15,400 | 16% | 20,300 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 3,733 | 25% | 15,200 | 21% | 17,600 | 16% | 23,200 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,787 | 24% | 11,500 | 21% | 13,200 | 16% | 17,400 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:30 AM to 9:30 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,804 | 26% | 18,480 | 21% | 22,800 | 16% | 30,216 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,707 | 27% | 6,440 | 21% | 8,120 | 16% | 11,004 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,337 | 23% | 14,350 | 21% | 15,950 | 15% | 21,615 |
| Broadway local | 14 St-Union Sq | 23 St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) 3 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,049 | 41% | 5,040 | 21% | 9,800 | 16% | 12,684 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 1,936 | 26% | 7,360 | 21% | 9,280 | 15% | 12,576 |
| Broadway local | 23 St | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,474 | 25% | 17,570 | 21% | 21,450 | 16% | 28,557 |
| Broadway-7 Av local | Houston St | Canal St | 8:00 AM to 9:00 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 3,896 | 21% | 18,700 | 21% | 18,700 | 16% | 24,650 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 6,499 | 23% | 28,480 | 21% | 31,200 | 16% | 41,088 |
| Brighton local | Newkirk Plaza | Avenue H | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,618 | 24% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,051 | 23% | 8,800 | 21% | 9,900 | 16% | 13,050 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,728 | 22% | 30,200 | 21% | 32,600 | 16% | 42,900 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,268 | 23% | 10,000 | 21% | 11,000 | 16% | 14,500 |
| 8 Av local | 103 St | 96 St | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,415 | 26% | 13,146 | 21% | 16,576 | 15% | 23,013 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,986 | 24% | 12,500 | 21% | 14,500 | 15% | 20,250 |
| 8 Av local | 145 St | 135 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 1,790 | 26% | 6,900 | 21% | 8,700 | 15% | 12,150 |
| Concourse local | 167 St | 170 St | 7:15 PM to 8:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,015 | 40% | 5,040 | 21% | 9,800 | 16% | 12,684 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 715 | 54% | 1,320 | 21% | 3,480 | 15% | 4,716 |
| Flushing local | Mets-Willets Point | 111 St | 2:45 PM to 3:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 2,982 | 45% | 6,600 | 21% | 14,520 | 16% | 19,140 |
| Broadway local | 28 St | 23 St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 5 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 4,116 | 25% | 16,450 | 21% | 20,050 | 15% | 26,745 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,427 | 26% | 5,520 | 21% | 6,960 | 15% | 9,432 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,970 | 24% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,184 | 54% | 2,200 | 20% | 5,800 | 15% | 8,100 |
| Jamaica local | Halsey St | Chauncey St | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,653 | 26% | 6,440 | 20% | 8,120 | 15% | 11,004 |
| Brighton local | Avenue J | Avenue H | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,278 | 25% | 9,280 | 20% | 11,200 | 16% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,683 | 21% | 12,600 | 20% | 13,200 | 15% | 17,400 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,650 | 24% | 10,850 | 20% | 13,050 | 15% | 17,685 |
| Broadway local | 57 St-7 Av | 49 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 6,888 | 22% | 31,850 | 20% | 34,050 | 15% | 44,865 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 4:30 PM to 5:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 1,998 | 23% | 8,800 | 20% | 9,900 | 15% | 13,050 |
| Jamaica local | Chauncey St | Broadway Junction | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,637 | 25% | 6,440 | 20% | 8,120 | 15% | 11,004 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,966 | 20% | 19,720 | 20% | 19,720 | 15% | 26,724 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 5:30 AM to 6:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,425 | 53% | 2,698 | 20% | 7,113 | 14% | 9,910 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,923 | 21% | 27,996 | 20% | 29,626 | 15% | 40,338 |
| Canarsie | 8 Av | 6 Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,939 | 20% | 19,720 | 20% | 19,720 | 15% | 26,724 |
| White Plains Rd local | Allerton Av | Burke Av | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,538 | 24% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Canarsie | Halsey St | Wilson Av | 4:00 PM to 5:00 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,242 | 20% | 15,920 | 20% | 16,240 | 15% | 22,008 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 289 | 25% | 1,150 | 20% | 1,450 | 15% | 1,965 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 417 | 25% | 1,680 | 20% | 2,100 | 15% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 416 | 25% | 1,680 | 20% | 2,100 | 15% | 2,718 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) 3 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 1,943 | 39% | 5,040 | 20% | 9,800 | 15% | 12,684 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,141 | 52% | 2,200 | 20% | 5,800 | 14% | 8,100 |
| 8 Av local | 86 St | 96 St | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,257 | 25% | 13,146 | 20% | 16,576 | 14% | 23,013 |
| Pelham local | E 149 St | Longwood Av | 3:30 PM to 4:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,506 | 23% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Brighton local | Avenue H | Avenue J | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,916 | 24% | 8,000 | 20% | 9,800 | 15% | 12,684 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,785 | 43% | 6,500 | 19% | 14,300 | 15% | 18,850 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 11:00 PM to 12:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 2,142 | 43% | 5,000 | 19% | 11,000 | 15% | 14,500 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,285 | 24% | 5,400 | 19% | 6,600 | 15% | 8,700 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 1,919 | 43% | 4,500 | 19% | 9,900 | 15% | 13,050 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,122 | 51% | 2,200 | 19% | 5,800 | 14% | 8,100 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 405 | 24% | 1,680 | 19% | 2,100 | 15% | 2,718 |
| Broadway-7 Av local | Canal St | Houston St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,180 | 19% | 16,500 | 19% | 16,500 | 15% | 21,750 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,480 | 23% | 6,500 | 19% | 7,700 | 15% | 10,150 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 11:00 PM to 12:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) 4 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,902 | 42% | 4,500 | 19% | 9,900 | 15% | 13,050 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,530 | 20% | 12,600 | 19% | 13,200 | 15% | 17,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 5:30 AM to 6:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 834 | 51% | 1,650 | 19% | 4,350 | 14% | 6,075 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 8:00 AM to 9:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 3,989 | 24% | 16,560 | 19% | 20,880 | 14% | 28,296 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,329 | 24% | 5,520 | 19% | 6,960 | 14% | 9,432 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,107 | 50% | 2,200 | 19% | 5,800 | 14% | 7,860 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,542 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 8:30 AM to 9:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,306 | 22% | 10,300 | 19% | 12,100 | 14% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,672 | 22% | 7,600 | 19% | 8,800 | 14% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,469 | 23% | 10,850 | 19% | 13,050 | 14% | 17,685 |
| Fulton St local | Euclid Av | Shepherd Av | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,096 | 50% | 2,200 | 19% | 5,800 | 14% | 8,100 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 1,918 | 24% | 8,050 | 19% | 10,150 | 14% | 14,175 |
| 8 Av local | 110 St | 103 St | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,131 | 24% | 13,146 | 19% | 16,576 | 14% | 23,013 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,106 | 22% | 18,950 | 19% | 21,750 | 14% | 29,715 |
| Nassau St | Chambers St | Canal St | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 1,531 | 24% | 6,440 | 19% | 8,120 | 14% | 11,004 |
| Sea Beach | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,372 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 3,699 | 24% | 15,640 | 19% | 19,720 | 14% | 26,724 |
| Sea Beach | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 2,100 | 23% | 9,280 | 19% | 11,200 | 14% | 14,496 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 3,660 | 22% | 16,525 | 19% | 19,575 | 14% | 26,738 |
| Brighton express | Sheepshead Bay | Kings Hwy | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 1,897 | 24% | 8,050 | 19% | 10,150 | 13% | 14,175 |
| Concourse express | Tremont Av | Fordham Rd | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,832 | 23% | 8,000 | 19% | 9,800 | 14% | 12,684 |
| Broadway-7 Av local | Canal St | Franklin St | 8:00 AM to 9:00 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 3,492 | 19% | 18,700 | 19% | 18,700 | 14% | 24,650 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,977 | 21% | 14,350 | 19% | 15,950 | 14% | 21,615 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:30 AM to 6:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 649 | 49% | 1,320 | 19% | 3,480 | 14% | 4,716 |
| Brighton local | Avenue M | Avenue J | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,301 | 36% | 3,600 | 19% | 7,000 | 14% | 9,060 |
| Concourse local | 174-175 Sts | 170 St | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,040 | 36% | 2,880 | 19% | 5,600 | 14% | 7,248 |
| Nostrand Av | Winthrop St | Church Av | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,648 | 21% | 17,600 | 18% | 19,800 | 14% | 26,100 |
| Brighton local | Avenue U | Kings Hwy | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,051 | 22% | 9,280 | 18% | 11,200 | 14% | 14,496 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 3:45 PM to 4:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,759 | 19% | 14,440 | 18% | 15,080 | 13% | 20,436 |
| Concourse local | 170 St | 174-175 Sts | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,536 | 36% | 4,320 | 18% | 8,400 | 14% | 10,872 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,060 | 48% | 2,200 | 18% | 5,800 | 13% | 8,100 |
| Pelham local | Longwood Av | Hunts Point Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,606 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 4,608 | 21% | 22,446 | 18% | 25,276 | 13% | 34,443 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:45 PM to 5:45 PM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,401 | 22% | 6,500 | 18% | 7,700 | 14% | 10,150 |
| 8 Av local | 23 St | 14 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,356 | 19% | 27,996 | 18% | 29,626 | 13% | 40,338 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,770 | 22% | 8,000 | 18% | 9,800 | 14% | 12,684 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,587 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Culver local | Ditmas Av | Church Av | 7:45 AM to 8:45 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,873 | 20% | 14,350 | 18% | 15,950 | 13% | 21,615 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,387 | 21% | 6,500 | 18% | 7,700 | 14% | 10,150 |
| Broadway local | Prince St | 8 St-NYU | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) 3 ![N](/src/mta_od_data/bullets/N.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,022 | 36% | 5,590 | 18% | 11,250 | 14% | 14,649 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 2,367 | 19% | 12,600 | 18% | 13,200 | 14% | 17,400 |
| Brighton local | Avenue J | Avenue M | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,755 | 22% | 8,000 | 18% | 9,800 | 14% | 12,684 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,770 | 20% | 24,296 | 18% | 26,726 | 13% | 36,408 |
| Fulton St local | Utica Av | Ralph Av | 5:15 PM to 6:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,403 | 22% | 6,246 | 18% | 7,876 | 13% | 10,863 |
| Broadway local | 8 St-NYU | Prince St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,243 | 35% | 6,480 | 18% | 12,600 | 14% | 16,308 |
| 8 Av local | 96 St | 103 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 2,951 | 22% | 13,146 | 18% | 16,576 | 13% | 23,013 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 11:15 PM to 12:15 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,742 | 35% | 5,040 | 18% | 9,800 | 14% | 12,684 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,051 | 22% | 9,200 | 18% | 11,600 | 13% | 16,200 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,360 | 21% | 6,500 | 18% | 7,700 | 13% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,280 | 22% | 5,750 | 18% | 7,250 | 13% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,280 | 22% | 5,750 | 18% | 7,250 | 13% | 10,125 |
| Broadway-7 Av local | Franklin St | Canal St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,928 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,541 | 20% | 7,600 | 18% | 8,800 | 13% | 11,600 |
| Nostrand Av | Beverly Rd | Church Av | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 3,466 | 20% | 17,600 | 18% | 19,800 | 13% | 26,100 |
| Brighton local | Kings Hwy | Avenue M | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,223 | 34% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Astoria | Astoria Blvd | 30 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,664 | 17% | 21,000 | 17% | 21,000 | 13% | 27,180 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,006 | 22% | 4,600 | 17% | 5,800 | 12% | 8,100 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,612 | 18% | 14,440 | 17% | 15,080 | 13% | 20,436 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,937 | 21% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,002 | 22% | 4,600 | 17% | 5,800 | 12% | 8,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,520 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 361 | 21% | 1,680 | 17% | 2,100 | 13% | 2,718 |
| Concourse local | Tremont Av | 174-175 Sts | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 962 | 33% | 2,880 | 17% | 5,600 | 13% | 7,248 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 1,694 | 19% | 8,800 | 17% | 9,900 | 13% | 13,050 |
| Astoria | 30 Av | Astoria Blvd | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 13.0 | 3,105 | 18% | 17,560 | 17% | 18,200 | 13% | 23,556 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:15 AM to 6:15 AM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 1,727 | 45% | 3,850 | 17% | 10,150 | 13% | 13,755 |
| Canarsie | Atlantic Av | Broadway Junction | 7:30 AM to 8:30 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,129 | 17% | 18,560 | 17% | 18,560 | 12% | 25,152 |
| Concourse local | 174-175 Sts | Tremont Av | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,646 | 33% | 5,040 | 17% | 9,800 | 13% | 12,684 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,200 | 19% | 11,800 | 17% | 13,200 | 13% | 17,400 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:30 PM to 12:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,445 | 44% | 3,300 | 17% | 8,700 | 12% | 12,150 |
| Pelham local | Parkchester | St Lawrence Av | 5:00 AM to 6:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,461 | 37% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| 8 Av local | 125 St | 135 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 2,751 | 21% | 13,146 | 17% | 16,576 | 12% | 23,013 |
| Brighton local | Kings Hwy | Avenue U | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,847 | 20% | 9,280 | 16% | 11,200 | 13% | 14,496 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 2,755 | 21% | 13,255 | 16% | 16,713 | 12% | 23,227 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 239 | 43% | 550 | 16% | 1,450 | 12% | 1,965 |
| 8 Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,956 | 21% | 14,296 | 16% | 18,026 | 12% | 25,038 |
| Pelham local | Whitlock Av | Elder Av | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,262 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| 8 Av local | 103 St | 110 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 2,698 | 21% | 13,146 | 16% | 16,576 | 12% | 23,013 |
| Canarsie | 6 Av | 8 Av | 8:45 AM to 9:45 AM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 3,389 | 16% | 20,880 | 16% | 20,880 | 12% | 28,296 |
| Broadway-7 Av local | Franklin St | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,669 | 16% | 16,500 | 16% | 16,500 | 12% | 21,750 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 931 | 42% | 2,200 | 16% | 5,800 | 11% | 8,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 5:30 AM to 6:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 698 | 42% | 1,650 | 16% | 4,350 | 11% | 6,075 |
| Culver local | 18 Av | Ditmas Av | 7:45 AM to 8:45 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,789 | 17% | 16,200 | 16% | 17,400 | 12% | 23,580 |
| Canarsie | Sutter Av | Atlantic Av | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 2,596 | 16% | 15,920 | 16% | 16,240 | 12% | 22,008 |
| White Plains Rd local | Burke Av | Allerton Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,579 | 18% | 8,800 | 16% | 9,900 | 12% | 13,050 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 8:15 AM to 9:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,707 | 17% | 27,996 | 16% | 29,626 | 12% | 40,338 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 6:30 AM to 7:30 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 1,382 | 20% | 6,900 | 16% | 8,700 | 12% | 11,790 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 689 | 20% | 3,450 | 16% | 4,350 | 12% | 5,895 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,673 | 18% | 20,800 | 16% | 23,200 | 12% | 31,680 |
| Broadway-7 Av local | Chambers St | Franklin St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,736 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 7:00 AM to 8:00 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 1,827 | 20% | 9,200 | 16% | 11,600 | 12% | 15,720 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,208 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 4:45 PM to 5:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 1,887 | 17% | 11,300 | 16% | 12,100 | 12% | 15,950 |
| Nassau St | Fulton St | Chambers St | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 1,445 | 20% | 7,360 | 16% | 9,280 | 11% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 902 | 41% | 2,200 | 16% | 5,800 | 11% | 8,100 |
| Nassau St | Chambers St | Fulton St | 8:45 AM to 9:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 1,618 | 19% | 8,680 | 15% | 10,440 | 11% | 14,148 |
| Brighton local | Avenue M | Kings Hwy | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,732 | 19% | 9,280 | 15% | 11,200 | 12% | 14,496 |
| Queens Blvd local | 169 St | Parsons Blvd | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 896 | 41% | 2,200 | 15% | 5,800 | 11% | 7,860 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,355 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| Queens Blvd local | Parsons Blvd | 169 St | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,454 | 17% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,353 | 18% | 7,600 | 15% | 8,800 | 12% | 11,600 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 6:15 PM to 7:15 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 845 | 34% | 2,500 | 15% | 5,500 | 12% | 7,250 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,523 | 15% | 16,500 | 15% | 16,500 | 12% | 21,750 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,756 | 19% | 9,200 | 15% | 11,600 | 11% | 16,200 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 1,753 | 19% | 9,200 | 15% | 11,600 | 11% | 15,720 |
| 8 Av local | 125 St | 116 St | 7:30 AM to 8:30 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 2,499 | 19% | 13,146 | 15% | 16,576 | 11% | 23,013 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 872 | 19% | 4,600 | 15% | 5,800 | 11% | 8,100 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 2,820 | 18% | 15,450 | 15% | 18,850 | 11% | 25,785 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 862 | 19% | 4,600 | 15% | 5,800 | 11% | 8,100 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,372 | 19% | 7,360 | 15% | 9,280 | 11% | 12,576 |
| Nostrand Av | Church Av | Beverly Rd | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,599 | 17% | 15,200 | 15% | 17,600 | 11% | 23,200 |
| Canarsie | Livonia Av | Sutter Av | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 2,394 | 15% | 15,920 | 15% | 16,240 | 11% | 22,008 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 4:30 PM to 5:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 1,450 | 16% | 8,800 | 15% | 9,900 | 11% | 13,050 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 212 | 18% | 1,150 | 15% | 1,450 | 11% | 1,965 |
| 8 Av local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,150 | 18% | 6,246 | 15% | 7,876 | 11% | 10,863 |
| Canarsie | Broadway Junction | Atlantic Av | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 2,370 | 15% | 15,920 | 15% | 16,240 | 11% | 22,008 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 4,579 | 15% | 31,460 | 15% | 31,460 | 11% | 41,470 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,178 | 18% | 6,440 | 15% | 8,120 | 11% | 11,004 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,280 | 15% | 27,996 | 14% | 29,626 | 11% | 40,338 |
| SAS Phase 1 | 96 St | 86 St | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,016 | 16% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,108 | 17% | 6,500 | 14% | 7,700 | 11% | 10,150 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 2,837 | 16% | 17,600 | 14% | 19,800 | 11% | 26,100 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,037 | 38% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Canarsie | Atlantic Av | Sutter Av | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,138 | 15% | 14,440 | 14% | 15,080 | 10% | 20,436 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,259 | 16% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,400 | 16% | 8,800 | 14% | 9,900 | 11% | 13,050 |
| Sea Beach | Kings Hwy | Bay Pkwy | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,572 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 813 | 18% | 4,600 | 14% | 5,800 | 10% | 8,100 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 968 | 18% | 5,520 | 14% | 6,960 | 10% | 9,432 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 3,702 | 15% | 24,296 | 14% | 26,726 | 10% | 36,408 |
| Culver local | Bay Pkwy | Avenue I | 7:45 AM to 8:45 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,007 | 16% | 12,500 | 14% | 14,500 | 10% | 19,650 |
| Sea Beach | Bay Pkwy | Kings Hwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,741 | 16% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| Concourse local | 182-183 Sts | Tremont Av | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 770 | 27% | 2,880 | 14% | 5,600 | 11% | 7,248 |
| Lexington Av local | Spring St | Bleecker St | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 2,722 | 14% | 19,800 | 14% | 19,800 | 10% | 26,100 |
| Fulton St local | Ralph Av | Rockaway Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 996 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 8:30 AM to 9:30 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 3,978 | 14% | 29,040 | 14% | 29,040 | 10% | 38,280 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,585 | 17% | 9,200 | 14% | 11,600 | 10% | 16,200 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,201 | 16% | 7,600 | 14% | 8,800 | 10% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,522 | 16% | 9,280 | 14% | 11,200 | 10% | 14,496 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 983 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Concourse local | Tremont Av | 182-183 Sts | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,316 | 26% | 5,040 | 13% | 9,800 | 10% | 12,684 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 1,911 | 14% | 13,900 | 13% | 14,300 | 10% | 18,850 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,029 | 16% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| 8 Av local | 145 St | 155 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 774 | 35% | 2,200 | 13% | 5,800 | 10% | 8,100 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 5:45 AM to 6:45 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 924 | 35% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| Brighton local | Neck Rd | Avenue U | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,486 | 16% | 9,280 | 13% | 11,200 | 10% | 14,496 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 768 | 35% | 2,200 | 13% | 5,800 | 9% | 8,100 |
| Canarsie | Sutter Av | Livonia Av | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,842 | 14% | 12,960 | 13% | 13,920 | 10% | 18,864 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:00 PM to 11:00 PM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 2,476 | 35% | 7,150 | 13% | 18,850 | 10% | 25,545 |
| Broadway local | Whitehall St-South Ferry | Rector St | 4:45 AM to 5:45 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) | 3.0 | 551 | 25% | 2,160 | 13% | 4,200 | 10% | 5,436 |
| Culver local | Church Av | Ditmas Av | 5:15 PM to 6:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,068 | 14% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 748 | 34% | 2,200 | 13% | 5,800 | 9% | 8,100 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 990 | 15% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 745 | 34% | 2,200 | 13% | 5,800 | 9% | 8,100 |
| Broadway local | Rector St | Cortlandt St | 4:45 AM to 5:45 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) | 3.0 | 539 | 25% | 2,160 | 13% | 4,200 | 10% | 5,436 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 926 | 34% | 2,750 | 13% | 7,250 | 9% | 10,125 |
| Lexington Av local | Canal St | Spring St | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 842 | 28% | 3,000 | 13% | 6,600 | 10% | 8,700 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,363 | 13% | 18,560 | 13% | 18,560 | 9% | 25,152 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,205 | 14% | 16,200 | 13% | 17,400 | 9% | 23,580 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,112 | 15% | 7,600 | 13% | 8,800 | 10% | 11,600 |
| Culver local | Fort Hamilton Pkwy | Church Av | 4:30 PM to 5:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 2,469 | 15% | 16,525 | 13% | 19,575 | 9% | 26,738 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,099 | 14% | 7,600 | 12% | 8,800 | 9% | 11,600 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 902 | 33% | 2,750 | 12% | 7,250 | 9% | 10,125 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,224 | 33% | 3,740 | 12% | 9,860 | 9% | 13,362 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 1,035 | 32% | 3,190 | 12% | 8,410 | 9% | 11,397 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 2,316 | 13% | 18,050 | 12% | 18,850 | 9% | 25,545 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,150 | 14% | 15,200 | 12% | 17,600 | 9% | 23,200 |
| Brighton local | Avenue U | Neck Rd | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,192 | 15% | 8,000 | 12% | 9,800 | 9% | 12,684 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 5:30 AM to 6:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 529 | 32% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| SAS Phase 1 | 86 St | 96 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,525 | 15% | 10,400 | 12% | 12,600 | 9% | 16,308 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 949 | 15% | 6,246 | 12% | 7,876 | 9% | 10,863 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,455 | 13% | 11,300 | 12% | 12,100 | 9% | 15,950 |
| 8 Av local | Spring St | Canal St | 10:45 PM to 11:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 1,893 | 31% | 6,050 | 12% | 15,950 | 9% | 21,975 |
| Queens Blvd local | Jamaica-179 St | 169 St | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 685 | 31% | 2,200 | 12% | 5,800 | 9% | 7,860 |
| Culver local | Ditmas Av | 18 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,043 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 2,552 | 31% | 8,250 | 12% | 21,750 | 9% | 29,475 |
| Concourse local | 182-183 Sts | Fordham Rd | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,147 | 23% | 5,040 | 12% | 9,800 | 9% | 12,684 |
| Broadway local | Rector St | Whitehall St-South Ferry | 11:30 PM to 12:30 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 648 | 23% | 2,880 | 12% | 5,600 | 9% | 7,248 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,844 | 13% | 14,350 | 12% | 15,950 | 9% | 21,615 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 1,900 | 12% | 16,500 | 12% | 16,500 | 9% | 21,750 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,013 | 13% | 7,600 | 12% | 8,800 | 9% | 11,600 |
| Queens Blvd local | 169 St | Jamaica-179 St | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 1,836 | 13% | 14,350 | 12% | 15,950 | 8% | 21,615 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,133 | 30% | 3,740 | 11% | 9,860 | 8% | 13,362 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,329 | 14% | 9,200 | 11% | 11,600 | 8% | 16,200 |
| Broadway local | Cortlandt St | Rector St | 11:45 PM to 12:45 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 638 | 22% | 2,880 | 11% | 5,600 | 9% | 7,248 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 868 | 13% | 6,500 | 11% | 7,700 | 9% | 10,150 |
| Fulton St local | Broadway Junction | Liberty Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 816 | 30% | 2,750 | 11% | 7,250 | 8% | 10,125 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 651 | 14% | 4,600 | 11% | 5,800 | 8% | 8,100 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 5:30 AM to 6:30 AM | 4 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,267 | 30% | 4,290 | 11% | 11,310 | 8% | 15,327 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 739 | 25% | 3,000 | 11% | 6,600 | 8% | 8,700 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,104 | 13% | 8,800 | 11% | 9,900 | 8% | 13,050 |
| Concourse local | Fordham Rd | 182-183 Sts | 4:15 AM to 5:15 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 464 | 22% | 2,160 | 11% | 4,200 | 9% | 5,436 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,027 | 14% | 14,900 | 11% | 18,500 | 8% | 24,834 |
| Broadway local | Prince St | Canal St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,337 | 13% | 17,570 | 11% | 21,450 | 8% | 28,557 |
| Broadway local | City Hall | Cortlandt St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,336 | 13% | 17,570 | 11% | 21,450 | 8% | 28,557 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 6:00 PM to 7:00 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 119 | 13% | 900 | 11% | 1,100 | 8% | 1,450 |
| Broadway local | Canal St | City Hall | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,325 | 13% | 17,570 | 11% | 21,450 | 8% | 28,557 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 949 | 24% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 622 | 14% | 4,600 | 11% | 5,800 | 8% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 622 | 28% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Pelham local | Elder Av | Morrison Av-Soundview | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 940 | 12% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 815 | 13% | 6,500 | 11% | 7,700 | 8% | 10,150 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 7:45 AM to 8:45 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 1,628 | 11% | 15,200 | 11% | 15,400 | 8% | 20,300 |
| Culver local | 18 Av | Avenue I | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,835 | 11% | 16,200 | 11% | 17,400 | 8% | 23,580 |
| Broadway local | Cortlandt St | City Hall | 5:15 AM to 6:15 AM | 2 ![N](/src/mta_od_data/bullets/N.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) | 4.0 | 595 | 23% | 2,540 | 10% | 5,700 | 8% | 7,554 |
| 8 Av local | 145 St | 135 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 821 | 13% | 6,246 | 10% | 7,876 | 8% | 10,863 |
| Lexington Av local | Bleecker St | Spring St | 9:30 AM to 10:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 1,710 | 23% | 7,500 | 10% | 16,500 | 8% | 21,750 |
| Canarsie | Livonia Av | New Lots Av | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 1,558 | 11% | 14,440 | 10% | 15,080 | 8% | 20,436 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,021 | 10% | 19,280 | 10% | 19,600 | 8% | 25,368 |
| Fulton St local | Van Siclen Av | Shepherd Av | 5:15 AM to 6:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 447 | 27% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| Dyre Av | Gun Hill Rd | Baychester Av | 6:15 PM to 7:15 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 563 | 23% | 2,500 | 10% | 5,500 | 8% | 7,250 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 896 | 12% | 7,600 | 10% | 8,800 | 8% | 11,600 |
| Broadway local | City Hall | Canal St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,179 | 13% | 17,200 | 10% | 21,400 | 8% | 28,404 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,015 | 11% | 17,600 | 10% | 19,800 | 8% | 26,100 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 1,851 | 11% | 17,560 | 10% | 18,200 | 8% | 23,556 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 881 | 13% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| Culver local | Avenue I | Bay Pkwy | 5:30 PM to 6:30 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,609 | 11% | 14,350 | 10% | 15,950 | 7% | 21,615 |
| Fulton St local | Liberty Av | Van Siclen Av | 12:00 AM to 1:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 729 | 26% | 2,750 | 10% | 7,250 | 7% | 10,125 |
| Fulton St local | Shepherd Av | Euclid Av | 5:15 AM to 6:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 435 | 26% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 870 | 13% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| Canarsie | East 105 St | New Lots Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,856 | 10% | 18,560 | 10% | 18,560 | 7% | 25,152 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,103 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 565 | 26% | 2,200 | 10% | 5,800 | 7% | 8,100 |
| Sea Beach | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,089 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 951 | 12% | 8,000 | 10% | 9,800 | 7% | 12,684 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 850 | 11% | 7,600 | 10% | 8,800 | 7% | 11,600 |
| Culver local | Bay Pkwy | Avenue N | 5:45 PM to 6:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,509 | 11% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Broadway local | Canal St | Prince St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,025 | 12% | 17,200 | 9% | 21,400 | 7% | 28,404 |
| Brighton local | Neck Rd | Sheepshead Bay | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,047 | 11% | 9,280 | 9% | 11,200 | 7% | 14,496 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 914 | 11% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Culver local | Kings Hwy | Avenue P | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,476 | 10% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Sea Beach | Kings Hwy | Avenue U | 5:45 PM to 6:45 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 907 | 11% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 812 | 11% | 7,600 | 9% | 8,800 | 7% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 912 | 10% | 8,800 | 9% | 9,900 | 7% | 13,050 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,012 | 10% | 10,000 | 9% | 11,000 | 7% | 14,500 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,157 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 707 | 11% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Pelham local | St Lawrence Av | Parkchester | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 802 | 11% | 7,600 | 9% | 8,800 | 7% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,192 | 9% | 12,600 | 9% | 13,200 | 7% | 17,400 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:00 PM to 6:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 635 | 11% | 5,750 | 9% | 7,250 | 6% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 506 | 23% | 2,200 | 9% | 5,800 | 6% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 504 | 11% | 4,600 | 9% | 5,800 | 6% | 8,100 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 727 | 17% | 4,320 | 9% | 8,400 | 7% | 10,872 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 3:45 PM to 4:45 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) | 14.0 | 1,311 | 10% | 13,000 | 9% | 15,400 | 6% | 20,300 |
| Culver local | Avenue N | Avenue P | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,343 | 9% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 939 | 10% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| Canarsie | New Lots Av | East 105 St | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 1,348 | 8% | 15,920 | 8% | 16,240 | 6% | 22,008 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 7:00 AM to 8:00 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 954 | 10% | 9,200 | 8% | 11,600 | 6% | 16,200 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 1,970 | 10% | 20,040 | 8% | 24,200 | 6% | 32,508 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,731 | 10% | 17,330 | 8% | 21,350 | 6% | 28,671 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 702 | 10% | 6,900 | 8% | 8,700 | 6% | 11,790 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 1,141 | 8% | 13,900 | 8% | 14,300 | 6% | 18,850 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 691 | 10% | 6,900 | 8% | 8,700 | 6% | 11,790 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 610 | 9% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 774 | 10% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,367 | 8% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 3:30 PM to 4:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 602 | 9% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 446 | 10% | 4,600 | 8% | 5,800 | 6% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 6:45 AM to 7:45 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 761 | 9% | 8,800 | 8% | 9,900 | 6% | 13,050 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 750 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Nassau St | Fulton St | Broad St | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 886 | 9% | 10,000 | 8% | 11,600 | 6% | 15,720 |
| Nassau St | Broad St | Fulton St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 878 | 9% | 10,000 | 8% | 11,600 | 6% | 15,720 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 595 | 10% | 6,246 | 8% | 7,876 | 5% | 10,863 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 1,244 | 9% | 13,620 | 7% | 17,100 | 5% | 23,022 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 624 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| Culver local | Avenue P | Kings Hwy | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,124 | 8% | 14,350 | 7% | 15,950 | 5% | 21,615 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:15 AM to 8:15 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 693 | 8% | 8,800 | 7% | 9,900 | 5% | 13,050 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 582 | 9% | 6,720 | 7% | 8,400 | 5% | 10,872 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 1,030 | 7% | 14,440 | 7% | 15,080 | 5% | 20,436 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 749 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 6:45 AM to 7:45 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 735 | 7% | 10,000 | 7% | 11,000 | 5% | 14,500 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 864 | 8% | 10,850 | 7% | 13,050 | 5% | 18,225 |
| Lexington Av local | Spring St | Canal St | 5:30 PM to 6:30 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 1,223 | 7% | 18,700 | 7% | 18,700 | 5% | 24,650 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 379 | 17% | 2,200 | 7% | 5,800 | 5% | 8,100 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 725 | 8% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Sea Beach | 86 St | Avenue U | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 632 | 8% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,363 | 6% | 21,750 | 6% | 21,750 | 5% | 29,475 |
| Sea Beach | Avenue U | 86 St | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 695 | 7% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 544 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 536 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 465 | 7% | 6,500 | 6% | 7,700 | 5% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 8:00 AM to 9:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 498 | 7% | 6,720 | 6% | 8,400 | 5% | 10,872 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 8:15 AM to 9:15 AM | 6 ![6X](/src/mta_od_data/bullets/6X.svg) | 6.0 | 390 | 7% | 5,400 | 6% | 6,600 | 4% | 8,700 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 5:15 PM to 6:15 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 5.0 | 428 | 7% | 5,750 | 6% | 7,250 | 4% | 9,825 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 492 | 11% | 4,320 | 6% | 8,400 | 5% | 10,872 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 7:30 AM to 8:30 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 580 | 7% | 8,050 | 6% | 10,150 | 4% | 13,755 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 501 | 7% | 7,600 | 6% | 8,800 | 4% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 329 | 7% | 4,600 | 6% | 5,800 | 4% | 8,100 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 554 | 7% | 8,000 | 6% | 9,800 | 4% | 12,684 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:45 PM to 5:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 619 | 6% | 10,000 | 6% | 11,000 | 4% | 14,500 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 457 | 7% | 6,440 | 6% | 8,120 | 4% | 11,004 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 493 | 6% | 7,600 | 6% | 8,800 | 4% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 726 | 7% | 10,850 | 6% | 13,050 | 4% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:00 AM to 8:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 466 | 7% | 6,720 | 6% | 8,400 | 4% | 10,872 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 708 | 6% | 12,600 | 5% | 13,200 | 4% | 17,400 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 3:30 PM to 4:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 403 | 6% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 414 | 6% | 6,440 | 5% | 8,120 | 4% | 11,004 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 7:45 AM to 8:45 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 423 | 6% | 6,720 | 5% | 8,400 | 4% | 10,872 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 1:00 AM to 2:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 3 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 327 | 11% | 3,000 | 5% | 6,600 | 4% | 8,700 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 565 | 6% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 139 | 13% | 1,100 | 5% | 2,900 | 3% | 4,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 553 | 6% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 471 | 5% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 521 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 449 | 5% | 8,800 | 5% | 9,900 | 3% | 13,050 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:00 AM to 8:00 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 347 | 5% | 6,500 | 5% | 7,700 | 3% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 378 | 6% | 6,720 | 4% | 8,400 | 3% | 10,872 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 186 | 5% | 3,450 | 4% | 4,350 | 3% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 370 | 5% | 6,900 | 4% | 8,700 | 3% | 11,790 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 437 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 6:30 AM to 7:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 203 | 5% | 4,500 | 4% | 5,500 | 3% | 7,250 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 8:15 AM to 9:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 308 | 5% | 6,720 | 4% | 8,400 | 3% | 10,872 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 156 | 5% | 3,450 | 4% | 4,350 | 3% | 5,895 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 87 | 8% | 1,100 | 3% | 2,900 | 2% | 4,050 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 249 | 3% | 7,600 | 3% | 8,800 | 2% | 11,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 81 | 4% | 2,300 | 3% | 2,900 | 2% | 4,050 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 202 | 3% | 6,900 | 2% | 8,700 | 2% | 11,790 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 95 | 3% | 3,450 | 2% | 4,350 | 2% | 5,895 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 57 | 5% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 52 | 2% | 2,300 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 43 | 4% | 1,100 | 1% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 36 | 2% | 2,300 | 1% | 2,900 | 1% | 4,050 |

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
| ![G](/src/mta_od_data/bullets/G.svg) | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 51% | 41% | 64% | 51% | 37% | 29% | 52% | 41% |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) | 47% | 24% | 48% | 24% | 35% | 17% | 40% | 22% |
| ![L](/src/mta_od_data/bullets/L.svg) | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 47% | 35% | 47% | 35% | 34% | 26% | 40% | 23% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 46% | 34% | 54% | 40% | 36% | 26% | 40% | 27% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) | 45% | 34% | 45% | 34% | 33% | 25% | 38% | 24% |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) | 43% | 25% | 47% | 27% | 33% | 19% | 37% | 23% |
| ![7](/src/mta_od_data/bullets/7.svg) | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 43% | 35% | 44% | 36% | 33% | 27% | 35% | 24% |
| ![4](/src/mta_od_data/bullets/4.svg) | 7:30 AM to 8:30 AM | ![4](/src/mta_od_data/bullets/4.svg) | 42% | 31% | 44% | 32% | 32% | 23% | 39% | 29% |
| ![5](/src/mta_od_data/bullets/5.svg) | 7:30 AM to 8:30 AM | ![5](/src/mta_od_data/bullets/5.svg) | 40% | 28% | 43% | 30% | 31% | 21% | 40% | 28% |
| ![N](/src/mta_od_data/bullets/N.svg) | 5:15 PM to 6:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 40% | 29% | 47% | 33% | 31% | 22% | 36% | 25% |
| ![B](/src/mta_od_data/bullets/B.svg) | 5:15 PM to 6:15 PM | ![B](/src/mta_od_data/bullets/B.svg) | 40% | 27% | 49% | 33% | 29% | 19% | 35% | 23% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 37% | 33% | 37% | 33% | 28% | 25% | 30% | 23% |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:00 AM to 9:00 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 36% | 27% | 37% | 28% | 27% | 21% | 33% | 22% |
| ![D](/src/mta_od_data/bullets/D.svg) | 8:00 AM to 9:00 AM | ![D](/src/mta_od_data/bullets/D.svg) | 35% | 24% | 41% | 28% | 27% | 19% | 32% | 22% |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:15 PM to 6:15 PM | ![3](/src/mta_od_data/bullets/3.svg) | 35% | 26% | 41% | 30% | 27% | 19% | 36% | 22% |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 35% | 29% | 35% | 29% | 26% | 22% | 31% | 25% |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 34% | 22% | 41% | 27% | 25% | 17% | 31% | 19% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | ![W](/src/mta_od_data/bullets/W.svg) | 33% | 24% | 33% | 25% | 25% | 18% | 28% | 16% |
| ![A](/src/mta_od_data/bullets/A.svg) | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) | 32% | 24% | 33% | 25% | 23% | 17% | 33% | 25% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:45 AM to 8:45 AM | ![Z](/src/mta_od_data/bullets/Z.svg) | 27% | 24% | 31% | 28% | 20% | 18% | 27% | 24% |
| ![C](/src/mta_od_data/bullets/C.svg) | 5:30 PM to 6:30 PM | ![C](/src/mta_od_data/bullets/C.svg) | 26% | 19% | 33% | 24% | 19% | 14% | 23% | 16% |
| ![J](/src/mta_od_data/bullets/J.svg) | 4:00 PM to 5:00 PM | ![J](/src/mta_od_data/bullets/J.svg) | 23% | 21% | 29% | 27% | 17% | 16% | 19% | 16% |
| ![R](/src/mta_od_data/bullets/R.svg) | 5:00 PM to 6:00 PM | ![R](/src/mta_od_data/bullets/R.svg) | 23% | 17% | 27% | 20% | 17% | 12% | 21% | 15% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 19% | 19% | 24% | 23% | 15% | 14% | 19% | 18% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5:30 AM to 6:30 AM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4% | 3% | 11% | 8% | 3% | 2% | 4% | 2% |
| **All, each in its peak hour** | | | 39% | 27% | 42% | 29% | 29% | 20% | 35% | 23% |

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
| 53 St | 8:00 AM to 9:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 63% | 57% | 64% | 58% | 47% | 42% | 55% | 37% |
| Crosstown | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 57% | 55% | 72% | 70% | 41% | 40% | 58% | 57% |
| Broadway-7 Av express | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 56% | 52% | 60% | 56% | 42% | 39% | 49% | 42% |
| Broadway express | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 53% | 50% | 61% | 58% | 41% | 38% | 45% | 39% |
| Queens Blvd express | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 51% | 44% | 51% | 44% | 38% | 32% | 45% | 31% |
| Lexington Av express | 7:45 AM to 8:45 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 50% | 46% | 52% | 48% | 38% | 35% | 49% | 43% |
| Flushing express | 5:00 PM to 6:00 PM | ![7X](/src/mta_od_data/bullets/7X.svg) | 48% | 45% | 51% | 48% | 37% | 34% | 48% | 45% |
| 4 Av express | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 48% | 47% | 55% | 54% | 37% | 36% | 43% | 35% |
| Manhattan Bridge | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 47% | 44% | 54% | 51% | 36% | 34% | 41% | 31% |
| 63 St | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 47% | 43% | 56% | 51% | 35% | 32% | 40% | 30% |
| Canarsie | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 47% | 35% | 47% | 35% | 34% | 26% | 40% | 23% |
| 6 Av local | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 46% | 44% | 52% | 50% | 34% | 32% | 38% | 32% |
| Culver express | 7:00 AM to 8:00 AM | ![FX](/src/mta_od_data/bullets/FX.svg) | 45% | 45% | 57% | 57% | 33% | 33% | 45% | 45% |
| SAS Phase 1 | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 45% | 36% | 51% | 40% | 35% | 27% | 39% | 28% |
| 6 Av express | 8:00 AM to 9:00 AM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 45% | 41% | 52% | 48% | 33% | 31% | 39% | 35% |
| 6 Av, other tracks | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) ![M](/src/mta_od_data/bullets/M.svg) | 44% | 40% | 50% | 46% | 32% | 29% | 39% | 34% |
| Brighton, other tracks | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 43% | 31% | 51% | 37% | 32% | 23% | 36% | 23% |
| Flushing, other tracks | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 43% | 35% | 43% | 35% | 32% | 27% | 36% | 24% |
| Flushing local | 7:00 AM to 8:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 43% | 33% | 44% | 34% | 32% | 25% | 34% | 18% |
| 8 Av express | 8:15 AM to 9:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 42% | 40% | 49% | 46% | 31% | 29% | 34% | 27% |
| Jerome Av local | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 41% | 32% | 42% | 33% | 31% | 24% | 36% | 27% |
| Fulton St express | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) | 41% | 36% | 41% | 36% | 29% | 26% | 37% | 29% |
| 8 Av, other tracks | 5:15 PM to 6:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 40% | 24% | 42% | 25% | 29% | 17% | 35% | 22% |
| Pelham express | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) | 40% | 38% | 42% | 40% | 30% | 28% | 40% | 38% |
| Lexington Av, other tracks | 8:00 AM to 9:00 AM | ![5](/src/mta_od_data/bullets/5.svg) ![4](/src/mta_od_data/bullets/4.svg) | 39% | 33% | 41% | 35% | 29% | 25% | 35% | 27% |
| Lexington Av local | 8:15 AM to 9:15 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 38% | 29% | 38% | 29% | 29% | 22% | 35% | 25% |
| Broadway, other tracks | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 37% | 25% | 39% | 28% | 28% | 19% | 32% | 20% |
| Lenox Av | 7:45 AM to 8:45 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 37% | 26% | 40% | 29% | 28% | 20% | 31% | 20% |
| 42 St Shuttle | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 37% | 33% | 37% | 33% | 28% | 25% | 30% | 23% |
| Broadway-7 Av local | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 36% | 32% | 36% | 32% | 27% | 24% | 33% | 30% |
| Brighton express | 7:15 AM to 8:15 AM | ![B](/src/mta_od_data/bullets/B.svg) | 35% | 32% | 42% | 38% | 25% | 23% | 31% | 23% |
| Eastern Pkwy express | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 35% | 31% | 37% | 33% | 27% | 24% | 31% | 19% |
| Astoria | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 35% | 30% | 35% | 30% | 27% | 23% | 31% | 17% |
| White Plains Rd express | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 35% | 33% | 36% | 34% | 27% | 25% | 35% | 33% |
| Jamaica local | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 34% | 31% | 42% | 38% | 25% | 23% | 29% | 17% |
| Broadway-7 Av, other tracks | 5:00 PM to 6:00 PM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 33% | 28% | 35% | 28% | 25% | 21% | 30% | 23% |
| Pelham, other tracks | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) ![6](/src/mta_od_data/bullets/6.svg) | 33% | 23% | 34% | 24% | 25% | 18% | 30% | 18% |
| White Plains Rd, other tracks | 7:15 AM to 8:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 33% | 19% | 34% | 20% | 25% | 15% | 30% | 18% |
| West End | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 33% | 26% | 38% | 30% | 25% | 20% | 28% | 18% |
| Jamaica express | 7:30 AM to 8:30 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 32% | 30% | 35% | 34% | 23% | 22% | 32% | 30% |
| Pelham local | 5:15 AM to 6:15 AM | ![6](/src/mta_od_data/bullets/6.svg) | 32% | 29% | 70% | 65% | 24% | 22% | 29% | 23% |
| Jamaica, other tracks | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 32% | 26% | 38% | 31% | 23% | 19% | 27% | 19% |
| 4 Av local | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 31% | 30% | 36% | 35% | 23% | 22% | 27% | 23% |
| 4 Av, other tracks | 8:00 AM to 9:00 AM | ![R](/src/mta_od_data/bullets/R.svg) | 31% | 24% | 36% | 29% | 23% | 18% | 26% | 16% |
| Fulton St, other tracks | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 31% | 23% | 32% | 24% | 22% | 17% | 28% | 18% |
| Concourse express | 7:30 AM to 8:30 AM | ![D](/src/mta_od_data/bullets/D.svg) | 30% | 28% | 36% | 33% | 23% | 21% | 30% | 28% |
| Queens Blvd, other tracks | 7:00 AM to 8:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg) | 30% | 27% | 33% | 29% | 22% | 20% | 26% | 21% |
| Culver local | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 30% | 23% | 34% | 26% | 22% | 17% | 24% | 14% |
| White Plains Rd local | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 29% | 28% | 35% | 33% | 22% | 21% | 24% | 19% |
| Eastern Pkwy, other tracks | 5:15 PM to 6:15 PM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 28% | 22% | 32% | 25% | 21% | 17% | 23% | 16% |
| Eastern Pkwy local | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 27% | 25% | 30% | 28% | 20% | 19% | 23% | 15% |
| Fulton St local | 8:00 AM to 9:00 AM | ![C](/src/mta_od_data/bullets/C.svg) | 26% | 19% | 33% | 24% | 19% | 14% | 23% | 13% |
| Brighton local | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 25% | 21% | 30% | 24% | 20% | 16% | 21% | 16% |
| Sea Beach | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) | 24% | 18% | 27% | 20% | 19% | 14% | 21% | 14% |
| Myrtle Av | 7:15 AM to 8:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 24% | 19% | 30% | 24% | 18% | 14% | 21% | 13% |
| Nostrand Av | 7:30 AM to 8:30 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 24% | 19% | 26% | 21% | 18% | 15% | 20% | 12% |
| Dyre Av | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 23% | 19% | 28% | 23% | 18% | 14% | 20% | 14% |
| Concourse local | 3:00 PM to 4:00 PM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 23% | 15% | 46% | 30% | 18% | 11% | 20% | 13% |
| Broadway local | 5:15 PM to 6:15 PM | ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg) ![N](/src/mta_od_data/bullets/N.svg) | 22% | 17% | 25% | 20% | 17% | 13% | 21% | 16% |
| 8 Av local | 5:15 PM to 6:15 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![B](/src/mta_od_data/bullets/B.svg) | 22% | 19% | 26% | 22% | 16% | 14% | 21% | 16% |
| Queens Blvd local | 7:15 AM to 8:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 22% | 18% | 24% | 20% | 16% | 13% | 19% | 13% |
| Nassau St | 5:00 PM to 6:00 PM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 20% | 16% | 21% | 18% | 15% | 12% | 17% | 13% |
| Franklin Av Shuttle | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 19% | 19% | 24% | 23% | 15% | 14% | 19% | 18% |
| Culver, other tracks | 7:30 AM to 8:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 18% | 11% | 22% | 14% | 13% | 8% | 17% | 9% |
| Rockaway | 7:00 AM to 8:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 11% | 8% | 13% | 10% | 8% | 6% | 10% | 7% |
| Concourse, other tracks | 4:15 PM to 5:15 PM | ![D](/src/mta_od_data/bullets/D.svg) | 5% | 5% | 6% | 6% | 4% | 4% | 4% | 4% |
| **All, each in its peak hour** | | | 40% | 30% | 44% | 34% | 30% | 23% | 35% | 23% |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 28,580 | 69% | 41,650 | 68% | 42,050 | 50% | 56,985 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 15,636 | 64% | 24,360 | 64% | 24,360 | 47% | 33,012 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,013 | 57% | 24,800 | 50% | 28,000 | 39% | 36,240 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 13,913 | 46% | 30,487 | 43% | 32,388 | 31% | 45,073 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,044 | 43% | 27,800 | 42% | 28,600 | 32% | 37,700 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,804 | 38% | 31,460 | 38% | 31,460 | 28% | 41,470 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,516 | 48% | 21,690 | 41% | 25,650 | 30% | 34,533 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 8,657 | 34% | 25,200 | 33% | 26,400 | 25% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,455 | 42% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,378 | 38% | 22,000 | 38% | 22,000 | 29% | 29,000 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,933 | 43% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 6,530 | 35% | 18,800 | 31% | 20,900 | 24% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,742 | 55% | 8,680 | 45% | 10,440 | 34% | 14,148 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,496 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,382 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,336 | 36% | 9,280 | 30% | 11,200 | 23% | 14,496 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,095 | 36% | 8,680 | 17% | 18,400 | 13% | 24,408 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,913 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 338.0 | 172,364 | 41% | 420,637 | 40% | 427,518 | 30% | 571,422 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 26,620 | 74% | 36,100 | 71% | 37,700 | 52% | 51,090 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 15,636 | 64% | 24,360 | 64% | 24,360 | 47% | 33,012 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 11,683 | 63% | 18,560 | 52% | 22,400 | 40% | 28,992 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,573 | 108% | 3,300 | 49% | 7,260 | 37% | 9,570 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,760 | 58% | 6,440 | 46% | 8,120 | 34% | 11,004 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 13,632 | 50% | 27,187 | 46% | 29,488 | 33% | 41,023 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 8,528 | 53% | 16,050 | 43% | 19,950 | 32% | 26,859 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,721 | 47% | 14,350 | 42% | 15,950 | 31% | 21,615 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,044 | 43% | 27,800 | 42% | 28,600 | 32% | 37,700 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,165 | 47% | 17,360 | 39% | 20,880 | 29% | 28,296 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,869 | 86% | 4,500 | 39% | 9,900 | 30% | 13,050 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,136 | 41% | 10,000 | 38% | 11,000 | 29% | 14,500 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,017 | 45% | 6,720 | 36% | 8,400 | 28% | 10,872 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,385 | 39% | 16,400 | 34% | 18,700 | 26% | 24,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 8,421 | 35% | 23,900 | 33% | 25,300 | 25% | 33,350 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 4:30 AM to 5:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 1,153 | 53% | 2,160 | 27% | 4,200 | 21% | 5,436 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,057 | 28% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,268 | 23% | 10,000 | 21% | 11,000 | 16% | 14,500 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 314.0 | 166,038 | 43% | 389,416 | 42% | 397,566 | 31% | 531,552 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 23,316 | 56% | 41,650 | 55% | 42,050 | 41% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 14,347 | 69% | 20,880 | 69% | 20,880 | 51% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,642 | 47% | 29,037 | 44% | 30,938 | 32% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,935 | 60% | 21,680 | 51% | 25,200 | 40% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,722 | 40% | 31,460 | 40% | 31,460 | 31% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,796 | 39% | 25,200 | 37% | 26,400 | 28% | 34,800 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,565 | 48% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,835 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,336 | 41% | 17,920 | 35% | 20,880 | 26% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 6,998 | 26% | 26,500 | 25% | 27,500 | 19% | 36,250 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,339 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,981 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,587 | 62% | 7,360 | 49% | 9,280 | 36% | 12,576 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,742 | 37% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,488 | 55% | 6,350 | 24% | 14,250 | 18% | 19,185 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,849 | 26% | 10,840 | 23% | 12,600 | 17% | 16,308 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,849 | 23% | 12,500 | 20% | 14,500 | 14% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,591 | 19% | 13,900 | 18% | 14,300 | 14% | 18,850 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 322.0 | 159,721 | 40% | 399,047 | 39% | 406,388 | 29% | 542,997 |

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
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 13,936 | 71% | 19,720 | 71% | 19,720 | 52% | 26,724 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 20,527 | 60% | 34,250 | 57% | 36,250 | 42% | 49,125 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,883 | 64% | 20,120 | 54% | 23,800 | 42% | 30,804 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,587 | 62% | 7,360 | 49% | 9,280 | 36% | 12,576 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 9,734 | 52% | 18,800 | 47% | 20,900 | 35% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,835 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,370 | 51% | 22,446 | 45% | 25,276 | 32% | 35,163 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 9,827 | 43% | 22,990 | 43% | 22,990 | 32% | 30,305 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,565 | 48% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,353 | 44% | 7,600 | 38% | 8,800 | 29% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,339 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 6,676 | 45% | 14,720 | 36% | 18,560 | 27% | 25,152 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,981 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,410 | 33% | 16,500 | 29% | 18,700 | 22% | 24,650 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,977 | 52% | 5,760 | 27% | 11,200 | 21% | 14,496 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,319 | 29% | 8,000 | 24% | 9,800 | 18% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,650 | 24% | 10,850 | 20% | 13,050 | 15% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,530 | 20% | 12,600 | 19% | 13,200 | 15% | 17,400 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 322.0 | 159,721 | 40% | 399,047 | 39% | 406,388 | 29% | 542,997 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 28,580 | 69% | 41,650 | 68% | 42,050 | 50% | 56,985 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 15,636 | 64% | 24,360 | 64% | 24,360 | 47% | 33,012 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,013 | 57% | 24,800 | 50% | 28,000 | 39% | 36,240 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 13,913 | 46% | 30,487 | 43% | 32,388 | 31% | 45,073 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 13,712 | 52% | 26,500 | 50% | 27,500 | 38% | 36,250 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 13,405 | 63% | 21,300 | 58% | 23,100 | 44% | 30,450 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,887 | 50% | 23,630 | 44% | 27,150 | 32% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,804 | 38% | 31,460 | 38% | 31,460 | 28% | 41,470 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,516 | 48% | 21,690 | 41% | 25,650 | 30% | 34,533 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,665 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 8,657 | 34% | 25,200 | 33% | 26,400 | 25% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,455 | 42% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,539 | 56% | 13,520 | 49% | 15,400 | 38% | 19,932 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,933 | 43% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,889 | 35% | 19,800 | 35% | 19,800 | 26% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 6,530 | 35% | 18,800 | 31% | 20,900 | 24% | 27,550 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,522 | 36% | 15,337 | 29% | 19,338 | 21% | 26,848 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,382 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,886 | 33% | 8,680 | 28% | 10,440 | 20% | 14,148 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 378.0 | 207,594 | 44% | 476,540 | 43% | 478,944 | 32% | 640,379 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 26,620 | 74% | 36,100 | 71% | 37,700 | 52% | 51,090 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 15,636 | 64% | 24,360 | 64% | 24,360 | 47% | 33,012 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,954 | 64% | 20,100 | 59% | 22,000 | 45% | 29,000 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 11,683 | 63% | 18,560 | 52% | 22,400 | 40% | 28,992 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,194 | 60% | 11,960 | 51% | 14,000 | 40% | 18,120 |
| Lexington Av express | 86 St | 59 St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,474 | 53% | 25,200 | 51% | 26,400 | 39% | 34,800 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,067 | 63% | 15,920 | 50% | 20,000 | 37% | 27,072 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,573 | 108% | 3,300 | 49% | 7,260 | 37% | 9,570 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,665 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 13,632 | 50% | 27,187 | 46% | 29,488 | 33% | 41,023 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,207 | 95% | 5,500 | 43% | 12,100 | 33% | 15,950 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 8,528 | 53% | 16,050 | 43% | 19,950 | 32% | 26,859 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,721 | 47% | 14,350 | 42% | 15,950 | 31% | 21,615 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,165 | 47% | 17,360 | 39% | 20,880 | 29% | 28,296 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,385 | 39% | 16,400 | 34% | 18,700 | 26% | 24,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 8,421 | 35% | 23,900 | 33% | 25,300 | 25% | 33,350 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,825 | 38% | 7,360 | 30% | 9,280 | 22% | 12,576 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,964 | 38% | 13,146 | 30% | 16,576 | 22% | 23,013 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,057 | 28% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 361.0 | 202,503 | 45% | 454,070 | 44% | 457,194 | 33% | 611,472 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 23,316 | 56% | 41,650 | 55% | 42,050 | 41% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 14,347 | 69% | 20,880 | 69% | 20,880 | 51% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,642 | 47% | 29,037 | 44% | 30,938 | 32% | 43,048 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,170 | 52% | 25,200 | 50% | 26,400 | 38% | 34,800 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,935 | 60% | 21,680 | 51% | 25,200 | 40% | 32,616 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,734 | 64% | 20,000 | 58% | 22,000 | 44% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,722 | 40% | 31,460 | 40% | 31,460 | 31% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,459 | 48% | 21,780 | 41% | 25,700 | 30% | 34,746 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,565 | 48% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,992 | 43% | 18,700 | 43% | 18,700 | 32% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,835 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,552 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,336 | 41% | 17,920 | 35% | 20,880 | 26% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 6,998 | 26% | 26,500 | 25% | 27,500 | 19% | 36,250 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,922 | 51% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,981 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,283 | 37% | 14,296 | 29% | 18,026 | 21% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,385 | 39% | 8,680 | 32% | 10,440 | 24% | 14,148 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,849 | 23% | 12,500 | 20% | 14,500 | 14% | 19,650 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 356.0 | 193,071 | 43% | 448,810 | 43% | 451,214 | 32% | 603,254 |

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
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 13,936 | 71% | 19,720 | 71% | 19,720 | 52% | 26,724 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,734 | 64% | 20,000 | 58% | 22,000 | 44% | 29,000 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 20,527 | 60% | 34,250 | 57% | 36,250 | 42% | 49,125 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,752 | 61% | 17,600 | 54% | 19,800 | 41% | 26,100 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,883 | 64% | 20,120 | 54% | 23,800 | 42% | 30,804 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,880 | 118% | 5,000 | 53% | 11,000 | 41% | 14,500 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,058 | 57% | 8,800 | 51% | 9,900 | 39% | 13,050 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,835 | 56% | 10,400 | 46% | 12,600 | 36% | 16,308 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,835 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 11,370 | 51% | 22,446 | 45% | 25,276 | 32% | 35,163 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 9,827 | 43% | 22,990 | 43% | 22,990 | 32% | 30,305 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 9,600 | 52% | 18,480 | 42% | 22,800 | 31% | 30,696 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,565 | 48% | 20,130 | 39% | 24,250 | 29% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,971 | 46% | 6,440 | 37% | 8,120 | 27% | 11,004 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 6,676 | 45% | 14,720 | 36% | 18,560 | 27% | 25,152 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,981 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,283 | 37% | 14,296 | 29% | 18,026 | 21% | 25,038 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,410 | 33% | 16,500 | 29% | 18,700 | 22% | 24,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,650 | 24% | 10,850 | 20% | 13,050 | 15% | 17,685 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 356.0 | 193,071 | 43% | 448,810 | 43% | 451,214 | 32% | 603,254 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 28,580 | 69% | 41,650 | 68% | 42,050 | 50% | 56,985 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 16,483 | 65% | 25,200 | 62% | 26,400 | 47% | 34,800 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 13,712 | 52% | 26,500 | 50% | 27,500 | 38% | 36,250 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 13,405 | 63% | 21,300 | 58% | 23,100 | 44% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 12,932 | 64% | 20,100 | 59% | 22,000 | 45% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 12,536 | 54% | 23,250 | 46% | 27,050 | 34% | 36,345 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,887 | 50% | 23,630 | 44% | 27,150 | 32% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,804 | 38% | 31,460 | 38% | 31,460 | 28% | 41,470 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,486 | 46% | 24,800 | 41% | 28,000 | 32% | 36,240 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,665 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 21.0 | 8,610 | 35% | 24,880 | 31% | 27,840 | 23% | 37,728 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,539 | 56% | 13,520 | 49% | 15,400 | 38% | 19,932 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,889 | 35% | 19,800 | 35% | 19,800 | 26% | 26,100 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,554 | 31% | 20,900 | 31% | 20,900 | 24% | 27,550 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,102 | 22% | 27,187 | 21% | 29,488 | 15% | 40,183 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,890 | 54% | 10,850 | 45% | 13,050 | 32% | 18,225 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,681 | 30% | 18,850 | 25% | 22,850 | 19% | 30,369 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,522 | 36% | 15,337 | 29% | 19,338 | 21% | 26,848 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,233 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,886 | 33% | 8,680 | 28% | 10,440 | 20% | 14,148 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 394.0 | 196,745 | 39% | 500,440 | 39% | 501,164 | 29% | 668,629 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 26,620 | 74% | 36,100 | 71% | 37,700 | 52% | 51,090 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 16,220 | 68% | 23,900 | 64% | 25,300 | 49% | 33,350 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,954 | 64% | 20,100 | 59% | 22,000 | 45% | 29,000 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 12,932 | 64% | 20,100 | 59% | 22,000 | 45% | 29,000 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,194 | 60% | 11,960 | 51% | 14,000 | 40% | 18,120 |
| Lexington Av express | 86 St | 59 St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,474 | 53% | 25,200 | 51% | 26,400 | 39% | 34,800 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,067 | 63% | 15,920 | 50% | 20,000 | 37% | 27,072 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,573 | 108% | 3,300 | 49% | 7,260 | 37% | 9,570 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 11,624 | 58% | 20,130 | 48% | 24,250 | 36% | 32,721 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,665 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,308 | 58% | 9,200 | 46% | 11,600 | 33% | 16,200 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,207 | 95% | 5,500 | 43% | 12,100 | 33% | 15,950 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 9,791 | 49% | 20,120 | 41% | 23,800 | 32% | 30,804 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 12,855 | 41% | 31,600 | 38% | 34,000 | 29% | 44,712 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,071 | 81% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,092 | 76% | 8,000 | 35% | 17,600 | 26% | 23,200 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,584 | 37% | 23,030 | 33% | 26,390 | 24% | 35,763 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,825 | 38% | 7,360 | 30% | 9,280 | 22% | 12,576 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,964 | 38% | 13,146 | 30% | 16,576 | 22% | 23,013 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,323 | 31% | 17,200 | 25% | 21,400 | 19% | 28,404 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 5,829 | 26% | 22,446 | 23% | 25,276 | 17% | 34,443 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 394.0 | 196,745 | 39% | 500,440 | 39% | 501,164 | 29% | 668,629 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 23,316 | 56% | 41,650 | 55% | 42,050 | 41% | 56,985 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 15,377 | 64% | 23,900 | 61% | 25,300 | 46% | 33,350 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,170 | 52% | 25,200 | 50% | 26,400 | 38% | 34,800 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,734 | 64% | 20,000 | 58% | 22,000 | 44% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,722 | 40% | 31,460 | 40% | 31,460 | 31% | 41,470 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,700 | 59% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 12,295 | 58% | 21,300 | 53% | 23,100 | 40% | 30,450 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,182 | 56% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,868 | 50% | 21,710 | 43% | 25,230 | 32% | 34,191 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,459 | 48% | 21,780 | 41% | 25,700 | 30% | 34,746 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,026 | 36% | 22,000 | 36% | 22,000 | 28% | 29,000 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,992 | 43% | 18,700 | 43% | 18,700 | 32% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,552 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,146 | 33% | 21,750 | 33% | 21,750 | 24% | 30,375 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,922 | 51% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,206 | 31% | 19,800 | 31% | 19,800 | 24% | 26,100 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,923 | 21% | 27,996 | 20% | 29,626 | 15% | 40,338 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,283 | 37% | 14,296 | 29% | 18,026 | 21% | 25,038 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 5,012 | 24% | 20,500 | 21% | 24,300 | 15% | 32,334 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,385 | 39% | 8,680 | 32% | 10,440 | 24% | 14,148 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 378.0 | 197,923 | 41% | 478,825 | 41% | 479,912 | 31% | 640,549 |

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
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 13,695 | 83% | 16,500 | 73% | 18,700 | 56% | 24,650 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,734 | 64% | 20,000 | 58% | 22,000 | 44% | 29,000 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:45 PM to 6:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 12 ![F](/src/mta_od_data/bullets/F.svg) | 25.0 | 20,527 | 60% | 34,250 | 57% | 36,250 | 42% | 49,125 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,752 | 61% | 17,600 | 54% | 19,800 | 41% | 26,100 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,880 | 118% | 5,000 | 53% | 11,000 | 41% | 14,500 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,747 | 58% | 20,100 | 53% | 22,000 | 41% | 29,000 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,483 | 62% | 20,120 | 52% | 23,800 | 41% | 30,804 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,058 | 57% | 8,800 | 51% | 9,900 | 39% | 13,050 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 11,347 | 60% | 18,850 | 50% | 22,850 | 37% | 30,909 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,835 | 56% | 10,400 | 46% | 12,600 | 36% | 16,308 |
| 8 Av express | 34 St-Penn Station | 14 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,152 | 56% | 9,200 | 44% | 11,600 | 32% | 16,200 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,868 | 50% | 21,710 | 43% | 25,230 | 32% | 34,191 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 6:00 PM to 7:00 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 9,827 | 43% | 22,990 | 43% | 22,990 | 32% | 30,305 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 9,600 | 52% | 18,480 | 42% | 22,800 | 31% | 30,696 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,245 | 46% | 26,760 | 41% | 29,800 | 31% | 39,276 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,058 | 84% | 6,000 | 38% | 13,200 | 29% | 17,400 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,971 | 46% | 6,440 | 37% | 8,120 | 27% | 11,004 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,026 | 36% | 22,000 | 36% | 22,000 | 28% | 29,000 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,283 | 37% | 14,296 | 29% | 18,026 | 21% | 25,038 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:30 AM to 9:30 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,804 | 26% | 18,480 | 21% | 22,800 | 16% | 30,216 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,923 | 21% | 27,996 | 20% | 29,626 | 15% | 40,338 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 368.0 | 196,467 | 42% | 466,145 | 42% | 467,232 | 32% | 623,385 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
