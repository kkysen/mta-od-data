# Peak Loads on Fridays

[Highest](../peak_loads.md) | [Weekday](../weekday/peak_loads.md) | [Monday](../monday/peak_loads.md) | [Tuesday](../tuesday/peak_loads.md) | [Wednesday](../wednesday/peak_loads.md) | [Thursday](../thursday/peak_loads.md) | **Friday** | [Weekend](../weekend/peak_loads.md) | [Saturday](../saturday/peak_loads.md) | [Sunday](../sunday/peak_loads.md)

Riders, including fare evaders, are for an average Friday, based on 5 Fridays, all counted as 2026-10-16, as `raptor assign-range` routes them.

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

(0.0%) 0 of the 227,760 daily train runs between two stops are on no track in `lines.json5`, for example because of reroutes. The track, interstation, and line numbers leave them out.

Produced by `mta-od-data peak-loads --month 2026-10 --each-day --markdown-out src/mta_od_data/ridership/2026-10/peak_loads.md`.

<details>
<summary><h2>By Route</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Route | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 14,866 | 68% | 21,750 | 68% | 21,750 | 50% | 29,475 |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Queens Plaza | 4:30 PM to 5:30 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 10,404 | 52% | 19,900 | 51% | 20,300 | 38% | 27,510 |
| ![7](/src/mta_od_data/bullets/7.svg) | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 14,563 | 48% | 30,250 | 48% | 30,250 | 37% | 39,875 |
| ![7](/src/mta_od_data/bullets/7.svg) | 46 St-Bliss St | 40 St-Lowery St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,518 | 38% | 32,670 | 38% | 32,670 | 29% | 43,065 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 14,176 | 68% | 20,880 | 68% | 20,880 | 50% | 28,296 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 13,024 | 53% | 24,360 | 53% | 24,360 | 39% | 33,012 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 13,547 | 62% | 21,750 | 62% | 21,750 | 46% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 10,463 | 48% | 21,750 | 48% | 21,750 | 35% | 29,475 |
| ![A](/src/mta_od_data/bullets/A.svg) | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,770 | 46% | 23,200 | 46% | 23,200 | 33% | 32,400 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,153 | 47% | 21,750 | 47% | 21,750 | 33% | 30,375 |
| ![6](/src/mta_od_data/bullets/6.svg) | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,965 | 43% | 20,900 | 43% | 20,900 | 33% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,174 | 44% | 18,700 | 44% | 18,700 | 33% | 24,650 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,243 | 44% | 18,700 | 44% | 18,700 | 33% | 24,650 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 6:00 PM to 7:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,014 | 49% | 16,500 | 49% | 16,500 | 37% | 21,750 |
| ![4](/src/mta_od_data/bullets/4.svg) | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,220 | 59% | 13,900 | 57% | 14,300 | 44% | 18,850 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 7,557 | 76% | 10,000 | 69% | 11,000 | 52% | 14,500 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 4:30 PM to 5:30 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 7,709 | 61% | 12,600 | 58% | 13,200 | 44% | 17,400 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 7,594 | 60% | 12,600 | 58% | 13,200 | 44% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 7,618 | 60% | 12,600 | 58% | 13,200 | 44% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 6,677 | 67% | 10,000 | 61% | 11,000 | 46% | 14,500 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,246 | 58% | 12,400 | 52% | 14,000 | 40% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,349 | 51% | 12,400 | 45% | 14,000 | 35% | 18,120 |
| ![N](/src/mta_od_data/bullets/N.svg) | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,839 | 63% | 10,840 | 54% | 12,600 | 42% | 16,308 |
| ![N](/src/mta_od_data/bullets/N.svg) | Atlantic Av | 36 St | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,642 | 52% | 10,840 | 45% | 12,600 | 35% | 16,308 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,361 | 51% | 12,500 | 44% | 14,500 | 31% | 20,250 |
| ![B](/src/mta_od_data/bullets/B.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,261 | 58% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 6,310 | 56% | 11,300 | 52% | 12,100 | 40% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | Times Sq-42 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 5,097 | 58% | 8,800 | 51% | 9,900 | 39% | 13,050 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,832 | 47% | 12,400 | 42% | 14,000 | 32% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,779 | 47% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,494 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,792 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| ![M](/src/mta_od_data/bullets/M.svg) | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,531 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | Lexington Av/63 St | Roosevelt Island | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,340 | 59% | 7,360 | 47% | 9,280 | 35% | 12,576 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:30 PM to 6:30 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 4,367 | 55% | 8,000 | 45% | 9,800 | 34% | 12,684 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 4,365 | 47% | 9,280 | 39% | 11,200 | 30% | 14,496 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 4:00 PM to 5:00 PM | 16 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 16.0 | 3,838 | 36% | 10,560 | 36% | 10,560 | 28% | 13,920 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,090 | 18% | 11,880 | 18% | 11,880 | 13% | 15,660 |
| ![G](/src/mta_od_data/bullets/G.svg) | Metropolitan Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,680 | 80% | 4,600 | 63% | 5,800 | 45% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,497 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| ![C](/src/mta_od_data/bullets/C.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 9:15 AM to 10:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,255 | 93% | 3,485 | 35% | 9,188 | 26% | 12,673 |
| ![C](/src/mta_od_data/bullets/C.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,210 | 44% | 7,287 | 35% | 9,188 | 25% | 12,673 |
| ![J](/src/mta_od_data/bullets/J.svg) | Broadway Junction | Alabama Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,230 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Van Siclen Av | Alabama Av | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,082 | 48% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Gates Av | Myrtle Av | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,053 | 37% | 5,520 | 30% | 6,960 | 22% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 1,924 | 35% | 5,520 | 28% | 6,960 | 20% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 572 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 520 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 175 | 8% | 2,300 | 6% | 2,900 | 4% | 4,050 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 141 | 13% | 1,100 | 5% | 2,900 | 3% | 4,050 |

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
| ![2](/src/mta_od_data/bullets/2.svg) | 59 St-Columbus Circle | 66 St-Lincoln Center | 12:15 AM to 1:15 AM | 1 ![2](/src/mta_od_data/bullets/2.svg) | 1.0 | 909 | 182% | 500 | 83% | 1,100 | 63% | 1,450 |
| ![2](/src/mta_od_data/bullets/2.svg) | Times Sq-42 St | 72 St | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 5,975 | 79% | 7,600 | 68% | 8,800 | 52% | 11,600 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 7,122 | 63% | 11,300 | 59% | 12,100 | 45% | 15,950 |
| ![7](/src/mta_od_data/bullets/7.svg) | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,839 | 94% | 8,360 | 81% | 9,680 | 61% | 12,760 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,034 | 137% | 4,400 | 62% | 9,680 | 47% | 12,760 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 4:30 AM to 5:30 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 1,096 | 199% | 550 | 76% | 1,450 | 56% | 1,965 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 5:45 AM to 6:45 AM | 8 ![E](/src/mta_od_data/bullets/E.svg) | 8.0 | 7,453 | 169% | 4,400 | 64% | 11,600 | 47% | 15,720 |
| ![E](/src/mta_od_data/bullets/E.svg) | Queens Plaza | Jackson Hts-Roosevelt Av | 3:15 PM to 4:15 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 8,287 | 151% | 5,500 | 57% | 14,500 | 42% | 19,650 |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 12,896 | 80% | 16,200 | 74% | 17,400 | 55% | 23,580 |
| ![F](/src/mta_od_data/bullets/F.svg) | Queens Plaza | Jackson Hts-Roosevelt Av | 4:00 PM to 5:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,146 | 64% | 14,350 | 57% | 15,950 | 42% | 21,615 |
| ![G](/src/mta_od_data/bullets/G.svg) | Broadway | Metropolitan Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,523 | 88% | 4,025 | 69% | 5,075 | 50% | 7,088 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,174 | 79% | 4,025 | 63% | 5,075 | 45% | 7,088 |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 13,626 | 69% | 19,720 | 69% | 19,720 | 51% | 26,724 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,838 | 55% | 19,720 | 55% | 19,720 | 41% | 26,724 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 7,557 | 76% | 10,000 | 69% | 11,000 | 52% | 14,500 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 7,414 | 74% | 10,000 | 67% | 11,000 | 51% | 14,500 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 5,201 | 80% | 6,500 | 68% | 7,700 | 51% | 10,150 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 2:30 PM to 3:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 4,923 | 141% | 3,500 | 64% | 7,700 | 49% | 10,150 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | 59 St-Columbus Circle | 11:15 PM to 12:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 4,136 | 138% | 3,000 | 63% | 6,600 | 48% | 8,700 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,984 | 120% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,775 | 74% | 9,200 | 58% | 11,600 | 42% | 16,200 |
| ![A](/src/mta_od_data/bullets/A.svg) | Nostrand Av | Hoyt-Schermerhorn Sts | 6:45 AM to 7:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 8,009 | 56% | 14,350 | 50% | 15,950 | 36% | 22,275 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 5,542 | 63% | 8,800 | 56% | 9,900 | 42% | 13,050 |
| ![3](/src/mta_od_data/bullets/3.svg) | 72 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 4,681 | 62% | 7,600 | 53% | 8,800 | 40% | 11,600 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,972 | 64% | 10,840 | 55% | 12,600 | 43% | 16,308 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | Lexington Av/63 St | 72 St | 7:00 AM to 8:00 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,897 | 61% | 8,000 | 50% | 9,800 | 39% | 12,684 |
| ![N](/src/mta_od_data/bullets/N.svg) | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,839 | 63% | 10,840 | 54% | 12,600 | 42% | 16,308 |
| ![N](/src/mta_od_data/bullets/N.svg) | 72 St | Lexington Av/63 St | 3:30 PM to 4:30 PM | 1 ![N](/src/mta_od_data/bullets/N.svg) | 1.0 | 682 | 61% | 1,120 | 49% | 1,400 | 38% | 1,812 |
| ![N](/src/mta_od_data/bullets/N.svg) | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,236 | 56% | 9,280 | 47% | 11,200 | 36% | 14,496 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,244 | 60% | 8,800 | 53% | 9,900 | 40% | 13,050 |
| ![6](/src/mta_od_data/bullets/6.svg) | Hunts Point Av | 3 Av-138 St | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 551 | 110% | 500 | 50% | 1,100 | 38% | 1,450 |
| ![6](/src/mta_od_data/bullets/6.svg) | 68 St-Hunter College | 59 St | 3:00 PM to 4:00 PM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 7,937 | 106% | 7,500 | 48% | 16,500 | 36% | 21,750 |
| ![B](/src/mta_od_data/bullets/B.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 5,655 | 61% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,039 | 56% | 10,850 | 46% | 13,050 | 33% | 18,225 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 3:30 PM to 4:30 PM | 5 ![W](/src/mta_od_data/bullets/W.svg) | 5.0 | 3,325 | 59% | 5,600 | 47% | 7,000 | 37% | 9,060 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 7:30 AM to 8:30 AM | 6 ![W](/src/mta_od_data/bullets/W.svg) | 6.0 | 3,537 | 53% | 6,720 | 42% | 8,400 | 33% | 10,872 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,204 | 125% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| ![J](/src/mta_od_data/bullets/J.svg) | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 938 | 51% | 1,840 | 40% | 2,320 | 30% | 3,144 |
| ![J](/src/mta_od_data/bullets/J.svg) | Van Siclen Av | Alabama Av | 7:00 AM to 8:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,800 | 49% | 3,680 | 39% | 4,640 | 29% | 6,288 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 4,642 | 58% | 8,000 | 47% | 9,800 | 37% | 12,684 |
| ![D](/src/mta_od_data/bullets/D.svg) | 125 St | 59 St-Columbus Circle | 7:30 AM to 8:30 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,830 | 57% | 6,720 | 46% | 8,400 | 35% | 10,872 |
| ![M](/src/mta_od_data/bullets/M.svg) | Lexington Av/63 St | Roosevelt Island | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,340 | 59% | 7,360 | 47% | 9,280 | 35% | 12,576 |
| ![M](/src/mta_od_data/bullets/M.svg) | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,613 | 56% | 6,440 | 44% | 8,120 | 33% | 11,004 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Van Siclen Av | Alabama Av | 6:45 AM to 7:45 AM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 494 | 54% | 920 | 43% | 1,160 | 31% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Alabama Av | Van Siclen Av | 4:30 PM to 5:30 PM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 415 | 45% | 920 | 36% | 1,160 | 26% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 4.0 | 1,590 | 43% | 3,680 | 34% | 4,640 | 25% | 6,288 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 1,924 | 35% | 5,520 | 28% | 6,960 | 20% | 9,432 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,494 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | Union St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,280 | 47% | 9,200 | 37% | 11,600 | 27% | 15,720 |
| ![C](/src/mta_od_data/bullets/C.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:30 PM to 5:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,404 | 46% | 5,205 | 37% | 6,563 | 27% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 9:15 AM to 10:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,255 | 93% | 3,485 | 35% | 9,188 | 26% | 12,673 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 4:00 PM to 5:00 PM | 16 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 16.0 | 3,838 | 36% | 10,560 | 36% | 10,560 | 28% | 13,920 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 9:15 AM to 10:15 AM | 16 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 16.0 | 1,877 | 39% | 4,800 | 18% | 10,560 | 13% | 13,920 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 572 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 520 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 175 | 8% | 2,300 | 6% | 2,900 | 4% | 4,050 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 5:45 AM to 6:45 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 112 | 14% | 825 | 5% | 2,175 | 4% | 3,038 |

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
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 27,370 | 63% | 43,500 | 63% | 43,500 | 46% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 19,584 | 45% | 43,500 | 45% | 43,500 | 33% | 58,950 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,241 | 63% | 41,650 | 62% | 42,050 | 46% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 20,580 | 49% | 41,650 | 49% | 42,050 | 36% | 56,985 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 15,146 | 57% | 26,500 | 55% | 27,500 | 42% | 36,250 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,733 | 58% | 25,200 | 56% | 26,400 | 42% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 14,563 | 48% | 30,250 | 48% | 30,250 | 37% | 39,875 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,518 | 38% | 32,670 | 38% | 32,670 | 29% | 43,065 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 14,176 | 68% | 20,880 | 68% | 20,880 | 50% | 28,296 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 13,024 | 53% | 24,360 | 53% | 24,360 | 39% | 33,012 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 12,842 | 46% | 27,996 | 43% | 29,626 | 31% | 41,238 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 7:45 AM to 8:45 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 12,804 | 42% | 30,487 | 40% | 32,388 | 28% | 45,073 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,694 | 46% | 27,800 | 44% | 28,600 | 34% | 37,700 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,174 | 54% | 18,800 | 49% | 20,900 | 37% | 27,550 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,411 | 50% | 24,800 | 44% | 28,000 | 34% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,503 | 53% | 21,680 | 46% | 25,200 | 35% | 32,616 |
| 4 Av express | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 18.0 | 12,381 | 57% | 21,680 | 49% | 25,200 | 38% | 32,616 |
| 4 Av express | Atlantic Av | 36 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 18.0 | 10,342 | 48% | 21,680 | 41% | 25,200 | 32% | 32,616 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,153 | 61% | 20,000 | 55% | 22,000 | 42% | 29,000 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 11,763 | 55% | 21,300 | 51% | 23,100 | 39% | 30,450 |
| Broadway express | 14 St-Union Sq | Canal St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,676 | 54% | 21,680 | 46% | 25,200 | 36% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 10,558 | 45% | 23,240 | 40% | 26,600 | 31% | 34,428 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 11,574 | 40% | 29,037 | 37% | 30,938 | 27% | 43,048 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 11,549 | 38% | 30,487 | 36% | 32,388 | 26% | 45,073 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,488 | 53% | 21,780 | 45% | 25,700 | 33% | 34,746 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:45 PM to 5:45 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,992 | 42% | 23,630 | 37% | 27,150 | 27% | 36,771 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,435 | 46% | 24,900 | 40% | 28,500 | 30% | 38,370 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 10,285 | 44% | 23,340 | 38% | 27,100 | 28% | 36,558 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,309 | 36% | 31,600 | 33% | 34,000 | 25% | 44,712 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 11,288 | 37% | 30,130 | 35% | 32,650 | 26% | 43,053 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,150 | 51% | 21,750 | 51% | 21,750 | 38% | 29,475 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 4:30 PM to 5:30 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 8,991 | 45% | 19,900 | 44% | 20,300 | 33% | 27,510 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,097 | 51% | 21,690 | 43% | 25,650 | 32% | 34,533 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 9,499 | 41% | 23,250 | 35% | 27,050 | 26% | 36,345 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:00 PM to 6:00 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,888 | 48% | 22,640 | 43% | 25,520 | 31% | 34,584 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:45 PM to 5:45 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 10,637 | 37% | 29,110 | 34% | 31,030 | 25% | 42,051 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 10,824 | 43% | 25,200 | 41% | 26,400 | 31% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,502 | 38% | 25,200 | 36% | 26,400 | 27% | 34,800 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,770 | 46% | 23,200 | 46% | 23,200 | 33% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,167 | 42% | 21,750 | 42% | 21,750 | 30% | 30,375 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 10,028 | 40% | 25,200 | 38% | 26,400 | 29% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 8,776 | 44% | 20,000 | 40% | 22,000 | 30% | 29,000 |
| Flushing local | 69 St | 61 St-Woodside | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 10,019 | 31% | 32,670 | 31% | 32,670 | 23% | 43,065 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,839 | 94% | 8,360 | 81% | 9,680 | 61% | 12,760 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 9,535 | 32% | 30,130 | 29% | 32,650 | 22% | 43,053 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 9,002 | 27% | 33,500 | 25% | 35,500 | 19% | 46,830 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,208 | 39% | 23,900 | 36% | 25,300 | 28% | 33,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 7,422 | 29% | 25,200 | 28% | 26,400 | 21% | 34,800 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,181 | 57% | 16,200 | 53% | 17,400 | 39% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 6,562 | 41% | 16,200 | 38% | 17,400 | 28% | 23,580 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,965 | 43% | 20,900 | 43% | 20,900 | 33% | 27,550 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,174 | 44% | 18,700 | 44% | 18,700 | 33% | 24,650 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,885 | 40% | 22,000 | 40% | 22,000 | 31% | 29,000 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,545 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,834 | 41% | 21,690 | 34% | 25,650 | 26% | 34,533 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,131 | 37% | 21,690 | 32% | 25,650 | 24% | 34,533 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,817 | 41% | 21,690 | 34% | 25,650 | 26% | 34,533 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,449 | 42% | 20,040 | 35% | 24,200 | 26% | 32,508 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 8,676 | 39% | 22,500 | 33% | 26,100 | 25% | 35,370 |
| Queens Blvd local | 36 St | Steinway St | 10:45 PM to 11:45 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) 7 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 6,546 | 85% | 7,700 | 32% | 20,300 | 24% | 27,510 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 8,361 | 60% | 13,860 | 58% | 14,520 | 44% | 19,140 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 6,872 | 38% | 18,150 | 38% | 18,150 | 29% | 23,925 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,243 | 44% | 18,700 | 44% | 18,700 | 33% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,264 | 44% | 16,500 | 44% | 16,500 | 33% | 21,750 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,220 | 59% | 13,900 | 57% | 14,300 | 44% | 18,850 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 6,373 | 56% | 11,300 | 53% | 12,100 | 40% | 15,950 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 6:00 PM to 7:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,014 | 49% | 16,500 | 49% | 16,500 | 37% | 21,750 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,374 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,013 | 40% | 20,040 | 33% | 24,200 | 25% | 32,508 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 7,848 | 42% | 18,890 | 34% | 22,750 | 26% | 30,483 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,503 | 27% | 27,996 | 25% | 29,626 | 19% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | 4:00 PM to 5:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 7,117 | 27% | 26,146 | 25% | 28,176 | 19% | 38,373 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,354 | 37% | 20,000 | 33% | 22,000 | 25% | 29,000 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 7,073 | 37% | 18,900 | 34% | 20,900 | 26% | 27,550 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 7,352 | 36% | 20,160 | 32% | 23,200 | 23% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,079 | 34% | 17,920 | 29% | 20,880 | 21% | 28,296 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,180 | 36% | 19,775 | 32% | 22,475 | 23% | 30,728 |
| Culver local | Bergen St | Carroll St | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 5,483 | 35% | 15,450 | 29% | 18,850 | 21% | 25,785 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 7,096 | 34% | 21,000 | 34% | 21,000 | 26% | 27,180 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,812 | 28% | 21,000 | 28% | 21,000 | 21% | 27,180 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,024 | 33% | 21,300 | 30% | 23,100 | 23% | 30,450 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 6,075 | 32% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,925 | 58% | 11,960 | 49% | 14,000 | 38% | 18,120 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 7:15 AM to 8:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,843 | 56% | 10,430 | 46% | 12,650 | 35% | 16,461 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 4:45 PM to 5:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 2 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,405 | 49% | 13,080 | 42% | 15,400 | 32% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,327 | 39% | 13,520 | 35% | 15,400 | 27% | 19,932 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,314 | 45% | 14,100 | 38% | 16,500 | 29% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,610 | 58% | 8,000 | 26% | 17,600 | 20% | 23,200 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,304 | 36% | 17,600 | 32% | 19,800 | 24% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 4,741 | 25% | 18,800 | 23% | 20,900 | 17% | 27,550 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,079 | 32% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 5,018 | 24% | 21,300 | 22% | 23,100 | 16% | 30,450 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 5,933 | 47% | 12,500 | 41% | 14,500 | 29% | 20,250 |
| Brighton express | Prospect Park | Church Av | 5:00 PM to 6:00 PM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,291 | 47% | 9,200 | 37% | 11,600 | 26% | 16,200 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,744 | 25% | 23,200 | 25% | 23,200 | 18% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,257 | 21% | 19,900 | 21% | 20,300 | 15% | 28,350 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,575 | 34% | 16,200 | 32% | 17,400 | 24% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,782 | 26% | 18,050 | 25% | 18,850 | 19% | 25,545 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,494 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,513 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,460 | 23% | 24,200 | 23% | 24,200 | 17% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,424 | 22% | 24,200 | 22% | 24,200 | 17% | 31,900 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,435 | 29% | 18,800 | 26% | 20,900 | 20% | 27,550 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,257 | 30% | 17,600 | 27% | 19,800 | 20% | 26,100 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,385 | 48% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,458 | 46% | 7,600 | 39% | 8,800 | 30% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,327 | 49% | 10,840 | 42% | 12,600 | 33% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,295 | 40% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,268 | 33% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,365 | 24% | 18,050 | 23% | 18,850 | 17% | 25,545 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,237 | 30% | 17,600 | 26% | 19,800 | 20% | 26,100 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,926 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| 4 Av local | Union St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,028 | 40% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,792 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,999 | 36% | 13,900 | 35% | 14,300 | 27% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,572 | 32% | 11,300 | 30% | 12,100 | 22% | 15,950 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,884 | 39% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,963 | 55% | 7,200 | 28% | 14,000 | 22% | 18,120 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,870 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,337 | 35% | 12,500 | 30% | 14,500 | 22% | 19,650 |
| Sea Beach | 8 Av | 59 St | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 4,841 | 34% | 14,120 | 31% | 15,400 | 24% | 19,932 |
| Sea Beach | 59 St | 8 Av | 4:30 PM to 5:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,123 | 38% | 10,840 | 33% | 12,600 | 25% | 16,308 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,798 | 42% | 11,300 | 40% | 12,100 | 30% | 15,950 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,977 | 40% | 10,000 | 36% | 11,000 | 27% | 14,500 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,531 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,340 | 59% | 7,360 | 47% | 9,280 | 35% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,329 | 38% | 11,480 | 34% | 12,760 | 25% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,538 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,326 | 33% | 12,960 | 31% | 13,920 | 23% | 18,864 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,101 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,056 | 32% | 12,500 | 28% | 14,500 | 20% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,997 | 32% | 12,500 | 28% | 14,500 | 20% | 20,250 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,920 | 45% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,919 | 45% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,869 | 61% | 6,350 | 27% | 14,250 | 20% | 19,185 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 4:15 PM to 5:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 3,374 | 16% | 21,600 | 13% | 25,600 | 10% | 34,320 |
| Jamaica express | Myrtle Av | Marcy Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,838 | 38% | 10,000 | 33% | 11,600 | 24% | 15,720 |
| Jamaica express | Marcy Av | Myrtle Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,944 | 26% | 11,480 | 23% | 12,760 | 17% | 17,292 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 4:00 PM to 5:00 PM | 16 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 16.0 | 3,838 | 36% | 10,560 | 36% | 10,560 | 28% | 13,920 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,090 | 18% | 11,880 | 18% | 11,880 | 13% | 15,660 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,736 | 23% | 16,500 | 23% | 16,500 | 17% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,822 | 14% | 19,800 | 14% | 19,800 | 11% | 26,100 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:00 PM to 12:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,726 | 97% | 3,850 | 37% | 10,150 | 26% | 14,175 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,961 | 41% | 7,287 | 32% | 9,188 | 23% | 12,673 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,705 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,331 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Crosstown | Metropolitan Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,680 | 80% | 4,600 | 63% | 5,800 | 45% | 8,100 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,497 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,558 | 38% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,688 | 25% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,503 | 34% | 10,300 | 29% | 12,100 | 22% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,552 | 29% | 8,800 | 26% | 9,900 | 20% | 13,050 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,393 | 85% | 4,000 | 39% | 8,800 | 29% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 7:45 AM to 8:45 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 2,238 | 14% | 16,500 | 14% | 16,500 | 10% | 21,750 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 9:45 PM to 10:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,392 | 77% | 4,400 | 29% | 11,600 | 22% | 15,720 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,996 | 35% | 8,680 | 29% | 10,440 | 21% | 14,148 |
| Nassau St | Delancey St-Essex St | Bowery | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,385 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,748 | 21% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,306 | 75% | 4,400 | 29% | 11,600 | 21% | 15,720 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,784 | 38% | 7,360 | 30% | 9,280 | 22% | 12,576 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 2,970 | 83% | 3,600 | 42% | 7,000 | 33% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,504 | 52% | 2,880 | 27% | 5,600 | 21% | 7,248 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,702 | 37% | 7,360 | 29% | 9,280 | 21% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 3:45 PM to 4:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,003 | 27% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 2,693 | 21% | 12,600 | 20% | 13,200 | 15% | 17,400 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,871 | 25% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,299 | 50% | 4,600 | 40% | 5,800 | 28% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 3:45 PM to 4:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,189 | 48% | 4,600 | 38% | 5,800 | 27% | 8,100 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,277 | 35% | 6,500 | 30% | 7,700 | 22% | 10,150 |
| Dyre Av | E 180 St | Morris Park | 4:15 PM to 5:15 PM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,636 | 19% | 8,800 | 17% | 9,900 | 13% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,133 | 9% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,714 | 8% | 21,600 | 7% | 25,600 | 5% | 34,320 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,077 | 28% | 7,360 | 22% | 9,280 | 17% | 12,576 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,076 | 24% | 8,680 | 20% | 10,440 | 15% | 14,148 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,929 | 15% | 12,500 | 13% | 14,500 | 10% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,473 | 12% | 12,500 | 10% | 14,500 | 7% | 20,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,852 | 10% | 17,800 | 9% | 19,800 | 7% | 26,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,464 | 12% | 11,800 | 11% | 13,200 | 8% | 17,400 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,339 | 58% | 2,300 | 46% | 2,900 | 34% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 788 | 34% | 2,300 | 27% | 2,900 | 20% | 3,930 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,319 | 7% | 19,900 | 6% | 20,300 | 5% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,093 | 5% | 21,750 | 5% | 21,750 | 4% | 29,475 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,132 | 7% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 882 | 11% | 8,050 | 9% | 10,150 | 6% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 850 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 782 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 6:45 AM to 7:45 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 698 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:15 PM to 5:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 583 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 572 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 520 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 469 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:00 PM to 4:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 273 | 6% | 4,400 | 2% | 11,600 | 2% | 15,720 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 253 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 228 | 4% | 5,175 | 4% | 6,525 | 3% | 9,112 |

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
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,839 | 94% | 8,360 | 81% | 9,680 | 61% | 12,760 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,034 | 137% | 4,400 | 62% | 9,680 | 47% | 12,760 |
| Crosstown | Broadway | Metropolitan Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,523 | 88% | 4,025 | 69% | 5,075 | 50% | 7,088 |
| Crosstown | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,174 | 79% | 4,025 | 63% | 5,075 | 45% | 7,088 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 13,626 | 69% | 19,720 | 69% | 19,720 | 51% | 26,724 |
| Canarsie | 1 Av | 3 Av | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,838 | 55% | 19,720 | 55% | 19,720 | 41% | 26,724 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 12,615 | 76% | 16,500 | 67% | 18,700 | 51% | 24,650 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 13,500 | 72% | 18,800 | 65% | 20,900 | 49% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 12,712 | 66% | 19,360 | 66% | 19,360 | 50% | 25,520 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,387 | 114% | 3,850 | 52% | 8,470 | 39% | 11,165 |
| Flushing express | 61 St-Woodside | Junction Blvd | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,828 | 71% | 11,000 | 65% | 12,100 | 49% | 15,950 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 6,853 | 41% | 16,720 | 40% | 16,940 | 31% | 22,330 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 24,052 | 67% | 36,100 | 64% | 37,700 | 47% | 51,090 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 3:30 PM to 4:30 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 17,193 | 60% | 28,700 | 54% | 31,900 | 40% | 43,230 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 24,011 | 67% | 36,100 | 64% | 37,700 | 47% | 51,090 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 3:45 PM to 4:45 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 17,498 | 61% | 28,700 | 55% | 31,900 | 40% | 43,230 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 11:15 PM to 12:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 4,136 | 138% | 3,000 | 63% | 6,600 | 48% | 8,700 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,984 | 120% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 5,745 | 65% | 8,800 | 58% | 9,900 | 44% | 13,050 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,220 | 59% | 13,900 | 57% | 14,300 | 44% | 18,850 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 12,020 | 64% | 18,800 | 58% | 20,900 | 44% | 27,550 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,370 | 57% | 20,100 | 52% | 22,000 | 39% | 29,000 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,643 | 72% | 9,200 | 57% | 11,600 | 41% | 16,200 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 6:45 AM to 7:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 8,009 | 56% | 14,350 | 50% | 15,950 | 36% | 22,275 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,886 | 61% | 16,200 | 57% | 17,400 | 42% | 23,580 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 3:45 PM to 4:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,329 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,061 | 121% | 5,000 | 55% | 11,000 | 42% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,498 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,834 | 64% | 7,600 | 55% | 8,800 | 42% | 11,600 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 4:30 AM to 5:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 479 | 96% | 500 | 44% | 1,100 | 33% | 1,450 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 9,782 | 41% | 23,900 | 39% | 25,300 | 29% | 33,350 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,187 | 67% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:45 PM to 6:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,637 | 61% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 746 | 104% | 720 | 53% | 1,400 | 41% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,994 | 92% | 2,160 | 47% | 4,200 | 37% | 5,436 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 619 | 86% | 720 | 44% | 1,400 | 34% | 1,812 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:15 AM to 6:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,224 | 57% | 2,160 | 29% | 4,200 | 23% | 5,436 |
| Lexington Av local | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,244 | 60% | 8,800 | 53% | 9,900 | 40% | 13,050 |
| Lexington Av local | 68 St-Hunter College | 59 St | 3:00 PM to 4:00 PM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 7,937 | 106% | 7,500 | 48% | 16,500 | 36% | 21,750 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,181 | 57% | 16,200 | 53% | 17,400 | 39% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 1:00 AM to 2:00 AM | 3 ![F](/src/mta_od_data/bullets/F.svg) | 3.0 | 1,688 | 102% | 1,650 | 39% | 4,350 | 29% | 5,895 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,867 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,616 | 58% | 8,000 | 47% | 9,800 | 36% | 12,684 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 551 | 110% | 500 | 50% | 1,100 | 38% | 1,450 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:00 AM to 8:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 10.0 | 4,973 | 50% | 10,000 | 45% | 11,000 | 34% | 14,500 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,458 | 46% | 7,600 | 39% | 8,800 | 30% | 11,600 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 7:00 AM to 8:00 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,897 | 61% | 8,000 | 50% | 9,800 | 39% | 12,684 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,256 | 58% | 10,840 | 50% | 12,600 | 38% | 16,308 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 3:45 PM to 4:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 9,876 | 56% | 17,600 | 50% | 19,800 | 38% | 26,100 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,694 | 46% | 27,800 | 44% | 28,600 | 34% | 37,700 |
| 4 Av express | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 10,350 | 60% | 17,280 | 49% | 21,000 | 38% | 27,180 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,837 | 52% | 9,280 | 43% | 11,200 | 33% | 14,496 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 10:30 PM to 11:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 4,272 | 129% | 3,300 | 49% | 8,700 | 36% | 11,790 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 12:15 AM to 1:15 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 2,156 | 98% | 2,200 | 37% | 5,800 | 27% | 7,860 |
| Culver express | 7 Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 697 | 61% | 1,150 | 48% | 1,450 | 35% | 1,965 |
| Culver express | Jay St-MetroTech | 7 Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 454 | 39% | 1,150 | 31% | 1,450 | 23% | 1,965 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,204 | 125% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,968 | 40% | 17,360 | 33% | 20,880 | 25% | 28,296 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 10,610 | 57% | 18,746 | 47% | 22,376 | 34% | 31,113 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 10,180 | 49% | 20,596 | 43% | 23,826 | 31% | 33,138 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,153 | 55% | 20,120 | 47% | 23,800 | 36% | 30,804 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,684 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,340 | 59% | 7,360 | 47% | 9,280 | 35% | 12,576 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,613 | 56% | 6,440 | 44% | 8,120 | 33% | 11,004 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 503 | 101% | 500 | 46% | 1,100 | 35% | 1,450 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,227 | 82% | 1,500 | 37% | 3,300 | 28% | 4,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,163 | 33% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,510 | 100% | 2,500 | 46% | 5,500 | 35% | 7,250 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 4:00 PM to 5:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,852 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 4,935 | 51% | 9,700 | 45% | 11,000 | 34% | 14,500 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,021 | 40% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,175 | 54% | 18,850 | 45% | 22,850 | 33% | 30,909 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,718 | 44% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,598 | 52% | 10,840 | 44% | 12,600 | 34% | 16,308 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 7:00 AM to 8:00 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,842 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 10,761 | 53% | 20,130 | 44% | 24,250 | 33% | 32,721 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,844 | 51% | 17,330 | 41% | 21,350 | 31% | 28,671 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 12:15 AM to 1:15 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) | 3.0 | 1,844 | 85% | 2,160 | 44% | 4,200 | 34% | 5,436 |
| Broadway local | 23 St | 14 St-Union Sq | 11:30 PM to 12:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,599 | 71% | 6,480 | 36% | 12,600 | 28% | 16,308 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,562 | 55% | 6,440 | 44% | 8,120 | 32% | 11,004 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,919 | 45% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 6:15 PM to 7:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 7,695 | 96% | 8,000 | 44% | 17,600 | 33% | 23,200 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 3:30 PM to 4:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 8,835 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| Jamaica local | Marcy Av | Hewes St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,027 | 115% | 1,760 | 44% | 4,640 | 32% | 6,288 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,715 | 43% | 8,680 | 36% | 10,440 | 26% | 14,148 |
| Brighton express | Church Av | Prospect Park | 7:15 AM to 8:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,689 | 52% | 10,850 | 44% | 13,050 | 31% | 18,225 |
| Brighton express | Prospect Park | Church Av | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,043 | 50% | 8,050 | 40% | 10,150 | 29% | 14,175 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 3:45 PM to 4:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 9,429 | 52% | 18,137 | 42% | 22,238 | 31% | 30,898 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 9:00 AM to 10:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 8,509 | 45% | 18,746 | 38% | 22,376 | 27% | 31,113 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,327 | 49% | 10,840 | 42% | 12,600 | 33% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,593 | 45% | 8,000 | 37% | 9,800 | 28% | 12,684 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,115 | 91% | 4,500 | 42% | 9,900 | 32% | 13,050 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 3:45 PM to 4:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 5,210 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,485 | 45% | 10,000 | 41% | 11,000 | 31% | 14,500 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,558 | 47% | 7,600 | 40% | 8,800 | 31% | 11,600 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,952 | 107% | 2,750 | 41% | 7,250 | 29% | 10,125 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 2,010 | 91% | 2,200 | 35% | 5,800 | 25% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,299 | 50% | 4,600 | 40% | 5,800 | 28% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,006 | 50% | 4,025 | 40% | 5,075 | 28% | 7,088 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 431 | 48% | 900 | 39% | 1,100 | 30% | 1,450 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,999 | 36% | 13,900 | 35% | 14,300 | 27% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,777 | 39% | 4,500 | 32% | 5,500 | 25% | 7,250 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,812 | 102% | 2,750 | 39% | 7,250 | 28% | 10,125 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 4:15 PM to 5:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,705 | 40% | 14,296 | 32% | 18,026 | 23% | 25,038 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,255 | 48% | 6,720 | 39% | 8,400 | 30% | 10,872 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,291 | 29% | 8,000 | 23% | 9,800 | 18% | 12,684 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,393 | 85% | 4,000 | 39% | 8,800 | 29% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:15 PM to 4:15 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,909 | 55% | 3,500 | 25% | 7,700 | 19% | 10,150 |
| Sea Beach | 8 Av | 59 St | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,774 | 47% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,358 | 42% | 8,000 | 34% | 9,800 | 26% | 12,684 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,716 | 46% | 18,890 | 38% | 22,750 | 29% | 30,483 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 7,126 | 41% | 17,330 | 33% | 21,350 | 25% | 28,671 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,104 | 48% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,230 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,494 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 3:45 PM to 4:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,926 | 43% | 9,200 | 34% | 11,600 | 25% | 15,720 |
| Brighton local | Parkside Av | Prospect Park | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,723 | 44% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| Brighton local | Prospect Park | Parkside Av | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,425 | 43% | 8,000 | 35% | 9,800 | 27% | 12,684 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,888 | 41% | 14,350 | 37% | 15,950 | 27% | 21,615 |
| Culver local | Jay St-MetroTech | Bergen St | 3:45 PM to 4:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,835 | 42% | 9,200 | 33% | 11,600 | 24% | 15,720 |
| 4 Av local | Atlantic Av | Union St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,280 | 47% | 9,200 | 37% | 11,600 | 27% | 15,720 |
| 4 Av local | Union St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,528 | 42% | 10,850 | 35% | 13,050 | 26% | 17,685 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 7,777 | 44% | 17,740 | 37% | 21,300 | 27% | 28,458 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:45 AM to 9:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 7,243 | 45% | 16,050 | 36% | 19,950 | 27% | 26,859 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 4:00 PM to 5:00 PM | 16 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 16.0 | 3,838 | 36% | 10,560 | 36% | 10,560 | 28% | 13,920 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:15 AM to 10:15 AM | 16 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 16.0 | 1,877 | 39% | 4,800 | 18% | 10,560 | 13% | 13,920 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 6,164 | 45% | 13,620 | 36% | 17,100 | 27% | 23,022 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 7,089 | 44% | 16,180 | 36% | 19,900 | 27% | 26,646 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,565 | 95% | 1,650 | 36% | 4,350 | 27% | 5,895 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,136 | 33% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 2 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,765 | 79% | 3,500 | 36% | 7,700 | 27% | 10,150 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,938 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 10,628 | 40% | 26,760 | 36% | 29,800 | 27% | 39,276 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![W](/src/mta_od_data/bullets/W.svg) | 20.0 | 10,134 | 41% | 24,970 | 36% | 28,450 | 27% | 37,617 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 11:00 PM to 12:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,471 | 69% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 7:15 AM to 8:15 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 12.0 | 5,798 | 37% | 15,840 | 35% | 16,800 | 27% | 21,744 |
| Jamaica express | Myrtle Av | Marcy Av | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,216 | 44% | 2,760 | 35% | 3,480 | 26% | 4,716 |
| Jamaica express | Marcy Av | Myrtle Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,776 | 32% | 8,680 | 27% | 10,440 | 20% | 14,148 |
| Queens Blvd local | Queens Plaza | 36 St | 10:30 PM to 11:30 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 3,037 | 92% | 3,300 | 35% | 8,700 | 26% | 11,790 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:00 AM to 8:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 8,151 | 42% | 19,530 | 35% | 23,490 | 26% | 31,833 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,828 | 44% | 6,440 | 35% | 8,120 | 26% | 11,004 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,867 | 39% | 7,360 | 31% | 9,280 | 23% | 12,576 |
| Nassau St | Bowery | Delancey St-Essex St | 11:30 PM to 12:30 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 2,015 | 92% | 2,200 | 35% | 5,800 | 26% | 7,860 |
| Nassau St | Delancey St-Essex St | Bowery | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,890 | 33% | 8,680 | 28% | 10,440 | 20% | 14,148 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,015 | 44% | 9,200 | 35% | 11,600 | 25% | 16,200 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,951 | 37% | 8,050 | 29% | 10,150 | 21% | 14,175 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,193 | 43% | 7,360 | 34% | 9,280 | 25% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,448 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,870 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 3:45 PM to 4:45 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 3,262 | 41% | 8,050 | 32% | 10,150 | 24% | 13,755 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,513 | 39% | 6,500 | 33% | 7,700 | 25% | 10,150 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,184 | 59% | 2,000 | 27% | 4,400 | 20% | 5,800 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,766 | 71% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,152 | 31% | 16,400 | 28% | 18,700 | 21% | 24,650 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,313 | 84% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,919 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,304 | 36% | 17,600 | 32% | 19,800 | 24% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 9:30 PM to 10:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,677 | 67% | 2,500 | 30% | 5,500 | 23% | 7,250 |
| Dyre Av | Morris Park | E 180 St | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,098 | 39% | 5,400 | 32% | 6,600 | 24% | 8,700 |
| Dyre Av | E 180 St | Morris Park | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,405 | 26% | 5,400 | 21% | 6,600 | 16% | 8,700 |
| Nostrand Av | Sterling St | President St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,814 | 35% | 16,400 | 31% | 18,700 | 24% | 24,650 |
| Nostrand Av | President St | Sterling St | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,920 | 64% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| Concourse local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,671 | 39% | 6,900 | 31% | 8,700 | 22% | 12,150 |
| Concourse local | 145 St | 155 St | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,155 | 55% | 5,760 | 28% | 11,200 | 22% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,676 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 3:15 PM to 4:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,107 | 60% | 3,500 | 27% | 7,700 | 21% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,424 | 37% | 9,200 | 30% | 11,600 | 21% | 16,200 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,987 | 78% | 3,850 | 29% | 10,150 | 21% | 14,175 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,702 | 37% | 7,360 | 29% | 9,280 | 21% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,940 | 30% | 6,440 | 24% | 8,120 | 18% | 11,004 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,648 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,780 | 30% | 9,200 | 24% | 11,600 | 18% | 15,720 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 572 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 520 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 5:45 AM to 6:45 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 616 | 70% | 880 | 27% | 2,320 | 20% | 3,144 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,814 | 33% | 5,520 | 26% | 6,960 | 19% | 9,432 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,636 | 30% | 5,520 | 24% | 6,960 | 17% | 9,432 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 4:00 PM to 5:00 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 5,172 | 25% | 20,570 | 25% | 20,570 | 19% | 27,115 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:15 AM to 9:15 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 18.0 | 4,983 | 23% | 21,780 | 23% | 21,780 | 17% | 28,710 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,249 | 26% | 12,600 | 25% | 13,200 | 19% | 17,400 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 3:30 PM to 4:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,128 | 19% | 11,300 | 18% | 12,100 | 13% | 15,950 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,784 | 27% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,871 | 25% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,204 | 55% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 3:45 PM to 4:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,091 | 24% | 4,600 | 19% | 5,800 | 13% | 8,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,296 | 17% | 7,600 | 15% | 8,800 | 11% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,127 | 13% | 8,800 | 11% | 9,900 | 9% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,022 | 13% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,241 | 11% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 838 | 12% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 814 | 12% | 6,900 | 9% | 8,700 | 7% | 11,790 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:00 AM to 8:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 658 | 10% | 6,720 | 8% | 8,400 | 6% | 10,872 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 557 | 7% | 8,000 | 6% | 9,800 | 4% | 12,684 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,271 | 8% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,093 | 5% | 21,750 | 5% | 21,750 | 4% | 29,475 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:00 AM to 8:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 611 | 9% | 6,720 | 7% | 8,400 | 6% | 10,872 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 766 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 165 | 7% | 2,300 | 6% | 2,900 | 4% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 141 | 13% | 1,100 | 5% | 2,900 | 3% | 4,050 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 469 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 235 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |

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
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 27,370 | 63% | 43,500 | 63% | 43,500 | 46% | 58,950 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,241 | 63% | 41,650 | 62% | 42,050 | 46% | 56,985 |
| 53 St | Queens Plaza | Court Sq-23 St | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 25,806 | 59% | 43,500 | 59% | 43,500 | 44% | 58,950 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 20,580 | 49% | 41,650 | 49% | 42,050 | 36% | 56,985 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 19,922 | 48% | 41,650 | 47% | 42,050 | 35% | 56,985 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 19,723 | 45% | 43,500 | 45% | 43,500 | 33% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 19,584 | 45% | 43,500 | 45% | 43,500 | 33% | 58,950 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 17,053 | 41% | 41,650 | 41% | 42,050 | 30% | 56,985 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 15,146 | 57% | 26,500 | 55% | 27,500 | 42% | 36,250 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,733 | 58% | 25,200 | 56% | 26,400 | 42% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 14,563 | 48% | 30,250 | 48% | 30,250 | 37% | 39,875 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 14,176 | 68% | 20,880 | 68% | 20,880 | 50% | 28,296 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 14,170 | 33% | 43,500 | 33% | 43,500 | 24% | 58,950 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 13,952 | 48% | 29,040 | 48% | 29,040 | 36% | 38,280 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,884 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:45 PM to 6:45 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 13,826 | 66% | 20,880 | 66% | 20,880 | 49% | 28,296 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 13,663 | 52% | 26,500 | 50% | 27,500 | 38% | 36,250 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 13,513 | 57% | 23,900 | 53% | 25,300 | 41% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,378 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,378 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 13,024 | 53% | 24,360 | 53% | 24,360 | 39% | 33,012 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 12,846 | 62% | 20,880 | 62% | 20,880 | 45% | 28,296 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 12,842 | 46% | 27,996 | 43% | 29,626 | 31% | 41,238 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 7:45 AM to 8:45 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 12,804 | 42% | 30,487 | 40% | 32,388 | 28% | 45,073 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,694 | 46% | 27,800 | 44% | 28,600 | 34% | 37,700 |
| Lexington Av express | 59 St | Grand Central-42 St | 7:30 AM to 8:30 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 12,646 | 48% | 26,500 | 46% | 27,500 | 35% | 36,250 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,637 | 52% | 24,360 | 52% | 24,360 | 38% | 33,012 |
| Canarsie | Bedford Av | 1 Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,615 | 52% | 24,360 | 52% | 24,360 | 38% | 33,012 |
| Lexington Av express | Grand Central-42 St | 59 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,521 | 50% | 25,200 | 47% | 26,400 | 36% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,518 | 38% | 32,670 | 38% | 32,670 | 29% | 43,065 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,503 | 38% | 32,670 | 38% | 32,670 | 29% | 43,065 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 4:45 PM to 5:45 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 28.0 | 12,444 | 31% | 39,800 | 31% | 40,600 | 23% | 55,020 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,411 | 50% | 24,800 | 44% | 28,000 | 34% | 36,240 |
| 4 Av express | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 18.0 | 12,381 | 57% | 21,680 | 49% | 25,200 | 38% | 32,616 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,338 | 49% | 25,200 | 47% | 26,400 | 35% | 34,800 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,153 | 61% | 20,000 | 55% | 22,000 | 42% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 12,010 | 37% | 32,670 | 37% | 32,670 | 28% | 43,065 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 11,911 | 59% | 20,100 | 54% | 22,000 | 41% | 29,000 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,826 | 59% | 20,000 | 54% | 22,000 | 41% | 29,000 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 11,763 | 55% | 21,300 | 51% | 23,100 | 39% | 30,450 |
| Broadway express | 14 St-Union Sq | Canal St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,676 | 54% | 21,680 | 46% | 25,200 | 36% | 32,616 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,672 | 54% | 21,680 | 46% | 25,200 | 36% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 11,598 | 38% | 30,250 | 38% | 30,250 | 29% | 39,875 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 11,574 | 40% | 29,037 | 37% | 30,938 | 27% | 43,048 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 11,556 | 35% | 32,670 | 35% | 32,670 | 27% | 43,065 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 11,549 | 38% | 30,487 | 36% | 32,388 | 26% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,503 | 53% | 21,680 | 46% | 25,200 | 35% | 32,616 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,488 | 53% | 21,780 | 45% | 25,700 | 33% | 34,746 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,483 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,435 | 46% | 24,900 | 40% | 28,500 | 30% | 38,370 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 11,415 | 53% | 21,400 | 49% | 23,100 | 37% | 30,450 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 11,414 | 49% | 23,340 | 42% | 27,100 | 31% | 36,558 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,309 | 36% | 31,600 | 33% | 34,000 | 25% | 44,712 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 11,295 | 37% | 30,487 | 35% | 32,388 | 25% | 45,073 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 11,288 | 37% | 30,130 | 35% | 32,650 | 26% | 43,053 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 11,262 | 34% | 32,670 | 34% | 32,670 | 26% | 43,065 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,150 | 51% | 21,750 | 51% | 21,750 | 38% | 29,475 |
| Canarsie | Lorimer St | Bedford Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 11,103 | 46% | 24,360 | 46% | 24,360 | 34% | 33,012 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,097 | 51% | 21,690 | 43% | 25,650 | 32% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 4:45 PM to 5:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 11,094 | 38% | 29,040 | 38% | 29,040 | 29% | 38,280 |
| Lexington Av express | 86 St | 125 St | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,946 | 58% | 18,900 | 52% | 20,900 | 40% | 27,550 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:00 PM to 6:00 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,888 | 48% | 22,640 | 43% | 25,520 | 31% | 34,584 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 10,870 | 50% | 21,600 | 42% | 25,600 | 32% | 34,320 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 10,824 | 43% | 25,200 | 41% | 26,400 | 31% | 34,800 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 10,797 | 51% | 21,300 | 47% | 23,100 | 35% | 30,450 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,770 | 46% | 23,200 | 46% | 23,200 | 33% | 32,400 |
| Canarsie | Bedford Av | Lorimer St | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 10,755 | 52% | 20,880 | 52% | 20,880 | 38% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 10,741 | 38% | 27,996 | 36% | 29,626 | 26% | 41,238 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:45 PM to 5:45 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 10,637 | 37% | 29,110 | 34% | 31,030 | 25% | 42,051 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 10,558 | 45% | 23,240 | 40% | 26,600 | 31% | 34,428 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 10,512 | 45% | 23,560 | 39% | 26,680 | 29% | 36,156 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 10,462 | 49% | 21,400 | 45% | 23,100 | 34% | 30,450 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 10,415 | 34% | 30,250 | 34% | 30,250 | 26% | 39,875 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 10,412 | 34% | 30,250 | 34% | 30,250 | 26% | 39,875 |
| 4 Av express | Atlantic Av | 36 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 18.0 | 10,342 | 48% | 21,680 | 41% | 25,200 | 32% | 32,616 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 10,285 | 44% | 23,340 | 38% | 27,100 | 28% | 36,558 |
| Canarsie | Graham Av | Lorimer St | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 10,221 | 42% | 24,360 | 42% | 24,360 | 31% | 33,012 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 10,198 | 48% | 21,300 | 44% | 23,100 | 33% | 30,450 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,174 | 54% | 18,800 | 49% | 20,900 | 37% | 27,550 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 10,078 | 43% | 23,250 | 37% | 27,050 | 28% | 36,345 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,045 | 32% | 31,460 | 32% | 31,460 | 24% | 41,470 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 10,028 | 40% | 25,200 | 38% | 26,400 | 29% | 34,800 |
| Flushing local | 69 St | 61 St-Woodside | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 10,019 | 31% | 32,670 | 31% | 32,670 | 23% | 43,065 |
| Broadway-7 Av express | Chambers St | 14 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 9,996 | 50% | 20,000 | 45% | 22,000 | 34% | 29,000 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:45 PM to 5:45 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,992 | 42% | 23,630 | 37% | 27,150 | 27% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 9,944 | 30% | 32,670 | 30% | 32,670 | 23% | 43,065 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 9,820 | 34% | 28,580 | 32% | 30,740 | 24% | 41,658 |
| Broadway-7 Av express | 72 St | 96 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 9,798 | 49% | 20,000 | 45% | 22,000 | 34% | 29,000 |
| Flushing local | 74 St-Broadway | 69 St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 9,741 | 30% | 32,670 | 30% | 32,670 | 23% | 43,065 |
| Canarsie | Grand St | Graham Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 9,680 | 40% | 24,360 | 40% | 24,360 | 29% | 33,012 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 9,677 | 39% | 24,800 | 35% | 28,000 | 27% | 36,240 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,640 | 44% | 21,690 | 38% | 25,650 | 28% | 34,533 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 9,535 | 32% | 30,130 | 29% | 32,650 | 22% | 43,053 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,515 | 42% | 22,640 | 37% | 25,520 | 28% | 34,584 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,502 | 38% | 25,200 | 36% | 26,400 | 27% | 34,800 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,501 | 48% | 19,720 | 48% | 19,720 | 36% | 26,724 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 9,499 | 41% | 23,250 | 35% | 27,050 | 26% | 36,345 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 5:00 PM to 6:00 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 9,467 | 36% | 26,500 | 34% | 27,500 | 26% | 36,250 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 24.0 | 9,450 | 31% | 30,430 | 29% | 32,190 | 22% | 43,623 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 4:45 PM to 5:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 9,307 | 32% | 29,040 | 32% | 29,040 | 24% | 38,280 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,267 | 43% | 21,710 | 37% | 25,230 | 27% | 34,191 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 9,253 | 44% | 20,880 | 44% | 20,880 | 33% | 28,296 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,217 | 41% | 22,640 | 36% | 25,520 | 27% | 34,584 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,208 | 39% | 23,900 | 36% | 25,300 | 28% | 33,350 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,181 | 57% | 16,200 | 53% | 17,400 | 39% | 23,580 |
| Canarsie | Montrose Av | Grand St | 7:30 AM to 8:30 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 9,176 | 42% | 22,040 | 42% | 22,040 | 31% | 29,868 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,167 | 42% | 21,750 | 42% | 21,750 | 30% | 30,375 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) | 14.0 | 9,158 | 55% | 16,720 | 54% | 16,940 | 41% | 22,330 |
| 53 St | 5 Av/53 St | 7 Av | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 9,148 | 42% | 21,750 | 42% | 21,750 | 31% | 29,475 |
| Canarsie | Morgan Av | Montrose Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 9,129 | 37% | 24,360 | 37% | 24,360 | 28% | 33,012 |
| Fulton St express | Utica Av | Nostrand Av | 7:15 AM to 8:15 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 9,085 | 46% | 19,900 | 45% | 20,300 | 32% | 28,350 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 9,002 | 27% | 33,500 | 25% | 35,500 | 19% | 46,830 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 4:30 PM to 5:30 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 8,991 | 45% | 19,900 | 44% | 20,300 | 33% | 27,510 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,965 | 43% | 20,900 | 43% | 20,900 | 33% | 27,550 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 8,957 | 36% | 25,200 | 34% | 26,400 | 26% | 34,800 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 8,932 | 38% | 23,250 | 33% | 27,050 | 25% | 36,345 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 8,931 | 41% | 21,690 | 35% | 25,650 | 26% | 34,533 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,885 | 40% | 22,000 | 40% | 22,000 | 31% | 29,000 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 8,868 | 40% | 22,000 | 40% | 22,000 | 31% | 29,000 |
| 53 St | 7 Av | 5 Av/53 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 8,835 | 41% | 21,750 | 41% | 21,750 | 30% | 29,475 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,834 | 41% | 21,690 | 34% | 25,650 | 26% | 34,533 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,823 | 42% | 20,900 | 42% | 20,900 | 32% | 27,550 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,817 | 41% | 21,690 | 34% | 25,650 | 26% | 34,533 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 8,776 | 44% | 20,000 | 40% | 22,000 | 30% | 29,000 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 8,726 | 37% | 23,900 | 34% | 25,300 | 26% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 8,710 | 26% | 33,880 | 26% | 33,880 | 20% | 44,660 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 8,676 | 39% | 22,500 | 33% | 26,100 | 25% | 35,370 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,630 | 31% | 27,996 | 29% | 29,626 | 21% | 41,238 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 7:15 AM to 8:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 8,584 | 27% | 31,460 | 27% | 31,460 | 21% | 41,470 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,554 | 43% | 20,040 | 35% | 24,200 | 26% | 32,508 |
| Canarsie | Grand St | Montrose Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,530 | 43% | 19,720 | 43% | 19,720 | 32% | 26,724 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,449 | 42% | 20,040 | 35% | 24,200 | 26% | 32,508 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 8,428 | 29% | 29,037 | 27% | 30,938 | 20% | 43,048 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 8,361 | 60% | 13,860 | 58% | 14,520 | 44% | 19,140 |
| Canarsie | DeKalb Av | Jefferson St | 7:30 AM to 8:30 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 8,355 | 36% | 23,200 | 36% | 23,200 | 27% | 31,440 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,338 | 38% | 21,690 | 33% | 25,650 | 24% | 34,533 |
| Canarsie | Jefferson St | Morgan Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 8,304 | 34% | 24,360 | 34% | 24,360 | 25% | 33,012 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 8,286 | 24% | 33,880 | 24% | 33,880 | 19% | 44,660 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,243 | 44% | 18,700 | 44% | 18,700 | 33% | 24,650 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,220 | 59% | 13,900 | 57% | 14,300 | 44% | 18,850 |
| 6 Av local | 23 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 8,192 | 28% | 29,110 | 26% | 31,030 | 19% | 42,051 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 8,181 | 54% | 15,290 | 52% | 15,730 | 39% | 20,735 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,174 | 44% | 18,700 | 44% | 18,700 | 33% | 24,650 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,131 | 37% | 21,690 | 32% | 25,650 | 24% | 34,533 |
| Lexington Av local | 59 St | 51 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 8,075 | 37% | 22,000 | 37% | 22,000 | 28% | 29,000 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,073 | 50% | 16,200 | 46% | 17,400 | 34% | 23,580 |
| Canarsie | Montrose Av | Morgan Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,070 | 41% | 19,720 | 41% | 19,720 | 30% | 26,724 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 8,042 | 38% | 20,900 | 38% | 20,900 | 29% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 8,022 | 34% | 23,900 | 32% | 25,300 | 24% | 33,350 |
| Fulton St express | Broadway Junction | Utica Av | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,017 | 37% | 21,750 | 37% | 21,750 | 26% | 30,375 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 6:00 PM to 7:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,014 | 49% | 16,500 | 49% | 16,500 | 37% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,013 | 40% | 20,040 | 33% | 24,200 | 25% | 32,508 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 8,000 | 34% | 23,340 | 30% | 27,100 | 22% | 36,558 |
| Fulton St express | Nostrand Av | Utica Av | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,882 | 36% | 21,750 | 36% | 21,750 | 26% | 30,375 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 7,848 | 42% | 18,890 | 34% | 22,750 | 26% | 30,483 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,839 | 94% | 8,360 | 81% | 9,680 | 61% | 12,760 |
| Lexington Av local | 51 St | 59 St | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,697 | 39% | 19,800 | 39% | 19,800 | 29% | 26,100 |
| Broadway-7 Av express | 14 St | Chambers St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,650 | 38% | 20,100 | 35% | 22,000 | 26% | 29,000 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 7,648 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 6:00 PM to 7:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,640 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 7,601 | 36% | 20,880 | 36% | 20,880 | 27% | 28,296 |
| Lexington Av local | Grand Central-42 St | 51 St | 4:45 PM to 5:45 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,600 | 36% | 20,900 | 36% | 20,900 | 28% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 7,585 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 7:00 AM to 8:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 7,560 | 35% | 21,750 | 35% | 21,750 | 26% | 29,475 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,503 | 27% | 27,996 | 25% | 29,626 | 19% | 40,338 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 7,496 | 37% | 20,040 | 31% | 24,200 | 23% | 32,508 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 7,422 | 29% | 25,200 | 28% | 26,400 | 21% | 34,800 |
| Lexington Av local | Grand Central-42 St | 33 St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 7,401 | 35% | 20,900 | 35% | 20,900 | 27% | 27,550 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,374 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 7,371 | 42% | 17,740 | 35% | 21,300 | 26% | 28,458 |
| Canarsie | Morgan Av | Jefferson St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,355 | 37% | 19,720 | 37% | 19,720 | 28% | 26,724 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,354 | 37% | 20,000 | 33% | 22,000 | 25% | 29,000 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 7,352 | 36% | 20,160 | 32% | 23,200 | 23% | 31,440 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 7,332 | 23% | 31,850 | 22% | 34,050 | 16% | 44,865 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 4:30 PM to 5:30 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 7,326 | 27% | 27,260 | 25% | 29,580 | 18% | 40,086 |
| 6 Av local | 14 St | 23 St | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 7,304 | 25% | 29,110 | 24% | 31,030 | 17% | 42,051 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 4:00 PM to 5:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 7,301 | 75% | 9,680 | 67% | 10,890 | 51% | 14,355 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,264 | 44% | 16,500 | 44% | 16,500 | 33% | 21,750 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,194 | 52% | 13,900 | 50% | 14,300 | 38% | 18,850 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 6:00 PM to 7:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,182 | 44% | 16,500 | 44% | 16,500 | 33% | 21,750 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,182 | 26% | 27,996 | 24% | 29,626 | 18% | 40,338 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,180 | 36% | 19,775 | 32% | 22,475 | 23% | 30,728 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,167 | 86% | 8,360 | 74% | 9,680 | 56% | 12,760 |
| Fulton St express | Utica Av | Broadway Junction | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,135 | 31% | 23,200 | 31% | 23,200 | 22% | 32,400 |
| 8 Av local | 50 St | 42 St-PABT | 4:00 PM to 5:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 7,117 | 27% | 26,146 | 25% | 28,176 | 19% | 38,373 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 7,096 | 34% | 21,000 | 34% | 21,000 | 26% | 27,180 |
| Lexington Av local | 33 St | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,095 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| Lexington Av local | 28 St | 23 St-Baruch College | 4:30 PM to 5:30 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,083 | 34% | 20,900 | 34% | 20,900 | 26% | 27,550 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,076 | 51% | 13,900 | 49% | 14,300 | 38% | 18,850 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 7,073 | 37% | 18,900 | 34% | 20,900 | 26% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,062 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 7:15 AM to 8:15 AM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 7,058 | 34% | 20,880 | 34% | 20,880 | 25% | 28,296 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 4:15 PM to 5:15 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,057 | 34% | 20,900 | 34% | 20,900 | 26% | 27,550 |
| Lexington Av local | 33 St | 28 St | 4:45 PM to 5:45 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,034 | 34% | 20,900 | 34% | 20,900 | 26% | 27,550 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,024 | 33% | 21,300 | 30% | 23,100 | 23% | 30,450 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 4:45 PM to 5:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,012 | 43% | 16,200 | 40% | 17,400 | 30% | 23,580 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,925 | 58% | 11,960 | 49% | 14,000 | 38% | 18,120 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,920 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:45 PM to 5:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,915 | 32% | 21,750 | 32% | 21,750 | 23% | 30,375 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,906 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| 53 St | 7 Av | 50 St | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,902 | 32% | 21,750 | 32% | 21,750 | 23% | 29,475 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 6,872 | 38% | 18,150 | 38% | 18,150 | 29% | 23,925 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,871 | 42% | 16,200 | 39% | 17,400 | 29% | 23,580 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,822 | 23% | 30,200 | 21% | 32,600 | 16% | 42,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 8:00 AM to 9:00 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 6,810 | 19% | 35,090 | 19% | 35,090 | 15% | 46,255 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 6,809 | 32% | 21,000 | 32% | 21,000 | 25% | 27,180 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,805 | 124% | 5,500 | 56% | 12,100 | 43% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,783 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:15 PM to 5:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 6,782 | 39% | 17,330 | 32% | 21,350 | 24% | 28,671 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,728 | 50% | 13,520 | 44% | 15,400 | 34% | 19,932 |
| Broadway local | 49 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,709 | 22% | 30,060 | 21% | 32,700 | 16% | 43,206 |
| Canarsie | Jefferson St | DeKalb Av | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 6,693 | 34% | 19,720 | 34% | 19,720 | 25% | 26,724 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 6,691 | 20% | 33,500 | 19% | 35,500 | 14% | 46,830 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 6,653 | 23% | 28,580 | 22% | 30,740 | 16% | 41,658 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,636 | 31% | 21,300 | 29% | 23,100 | 22% | 30,450 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,627 | 92% | 7,200 | 47% | 14,000 | 37% | 18,120 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 4:00 PM to 5:00 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 6,617 | 41% | 16,200 | 38% | 17,400 | 27% | 24,300 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,595 | 43% | 15,290 | 42% | 15,730 | 32% | 20,735 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,588 | 82% | 8,000 | 37% | 17,600 | 28% | 23,200 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 6,562 | 41% | 16,200 | 38% | 17,400 | 28% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,550 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| Queens Blvd local | 36 St | Steinway St | 10:45 PM to 11:45 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) 7 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 6,546 | 85% | 7,700 | 32% | 20,300 | 24% | 27,510 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 7:00 AM to 8:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 6,538 | 33% | 19,530 | 28% | 23,490 | 21% | 31,833 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,523 | 47% | 13,900 | 46% | 14,300 | 35% | 18,850 |
| 4 Av express | 59 St | 36 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,475 | 52% | 12,400 | 46% | 14,000 | 36% | 18,120 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 4:30 PM to 5:30 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,457 | 30% | 21,750 | 30% | 21,750 | 21% | 30,375 |
| 8 Av express | Canal St | Chambers St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,443 | 30% | 21,750 | 30% | 21,750 | 21% | 30,375 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 6,433 | 23% | 28,480 | 21% | 31,200 | 16% | 41,088 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 6,422 | 45% | 14,350 | 40% | 15,950 | 29% | 22,275 |
| 8 Av express | 145 St | 125 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,410 | 51% | 12,500 | 44% | 14,500 | 32% | 20,250 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 4:45 PM to 5:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 2 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,405 | 49% | 13,080 | 42% | 15,400 | 32% | 19,932 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,398 | 29% | 21,750 | 29% | 21,750 | 21% | 30,375 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 6,373 | 56% | 11,300 | 53% | 12,100 | 40% | 15,950 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 6,351 | 38% | 16,560 | 30% | 20,880 | 22% | 28,296 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 6,334 | 28% | 22,446 | 25% | 25,276 | 18% | 34,443 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 6,332 | 32% | 19,900 | 31% | 20,300 | 23% | 27,510 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,314 | 45% | 14,100 | 38% | 16,500 | 29% | 21,750 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 2:30 PM to 3:30 PM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 6,312 | 115% | 5,500 | 52% | 12,100 | 40% | 15,950 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,304 | 36% | 17,600 | 32% | 19,800 | 24% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 5:00 PM to 6:00 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 6,299 | 24% | 26,500 | 23% | 27,500 | 17% | 36,250 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 5:30 PM to 6:30 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 6,283 | 26% | 23,900 | 25% | 25,300 | 19% | 33,350 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 6,255 | 28% | 22,000 | 28% | 22,000 | 22% | 29,000 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,241 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Flushing local | 61 St-Woodside | 69 St | 2:15 PM to 3:15 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 6,235 | 103% | 6,050 | 47% | 13,310 | 36% | 17,545 |
| Flushing local | 69 St | 74 St-Broadway | 2:15 PM to 3:15 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 6,235 | 103% | 6,050 | 47% | 13,310 | 36% | 17,545 |
| Culver local | Smith-9 Sts | Carroll St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,226 | 31% | 20,225 | 28% | 22,475 | 20% | 30,668 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,225 | 29% | 21,400 | 27% | 23,100 | 20% | 30,450 |
| 8 Av express | Chambers St | Canal St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,223 | 27% | 23,200 | 27% | 23,200 | 19% | 32,400 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,213 | 51% | 12,100 | 43% | 14,300 | 33% | 18,850 |
| 8 Av express | 14 St | 34 St-Penn Station | 4:30 PM to 5:30 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 6,211 | 43% | 14,350 | 39% | 15,950 | 28% | 22,275 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,193 | 38% | 16,500 | 38% | 16,500 | 28% | 21,750 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,192 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| Jerome Av local | 170 St | 167 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,186 | 45% | 13,900 | 43% | 14,300 | 33% | 18,850 |
| Lexington Av local | 68 St-Hunter College | 77 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,183 | 30% | 20,900 | 30% | 20,900 | 22% | 27,550 |
| Queens Blvd local | Steinway St | 46 St | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 6,169 | 80% | 7,700 | 30% | 20,300 | 22% | 27,510 |
| Astoria | Broadway | 36 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,114 | 29% | 21,000 | 29% | 21,000 | 22% | 27,180 |
| 8 Av local | 14 St | 23 St | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 6,087 | 23% | 26,146 | 22% | 28,176 | 16% | 38,373 |
| Queens Blvd local | Steinway St | 36 St | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 6,081 | 29% | 21,180 | 24% | 24,940 | 18% | 33,798 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,079 | 34% | 17,920 | 29% | 20,880 | 21% | 28,296 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,079 | 32% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,077 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 6,075 | 32% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,073 | 32% | 18,950 | 28% | 21,750 | 20% | 29,715 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 6,062 | 37% | 16,200 | 35% | 17,400 | 26% | 23,580 |
| Broadway-7 Av local | 72 St | 79 St | 4:30 PM to 5:30 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 6,035 | 43% | 13,900 | 42% | 14,300 | 32% | 18,850 |
| Flushing express | Junction Blvd | Mets-Willets Point | 5:00 PM to 6:00 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 11.0 | 6,030 | 49% | 12,430 | 45% | 13,310 | 34% | 17,545 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 6,011 | 21% | 28,480 | 19% | 31,200 | 15% | 41,088 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 15.0 | 5,998 | 35% | 17,096 | 29% | 20,926 | 21% | 29,088 |
| White Plains Rd local | Prospect Av | Intervale Av | 3:15 PM to 4:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,991 | 75% | 8,000 | 34% | 17,600 | 26% | 23,200 |
| Lexington Av local | 23 St-Baruch College | 28 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,980 | 75% | 8,000 | 34% | 17,600 | 26% | 23,200 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 5,976 | 60% | 10,000 | 54% | 11,000 | 41% | 14,500 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,959 | 32% | 18,850 | 26% | 22,850 | 20% | 30,369 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 4:30 PM to 5:30 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 5,957 | 32% | 18,560 | 32% | 18,560 | 24% | 25,152 |
| Broadway-7 Av local | 79 St | 72 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,952 | 36% | 16,500 | 36% | 16,500 | 27% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,949 | 36% | 16,500 | 36% | 16,500 | 27% | 21,750 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,948 | 36% | 16,500 | 36% | 16,500 | 27% | 21,750 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 5,933 | 47% | 12,500 | 41% | 14,500 | 29% | 20,250 |
| 8 Av express | 168 St | 145 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,932 | 47% | 12,500 | 41% | 14,500 | 29% | 20,250 |
| Canarsie | 14 St-Union Sq | 6 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 5,921 | 24% | 24,360 | 24% | 24,360 | 18% | 33,012 |
| Fulton St express | Euclid Av | Broadway Junction | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 5,920 | 27% | 21,750 | 27% | 21,750 | 19% | 30,375 |
| Queens Blvd local | Northern Blvd | 65 St | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,908 | 72% | 8,250 | 27% | 21,750 | 20% | 29,475 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 6:00 PM to 7:00 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 5,889 | 33% | 18,050 | 31% | 18,850 | 23% | 25,545 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,888 | 41% | 14,350 | 37% | 15,950 | 27% | 21,615 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,883 | 33% | 17,600 | 33% | 17,600 | 25% | 23,200 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,870 | 21% | 27,996 | 20% | 29,626 | 15% | 40,338 |
| Eastern Pkwy express | Borough Hall | Nevins St | 5:15 PM to 6:15 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 5,857 | 22% | 26,500 | 21% | 27,500 | 16% | 36,250 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 5,856 | 27% | 21,750 | 27% | 21,750 | 20% | 29,475 |
| Queens Blvd local | 46 St | Northern Blvd | 10:30 PM to 11:30 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) 7 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,854 | 76% | 7,700 | 29% | 20,300 | 21% | 27,510 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 7:15 AM to 8:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,843 | 56% | 10,430 | 46% | 12,650 | 35% | 16,461 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 7:30 AM to 8:30 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 5,838 | 27% | 21,300 | 25% | 23,100 | 19% | 30,450 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 4:45 PM to 5:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 5,827 | 27% | 21,750 | 27% | 21,750 | 19% | 30,375 |
| Lexington Av local | 110 St | 103 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,821 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,812 | 28% | 21,000 | 28% | 21,000 | 21% | 27,180 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 5,801 | 23% | 25,200 | 22% | 26,400 | 17% | 34,800 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 5,771 | 36% | 16,200 | 33% | 17,400 | 24% | 23,580 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,767 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,744 | 25% | 23,200 | 25% | 23,200 | 18% | 32,400 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 5,709 | 20% | 28,480 | 18% | 31,200 | 14% | 41,088 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 5,685 | 32% | 17,560 | 31% | 18,200 | 24% | 23,556 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,672 | 52% | 10,850 | 43% | 13,050 | 31% | 18,225 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,664 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,651 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 5,646 | 21% | 26,500 | 21% | 27,500 | 16% | 36,250 |
| Broadway local | 57 St-7 Av | 49 St | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 5,638 | 18% | 31,600 | 17% | 34,000 | 13% | 44,712 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:45 PM to 6:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,637 | 61% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,636 | 32% | 17,600 | 28% | 19,800 | 22% | 26,100 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,636 | 68% | 8,250 | 26% | 21,750 | 19% | 29,475 |
| Lexington Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,623 | 27% | 20,900 | 27% | 20,900 | 20% | 27,550 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 4:30 PM to 5:30 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,610 | 27% | 20,900 | 27% | 20,900 | 20% | 27,550 |
| Queens Blvd local | 46 St | Steinway St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 5,603 | 27% | 20,850 | 23% | 24,650 | 17% | 33,405 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 5,602 | 37% | 15,290 | 36% | 15,730 | 27% | 20,735 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,589 | 37% | 15,200 | 36% | 15,400 | 28% | 20,300 |
| Broadway-7 Av local | 79 St | 86 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,577 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,575 | 34% | 16,200 | 32% | 17,400 | 24% | 23,580 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 5,573 | 27% | 20,800 | 24% | 23,200 | 18% | 31,680 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 7:45 AM to 8:45 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 5,559 | 26% | 21,750 | 26% | 21,750 | 19% | 29,475 |
| 8 Av express | 125 St | 145 St | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,552 | 44% | 12,500 | 38% | 14,500 | 27% | 20,250 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,545 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,528 | 25% | 21,750 | 25% | 21,750 | 19% | 29,475 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,494 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 3:30 PM to 4:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,490 | 49% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| Lexington Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,486 | 26% | 20,900 | 26% | 20,900 | 20% | 27,550 |
| Culver local | Bergen St | Carroll St | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 5,483 | 35% | 15,450 | 29% | 18,850 | 21% | 25,785 |
| Nostrand Av | Winthrop St | Sterling St | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,482 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| White Plains Rd local | Intervale Av | Simpson St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,480 | 42% | 13,000 | 36% | 15,400 | 27% | 20,300 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,478 | 50% | 10,850 | 42% | 13,050 | 30% | 18,225 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,464 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,460 | 23% | 24,200 | 23% | 24,200 | 17% | 31,900 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,452 | 39% | 13,900 | 38% | 14,300 | 29% | 18,850 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 6:00 PM to 7:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,439 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,435 | 29% | 18,800 | 26% | 20,900 | 20% | 27,550 |
| Lexington Av local | 77 St | 86 St | 4:30 PM to 5:30 PM | 9 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 18.0 | 5,427 | 27% | 19,800 | 27% | 19,800 | 21% | 26,100 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,424 | 22% | 24,200 | 22% | 24,200 | 17% | 31,900 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,415 | 31% | 17,600 | 27% | 19,800 | 21% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,405 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,394 | 33% | 16,400 | 29% | 18,700 | 22% | 24,650 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,385 | 48% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| Broadway local | 23 St | 28 St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,378 | 29% | 18,480 | 24% | 22,800 | 18% | 30,216 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 4:15 PM to 5:15 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,369 | 26% | 20,900 | 26% | 20,900 | 19% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,345 | 37% | 14,350 | 34% | 15,950 | 25% | 21,615 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,327 | 39% | 13,520 | 35% | 15,400 | 27% | 19,932 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,327 | 49% | 10,840 | 42% | 12,600 | 33% | 16,308 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,323 | 30% | 17,600 | 27% | 19,800 | 20% | 26,100 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,321 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,315 | 27% | 19,900 | 26% | 20,300 | 19% | 27,510 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,277 | 30% | 17,600 | 27% | 19,800 | 20% | 26,100 |
| Broadway-7 Av local | 86 St | 79 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,273 | 27% | 19,800 | 27% | 19,800 | 20% | 26,100 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,268 | 33% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,257 | 30% | 17,600 | 27% | 19,800 | 20% | 26,100 |
| Brighton express | Newkirk Plaza | Church Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 5,252 | 42% | 12,500 | 36% | 14,500 | 26% | 20,250 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,250 | 63% | 8,360 | 54% | 9,680 | 41% | 12,760 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,243 | 19% | 27,996 | 18% | 29,626 | 13% | 40,338 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,238 | 48% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,237 | 30% | 17,600 | 26% | 19,800 | 20% | 26,100 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,210 | 37% | 13,900 | 36% | 14,300 | 28% | 18,850 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 5,193 | 27% | 19,530 | 22% | 23,490 | 16% | 31,833 |
| 8 Av local | 81 St | 72 St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 5,183 | 29% | 18,137 | 23% | 22,238 | 17% | 30,898 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,131 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| 8 Av local | 23 St | 14 St | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,122 | 78% | 6,600 | 29% | 17,400 | 21% | 23,940 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 5,110 | 26% | 19,720 | 26% | 19,720 | 19% | 26,724 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,096 | 43% | 11,960 | 36% | 14,000 | 28% | 18,120 |
| Lexington Av local | 86 St | 96 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,089 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 5:15 AM to 6:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,085 | 77% | 6,600 | 29% | 17,400 | 22% | 23,580 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 5,080 | 26% | 19,800 | 26% | 19,800 | 19% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,077 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,063 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,058 | 29% | 17,600 | 26% | 19,800 | 19% | 26,100 |
| Lexington Av local | Bleecker St | Astor Pl | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,058 | 24% | 20,900 | 24% | 20,900 | 18% | 27,550 |
| Broadway-7 Av local | 86 St | 96 St | 3:45 PM to 4:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,053 | 40% | 12,600 | 38% | 13,200 | 29% | 17,400 |
| Astoria | 36 Av | Broadway | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 5,049 | 26% | 19,280 | 26% | 19,600 | 20% | 25,368 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,049 | 22% | 23,200 | 22% | 23,200 | 16% | 32,400 |
| White Plains Rd local | Freeman St | 174 St | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,044 | 36% | 14,100 | 31% | 16,500 | 23% | 21,750 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,036 | 29% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| Queens Blvd local | Northern Blvd | 46 St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 5,035 | 24% | 20,850 | 20% | 24,650 | 15% | 33,405 |
| 4 Av local | Union St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,028 | 40% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 5,018 | 24% | 21,300 | 22% | 23,100 | 16% | 30,450 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,005 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,999 | 36% | 13,900 | 35% | 14,300 | 27% | 18,850 |
| White Plains Rd local | Simpson St | Freeman St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,985 | 38% | 13,000 | 32% | 15,400 | 25% | 20,300 |
| Fulton St express | Broadway Junction | Euclid Av | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 4,977 | 21% | 23,200 | 21% | 23,200 | 15% | 32,400 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,955 | 40% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Jerome Av local | 167 St | 170 St | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,937 | 44% | 11,300 | 41% | 12,100 | 31% | 15,950 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,926 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,918 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| 4 Av express | 36 St | 59 St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,902 | 45% | 10,840 | 39% | 12,600 | 30% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,901 | 40% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Culver local | Carroll St | Smith-9 Sts | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 4,887 | 32% | 15,450 | 26% | 18,850 | 19% | 25,785 |
| Broadway-7 Av local | 96 St | 86 St | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,885 | 28% | 17,600 | 28% | 17,600 | 21% | 23,200 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,884 | 39% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 7:45 PM to 8:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 23.0 | 4,884 | 39% | 12,650 | 15% | 33,350 | 11% | 45,195 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,870 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,866 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 4,857 | 24% | 20,000 | 22% | 22,000 | 17% | 29,000 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,849 | 20% | 24,296 | 18% | 26,726 | 13% | 36,408 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 7:30 AM to 8:30 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,847 | 39% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Sea Beach | 8 Av | 59 St | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 4,841 | 34% | 14,120 | 31% | 15,400 | 24% | 19,932 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,834 | 64% | 7,600 | 55% | 8,800 | 42% | 11,600 |
| Lexington Av local | 96 St | 103 St | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 4,832 | 27% | 17,600 | 27% | 17,600 | 21% | 23,200 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,820 | 25% | 18,950 | 22% | 21,750 | 16% | 29,715 |
| Nostrand Av | Church Av | Winthrop St | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 4,806 | 27% | 17,600 | 24% | 19,800 | 18% | 26,100 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,798 | 42% | 11,300 | 40% | 12,100 | 30% | 15,950 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,792 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,782 | 26% | 18,050 | 25% | 18,850 | 19% | 25,545 |
| 4 Av local | 45 St | 36 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,768 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 4,741 | 25% | 18,800 | 23% | 20,900 | 17% | 27,550 |
| Lexington Av local | Astor Pl | Bleecker St | 4:15 PM to 5:15 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 4,734 | 23% | 20,900 | 23% | 20,900 | 17% | 27,550 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 4,733 | 28% | 16,720 | 28% | 16,940 | 21% | 22,330 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,724 | 33% | 14,296 | 26% | 18,026 | 19% | 25,038 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,724 | 29% | 16,500 | 29% | 16,500 | 22% | 21,750 |
| 4 Av local | Prospect Av | 4 Av-9 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,724 | 39% | 11,970 | 33% | 14,450 | 24% | 19,497 |
| Astoria | 30 Av | Broadway | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,715 | 22% | 21,000 | 22% | 21,000 | 17% | 27,180 |
| 8 Av express | 145 St | 168 St | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,704 | 43% | 10,850 | 36% | 13,050 | 26% | 18,225 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 4:30 PM to 5:30 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,694 | 31% | 15,200 | 30% | 15,400 | 23% | 20,300 |
| Brighton local | Church Av | Parkside Av | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,682 | 38% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 4,676 | 33% | 14,350 | 29% | 15,950 | 22% | 21,615 |
| Jerome Av local | Burnside Av | 176 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,670 | 34% | 13,900 | 33% | 14,300 | 25% | 18,850 |
| Lexington Av local | 103 St | 110 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 4,660 | 58% | 8,000 | 26% | 17,600 | 20% | 23,200 |
| Queens Blvd local | 65 St | Northern Blvd | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,646 | 22% | 21,180 | 19% | 24,940 | 14% | 33,798 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,643 | 37% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| Broadway-7 Av local | 23 St | 28 St | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,642 | 84% | 5,500 | 38% | 12,100 | 29% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,617 | 33% | 13,900 | 32% | 14,300 | 24% | 18,850 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 4,617 | 33% | 14,100 | 28% | 16,500 | 21% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,616 | 30% | 15,200 | 30% | 15,400 | 23% | 20,300 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,610 | 58% | 8,000 | 26% | 17,600 | 20% | 23,200 |
| Broadway local | 14 St-Union Sq | 23 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,601 | 27% | 17,200 | 22% | 21,400 | 16% | 28,404 |
| Broadway local | 23 St | 14 St-Union Sq | 11:30 PM to 12:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,599 | 71% | 6,480 | 36% | 12,600 | 28% | 16,308 |
| Broadway local | 28 St | 23 St | 11:30 PM to 12:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,562 | 70% | 6,480 | 36% | 12,600 | 28% | 16,308 |
| Broadway local | 34 St-Herald Sq | 28 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,540 | 24% | 19,220 | 20% | 22,900 | 15% | 30,522 |
| 4 Av local | 4 Av-9 St | Union St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,536 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,531 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 7:00 AM to 8:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 4,531 | 22% | 20,850 | 18% | 24,650 | 14% | 33,405 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,513 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,505 | 36% | 12,400 | 32% | 14,000 | 25% | 18,120 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,501 | 23% | 19,800 | 23% | 19,800 | 17% | 26,100 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,471 | 27% | 16,400 | 24% | 18,700 | 18% | 24,650 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 4,469 | 20% | 22,446 | 18% | 25,276 | 13% | 34,443 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,429 | 25% | 17,600 | 22% | 19,800 | 17% | 26,100 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,397 | 21% | 21,180 | 18% | 24,940 | 13% | 33,798 |
| Broadway-7 Av local | 28 St | 23 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,393 | 22% | 19,800 | 22% | 19,800 | 17% | 26,100 |
| Canarsie | Wilson Av | Halsey St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,390 | 24% | 18,560 | 24% | 18,560 | 17% | 25,152 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 7:00 AM to 8:00 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,371 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,365 | 24% | 18,050 | 23% | 18,850 | 17% | 25,545 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,363 | 23% | 18,950 | 20% | 21,750 | 15% | 29,715 |
| Nostrand Av | Sterling St | Winthrop St | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 4,345 | 22% | 20,100 | 20% | 22,000 | 15% | 29,000 |
| Culver local | 4 Av-9 St | 7 Av | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 4,344 | 24% | 18,375 | 21% | 21,025 | 15% | 28,702 |
| 4 Av local | Union St | 4 Av-9 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,342 | 40% | 10,850 | 33% | 13,050 | 25% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,341 | 25% | 17,600 | 25% | 17,600 | 19% | 23,200 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,340 | 59% | 7,360 | 47% | 9,280 | 35% | 12,576 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,337 | 35% | 12,500 | 30% | 14,500 | 22% | 19,650 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,329 | 38% | 11,480 | 34% | 12,760 | 25% | 17,292 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,326 | 33% | 12,960 | 31% | 13,920 | 23% | 18,864 |
| 4 Av local | 25 St | Prospect Av | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,307 | 36% | 11,970 | 30% | 14,450 | 22% | 19,497 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,306 | 22% | 19,720 | 22% | 19,720 | 16% | 26,724 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,295 | 40% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 10:45 PM to 11:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,293 | 60% | 7,150 | 23% | 18,850 | 17% | 25,965 |
| Lexington Av local | 110 St | 116 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 4,293 | 24% | 17,600 | 24% | 17,600 | 19% | 23,200 |
| Brighton express | Prospect Park | Church Av | 5:00 PM to 6:00 PM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,291 | 47% | 9,200 | 37% | 11,600 | 26% | 16,200 |
| Jerome Av local | 170 St | Mt Eden Av | 3:30 PM to 4:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,278 | 43% | 10,000 | 39% | 11,000 | 30% | 14,500 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 4,273 | 21% | 19,900 | 21% | 20,300 | 16% | 27,510 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,265 | 23% | 18,850 | 19% | 22,850 | 14% | 30,369 |
| Brighton express | Kings Hwy | Newkirk Plaza | 7:00 AM to 8:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,262 | 39% | 10,850 | 33% | 13,050 | 23% | 18,225 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,257 | 21% | 19,900 | 21% | 20,300 | 15% | 28,350 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 5:15 AM to 6:15 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,237 | 64% | 6,600 | 24% | 17,400 | 18% | 23,580 |
| SAS Phase 1 | 86 St | 72 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 4,220 | 31% | 13,520 | 27% | 15,400 | 21% | 19,932 |
| Flushing local | 111 St | 103 St-Corona Plaza | 10:00 PM to 11:00 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,218 | 70% | 6,050 | 32% | 13,310 | 24% | 17,545 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,208 | 24% | 17,800 | 21% | 19,800 | 16% | 26,100 |
| Broadway-7 Av local | 18 St | 23 St | 3:30 PM to 4:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,200 | 33% | 12,600 | 32% | 13,200 | 24% | 17,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,197 | 21% | 19,900 | 21% | 20,300 | 15% | 28,350 |
| Broadway local | 8 St-NYU | Prince St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,174 | 64% | 6,480 | 33% | 12,600 | 26% | 16,308 |
| Lexington Av local | 116 St | 125 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 4,174 | 56% | 7,500 | 25% | 16,500 | 19% | 21,750 |
| 8 Av local | 86 St | 81 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,146 | 29% | 14,296 | 23% | 18,026 | 17% | 25,038 |
| Canarsie | 8 Av | 6 Av | 5:45 PM to 6:45 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 4,126 | 20% | 20,880 | 20% | 20,880 | 15% | 28,296 |
| White Plains Rd local | Simpson St | Intervale Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,124 | 27% | 15,300 | 23% | 17,600 | 18% | 23,200 |
| Sea Beach | 59 St | 8 Av | 4:30 PM to 5:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,123 | 38% | 10,840 | 33% | 12,600 | 25% | 16,308 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 4,120 | 50% | 8,250 | 19% | 21,750 | 14% | 29,475 |
| 4 Av local | 36 St | 25 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,118 | 34% | 11,970 | 28% | 14,450 | 21% | 19,497 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 16.0 | 4,108 | 51% | 8,000 | 23% | 17,600 | 18% | 23,200 |
| 4 Av local | 36 St | 45 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,108 | 38% | 10,850 | 31% | 13,050 | 23% | 17,685 |
| White Plains Rd local | Prospect Av | Jackson Av | 3:00 PM to 4:00 PM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 4,105 | 46% | 9,000 | 21% | 19,800 | 16% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 4,077 | 13% | 31,460 | 13% | 31,460 | 10% | 41,470 |
| Flushing local | Mets-Willets Point | 111 St | 10:00 PM to 11:00 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,069 | 67% | 6,050 | 31% | 13,310 | 23% | 17,545 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,068 | 41% | 10,000 | 35% | 11,600 | 26% | 15,720 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 7:15 AM to 8:15 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,059 | 31% | 13,100 | 28% | 14,300 | 22% | 18,850 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,056 | 32% | 12,500 | 28% | 14,500 | 20% | 20,250 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,050 | 37% | 10,850 | 31% | 13,050 | 23% | 17,685 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,047 | 29% | 13,900 | 28% | 14,300 | 21% | 18,850 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,039 | 40% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,018 | 32% | 12,400 | 29% | 14,000 | 22% | 18,120 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,000 | 35% | 11,480 | 31% | 12,760 | 23% | 17,292 |
| Jamaica local | Hewes St | Marcy Av | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 3,998 | 40% | 10,000 | 34% | 11,600 | 25% | 15,720 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,998 | 23% | 17,600 | 20% | 19,800 | 15% | 26,100 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,997 | 32% | 12,500 | 28% | 14,500 | 20% | 20,250 |
| Astoria | Broadway | 30 Av | 5:00 PM to 6:00 PM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 3,993 | 19% | 21,000 | 19% | 21,000 | 15% | 27,180 |
| Pelham express | Parkchester | Hunts Point Av | 6:45 AM to 7:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,989 | 35% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,986 | 31% | 13,000 | 26% | 15,400 | 20% | 20,300 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 16.0 | 3,984 | 50% | 8,000 | 23% | 17,600 | 17% | 23,200 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,977 | 40% | 10,000 | 36% | 11,000 | 27% | 14,500 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,972 | 24% | 16,500 | 24% | 16,500 | 18% | 21,750 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,965 | 32% | 12,400 | 28% | 14,000 | 22% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,963 | 55% | 7,200 | 28% | 14,000 | 22% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,953 | 31% | 12,600 | 30% | 13,200 | 23% | 17,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,950 | 28% | 13,900 | 28% | 14,300 | 21% | 18,850 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,920 | 45% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,919 | 45% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| 8 Av local | 72 St | 81 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,918 | 27% | 14,296 | 22% | 18,026 | 16% | 25,038 |
| 4 Av local | 53 St | 45 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,901 | 33% | 11,970 | 27% | 14,450 | 20% | 19,497 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:00 AM to 8:00 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,896 | 18% | 21,750 | 18% | 21,750 | 13% | 30,375 |
| Broadway-7 Av local | 14 St | 18 St | 3:30 PM to 4:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,895 | 31% | 12,600 | 30% | 13,200 | 22% | 17,400 |
| 8 Av express | 145 St | 125 St | 7:30 AM to 8:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,894 | 49% | 8,000 | 40% | 9,800 | 31% | 12,684 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,887 | 20% | 19,720 | 20% | 19,720 | 15% | 26,724 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,885 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,869 | 61% | 6,350 | 27% | 14,250 | 20% | 19,185 |
| 4 Av local | Prospect Av | 25 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,864 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 9:45 PM to 10:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,862 | 88% | 4,400 | 33% | 11,600 | 25% | 15,720 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,855 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 10:00 PM to 11:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,853 | 43% | 9,000 | 19% | 19,800 | 15% | 26,100 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,853 | 21% | 18,560 | 21% | 18,560 | 15% | 25,152 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,853 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,851 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Jerome Av local | 176 St | Burnside Av | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,839 | 34% | 11,300 | 32% | 12,100 | 24% | 15,950 |
| Jamaica express | Myrtle Av | Marcy Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,838 | 38% | 10,000 | 33% | 11,600 | 24% | 15,720 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 4:00 PM to 5:00 PM | 16 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 16.0 | 3,838 | 36% | 10,560 | 36% | 10,560 | 28% | 13,920 |
| White Plains Rd local | Intervale Av | Prospect Av | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,820 | 29% | 13,000 | 25% | 15,400 | 19% | 20,300 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 16.0 | 3,816 | 48% | 8,000 | 22% | 17,600 | 16% | 23,200 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 3,808 | 43% | 8,800 | 16% | 23,200 | 12% | 31,440 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 7:00 AM to 8:00 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,806 | 23% | 16,500 | 23% | 16,500 | 17% | 21,750 |
| SAS Phase 1 | 72 St | 86 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,795 | 32% | 11,960 | 27% | 14,000 | 21% | 18,120 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,791 | 44% | 8,680 | 36% | 10,440 | 27% | 14,148 |
| 8 Av local | Spring St | Canal St | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 3,789 | 57% | 6,600 | 22% | 17,400 | 16% | 23,940 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 11:30 PM to 12:30 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,787 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 3,786 | 52% | 7,240 | 24% | 15,600 | 18% | 20,784 |
| Jamaica local | Gates Av | Kosciuszko St | 7:45 AM to 8:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,765 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| 8 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,760 | 26% | 14,296 | 21% | 18,026 | 15% | 25,038 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,759 | 33% | 11,480 | 29% | 12,760 | 22% | 17,292 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,748 | 35% | 10,840 | 30% | 12,600 | 23% | 16,308 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 7:45 AM to 8:45 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 3,743 | 20% | 18,800 | 18% | 20,900 | 14% | 27,550 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,738 | 21% | 18,000 | 19% | 19,800 | 14% | 26,100 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,736 | 23% | 16,500 | 23% | 16,500 | 17% | 21,750 |
| Nostrand Av | Beverly Rd | Church Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 3,734 | 20% | 18,800 | 18% | 20,900 | 14% | 27,550 |
| Broadway-7 Av local | 23 St | 18 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,732 | 23% | 16,500 | 23% | 16,500 | 17% | 21,750 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:00 PM to 12:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,726 | 97% | 3,850 | 37% | 10,150 | 26% | 14,175 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 3,725 | 15% | 24,296 | 14% | 26,726 | 10% | 36,408 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 3,719 | 20% | 18,950 | 17% | 21,750 | 13% | 29,715 |
| 8 Av local | 103 St | 96 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,719 | 26% | 14,296 | 21% | 18,026 | 15% | 25,038 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,715 | 43% | 8,680 | 36% | 10,440 | 26% | 14,148 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,705 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Nostrand Av | Winthrop St | Church Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 3,705 | 19% | 20,000 | 17% | 22,000 | 13% | 29,000 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 11:00 PM to 12:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,692 | 96% | 3,850 | 36% | 10,150 | 26% | 14,175 |
| 4 Av local | 25 St | 36 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,685 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| Crosstown | Metropolitan Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,680 | 80% | 4,600 | 63% | 5,800 | 45% | 8,100 |
| Crosstown | Nassau Av | Greenpoint Av | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,678 | 80% | 4,600 | 63% | 5,800 | 45% | 8,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 4:45 PM to 5:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 3,665 | 23% | 16,200 | 21% | 17,400 | 15% | 24,300 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,660 | 34% | 10,840 | 29% | 12,600 | 22% | 16,308 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 9:45 PM to 10:45 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 3,650 | 74% | 4,950 | 28% | 13,050 | 21% | 17,685 |
| Brighton local | Beverley Rd | Church Av | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,641 | 34% | 10,840 | 29% | 12,600 | 22% | 16,308 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,631 | 79% | 4,600 | 63% | 5,800 | 45% | 8,100 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,610 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Broadway-7 Av local | 18 St | 14 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,606 | 22% | 16,500 | 22% | 16,500 | 17% | 21,750 |
| Brighton express | Church Av | Newkirk Plaza | 5:15 PM to 6:15 PM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 3,580 | 39% | 9,200 | 31% | 11,600 | 22% | 16,200 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,575 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,572 | 32% | 11,300 | 30% | 12,100 | 22% | 15,950 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,560 | 20% | 17,800 | 18% | 19,800 | 14% | 26,100 |
| Crosstown | 21 St | Court Sq | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,560 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,558 | 38% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 3:45 PM to 4:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 3,556 | 14% | 25,337 | 13% | 28,038 | 9% | 38,218 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,554 | 28% | 12,600 | 27% | 13,200 | 20% | 17,400 |
| Crosstown | Broadway | Metropolitan Av | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,553 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Brighton local | Parkside Av | Church Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,551 | 33% | 10,840 | 28% | 12,600 | 22% | 16,308 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,541 | 31% | 11,480 | 28% | 12,760 | 20% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,538 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,521 | 20% | 18,050 | 19% | 18,850 | 14% | 25,545 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 8:15 AM to 9:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 3,515 | 11% | 32,670 | 11% | 32,670 | 8% | 43,065 |
| Crosstown | Greenpoint Av | 21 St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,511 | 76% | 4,600 | 61% | 5,800 | 43% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,510 | 28% | 12,400 | 25% | 14,000 | 19% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,503 | 34% | 10,300 | 29% | 12,100 | 22% | 15,950 |
| Jerome Av local | Fordham Rd | 183 St | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,502 | 25% | 13,900 | 24% | 14,300 | 19% | 18,850 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,497 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 3,496 | 91% | 3,850 | 34% | 10,150 | 25% | 13,755 |
| Canarsie | Atlantic Av | Broadway Junction | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,492 | 18% | 19,720 | 18% | 19,720 | 13% | 26,724 |
| Canarsie | Halsey St | Wilson Av | 4:30 PM to 5:30 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,491 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,482 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Crosstown | Nassau Av | Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,474 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Crosstown | Flushing Av | Broadway | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,471 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,463 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Crosstown | Greenpoint Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,460 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,458 | 46% | 7,600 | 39% | 8,800 | 30% | 11,600 |
| White Plains Rd local | Freeman St | Simpson St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,458 | 25% | 14,100 | 21% | 16,500 | 16% | 21,750 |
| Culver local | 7 Av | 15 St-Prospect Park | 4:15 PM to 5:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,457 | 20% | 17,100 | 17% | 20,300 | 12% | 27,750 |
| 8 Av local | 110 St | 103 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,453 | 24% | 14,296 | 19% | 18,026 | 14% | 25,038 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 3,446 | 48% | 7,240 | 22% | 15,600 | 17% | 20,784 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,433 | 42% | 8,250 | 16% | 21,750 | 12% | 29,475 |
| 8 Av express | 125 St | 145 St | 3:30 PM to 4:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,424 | 37% | 9,280 | 31% | 11,200 | 24% | 14,496 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 3,421 | 16% | 21,750 | 16% | 21,750 | 12% | 29,475 |
| Canarsie | 6 Av | 8 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,408 | 17% | 19,720 | 17% | 19,720 | 13% | 26,724 |
| 8 Av local | 81 St | 86 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,407 | 26% | 13,146 | 21% | 16,576 | 15% | 23,013 |
| Flushing local | 111 St | Mets-Willets Point | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,398 | 48% | 7,150 | 40% | 8,470 | 30% | 11,165 |
| Broadway local | Prince St | 8 St-NYU | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,397 | 18% | 18,850 | 15% | 22,850 | 11% | 30,369 |
| Sea Beach | 18 Av | New Utrecht Av | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,397 | 27% | 12,400 | 24% | 14,000 | 19% | 18,120 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,393 | 85% | 4,000 | 39% | 8,800 | 29% | 11,600 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 9:45 PM to 10:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,392 | 77% | 4,400 | 29% | 11,600 | 22% | 15,720 |
| Nassau St | Delancey St-Essex St | Bowery | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,385 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,375 | 31% | 10,840 | 27% | 12,600 | 21% | 16,308 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 4:15 PM to 5:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 3,374 | 16% | 21,600 | 13% | 25,600 | 10% | 34,320 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,358 | 31% | 10,840 | 27% | 12,600 | 21% | 16,308 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,358 | 29% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,358 | 16% | 20,800 | 14% | 23,200 | 11% | 31,680 |
| Nassau St | Bowery | Canal St | 7:45 AM to 8:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,353 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,349 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| Concourse local | 167 St | 170 St | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,338 | 42% | 7,960 | 20% | 17,000 | 15% | 22,596 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,331 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| 4 Av local | 45 St | 53 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,326 | 36% | 9,200 | 29% | 11,600 | 21% | 15,720 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,317 | 82% | 4,025 | 65% | 5,075 | 47% | 7,088 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,306 | 75% | 4,400 | 29% | 11,600 | 21% | 15,720 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,305 | 27% | 12,400 | 24% | 14,000 | 18% | 18,120 |
| Concourse local | 155 St | 145 St | 4:00 PM to 5:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 3,302 | 17% | 18,890 | 15% | 22,750 | 11% | 30,483 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,300 | 72% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,294 | 30% | 10,850 | 25% | 13,050 | 18% | 18,225 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:00 PM to 6:00 PM | 13 ![A](/src/mta_od_data/bullets/A.svg) | 13.0 | 3,291 | 18% | 18,050 | 17% | 18,850 | 12% | 26,325 |
| Jamaica local | Halsey St | Gates Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,285 | 33% | 10,000 | 28% | 11,600 | 21% | 15,720 |
| White Plains Rd local | 174 St | Freeman St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,284 | 23% | 14,100 | 20% | 16,500 | 15% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,259 | 23% | 13,900 | 23% | 14,300 | 17% | 18,850 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,238 | 28% | 11,480 | 25% | 12,760 | 19% | 17,292 |
| Jerome Av local | Burnside Av | 183 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,217 | 32% | 10,000 | 29% | 11,000 | 22% | 14,500 |
| Pelham local | Cypress Av | Brook Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,214 | 80% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,211 | 28% | 11,480 | 25% | 12,760 | 19% | 17,292 |
| Crosstown | Clinton-Washington Avs | Fulton St | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,210 | 59% | 5,425 | 49% | 6,525 | 35% | 9,112 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,205 | 28% | 11,480 | 25% | 12,760 | 19% | 17,292 |
| Crosstown | Metropolitan Av | Broadway | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,199 | 70% | 4,600 | 55% | 5,800 | 39% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 7:00 AM to 8:00 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,197 | 19% | 16,500 | 19% | 16,500 | 15% | 21,750 |
| Canarsie | Sutter Av | Atlantic Av | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,176 | 17% | 18,560 | 17% | 18,560 | 13% | 25,152 |
| 8 Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,175 | 22% | 14,187 | 18% | 17,888 | 13% | 24,823 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,168 | 16% | 19,720 | 16% | 19,720 | 12% | 26,724 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,163 | 18% | 18,050 | 17% | 18,850 | 12% | 25,545 |
| 4 Av local | 59 St | 53 St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,158 | 25% | 12,500 | 22% | 14,500 | 16% | 19,650 |
| Crosstown | Court Sq | 21 St | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,157 | 69% | 4,600 | 54% | 5,800 | 39% | 8,100 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 6:45 AM to 7:45 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 3,156 | 15% | 21,750 | 15% | 21,750 | 11% | 29,475 |
| Crosstown | Classon Av | Clinton-Washington Avs | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,152 | 58% | 5,425 | 48% | 6,525 | 35% | 9,112 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,146 | 79% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Pelham local | Longwood Av | E 149 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,131 | 78% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Lexington Av local | Spring St | Bleecker St | 4:30 PM to 5:30 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 3,131 | 15% | 20,900 | 15% | 20,900 | 11% | 27,550 |
| Astoria | Astoria Blvd | 30 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,123 | 15% | 21,000 | 15% | 21,000 | 11% | 27,180 |
| Sea Beach | New Utrecht Av | 18 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,123 | 29% | 10,840 | 25% | 12,600 | 19% | 16,308 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,118 | 27% | 11,480 | 24% | 12,760 | 18% | 17,292 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,113 | 68% | 4,600 | 54% | 5,800 | 38% | 8,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,111 | 25% | 12,500 | 21% | 14,500 | 16% | 19,650 |
| 8 Av local | 116 St | 110 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,110 | 22% | 14,296 | 17% | 18,026 | 12% | 25,038 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,108 | 68% | 4,600 | 54% | 5,800 | 38% | 8,100 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,101 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Jamaica local | Marcy Av | Hewes St | 8:00 PM to 9:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) | 13.0 | 3,100 | 54% | 5,720 | 21% | 15,080 | 15% | 20,436 |
| Canarsie | Livonia Av | Sutter Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,083 | 16% | 19,720 | 16% | 19,720 | 12% | 26,724 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,076 | 37% | 8,250 | 14% | 21,750 | 10% | 29,475 |
| Broadway-7 Av local | Houston St | Canal St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,075 | 16% | 19,800 | 16% | 19,800 | 12% | 26,100 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 11:30 PM to 12:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,075 | 93% | 3,300 | 35% | 8,700 | 25% | 12,150 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,073 | 22% | 14,100 | 19% | 16,500 | 14% | 21,750 |
| Pelham express | Hunts Point Av | Parkchester | 4:45 PM to 5:45 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 3,071 | 35% | 8,800 | 31% | 9,900 | 24% | 13,050 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,071 | 25% | 12,500 | 21% | 14,500 | 15% | 20,250 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,065 | 17% | 18,560 | 17% | 18,560 | 12% | 25,152 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,059 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:45 PM to 6:45 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 3,049 | 24% | 12,500 | 21% | 14,500 | 15% | 20,250 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,048 | 17% | 17,800 | 15% | 19,800 | 12% | 26,100 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,039 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| Jamaica local | Chauncey St | Halsey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,038 | 23% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,034 | 76% | 4,000 | 34% | 8,800 | 26% | 11,600 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,025 | 20% | 15,300 | 17% | 17,600 | 13% | 23,200 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,009 | 23% | 13,255 | 18% | 16,713 | 13% | 23,227 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,004 | 65% | 4,600 | 52% | 5,800 | 37% | 8,100 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,996 | 35% | 8,680 | 29% | 10,440 | 21% | 14,148 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,994 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| Queens Blvd local | 36 St | Queens Plaza | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,988 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| 8 Av local | 96 St | 103 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 2,976 | 19% | 15,337 | 15% | 19,338 | 11% | 26,848 |
| Fulton St local | Franklin Av | Nostrand Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,973 | 78% | 3,798 | 30% | 10,013 | 21% | 13,960 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 4:15 PM to 5:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 2,973 | 17% | 17,100 | 15% | 20,300 | 11% | 27,750 |
| 8 Av local | 125 St | 135 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,971 | 21% | 14,296 | 16% | 18,026 | 12% | 25,038 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 2,970 | 83% | 3,600 | 42% | 7,000 | 33% | 9,060 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 2,965 | 17% | 17,600 | 15% | 19,800 | 11% | 26,100 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,961 | 41% | 7,287 | 32% | 9,188 | 23% | 12,673 |
| Broadway-7 Av local | Canal St | Houston St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,952 | 18% | 16,500 | 18% | 16,500 | 14% | 21,750 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,947 | 40% | 7,287 | 32% | 9,188 | 23% | 12,673 |
| Jamaica express | Marcy Av | Myrtle Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,944 | 26% | 11,480 | 23% | 12,760 | 17% | 17,292 |
| Jamaica local | Broadway Junction | Chauncey St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,932 | 26% | 11,480 | 23% | 12,760 | 17% | 17,292 |
| Jamaica local | Flushing Av | Myrtle Av | 8:15 PM to 9:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) | 13.0 | 2,923 | 51% | 5,720 | 19% | 15,080 | 14% | 20,436 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 3:45 PM to 4:45 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,920 | 33% | 8,800 | 29% | 9,900 | 22% | 13,050 |
| 4 Av local | 53 St | 59 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,918 | 23% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| Sea Beach | 20 Av | 18 Av | 7:00 AM to 8:00 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 2,913 | 23% | 12,400 | 21% | 14,000 | 16% | 18,120 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,906 | 63% | 4,600 | 50% | 5,800 | 36% | 8,100 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,896 | 21% | 13,600 | 19% | 15,400 | 14% | 20,300 |
| Culver local | Ditmas Av | Church Av | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,895 | 18% | 16,200 | 17% | 17,400 | 12% | 23,580 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,890 | 64% | 4,500 | 29% | 9,900 | 22% | 13,050 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 7:45 AM to 8:45 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,886 | 53% | 5,425 | 44% | 6,525 | 32% | 9,112 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,876 | 28% | 10,300 | 24% | 12,100 | 18% | 15,950 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,874 | 25% | 11,480 | 23% | 12,760 | 17% | 17,292 |
| Jamaica local | Hewes St | Lorimer St | 7:45 PM to 8:45 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 5 ![J](/src/mta_od_data/bullets/J.svg) | 12.0 | 2,869 | 54% | 5,280 | 21% | 13,920 | 15% | 18,864 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,864 | 25% | 11,500 | 22% | 13,200 | 16% | 17,400 |
| 8 Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,858 | 20% | 14,296 | 16% | 18,026 | 11% | 25,038 |
| Brighton local | Church Av | Beverley Rd | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,845 | 40% | 7,200 | 20% | 14,000 | 16% | 18,120 |
| Sea Beach | Bay Pkwy | 20 Av | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,841 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:00 PM to 6:00 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 2,834 | 20% | 14,350 | 18% | 15,950 | 13% | 22,275 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,822 | 14% | 19,800 | 14% | 19,800 | 11% | 26,100 |
| Jerome Av local | 183 St | Fordham Rd | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 2,813 | 28% | 10,000 | 26% | 11,000 | 19% | 14,500 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,812 | 102% | 2,750 | 39% | 7,250 | 28% | 10,125 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 2:15 PM to 3:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,795 | 35% | 7,960 | 16% | 17,000 | 12% | 22,596 |
| Jamaica local | Lorimer St | Flushing Av | 7:45 PM to 8:45 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 5 ![J](/src/mta_od_data/bullets/J.svg) | 12.0 | 2,790 | 53% | 5,280 | 20% | 13,920 | 15% | 18,864 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,784 | 38% | 7,360 | 30% | 9,280 | 22% | 12,576 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,782 | 22% | 12,500 | 19% | 14,500 | 14% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,780 | 22% | 12,500 | 19% | 14,500 | 14% | 19,650 |
| Nostrand Av | Church Av | Beverly Rd | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,775 | 15% | 18,800 | 13% | 20,900 | 10% | 27,550 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,754 | 69% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,748 | 21% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 2,744 | 17% | 16,200 | 16% | 17,400 | 12% | 23,580 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,731 | 21% | 12,960 | 20% | 13,920 | 14% | 18,864 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,730 | 20% | 13,900 | 19% | 14,300 | 14% | 18,850 |
| Broadway-7 Av local | Canal St | Franklin St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,720 | 14% | 19,800 | 14% | 19,800 | 10% | 26,100 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 7:00 AM to 8:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,719 | 25% | 10,840 | 22% | 12,600 | 17% | 16,308 |
| Sea Beach | 18 Av | 20 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,706 | 25% | 10,840 | 21% | 12,600 | 17% | 16,308 |
| Nassau St | Canal St | Bowery | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,704 | 21% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,702 | 37% | 7,360 | 29% | 9,280 | 21% | 12,576 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 2,701 | 13% | 21,180 | 11% | 24,940 | 8% | 33,798 |
| Brighton local | Beverley Rd | Cortelyou Rd | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,696 | 22% | 12,400 | 19% | 14,000 | 15% | 18,120 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 2,693 | 21% | 12,600 | 20% | 13,200 | 15% | 17,400 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,693 | 21% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,688 | 25% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,685 | 35% | 7,600 | 31% | 8,800 | 23% | 11,600 |
| 8 Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,682 | 19% | 14,296 | 15% | 18,026 | 11% | 25,038 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,652 | 24% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,619 | 19% | 13,900 | 18% | 14,300 | 14% | 18,850 |
| Jamaica local | Kosciuszko St | Gates Av | 5:15 PM to 6:15 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) 5 ![J](/src/mta_od_data/bullets/J.svg) | 11.0 | 2,610 | 23% | 11,480 | 20% | 12,760 | 15% | 17,292 |
| Astoria | 30 Av | Astoria Blvd | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,610 | 14% | 19,280 | 13% | 19,600 | 10% | 25,368 |
| Queens Blvd local | Parsons Blvd | 169 St | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,601 | 14% | 18,050 | 14% | 18,850 | 10% | 25,545 |
| Queens Blvd local | 169 St | Parsons Blvd | 7:00 AM to 8:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 2,599 | 12% | 21,750 | 12% | 21,750 | 9% | 29,475 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,579 | 22% | 11,480 | 20% | 12,760 | 15% | 17,292 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,561 | 14% | 18,560 | 14% | 18,560 | 10% | 25,152 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 9:15 AM to 10:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,557 | 73% | 3,520 | 28% | 9,280 | 20% | 12,576 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,552 | 29% | 8,800 | 26% | 9,900 | 20% | 13,050 |
| Broadway-7 Av local | Franklin St | Canal St | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,550 | 15% | 16,500 | 15% | 16,500 | 12% | 21,750 |
| Concourse local | 170 St | 174-175 Sts | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,539 | 38% | 6,690 | 18% | 14,150 | 14% | 18,759 |
| Culver local | 18 Av | Ditmas Av | 7:45 AM to 8:45 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,533 | 16% | 16,200 | 15% | 17,400 | 11% | 23,580 |
| Brighton local | Avenue H | Newkirk Plaza | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,522 | 20% | 12,400 | 18% | 14,000 | 14% | 18,120 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,504 | 15% | 16,600 | 14% | 17,600 | 11% | 23,200 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,495 | 20% | 12,500 | 17% | 14,500 | 13% | 19,650 |
| Concourse local | 170 St | 167 St | 2:30 PM to 3:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,494 | 31% | 7,960 | 15% | 17,000 | 11% | 22,596 |
| Concourse express | Fordham Rd | Tremont Av | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,492 | 31% | 8,000 | 25% | 9,800 | 20% | 12,684 |
| Fulton St local | Nostrand Av | Franklin Av | 7:15 AM to 8:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,491 | 34% | 7,287 | 27% | 9,188 | 20% | 12,673 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,488 | 14% | 17,600 | 14% | 17,600 | 11% | 23,200 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:00 AM to 8:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,487 | 34% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,483 | 19% | 12,960 | 18% | 13,920 | 13% | 18,864 |
| White Plains Rd local | Burke Av | Allerton Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,474 | 15% | 16,700 | 13% | 18,700 | 10% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,467 | 18% | 13,900 | 17% | 14,300 | 13% | 18,850 |
| Broadway local | Prince St | Canal St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,463 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Culver local | Fort Hamilton Pkwy | Church Av | 4:15 PM to 5:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 2,463 | 14% | 17,100 | 12% | 20,300 | 9% | 27,750 |
| Broadway local | Canal St | Prince St | 3:15 PM to 4:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,462 | 25% | 9,820 | 11% | 22,900 | 8% | 30,522 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:45 PM to 6:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,451 | 34% | 7,287 | 27% | 9,188 | 19% | 12,673 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,445 | 34% | 7,287 | 27% | 9,188 | 19% | 12,673 |
| Canarsie | Broadway Junction | Atlantic Av | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,439 | 13% | 18,560 | 13% | 18,560 | 10% | 25,152 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,437 | 64% | 3,798 | 24% | 10,013 | 17% | 13,960 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 7:00 AM to 8:00 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,435 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Concourse local | 174-175 Sts | Tremont Av | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,427 | 34% | 7,070 | 16% | 15,650 | 12% | 20,997 |
| Brighton express | Sheepshead Bay | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,426 | 19% | 12,500 | 17% | 14,500 | 12% | 20,250 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,421 | 54% | 4,500 | 24% | 9,900 | 19% | 13,050 |
| Myrtle Av | Knickerbocker Av | Central Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,387 | 32% | 7,360 | 26% | 9,280 | 19% | 12,576 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,380 | 22% | 10,850 | 18% | 13,050 | 13% | 17,685 |
| Broadway-7 Av local | Franklin St | Chambers St | 3:15 PM to 4:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,375 | 40% | 6,000 | 18% | 13,200 | 14% | 17,400 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 7:45 AM to 8:45 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,375 | 27% | 8,800 | 24% | 9,900 | 18% | 13,050 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,364 | 25% | 9,280 | 21% | 11,200 | 16% | 14,496 |
| Brighton local | Avenue U | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,363 | 19% | 12,400 | 17% | 14,000 | 13% | 18,120 |
| Broadway local | City Hall | Canal St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,357 | 12% | 20,130 | 10% | 24,250 | 7% | 32,181 |
| Sea Beach | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,353 | 22% | 10,840 | 19% | 12,600 | 14% | 16,308 |
| Jamaica local | Gates Av | Halsey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,351 | 20% | 11,480 | 18% | 12,760 | 14% | 17,292 |
| Brighton local | Avenue J | Avenue H | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,345 | 19% | 12,400 | 17% | 14,000 | 13% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,338 | 23% | 10,300 | 19% | 12,100 | 15% | 15,950 |
| 8 Av local | 135 St | 145 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,323 | 29% | 8,050 | 23% | 10,150 | 16% | 14,175 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,319 | 18% | 12,960 | 17% | 13,920 | 12% | 18,864 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,316 | 19% | 12,500 | 16% | 14,500 | 12% | 19,650 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,313 | 84% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| 8 Av local | 110 St | 116 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,313 | 16% | 14,296 | 13% | 18,026 | 9% | 25,038 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,311 | 13% | 17,800 | 12% | 19,800 | 9% | 26,100 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 3:30 PM to 4:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,305 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Broadway local | City Hall | Cortlandt St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,305 | 12% | 19,220 | 10% | 22,900 | 8% | 30,522 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,299 | 50% | 4,600 | 40% | 5,800 | 28% | 8,100 |
| Broadway local | Rector St | Whitehall St-South Ferry | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,284 | 12% | 19,220 | 10% | 22,900 | 7% | 30,522 |
| Canarsie | Atlantic Av | Sutter Av | 4:30 PM to 5:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,283 | 13% | 17,400 | 13% | 17,400 | 10% | 23,580 |
| Broadway local | Canal St | City Hall | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,282 | 12% | 19,220 | 10% | 22,900 | 7% | 30,522 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,278 | 12% | 18,800 | 11% | 20,900 | 8% | 27,550 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,277 | 35% | 6,500 | 30% | 7,700 | 22% | 10,150 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,276 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 2,273 | 11% | 19,900 | 11% | 20,300 | 8% | 27,510 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,268 | 14% | 16,500 | 14% | 16,500 | 10% | 21,750 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 2,261 | 18% | 12,400 | 16% | 14,300 | 12% | 18,850 |
| Lexington Av local | Canal St | Spring St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,240 | 11% | 20,900 | 11% | 20,900 | 8% | 27,550 |
| Pelham local | 3 Av-138 St | Brook Av | 7:45 AM to 8:45 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 2,238 | 14% | 16,500 | 14% | 16,500 | 10% | 21,750 |
| 8 Av local | 145 St | 135 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,236 | 28% | 8,050 | 22% | 10,150 | 16% | 14,175 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,224 | 26% | 8,500 | 22% | 9,900 | 17% | 13,050 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,212 | 20% | 10,850 | 17% | 13,050 | 12% | 18,225 |
| Broadway local | Cortlandt St | Rector St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,209 | 11% | 19,220 | 10% | 22,900 | 7% | 30,522 |
| Concourse local | 174-175 Sts | 170 St | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,197 | 28% | 7,960 | 13% | 17,000 | 10% | 22,596 |
| Broadway-7 Av local | Chambers St | Franklin St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,196 | 13% | 16,500 | 13% | 16,500 | 10% | 21,750 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,196 | 30% | 7,287 | 24% | 9,188 | 17% | 12,673 |
| Canarsie | Sutter Av | Livonia Av | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,194 | 12% | 18,560 | 12% | 18,560 | 9% | 25,152 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 3:45 PM to 4:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,189 | 48% | 4,600 | 38% | 5,800 | 27% | 8,100 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,186 | 58% | 3,798 | 22% | 10,013 | 16% | 13,960 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,176 | 15% | 14,900 | 12% | 18,500 | 9% | 24,834 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,174 | 15% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 7:30 AM to 8:30 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 2,171 | 22% | 9,700 | 20% | 11,000 | 15% | 14,500 |
| Nassau St | Canal St | Chambers St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,157 | 19% | 11,480 | 17% | 12,760 | 12% | 17,292 |
| Brighton local | Newkirk Plaza | Avenue H | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,153 | 17% | 12,400 | 15% | 14,000 | 12% | 18,120 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 2,150 | 11% | 18,800 | 10% | 20,900 | 8% | 27,550 |
| Concourse express | Tremont Av | Fordham Rd | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,144 | 20% | 10,840 | 17% | 12,600 | 13% | 16,308 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,142 | 19% | 11,480 | 17% | 12,760 | 12% | 17,292 |
| Jamaica local | Halsey St | Chauncey St | 5:15 PM to 6:15 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) 5 ![J](/src/mta_od_data/bullets/J.svg) | 11.0 | 2,141 | 19% | 11,480 | 17% | 12,760 | 12% | 17,292 |
| Culver local | Bay Pkwy | Avenue I | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,136 | 15% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 5:00 PM to 6:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,135 | 19% | 11,300 | 18% | 12,100 | 13% | 15,950 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,133 | 9% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,131 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Lexington Av local | Bleecker St | Spring St | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 2,127 | 11% | 18,700 | 11% | 18,700 | 9% | 24,650 |
| 8 Av local | 116 St | 125 St | 4:00 PM to 5:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 2,124 | 14% | 15,337 | 11% | 19,338 | 8% | 26,848 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 8:00 PM to 9:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 2,111 | 35% | 6,050 | 13% | 15,950 | 10% | 21,615 |
| Myrtle Av | Forest Av | Seneca Av | 7:00 AM to 8:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,104 | 29% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| Broadway local | Whitehall St-South Ferry | Rector St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,092 | 10% | 20,500 | 9% | 24,300 | 6% | 32,334 |
| Jamaica local | Chauncey St | Broadway Junction | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,092 | 18% | 11,480 | 16% | 12,760 | 12% | 17,292 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,090 | 18% | 11,880 | 18% | 11,880 | 13% | 15,660 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,081 | 18% | 11,480 | 16% | 12,760 | 12% | 17,292 |
| Pelham local | Brook Av | Cypress Av | 7:30 AM to 8:30 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 2,080 | 14% | 15,200 | 14% | 15,400 | 10% | 20,300 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,077 | 28% | 7,360 | 22% | 9,280 | 17% | 12,576 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,076 | 24% | 8,680 | 20% | 10,440 | 15% | 14,148 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,075 | 19% | 10,840 | 16% | 12,600 | 13% | 16,308 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,071 | 15% | 13,900 | 14% | 14,300 | 11% | 18,850 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,068 | 18% | 11,300 | 17% | 12,100 | 13% | 15,950 |
| Fulton St local | Ralph Av | Utica Av | 7:30 AM to 8:30 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,060 | 28% | 7,287 | 22% | 9,188 | 16% | 12,673 |
| Broadway local | Cortlandt St | City Hall | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,059 | 11% | 18,850 | 9% | 22,850 | 7% | 30,369 |
| Sea Beach | Kings Hwy | Bay Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,046 | 16% | 12,400 | 15% | 14,000 | 11% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,039 | 24% | 8,500 | 21% | 9,900 | 16% | 13,050 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,010 | 16% | 12,960 | 14% | 13,920 | 11% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,004 | 16% | 12,600 | 15% | 13,200 | 12% | 17,400 |
| Myrtle Av | Myrtle Av | Central Av | 3:45 PM to 4:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,003 | 27% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Canarsie | East 105 St | New Lots Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,993 | 11% | 18,560 | 11% | 18,560 | 8% | 25,152 |
| Broadway local | Rector St | Cortlandt St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 1,990 | 10% | 19,220 | 9% | 22,900 | 7% | 30,522 |
| 8 Av local | Canal St | Chambers St | 9:45 PM to 10:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,987 | 57% | 3,485 | 22% | 9,188 | 16% | 12,673 |
| Concourse local | Tremont Av | 174-175 Sts | 3:15 PM to 4:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,979 | 23% | 8,510 | 11% | 18,450 | 8% | 24,621 |
| Concourse local | Tremont Av | 182-183 Sts | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 1,978 | 28% | 7,070 | 13% | 15,650 | 9% | 20,997 |
| Culver local | Church Av | Ditmas Av | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,975 | 12% | 16,200 | 11% | 17,400 | 8% | 23,580 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 1,959 | 44% | 4,500 | 20% | 9,900 | 15% | 13,050 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 7:30 AM to 8:30 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 1,956 | 13% | 15,200 | 13% | 15,400 | 10% | 20,300 |
| Brighton local | Avenue M | Avenue J | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,955 | 18% | 10,840 | 16% | 12,600 | 12% | 16,308 |
| Myrtle Av | Central Av | Knickerbocker Av | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,951 | 27% | 7,360 | 21% | 9,280 | 16% | 12,576 |
| Brighton local | Avenue H | Avenue J | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,936 | 27% | 7,200 | 14% | 14,000 | 11% | 18,120 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,933 | 30% | 6,440 | 24% | 8,120 | 18% | 11,004 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,933 | 15% | 12,960 | 14% | 13,920 | 10% | 18,864 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,929 | 15% | 12,500 | 13% | 14,500 | 10% | 20,250 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,929 | 71% | 2,698 | 27% | 7,113 | 19% | 9,910 |
| White Plains Rd local | Allerton Av | Burke Av | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,923 | 20% | 9,700 | 17% | 11,000 | 13% | 14,500 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 7:30 AM to 8:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,919 | 26% | 7,360 | 21% | 9,280 | 15% | 12,576 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 1,912 | 18% | 10,850 | 15% | 13,050 | 11% | 17,685 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,902 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| Queens Blvd local | Jamaica-179 St | 169 St | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,885 | 10% | 18,050 | 10% | 18,850 | 7% | 25,545 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,871 | 25% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,858 | 25% | 7,360 | 20% | 9,280 | 15% | 12,576 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,852 | 10% | 17,800 | 9% | 19,800 | 7% | 26,100 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 4:00 PM to 5:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,851 | 25% | 7,360 | 20% | 9,280 | 15% | 12,576 |
| Concourse local | 182-183 Sts | Fordham Rd | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,848 | 23% | 7,960 | 11% | 17,000 | 8% | 22,596 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,845 | 18% | 10,300 | 15% | 12,100 | 12% | 15,950 |
| Queens Blvd local | 169 St | Jamaica-179 St | 4:30 PM to 5:30 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,844 | 11% | 16,200 | 11% | 17,400 | 8% | 23,580 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,830 | 17% | 10,850 | 14% | 13,050 | 10% | 18,225 |
| Dyre Av | Pelham Pkwy | Morris Park | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,828 | 28% | 6,500 | 24% | 7,700 | 18% | 10,150 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 7:45 AM to 8:45 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 1,826 | 9% | 21,000 | 9% | 21,000 | 7% | 27,180 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 7:30 AM to 8:30 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,812 | 17% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| Brighton local | Kings Hwy | Avenue M | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,811 | 15% | 12,400 | 13% | 14,000 | 10% | 18,120 |
| Fulton St local | Utica Av | Ralph Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,800 | 47% | 3,798 | 18% | 10,013 | 13% | 13,960 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,796 | 16% | 11,300 | 15% | 12,100 | 11% | 15,950 |
| SAS Phase 1 | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 1,789 | 13% | 13,520 | 12% | 15,400 | 9% | 19,932 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,782 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,773 | 14% | 12,500 | 12% | 14,500 | 9% | 20,250 |
| Nassau St | Chambers St | Canal St | 4:45 PM to 5:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,770 | 14% | 12,960 | 13% | 13,920 | 9% | 18,864 |
| Brighton local | Avenue J | Avenue M | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,756 | 24% | 7,200 | 13% | 14,000 | 10% | 18,120 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,741 | 14% | 12,500 | 12% | 14,500 | 9% | 19,650 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,726 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Concourse local | 182-183 Sts | Tremont Av | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,725 | 20% | 8,510 | 9% | 18,450 | 7% | 24,621 |
| Sea Beach | Bay Pkwy | Kings Hwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,720 | 16% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| Culver local | Ditmas Av | 18 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,719 | 11% | 16,200 | 10% | 17,400 | 7% | 23,580 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,718 | 14% | 12,500 | 12% | 14,500 | 8% | 20,250 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 1,718 | 16% | 10,850 | 13% | 13,050 | 9% | 18,225 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,714 | 8% | 21,600 | 7% | 25,600 | 5% | 34,320 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,701 | 22% | 7,600 | 19% | 8,800 | 15% | 11,600 |
| Fulton St local | Rockaway Av | Ralph Av | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,697 | 63% | 2,698 | 24% | 7,113 | 17% | 9,910 |
| Brighton local | Neck Rd | Avenue U | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,689 | 14% | 12,400 | 12% | 14,000 | 9% | 18,120 |
| Brighton local | Kings Hwy | Avenue U | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,683 | 18% | 9,280 | 15% | 11,200 | 12% | 14,496 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 1,674 | 7% | 22,500 | 6% | 26,100 | 5% | 35,370 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,671 | 43% | 3,850 | 16% | 10,150 | 12% | 14,175 |
| Culver local | 18 Av | Avenue I | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,651 | 9% | 18,050 | 9% | 18,850 | 6% | 25,545 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 10:45 PM to 11:45 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,650 | 25% | 6,600 | 9% | 17,400 | 7% | 23,580 |
| Pelham local | Parkchester | St Lawrence Av | 3:00 PM to 4:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 1,648 | 18% | 9,000 | 8% | 19,800 | 6% | 26,100 |
| 8 Av local | Chambers St | Canal St | 3:00 PM to 4:00 PM | 8 ![C](/src/mta_od_data/bullets/C.svg) | 8.0 | 1,647 | 41% | 3,983 | 16% | 10,501 | 11% | 14,483 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 4:15 PM to 5:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 1,638 | 11% | 15,200 | 11% | 15,400 | 8% | 20,300 |
| Dyre Av | E 180 St | Morris Park | 4:15 PM to 5:15 PM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,636 | 19% | 8,800 | 17% | 9,900 | 13% | 13,050 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 1,628 | 9% | 18,800 | 8% | 20,900 | 6% | 27,550 |
| Fulton St local | Ralph Av | Rockaway Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,627 | 43% | 3,798 | 16% | 10,013 | 12% | 13,960 |
| Canarsie | Livonia Av | New Lots Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 1,623 | 8% | 19,720 | 8% | 19,720 | 6% | 26,724 |
| Culver local | Avenue I | Bay Pkwy | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,614 | 9% | 18,050 | 9% | 18,850 | 6% | 25,545 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 1,610 | 10% | 16,500 | 10% | 16,500 | 7% | 21,750 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,609 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 4:30 PM to 5:30 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 1,603 | 10% | 16,050 | 8% | 19,950 | 6% | 26,859 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 7:00 AM to 8:00 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 1,599 | 13% | 12,600 | 12% | 13,200 | 9% | 17,400 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 7:15 AM to 8:15 AM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,596 | 12% | 12,960 | 11% | 13,920 | 8% | 18,864 |
| Brighton local | Avenue M | Kings Hwy | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,591 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Myrtle Av | Seneca Av | Forest Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,591 | 22% | 7,360 | 17% | 9,280 | 13% | 12,576 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,583 | 58% | 2,750 | 22% | 7,250 | 16% | 10,125 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,573 | 14% | 11,300 | 13% | 12,100 | 10% | 15,950 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,567 | 14% | 11,300 | 13% | 12,100 | 10% | 15,950 |
| Pelham local | Longwood Av | Hunts Point Av | 7:30 AM to 8:30 AM | 13 ![6](/src/mta_od_data/bullets/6.svg) | 13.0 | 1,557 | 11% | 13,900 | 11% | 14,300 | 8% | 18,850 |
| Pelham local | E 149 St | Longwood Av | 7:30 AM to 8:30 AM | 13 ![6](/src/mta_od_data/bullets/6.svg) | 13.0 | 1,553 | 11% | 13,900 | 11% | 14,300 | 8% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,551 | 14% | 10,840 | 12% | 12,600 | 10% | 16,308 |
| Culver local | Bay Pkwy | Avenue N | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,545 | 9% | 18,050 | 8% | 18,850 | 6% | 25,545 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,544 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:00 PM to 6:00 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 1,541 | 8% | 19,280 | 8% | 19,600 | 6% | 25,368 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,521 | 23% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,520 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,504 | 52% | 2,880 | 27% | 5,600 | 21% | 7,248 |
| Nassau St | Chambers St | Fulton St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,498 | 13% | 11,480 | 12% | 12,760 | 9% | 17,292 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,493 | 9% | 16,500 | 8% | 18,700 | 6% | 24,650 |
| SAS Phase 1 | 86 St | 96 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 1,489 | 11% | 13,520 | 10% | 15,400 | 7% | 19,932 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,473 | 12% | 12,500 | 10% | 14,500 | 7% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,473 | 12% | 12,500 | 10% | 14,500 | 7% | 20,250 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,471 | 67% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,464 | 12% | 11,800 | 11% | 13,200 | 8% | 17,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,456 | 8% | 17,600 | 8% | 17,600 | 6% | 23,200 |
| Culver local | Kings Hwy | Avenue P | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,455 | 9% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| Nassau St | Fulton St | Chambers St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,449 | 13% | 11,480 | 11% | 12,760 | 8% | 17,292 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,448 | 13% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Concourse local | Fordham Rd | 182-183 Sts | 3:15 PM to 4:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,448 | 17% | 8,510 | 8% | 18,450 | 6% | 24,621 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:00 AM to 8:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,443 | 20% | 7,360 | 16% | 9,280 | 11% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,443 | 19% | 7,600 | 16% | 8,800 | 12% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,442 | 14% | 10,300 | 12% | 12,100 | 9% | 15,950 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,436 | 11% | 12,500 | 10% | 14,500 | 7% | 20,250 |
| Lexington Av local | Spring St | Canal St | 5:30 PM to 6:30 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 1,436 | 8% | 18,700 | 8% | 18,700 | 6% | 24,650 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,435 | 10% | 14,900 | 8% | 18,500 | 6% | 24,834 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,429 | 16% | 8,800 | 14% | 9,900 | 11% | 13,050 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,429 | 19% | 7,600 | 16% | 8,800 | 12% | 11,600 |
| Brighton local | Avenue U | Neck Rd | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,427 | 13% | 10,840 | 11% | 12,600 | 9% | 16,308 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,417 | 53% | 2,698 | 20% | 7,113 | 14% | 9,910 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,409 | 51% | 2,750 | 19% | 7,250 | 14% | 10,125 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,387 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Fulton St local | Broadway Junction | Liberty Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,372 | 36% | 3,850 | 14% | 10,150 | 10% | 14,175 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,359 | 11% | 12,400 | 10% | 14,000 | 8% | 18,120 |
| Pelham local | Whitlock Av | Elder Av | 7:15 AM to 8:15 AM | 11 ![6](/src/mta_od_data/bullets/6.svg) | 11.0 | 1,348 | 12% | 11,300 | 11% | 12,100 | 8% | 15,950 |
| Canarsie | New Lots Av | East 105 St | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,346 | 7% | 18,560 | 7% | 18,560 | 5% | 25,152 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,342 | 49% | 2,750 | 19% | 7,250 | 13% | 10,125 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,339 | 58% | 2,300 | 46% | 2,900 | 34% | 3,930 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,329 | 17% | 8,050 | 13% | 10,150 | 9% | 14,175 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,321 | 12% | 10,850 | 10% | 13,050 | 7% | 18,225 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,319 | 7% | 19,900 | 6% | 20,300 | 5% | 27,510 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,315 | 34% | 3,850 | 13% | 10,150 | 9% | 14,175 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,301 | 20% | 6,500 | 17% | 7,700 | 13% | 10,150 |
| Fulton St local | Euclid Av | Shepherd Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,301 | 48% | 2,698 | 18% | 7,113 | 13% | 9,910 |
| Culver local | Avenue N | Avenue P | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,294 | 9% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,271 | 17% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,267 | 39% | 3,248 | 15% | 8,563 | 11% | 11,935 |
| Pelham local | St Lawrence Av | Parkchester | 8:00 AM to 9:00 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 1,260 | 8% | 16,500 | 8% | 16,500 | 6% | 21,750 |
| 8 Av local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,234 | 20% | 6,246 | 16% | 7,876 | 11% | 10,863 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 7:15 AM to 8:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,230 | 7% | 18,000 | 6% | 19,800 | 5% | 26,100 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,219 | 11% | 10,840 | 10% | 12,600 | 7% | 16,308 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,216 | 11% | 11,300 | 10% | 12,100 | 8% | 15,950 |
| Sea Beach | Avenue U | Kings Hwy | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,209 | 11% | 10,840 | 10% | 12,600 | 7% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,203 | 11% | 11,300 | 10% | 12,100 | 8% | 15,950 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,194 | 11% | 10,600 | 10% | 12,100 | 7% | 15,950 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,190 | 7% | 17,330 | 6% | 21,350 | 4% | 28,671 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 1,190 | 9% | 13,900 | 8% | 14,300 | 6% | 18,850 |
| Pelham local | Elder Av | Morrison Av-Soundview | 7:45 AM to 8:45 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 1,189 | 8% | 15,200 | 8% | 15,400 | 6% | 20,300 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,167 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,167 | 9% | 12,960 | 8% | 13,920 | 6% | 18,864 |
| Culver express | Church Av | 7 Av | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,155 | 50% | 2,300 | 40% | 2,900 | 29% | 3,930 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 1,154 | 7% | 16,500 | 7% | 16,500 | 5% | 21,750 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,150 | 20% | 5,750 | 16% | 7,250 | 11% | 10,125 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:45 PM to 12:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,136 | 34% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,132 | 7% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 7:45 AM to 8:45 AM | 13 ![6](/src/mta_od_data/bullets/6.svg) | 13.0 | 1,127 | 8% | 13,900 | 8% | 14,300 | 6% | 18,850 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,125 | 13% | 8,800 | 11% | 9,900 | 9% | 13,050 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,125 | 32% | 3,500 | 15% | 7,700 | 11% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,124 | 10% | 10,850 | 9% | 13,050 | 6% | 18,225 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,120 | 15% | 7,360 | 12% | 9,280 | 9% | 12,576 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,113 | 6% | 18,560 | 6% | 18,560 | 4% | 25,152 |
| Culver local | Avenue P | Kings Hwy | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,112 | 8% | 14,350 | 7% | 15,950 | 5% | 21,615 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,109 | 9% | 12,400 | 8% | 14,000 | 6% | 18,120 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,103 | 14% | 8,050 | 11% | 10,150 | 8% | 14,175 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,100 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:00 PM to 6:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,099 | 19% | 5,750 | 15% | 7,250 | 11% | 10,125 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,093 | 5% | 21,750 | 5% | 21,750 | 4% | 29,475 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 7:00 AM to 8:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,089 | 9% | 12,400 | 8% | 14,000 | 6% | 18,120 |
| Brighton local | Neck Rd | Sheepshead Bay | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,088 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,085 | 17% | 6,500 | 14% | 7,700 | 11% | 10,150 |
| Fulton St local | Shepherd Av | Euclid Av | 11:45 PM to 12:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,082 | 33% | 3,300 | 12% | 8,700 | 9% | 12,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,067 | 10% | 10,300 | 9% | 12,100 | 7% | 15,950 |
| 8 Av local | 145 St | 135 St | 4:30 PM to 5:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,055 | 11% | 9,696 | 9% | 12,226 | 6% | 16,938 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,028 | 16% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,010 | 13% | 7,600 | 11% | 8,800 | 9% | 11,600 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,009 | 18% | 5,520 | 15% | 6,960 | 11% | 9,432 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,005 | 16% | 6,246 | 13% | 7,876 | 9% | 10,863 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 984 | 9% | 10,850 | 8% | 13,050 | 5% | 18,225 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 966 | 28% | 3,450 | 22% | 4,350 | 16% | 5,895 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 962 | 10% | 9,280 | 9% | 11,200 | 7% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 932 | 6% | 16,200 | 5% | 17,400 | 4% | 23,580 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 926 | 9% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 925 | 11% | 8,800 | 9% | 9,900 | 7% | 13,050 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 907 | 7% | 12,500 | 6% | 14,500 | 4% | 20,250 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 891 | 13% | 6,900 | 10% | 8,700 | 7% | 12,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 882 | 11% | 8,050 | 9% | 10,150 | 6% | 13,755 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 871 | 5% | 16,700 | 5% | 18,700 | 4% | 24,650 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 851 | 8% | 11,300 | 7% | 12,100 | 5% | 15,950 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 850 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:00 PM to 5:00 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 834 | 11% | 7,600 | 9% | 8,800 | 7% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 831 | 14% | 5,750 | 11% | 7,250 | 8% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 3:45 PM to 4:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 815 | 14% | 5,750 | 11% | 7,250 | 8% | 10,125 |
| Sea Beach | Avenue U | 86 St | 4:15 PM to 5:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 808 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 806 | 10% | 8,050 | 8% | 10,150 | 6% | 14,175 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 4:30 PM to 5:30 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 804 | 4% | 20,900 | 4% | 20,900 | 3% | 27,550 |
| Nassau St | Fulton St | Broad St | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 796 | 6% | 12,960 | 6% | 13,920 | 4% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 7:00 AM to 8:00 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 790 | 8% | 10,000 | 7% | 11,000 | 5% | 14,500 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 788 | 34% | 2,300 | 27% | 2,900 | 20% | 3,930 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 782 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 767 | 9% | 8,500 | 8% | 9,900 | 6% | 13,050 |
| Nassau St | Broad St | Fulton St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 762 | 7% | 11,480 | 6% | 12,760 | 4% | 17,292 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:30 AM to 8:30 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 755 | 8% | 10,000 | 7% | 11,000 | 5% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 749 | 9% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| Sea Beach | 86 St | Avenue U | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 744 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 738 | 11% | 6,900 | 8% | 8,700 | 6% | 12,150 |
| Dyre Av | Gun Hill Rd | Baychester Av | 4:15 PM to 5:15 PM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 706 | 8% | 8,800 | 7% | 9,900 | 5% | 13,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 7:00 AM to 8:00 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 9.0 | 700 | 6% | 10,850 | 5% | 13,050 | 4% | 17,685 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 6:45 AM to 7:45 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 698 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 698 | 6% | 10,850 | 5% | 13,050 | 4% | 17,685 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 698 | 20% | 3,450 | 16% | 4,350 | 12% | 5,895 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 690 | 7% | 10,300 | 6% | 12,100 | 4% | 15,950 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 687 | 9% | 8,050 | 7% | 10,150 | 5% | 13,755 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 670 | 8% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 10:15 PM to 11:15 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 665 | 17% | 3,850 | 7% | 10,150 | 5% | 14,175 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 658 | 10% | 6,900 | 8% | 8,700 | 5% | 12,150 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 657 | 6% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 638 | 10% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 638 | 8% | 8,000 | 7% | 9,800 | 5% | 12,684 |
| Culver express | 7 Av | Church Av | 5:15 PM to 6:15 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 635 | 28% | 2,300 | 22% | 2,900 | 16% | 3,930 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 629 | 5% | 12,600 | 5% | 13,200 | 4% | 17,400 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 628 | 6% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 4:00 PM to 5:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 623 | 7% | 9,280 | 6% | 11,200 | 4% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 616 | 9% | 6,900 | 7% | 8,700 | 5% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 609 | 7% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 605 | 7% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 596 | 4% | 13,600 | 4% | 15,400 | 3% | 20,300 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:15 PM to 5:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 583 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 572 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 570 | 5% | 12,500 | 4% | 14,500 | 3% | 19,650 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 561 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 555 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 550 | 33% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 547 | 5% | 10,000 | 5% | 11,000 | 4% | 14,500 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 545 | 7% | 7,360 | 6% | 9,280 | 4% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 538 | 9% | 5,750 | 7% | 7,250 | 5% | 10,125 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 520 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 513 | 5% | 10,000 | 5% | 11,000 | 4% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 501 | 6% | 8,050 | 5% | 10,150 | 4% | 14,175 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 494 | 29% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 492 | 6% | 8,050 | 5% | 10,150 | 4% | 13,755 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 489 | 6% | 8,500 | 5% | 9,900 | 4% | 13,050 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 482 | 21% | 2,300 | 17% | 2,900 | 12% | 3,930 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 4:00 PM to 5:00 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 480 | 6% | 7,600 | 5% | 8,800 | 4% | 11,600 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 469 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 442 | 26% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:30 PM to 6:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 441 | 8% | 5,750 | 6% | 7,250 | 4% | 10,125 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 440 | 5% | 8,050 | 4% | 10,150 | 3% | 13,755 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 434 | 26% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 410 | 5% | 7,600 | 5% | 8,800 | 4% | 11,600 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 408 | 6% | 7,360 | 4% | 9,280 | 3% | 12,576 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 390 | 6% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 2:45 PM to 3:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 376 | 7% | 5,760 | 3% | 11,200 | 3% | 14,496 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 359 | 16% | 2,300 | 12% | 2,900 | 9% | 3,930 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 5:45 PM to 6:45 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 343 | 3% | 11,300 | 3% | 12,100 | 2% | 15,950 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:30 PM to 6:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 334 | 6% | 5,750 | 5% | 7,250 | 3% | 10,125 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 280 | 3% | 10,000 | 3% | 11,000 | 2% | 14,500 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:00 PM to 4:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 273 | 6% | 4,400 | 2% | 11,600 | 2% | 15,720 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 253 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 5:30 PM to 6:30 PM | 2 ![5](/src/mta_od_data/bullets/5.svg) | 2.0 | 238 | 13% | 1,800 | 11% | 2,200 | 8% | 2,900 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 228 | 4% | 5,175 | 4% | 6,525 | 3% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 145 | 3% | 5,175 | 2% | 6,525 | 2% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 7:00 AM to 8:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 117 | 2% | 6,325 | 1% | 7,975 | 1% | 11,138 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:45 PM to 5:45 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 2 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 115 | 3% | 4,600 | 2% | 5,800 | 1% | 8,100 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 78 | 1% | 5,750 | 1% | 7,250 | 1% | 10,125 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 76 | 1% | 5,175 | 1% | 6,525 | 1% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 56 | 1% | 5,175 | 1% | 6,525 | 1% | 9,112 |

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
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,839 | 94% | 8,360 | 81% | 9,680 | 61% | 12,760 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 6,524 | 91% | 7,150 | 77% | 8,470 | 58% | 11,165 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,167 | 86% | 8,360 | 74% | 9,680 | 56% | 12,760 |
| Crosstown | Broadway | Metropolitan Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,523 | 88% | 4,025 | 69% | 5,075 | 50% | 7,088 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 13,626 | 69% | 19,720 | 69% | 19,720 | 51% | 26,724 |
| Crosstown | Metropolitan Av | Nassau Av | 5:15 PM to 6:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 2,987 | 87% | 3,450 | 69% | 4,350 | 49% | 6,075 |
| Canarsie | 3 Av | 1 Av | 4:00 PM to 5:00 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 11,143 | 70% | 15,920 | 69% | 16,240 | 51% | 22,008 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 12,615 | 76% | 16,500 | 67% | 18,700 | 51% | 24,650 |
| Crosstown | Greenpoint Av | 21 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,374 | 84% | 4,025 | 66% | 5,075 | 48% | 7,088 |
| Crosstown | Flushing Av | Broadway | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,364 | 84% | 4,025 | 66% | 5,075 | 47% | 7,088 |
| Crosstown | Nassau Av | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,355 | 83% | 4,025 | 66% | 5,075 | 47% | 7,088 |
| Canarsie | 1 Av | Bedford Av | 3:45 PM to 4:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 9,965 | 69% | 14,440 | 66% | 15,080 | 49% | 20,436 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 12,712 | 66% | 19,360 | 66% | 19,360 | 50% | 25,520 |
| Crosstown | 21 St | Court Sq | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,327 | 83% | 4,025 | 66% | 5,075 | 47% | 7,088 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,317 | 82% | 4,025 | 65% | 5,075 | 47% | 7,088 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,842 | 65% | 18,150 | 65% | 18,150 | 49% | 23,925 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,298 | 82% | 4,025 | 65% | 5,075 | 47% | 7,088 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,287 | 82% | 4,025 | 65% | 5,075 | 46% | 7,088 |
| Flushing express | 61 St-Woodside | Junction Blvd | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,828 | 71% | 11,000 | 65% | 12,100 | 49% | 15,950 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,255 | 75% | 8,360 | 65% | 9,680 | 49% | 12,760 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 13,500 | 72% | 18,800 | 65% | 20,900 | 49% | 27,550 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,268 | 81% | 4,025 | 64% | 5,075 | 46% | 7,088 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,261 | 81% | 4,025 | 64% | 5,075 | 46% | 7,088 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,240 | 80% | 4,025 | 64% | 5,075 | 46% | 7,088 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 24,052 | 67% | 36,100 | 64% | 37,700 | 47% | 51,090 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 24,011 | 67% | 36,100 | 64% | 37,700 | 47% | 51,090 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 7 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 11,540 | 64% | 18,150 | 64% | 18,150 | 48% | 23,925 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 23,722 | 66% | 36,100 | 63% | 37,700 | 46% | 51,090 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 11:15 PM to 12:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 4,136 | 138% | 3,000 | 63% | 6,600 | 48% | 8,700 |
| Crosstown | 21 St | Greenpoint Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,174 | 79% | 4,025 | 63% | 5,075 | 45% | 7,088 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,335 | 62% | 18,150 | 62% | 18,150 | 47% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,335 | 62% | 18,150 | 62% | 18,150 | 47% | 23,925 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,034 | 137% | 4,400 | 62% | 9,680 | 47% | 12,760 |
| Crosstown | Nassau Av | Metropolitan Av | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,073 | 76% | 4,025 | 61% | 5,075 | 43% | 7,088 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 11:15 PM to 12:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 3,986 | 133% | 3,000 | 60% | 6,600 | 46% | 8,700 |
| Crosstown | Court Sq | 21 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,060 | 76% | 4,025 | 60% | 5,075 | 43% | 7,088 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 11:15 PM to 12:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 3,968 | 132% | 3,000 | 60% | 6,600 | 46% | 8,700 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 11:15 PM to 12:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 3,942 | 131% | 3,000 | 60% | 6,600 | 45% | 8,700 |
| Crosstown | Greenpoint Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,460 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,764 | 131% | 4,400 | 60% | 9,680 | 45% | 12,760 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 5,745 | 65% | 8,800 | 58% | 9,900 | 44% | 13,050 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 12,020 | 64% | 18,800 | 58% | 20,900 | 44% | 27,550 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,220 | 59% | 13,900 | 57% | 14,300 | 44% | 18,850 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,643 | 72% | 9,200 | 57% | 11,600 | 41% | 16,200 |
| Canarsie | Bedford Av | Lorimer St | 3:30 PM to 4:30 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 8,593 | 60% | 14,440 | 57% | 15,080 | 42% | 20,436 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,886 | 61% | 16,200 | 57% | 17,400 | 42% | 23,580 |
| Crosstown | Metropolitan Av | Broadway | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,857 | 71% | 4,025 | 56% | 5,075 | 40% | 7,088 |
| Lexington Av express | Grand Central-42 St | 59 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,078 | 63% | 17,600 | 56% | 19,800 | 42% | 26,100 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 11,678 | 62% | 18,800 | 56% | 20,900 | 42% | 27,550 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 11,620 | 62% | 18,800 | 56% | 20,900 | 42% | 27,550 |
| Flushing local | 61 St-Woodside | 69 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,359 | 64% | 8,360 | 55% | 9,680 | 42% | 12,760 |
| Flushing local | 69 St | 74 St-Broadway | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,359 | 64% | 8,360 | 55% | 9,680 | 42% | 12,760 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,959 | 62% | 17,600 | 55% | 19,800 | 42% | 26,100 |
| Broadway-7 Av local | 72 St | 79 St | 11:30 PM to 12:30 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 3,639 | 121% | 3,000 | 55% | 6,600 | 42% | 8,700 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,061 | 121% | 5,000 | 55% | 11,000 | 42% | 14,500 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 15,146 | 57% | 26,500 | 55% | 27,500 | 42% | 36,250 |
| Canarsie | 1 Av | 3 Av | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,838 | 55% | 19,720 | 55% | 19,720 | 41% | 26,724 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,834 | 64% | 7,600 | 55% | 8,800 | 42% | 11,600 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 3:45 PM to 4:45 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 17,498 | 61% | 28,700 | 55% | 31,900 | 40% | 43,230 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 11:00 PM to 12:00 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 3,597 | 120% | 3,000 | 55% | 6,600 | 41% | 8,700 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,984 | 120% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 5,976 | 60% | 10,000 | 54% | 11,000 | 41% | 14,500 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,250 | 63% | 8,360 | 54% | 9,680 | 41% | 12,760 |
| Canarsie | Bedford Av | 1 Av | 7:00 AM to 8:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 8,789 | 55% | 15,920 | 54% | 16,240 | 40% | 22,008 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 3:30 PM to 4:30 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 17,193 | 60% | 28,700 | 54% | 31,900 | 40% | 43,230 |
| Canarsie | 3 Av | 14 St-Union Sq | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 10,605 | 54% | 19,720 | 54% | 19,720 | 40% | 26,724 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,113 | 68% | 4,600 | 54% | 5,800 | 38% | 8,100 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,108 | 68% | 4,600 | 54% | 5,800 | 38% | 8,100 |
| Lexington Av express | 59 St | Grand Central-42 St | 3:00 PM to 4:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,594 | 118% | 9,000 | 54% | 19,800 | 41% | 26,100 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,187 | 67% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 746 | 104% | 720 | 53% | 1,400 | 41% | 1,812 |
| Fulton St express | Nostrand Av | Utica Av | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,162 | 67% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| Lexington Av local | 51 St | 59 St | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,244 | 60% | 8,800 | 53% | 9,900 | 40% | 13,050 |
| 53 St | Court Sq-23 St | Queens Plaza | 3:45 PM to 4:45 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 16,853 | 59% | 28,700 | 53% | 31,900 | 39% | 43,230 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,181 | 57% | 16,200 | 53% | 17,400 | 39% | 23,580 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,373 | 116% | 5,500 | 53% | 12,100 | 40% | 15,950 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 1:00 AM to 2:00 AM | 3 ![7](/src/mta_od_data/bullets/7.svg) | 3.0 | 1,907 | 116% | 1,650 | 53% | 3,630 | 40% | 4,785 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,867 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| Lexington Av express | 86 St | 125 St | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,946 | 58% | 18,900 | 52% | 20,900 | 40% | 27,550 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,334 | 115% | 5,500 | 52% | 12,100 | 40% | 15,950 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,176 | 59% | 8,800 | 52% | 9,900 | 40% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 10,093 | 52% | 19,360 | 52% | 19,360 | 40% | 25,520 |
| Canarsie | Lorimer St | Graham Av | 3:15 PM to 4:15 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 7,245 | 137% | 5,280 | 52% | 13,920 | 38% | 18,864 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,022 | 114% | 4,400 | 52% | 9,680 | 39% | 12,760 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,004 | 65% | 4,600 | 52% | 5,800 | 37% | 8,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,387 | 114% | 3,850 | 52% | 8,470 | 39% | 11,165 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,687 | 114% | 5,000 | 52% | 11,000 | 39% | 14,500 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,370 | 57% | 20,100 | 52% | 22,000 | 39% | 29,000 |
| Lexington Av express | 86 St | 59 St | 2:45 PM to 3:45 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 9,639 | 113% | 8,500 | 52% | 18,700 | 39% | 24,650 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,614 | 65% | 4,025 | 52% | 5,075 | 37% | 7,088 |
| Broadway-7 Av local | 79 St | 86 St | 11:30 PM to 12:30 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 3,390 | 113% | 3,000 | 51% | 6,600 | 39% | 8,700 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,185 | 63% | 16,050 | 51% | 19,950 | 38% | 26,859 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,309 | 112% | 3,850 | 51% | 8,470 | 39% | 11,165 |
| Crosstown | Clinton-Washington Avs | Fulton St | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,580 | 64% | 4,025 | 51% | 5,075 | 36% | 7,088 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,912 | 112% | 4,400 | 51% | 9,680 | 38% | 12,760 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 18,243 | 53% | 34,250 | 50% | 36,250 | 37% | 49,125 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,194 | 52% | 13,900 | 50% | 14,300 | 38% | 18,850 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 6:45 AM to 7:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 8,009 | 56% | 14,350 | 50% | 15,950 | 36% | 22,275 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 551 | 110% | 500 | 50% | 1,100 | 38% | 1,450 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 6,601 | 52% | 12,600 | 50% | 13,200 | 38% | 17,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,498 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 7:00 AM to 8:00 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,897 | 61% | 8,000 | 50% | 9,800 | 39% | 12,684 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 3:45 PM to 4:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 9,876 | 56% | 17,600 | 50% | 19,800 | 38% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 1:00 AM to 2:00 AM | 3 ![7](/src/mta_od_data/bullets/7.svg) | 3.0 | 1,807 | 110% | 1,650 | 50% | 3,630 | 38% | 4,785 |
| Canarsie | Lorimer St | Bedford Av | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 7,500 | 52% | 14,440 | 50% | 15,080 | 37% | 20,436 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,256 | 58% | 10,840 | 50% | 12,600 | 38% | 16,308 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 1:00 AM to 2:00 AM | 3 ![7](/src/mta_od_data/bullets/7.svg) | 3.0 | 1,796 | 109% | 1,650 | 49% | 3,630 | 38% | 4,785 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,189 | 109% | 3,850 | 49% | 8,470 | 38% | 11,165 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 3:30 PM to 4:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,330 | 55% | 18,900 | 49% | 20,900 | 37% | 27,550 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 11,415 | 53% | 21,400 | 49% | 23,100 | 37% | 30,450 |
| 4 Av express | 36 St | Atlantic Av | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 10,350 | 60% | 17,280 | 49% | 21,000 | 38% | 27,180 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,329 | 108% | 4,000 | 49% | 8,800 | 37% | 11,600 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,755 | 108% | 4,400 | 49% | 9,680 | 37% | 12,760 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 10:30 PM to 11:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 4,272 | 129% | 3,300 | 49% | 8,700 | 36% | 11,790 |
| Canarsie | Graham Av | Grand St | 3:15 PM to 4:15 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 6,835 | 129% | 5,280 | 49% | 13,920 | 36% | 18,864 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 10:30 PM to 11:30 PM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 2,146 | 107% | 2,000 | 49% | 4,400 | 37% | 5,800 |
| Canarsie | Graham Av | Lorimer St | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 7,348 | 51% | 14,440 | 49% | 15,080 | 36% | 20,436 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:45 PM to 6:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,637 | 61% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| Broadway-7 Av local | 86 St | 96 St | 11:30 PM to 12:30 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 3,197 | 107% | 3,000 | 48% | 6,600 | 37% | 8,700 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 5:30 PM to 6:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,909 | 61% | 8,050 | 48% | 10,150 | 35% | 14,175 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 9,033 | 55% | 16,400 | 48% | 18,700 | 37% | 24,650 |
| Crosstown | Classon Av | Clinton-Washington Avs | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,802 | 61% | 4,600 | 48% | 5,800 | 35% | 8,100 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,451 | 61% | 4,025 | 48% | 5,075 | 35% | 7,088 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 8,756 | 106% | 8,250 | 48% | 18,150 | 37% | 23,925 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,477 | 57% | 20,120 | 48% | 23,800 | 37% | 30,804 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 3:15 PM to 4:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,822 | 106% | 5,500 | 48% | 12,100 | 37% | 15,950 |
| Lexington Av local | 68 St-Hunter College | 59 St | 3:00 PM to 4:00 PM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 7,937 | 106% | 7,500 | 48% | 16,500 | 36% | 21,750 |
| Culver express | 7 Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 697 | 61% | 1,150 | 48% | 1,450 | 35% | 1,965 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,244 | 58% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| Fulton St express | Utica Av | Nostrand Av | 6:30 AM to 7:30 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,917 | 55% | 12,500 | 48% | 14,500 | 34% | 20,250 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,519 | 60% | 9,200 | 48% | 11,600 | 34% | 16,200 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,204 | 125% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,994 | 92% | 2,160 | 47% | 4,200 | 37% | 5,436 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 10,610 | 57% | 18,746 | 47% | 22,376 | 34% | 31,113 |
| Broadway express | 14 St-Union Sq | Canal St | 5:00 PM to 6:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 10,598 | 57% | 18,560 | 47% | 22,400 | 37% | 28,992 |
| Canarsie | Grand St | Montrose Av | 3:30 PM to 4:30 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 7,115 | 49% | 14,440 | 47% | 15,080 | 35% | 20,436 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,990 | 104% | 3,850 | 47% | 8,470 | 36% | 11,165 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,616 | 58% | 8,000 | 47% | 9,800 | 36% | 12,684 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 10:45 PM to 11:45 PM | 6 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 3,096 | 103% | 3,000 | 47% | 6,600 | 36% | 8,700 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,153 | 55% | 20,120 | 47% | 23,800 | 36% | 30,804 |
| Broadway-7 Av express | Chambers St | 14 St | 4:00 PM to 5:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 9,271 | 53% | 17,600 | 47% | 19,800 | 36% | 26,100 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,340 | 59% | 7,360 | 47% | 9,280 | 35% | 12,576 |
| Flushing local | 74 St-Broadway | 69 St | 4:45 AM to 5:45 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,387 | 103% | 3,300 | 47% | 7,260 | 35% | 9,570 |
| Flushing express | Junction Blvd | Mets-Willets Point | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 5,637 | 51% | 11,000 | 47% | 12,100 | 35% | 15,950 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 2 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,520 | 57% | 11,520 | 47% | 14,000 | 36% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,122 | 102% | 5,000 | 47% | 11,000 | 35% | 14,500 |
| Flushing local | 69 St | 61 St-Woodside | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,940 | 102% | 3,850 | 47% | 8,470 | 35% | 11,165 |
| Canarsie | Grand St | Graham Av | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 7,008 | 49% | 14,440 | 46% | 15,080 | 34% | 20,436 |
| Broadway-7 Av express | 72 St | 96 St | 4:15 PM to 5:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 9,195 | 52% | 17,600 | 46% | 19,800 | 35% | 26,100 |
| 4 Av express | 59 St | 36 St | 7:00 AM to 8:00 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,849 | 54% | 10,840 | 46% | 12,600 | 36% | 16,308 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,073 | 50% | 16,200 | 46% | 17,400 | 34% | 23,580 |
| Fulton St express | Utica Av | Broadway Junction | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,054 | 56% | 10,850 | 46% | 13,050 | 33% | 18,225 |
| Canarsie | Montrose Av | Morgan Av | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 6,405 | 49% | 12,960 | 46% | 13,920 | 34% | 18,864 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:45 PM to 6:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,335 | 58% | 9,200 | 46% | 11,600 | 33% | 16,200 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 10:30 PM to 11:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 4,000 | 121% | 3,300 | 46% | 8,700 | 34% | 11,790 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 3:45 PM to 4:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,329 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,333 | 101% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 503 | 101% | 500 | 46% | 1,100 | 35% | 1,450 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,510 | 100% | 2,500 | 46% | 5,500 | 35% | 7,250 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,007 | 54% | 13,000 | 46% | 15,400 | 35% | 20,300 |
| Canarsie | Montrose Av | Grand St | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,910 | 45% | 17,400 | 45% | 17,400 | 34% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,294 | 100% | 3,300 | 45% | 7,260 | 34% | 9,570 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,984 | 100% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| 53 St | 7 Av | 5 Av/53 St | 3:15 PM to 4:15 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 7,223 | 119% | 6,050 | 45% | 15,950 | 33% | 21,615 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:00 AM to 8:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 10.0 | 4,973 | 50% | 10,000 | 45% | 11,000 | 34% | 14,500 |
| 8 Av express | Chambers St | Canal St | 5:30 PM to 6:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,578 | 57% | 8,050 | 45% | 10,150 | 32% | 14,175 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,684 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 4,935 | 51% | 9,700 | 45% | 11,000 | 34% | 14,500 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 3:15 PM to 4:15 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) 10 ![F](/src/mta_od_data/bullets/F.svg) | 20.0 | 12,979 | 118% | 11,000 | 45% | 29,000 | 33% | 39,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,248 | 98% | 3,300 | 45% | 7,260 | 34% | 9,570 |
| Jerome Av local | 167 St | 170 St | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 4,421 | 98% | 4,500 | 45% | 9,900 | 34% | 13,050 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,175 | 54% | 18,850 | 45% | 22,850 | 33% | 30,909 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,613 | 56% | 6,440 | 44% | 8,120 | 33% | 11,004 |
| Broadway-7 Av local | 79 St | 72 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,893 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,598 | 52% | 10,840 | 44% | 12,600 | 34% | 16,308 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,694 | 46% | 27,800 | 44% | 28,600 | 34% | 37,700 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 10,761 | 53% | 20,130 | 44% | 24,250 | 33% | 32,721 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 2:30 PM to 3:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,881 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,924 | 117% | 1,650 | 44% | 4,350 | 33% | 5,895 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 619 | 86% | 720 | 44% | 1,400 | 34% | 1,812 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 10,032 | 53% | 18,890 | 44% | 22,750 | 33% | 30,483 |
| Broadway-7 Av express | 14 St | Chambers St | 10:45 PM to 11:45 PM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,453 | 97% | 1,500 | 44% | 3,300 | 33% | 4,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,838 | 97% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,101 | 55% | 9,200 | 44% | 11,600 | 31% | 16,200 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 12:15 AM to 1:15 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) | 3.0 | 1,844 | 85% | 2,160 | 44% | 4,200 | 34% | 5,436 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,562 | 55% | 6,440 | 44% | 8,120 | 32% | 11,004 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 6:15 PM to 7:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 7,695 | 96% | 8,000 | 44% | 17,600 | 33% | 23,200 |
| Jamaica local | Marcy Av | Hewes St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,027 | 115% | 1,760 | 44% | 4,640 | 32% | 6,288 |
| Brighton express | Church Av | Prospect Park | 7:15 AM to 8:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,689 | 52% | 10,850 | 44% | 13,050 | 31% | 18,225 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 4:30 AM to 5:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 479 | 96% | 500 | 44% | 1,100 | 33% | 1,450 |
| Canarsie | Morgan Av | Montrose Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 8,072 | 43% | 18,560 | 43% | 18,560 | 32% | 25,152 |
| Jerome Av local | 170 St | 167 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,186 | 45% | 13,900 | 43% | 14,300 | 33% | 18,850 |
| Canarsie | Morgan Av | Jefferson St | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 6,018 | 46% | 12,960 | 43% | 13,920 | 32% | 18,864 |
| 8 Av express | 168 St | 145 St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,641 | 52% | 10,850 | 43% | 13,050 | 31% | 18,225 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,837 | 52% | 9,280 | 43% | 11,200 | 33% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 3:15 PM to 4:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 5,602 | 113% | 4,950 | 43% | 13,050 | 32% | 17,685 |
| Canarsie | 6 Av | 14 St-Union Sq | 11:15 PM to 12:15 AM | 7 ![L](/src/mta_od_data/bullets/L.svg) | 7.0 | 3,485 | 113% | 3,080 | 43% | 8,120 | 32% | 11,004 |
| Lexington Av local | 68 St-Hunter College | 77 St | 6:00 AM to 7:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 2,824 | 94% | 3,000 | 43% | 6,600 | 32% | 8,700 |
| Fulton St express | Broadway Junction | Utica Av | 6:30 AM to 7:30 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 6,826 | 48% | 14,350 | 43% | 15,950 | 31% | 22,275 |
| 6 Av local | 34 St-Herald Sq | 23 St | 10:30 PM to 11:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 3,722 | 113% | 3,300 | 43% | 8,700 | 32% | 11,790 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,174 | 51% | 20,120 | 43% | 23,800 | 33% | 30,804 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 10,180 | 49% | 20,596 | 43% | 23,826 | 31% | 33,138 |
| 6 Av local | 23 St | 14 St | 10:30 PM to 11:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 3,710 | 112% | 3,300 | 43% | 8,700 | 31% | 11,790 |
| Jamaica local | Hewes St | Lorimer St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,976 | 112% | 1,760 | 43% | 4,640 | 31% | 6,288 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 3:45 PM to 4:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 9,429 | 52% | 18,137 | 42% | 22,238 | 31% | 30,898 |
| Lexington Av local | 51 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 6,986 | 93% | 7,500 | 42% | 16,500 | 32% | 21,750 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,654 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 7:15 AM to 8:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 10,852 | 50% | 21,690 | 42% | 25,650 | 31% | 34,533 |
| 8 Av express | 34 St-Penn Station | 14 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,908 | 53% | 9,200 | 42% | 11,600 | 30% | 16,200 |
| 8 Av express | Canal St | Chambers St | 3:15 PM to 4:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,906 | 111% | 4,400 | 42% | 11,600 | 30% | 16,200 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,327 | 49% | 10,840 | 42% | 12,600 | 33% | 16,308 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 3:30 PM to 4:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 8,835 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 3:15 PM to 4:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 8,183 | 93% | 8,800 | 42% | 19,360 | 32% | 25,520 |
| 53 St | 5 Av/53 St | 7 Av | 7:15 AM to 8:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 8,574 | 43% | 19,900 | 42% | 20,300 | 31% | 27,510 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,892 | 53% | 9,200 | 42% | 11,600 | 30% | 16,200 |
| Canarsie | Jefferson St | Morgan Av | 6:45 AM to 7:45 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,847 | 43% | 15,920 | 42% | 16,240 | 31% | 22,008 |
| Culver express | Church Av | 7 Av | 7:30 AM to 8:30 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 610 | 53% | 1,150 | 42% | 1,450 | 31% | 1,965 |
| Lexington Av local | 59 St | 51 St | 3:00 PM to 4:00 PM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 6,470 | 92% | 7,000 | 42% | 15,400 | 32% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,462 | 43% | 15,200 | 42% | 15,400 | 32% | 20,300 |
| 8 Av express | 145 St | 125 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,513 | 52% | 6,720 | 42% | 8,400 | 32% | 10,872 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 3:15 PM to 4:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,851 | 110% | 4,400 | 42% | 11,600 | 30% | 16,200 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 3:45 PM to 4:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 15.0 | 8,722 | 51% | 17,096 | 42% | 20,926 | 30% | 29,088 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,291 | 92% | 2,500 | 42% | 5,500 | 32% | 7,250 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,115 | 91% | 4,500 | 42% | 9,900 | 32% | 13,050 |
| Lexington Av local | 33 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 6,854 | 91% | 7,500 | 42% | 16,500 | 32% | 21,750 |
| Lexington Av local | Grand Central-42 St | 51 St | 3:45 PM to 4:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 6,850 | 42% | 16,500 | 42% | 16,500 | 31% | 21,750 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,844 | 51% | 17,330 | 41% | 21,350 | 31% | 28,671 |
| Jamaica local | Lorimer St | Flushing Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,922 | 109% | 1,760 | 41% | 4,640 | 31% | 6,288 |
| 8 Av express | 125 St | 145 St | 5:45 PM to 6:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,189 | 52% | 8,050 | 41% | 10,150 | 30% | 14,175 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,894 | 49% | 12,100 | 41% | 14,300 | 31% | 18,850 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,784 | 51% | 17,330 | 41% | 21,350 | 31% | 28,671 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,783 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Broadway-7 Av local | 86 St | 79 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,489 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,485 | 45% | 10,000 | 41% | 11,000 | 31% | 14,500 |
| Pelham express | Parkchester | Hunts Point Av | 5:30 AM to 6:30 AM | 2 ![6X](/src/mta_od_data/bullets/6X.svg) | 2.0 | 896 | 90% | 1,000 | 41% | 2,200 | 31% | 2,900 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,952 | 107% | 2,750 | 41% | 7,250 | 29% | 10,125 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 9,799 | 47% | 20,790 | 41% | 24,070 | 30% | 32,619 |
| Jerome Av local | 170 St | Mt Eden Av | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 4,029 | 90% | 4,500 | 41% | 9,900 | 31% | 13,050 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 8:30 AM to 9:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,562 | 47% | 7,600 | 40% | 8,800 | 31% | 11,600 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 6,853 | 41% | 16,720 | 40% | 16,940 | 31% | 22,330 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,558 | 47% | 7,600 | 40% | 8,800 | 31% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,992 | 45% | 8,800 | 40% | 9,900 | 31% | 13,050 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 8,868 | 40% | 22,000 | 40% | 22,000 | 31% | 29,000 |
| Canarsie | DeKalb Av | Jefferson St | 6:45 AM to 7:45 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,521 | 41% | 15,920 | 40% | 16,240 | 30% | 22,008 |
| Flushing local | 111 St | Mets-Willets Point | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,398 | 48% | 7,150 | 40% | 8,470 | 30% | 11,165 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 3:15 PM to 4:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 4,652 | 106% | 4,400 | 40% | 11,600 | 30% | 15,720 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,719 | 51% | 7,360 | 40% | 9,280 | 30% | 12,576 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 3:15 PM to 4:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,643 | 106% | 4,400 | 40% | 11,600 | 29% | 16,200 |
| Jamaica local | Flushing Av | Myrtle Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,857 | 106% | 1,760 | 40% | 4,640 | 30% | 6,288 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,899 | 105% | 2,750 | 40% | 7,250 | 29% | 10,125 |
| Broadway express | Canal St | 14 St-Union Sq | 7:30 AM to 8:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 10,057 | 46% | 21,680 | 40% | 25,200 | 31% | 32,616 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 6:45 AM to 7:45 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,904 | 49% | 8,000 | 40% | 9,800 | 31% | 12,684 |
| Brighton express | Prospect Park | Church Av | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,043 | 50% | 8,050 | 40% | 10,150 | 29% | 14,175 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 9,639 | 48% | 20,040 | 40% | 24,200 | 30% | 32,508 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 6:30 AM to 7:30 AM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,805 | 43% | 11,300 | 40% | 12,100 | 30% | 15,950 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,299 | 50% | 4,600 | 40% | 5,800 | 28% | 8,100 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,664 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,006 | 50% | 4,025 | 40% | 5,075 | 28% | 7,088 |
| Pelham express | Parkchester | Hunts Point Av | 5:45 AM to 6:45 AM | 3 ![6X](/src/mta_od_data/bullets/6X.svg) | 3.0 | 1,303 | 87% | 1,500 | 39% | 3,300 | 30% | 4,350 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 4:30 AM to 5:30 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) 1 ![F](/src/mta_od_data/bullets/F.svg) | 2.0 | 1,144 | 104% | 1,100 | 39% | 2,900 | 29% | 3,930 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,324 | 86% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,458 | 46% | 7,600 | 39% | 8,800 | 30% | 11,600 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,385 | 48% | 17,330 | 39% | 21,350 | 29% | 28,671 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 7:00 AM to 8:00 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,842 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 431 | 48% | 900 | 39% | 1,100 | 30% | 1,450 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,731 | 86% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 7,776 | 48% | 16,180 | 39% | 19,900 | 29% | 26,646 |
| Canarsie | Jefferson St | DeKalb Av | 3:30 PM to 4:30 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,869 | 41% | 14,440 | 39% | 15,080 | 29% | 20,436 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 1:00 AM to 2:00 AM | 3 ![F](/src/mta_od_data/bullets/F.svg) | 3.0 | 1,688 | 102% | 1,650 | 39% | 4,350 | 29% | 5,895 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,812 | 102% | 2,750 | 39% | 7,250 | 28% | 10,125 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,255 | 48% | 6,720 | 39% | 8,400 | 30% | 10,872 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,805 | 102% | 2,750 | 39% | 7,250 | 28% | 10,125 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 9,782 | 41% | 23,900 | 39% | 25,300 | 29% | 33,350 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,393 | 85% | 4,000 | 39% | 8,800 | 29% | 11,600 |
| Sea Beach | 8 Av | 59 St | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,774 | 47% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 8,042 | 38% | 20,900 | 38% | 20,900 | 29% | 27,550 |
| Jerome Av local | Mt Eden Av | 176 St | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 3,808 | 85% | 4,500 | 38% | 9,900 | 29% | 13,050 |
| Broadway-7 Av local | 23 St | 28 St | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,642 | 84% | 5,500 | 38% | 12,100 | 29% | 15,950 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 4:45 AM to 5:45 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,247 | 84% | 3,850 | 38% | 8,470 | 29% | 11,165 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,716 | 46% | 18,890 | 38% | 22,750 | 29% | 30,483 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,287 | 46% | 20,130 | 38% | 24,250 | 28% | 32,721 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,104 | 48% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:00 AM to 8:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 5,044 | 40% | 12,600 | 38% | 13,200 | 29% | 17,400 |
| Brighton express | Newkirk Plaza | Church Av | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,432 | 48% | 9,200 | 38% | 11,600 | 27% | 16,200 |
| White Plains Rd local | Prospect Av | Intervale Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,607 | 45% | 10,300 | 38% | 12,100 | 29% | 15,950 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 9:00 AM to 10:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 8,509 | 45% | 18,746 | 38% | 22,376 | 27% | 31,113 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,082 | 48% | 6,440 | 38% | 8,120 | 28% | 11,004 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,494 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 2:45 PM to 3:45 PM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 5,821 | 83% | 7,000 | 38% | 15,400 | 29% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,757 | 44% | 10,840 | 38% | 12,600 | 29% | 16,308 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,919 | 45% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| Brighton local | Parkside Av | Prospect Park | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,723 | 44% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| Lexington Av local | Grand Central-42 St | 33 St | 3:00 PM to 4:00 PM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 5,773 | 82% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,588 | 82% | 8,000 | 37% | 17,600 | 28% | 23,200 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 9:00 AM to 10:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 8,344 | 45% | 18,746 | 37% | 22,376 | 27% | 31,113 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,321 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,227 | 82% | 1,500 | 37% | 3,300 | 28% | 4,350 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 12:15 AM to 1:15 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 2,156 | 98% | 2,200 | 37% | 5,800 | 27% | 7,860 |
| Lexington Av local | 28 St | 23 St-Baruch College | 2:45 PM to 3:45 PM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 5,715 | 82% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 4:45 AM to 5:45 AM | 3 ![F](/src/mta_od_data/bullets/F.svg) 2 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,679 | 97% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 3:45 PM to 4:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 18.0 | 8,890 | 43% | 20,790 | 37% | 24,070 | 27% | 32,619 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,888 | 41% | 14,350 | 37% | 15,950 | 27% | 21,615 |
| 4 Av local | Atlantic Av | Union St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,280 | 47% | 9,200 | 37% | 11,600 | 27% | 15,720 |
| 8 Av express | 145 St | 168 St | 4:00 PM to 5:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,274 | 46% | 9,200 | 37% | 11,600 | 26% | 16,200 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 3:15 PM to 4:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 4,271 | 97% | 4,400 | 37% | 11,600 | 27% | 15,720 |
| Broadway-7 Av local | 96 St | 86 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,045 | 81% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,597 | 45% | 8,000 | 37% | 9,800 | 28% | 12,684 |
| Lexington Av local | 33 St | 28 St | 3:00 PM to 4:00 PM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 6,051 | 81% | 7,500 | 37% | 16,500 | 28% | 21,750 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,593 | 45% | 8,000 | 37% | 9,800 | 28% | 12,684 |
| White Plains Rd local | Intervale Av | Simpson St | 4:00 PM to 5:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,833 | 42% | 11,500 | 37% | 13,200 | 28% | 17,400 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:30 AM to 9:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,394 | 46% | 7,360 | 37% | 9,280 | 27% | 12,576 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,021 | 40% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,326 | 41% | 22,640 | 37% | 25,520 | 27% | 34,584 |
| Pelham local | Cypress Av | Brook Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,214 | 80% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 7,777 | 44% | 17,740 | 37% | 21,300 | 27% | 28,458 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 7:30 AM to 8:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 9,200 | 42% | 21,680 | 37% | 25,200 | 28% | 32,616 |
| Broadway local | 23 St | 14 St-Union Sq | 11:30 PM to 12:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,599 | 71% | 6,480 | 36% | 12,600 | 28% | 16,308 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,208 | 39% | 23,900 | 36% | 25,300 | 28% | 33,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,599 | 41% | 8,800 | 36% | 9,900 | 28% | 13,050 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 4:00 PM to 5:00 PM | 16 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 16.0 | 3,838 | 36% | 10,560 | 36% | 10,560 | 28% | 13,920 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,634 | 96% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:45 AM to 9:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 7,243 | 45% | 16,050 | 36% | 19,950 | 27% | 26,859 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,994 | 80% | 2,500 | 36% | 5,500 | 28% | 7,250 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,788 | 80% | 3,500 | 36% | 7,700 | 27% | 10,150 |
| Broadway local | 28 St | 23 St | 11:30 PM to 12:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,562 | 70% | 6,480 | 36% | 12,600 | 28% | 16,308 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,215 | 43% | 18,890 | 36% | 22,750 | 27% | 30,483 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 6,164 | 45% | 13,620 | 36% | 17,100 | 27% | 23,022 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,718 | 44% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,565 | 95% | 1,650 | 36% | 4,350 | 27% | 5,895 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 11:45 PM to 12:45 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,608 | 95% | 2,750 | 36% | 7,250 | 27% | 9,825 |
| Broadway local | 34 St-Herald Sq | 28 St | 11:30 PM to 12:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,532 | 70% | 6,480 | 36% | 12,600 | 28% | 16,308 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 2 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,765 | 79% | 3,500 | 36% | 7,700 | 27% | 10,150 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,602 | 95% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 5:15 AM to 6:15 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,474 | 79% | 4,400 | 36% | 9,680 | 27% | 12,760 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,942 | 39% | 10,000 | 36% | 11,000 | 27% | 14,500 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,146 | 79% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,700 | 40% | 14,350 | 36% | 15,950 | 26% | 21,615 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,162 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 7:00 AM to 8:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,998 | 43% | 9,280 | 36% | 11,200 | 28% | 14,496 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 10,628 | 40% | 26,760 | 36% | 29,800 | 27% | 39,276 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 7,089 | 44% | 16,180 | 36% | 19,900 | 27% | 26,646 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![W](/src/mta_od_data/bullets/W.svg) | 20.0 | 10,134 | 41% | 24,970 | 36% | 28,450 | 27% | 37,617 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 6:30 AM to 7:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,478 | 45% | 5,520 | 36% | 6,960 | 26% | 9,432 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,715 | 43% | 8,680 | 36% | 10,440 | 26% | 14,148 |
| Pelham local | Longwood Av | E 149 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,131 | 78% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,670 | 40% | 14,350 | 36% | 15,950 | 26% | 21,615 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,586 | 38% | 22,600 | 35% | 24,200 | 27% | 31,900 |
| Jamaica local | Hewes St | Marcy Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,693 | 43% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Fulton St express | Broadway Junction | Euclid Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,096 | 45% | 9,200 | 35% | 11,600 | 25% | 16,200 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 11:00 PM to 12:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,471 | 69% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| Jerome Av local | 176 St | Burnside Av | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,106 | 78% | 4,000 | 35% | 8,800 | 27% | 11,600 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,881 | 78% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Brighton express | Church Av | Newkirk Plaza | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,561 | 44% | 8,050 | 35% | 10,150 | 25% | 14,175 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 7,473 | 42% | 17,740 | 35% | 21,300 | 26% | 28,458 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,285 | 37% | 14,440 | 35% | 15,080 | 26% | 20,436 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,901 | 40% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,999 | 36% | 13,900 | 35% | 14,300 | 27% | 18,850 |
| Brighton local | Prospect Park | Parkside Av | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,425 | 43% | 8,000 | 35% | 9,800 | 27% | 12,684 |
| Jamaica express | Myrtle Av | Marcy Av | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,216 | 44% | 2,760 | 35% | 3,480 | 26% | 4,716 |
| Queens Blvd local | Queens Plaza | 36 St | 10:30 PM to 11:30 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 3,037 | 92% | 3,300 | 35% | 8,700 | 26% | 11,790 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,828 | 44% | 6,440 | 35% | 8,120 | 26% | 11,004 |
| Lexington Av local | 23 St-Baruch College | 28 St | 10:30 PM to 11:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,681 | 77% | 3,500 | 35% | 7,700 | 26% | 10,150 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,230 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,226 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Nassau St | Bowery | Delancey St-Essex St | 11:30 PM to 12:30 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 2,015 | 92% | 2,200 | 35% | 5,800 | 26% | 7,860 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,820 | 38% | 10,000 | 35% | 11,000 | 26% | 14,500 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:00 AM to 8:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 8,151 | 42% | 19,530 | 35% | 23,490 | 26% | 31,833 |
| 4 Av local | Union St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,528 | 42% | 10,850 | 35% | 13,050 | 26% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 7:00 AM to 8:00 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,371 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,882 | 42% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 2,010 | 91% | 2,200 | 35% | 5,800 | 25% | 8,100 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,015 | 44% | 9,200 | 35% | 11,600 | 25% | 16,200 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 4:00 PM to 5:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,852 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 2,007 | 91% | 2,200 | 35% | 5,800 | 25% | 8,100 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,610 | 42% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| 53 St | 50 St | 7 Av | 3:15 PM to 4:15 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,009 | 91% | 5,500 | 35% | 14,500 | 25% | 19,650 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,039 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 12:00 AM to 1:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 2,279 | 76% | 3,000 | 35% | 6,600 | 26% | 8,700 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 7:15 AM to 8:15 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 12.0 | 5,798 | 37% | 15,840 | 35% | 16,800 | 27% | 21,744 |
| Canarsie | 14 St-Union Sq | 6 Av | 3:00 PM to 4:00 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 4,803 | 91% | 5,280 | 35% | 13,920 | 25% | 18,864 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 8,726 | 37% | 23,900 | 34% | 25,300 | 26% | 33,350 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 4,790 | 37% | 12,960 | 34% | 13,920 | 25% | 18,864 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,991 | 43% | 9,200 | 34% | 11,600 | 25% | 15,720 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,193 | 43% | 7,360 | 34% | 9,280 | 25% | 12,576 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 11:15 PM to 12:15 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,364 | 67% | 5,040 | 34% | 9,800 | 27% | 12,684 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,990 | 90% | 2,200 | 34% | 5,800 | 25% | 8,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 10:45 PM to 11:45 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,886 | 75% | 2,500 | 34% | 5,500 | 26% | 7,250 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,358 | 42% | 8,000 | 34% | 9,800 | 26% | 12,684 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,575 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| 8 Av local | 72 St | 81 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,478 | 90% | 2,750 | 34% | 7,250 | 24% | 10,125 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) 10 ![F](/src/mta_od_data/bullets/F.svg) | 20.0 | 9,898 | 40% | 25,000 | 34% | 29,000 | 25% | 39,300 |
| Broadway local | 28 St | 34 St-Herald Sq | 12:00 AM to 1:00 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,814 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Fulton St local | Franklin Av | Nostrand Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,468 | 90% | 2,750 | 34% | 7,250 | 24% | 10,125 |
| Fulton St express | Euclid Av | Broadway Junction | 5:30 AM to 6:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,467 | 90% | 2,750 | 34% | 7,250 | 24% | 10,125 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,330 | 42% | 8,000 | 34% | 9,800 | 26% | 12,684 |
| 4 Av local | 45 St | 36 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,430 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,408 | 38% | 14,350 | 34% | 15,950 | 25% | 21,615 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 3:45 PM to 4:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,926 | 43% | 9,200 | 34% | 11,600 | 25% | 15,720 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,350 | 38% | 8,800 | 34% | 9,900 | 26% | 13,050 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,887 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Queens Blvd local | 36 St | Steinway St | 11:15 PM to 12:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,852 | 89% | 6,600 | 34% | 17,400 | 25% | 23,580 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,870 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Broadway-7 Av local | 18 St | 23 St | 11:00 PM to 12:00 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 2,215 | 74% | 3,000 | 34% | 6,600 | 25% | 8,700 |
| Nassau St | Canal St | Bowery | 10:45 PM to 11:45 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,945 | 88% | 2,200 | 34% | 5,800 | 25% | 7,860 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,345 | 37% | 14,350 | 34% | 15,950 | 25% | 21,615 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 7:15 AM to 8:15 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 12.0 | 5,629 | 36% | 15,840 | 34% | 16,800 | 26% | 21,744 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,498 | 40% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Brighton local | Church Av | Parkside Av | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,682 | 38% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| White Plains Rd local | Prospect Av | Jackson Av | 6:45 AM to 7:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 3,305 | 38% | 8,800 | 33% | 9,900 | 25% | 13,050 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 7,126 | 41% | 17,330 | 33% | 21,350 | 25% | 28,671 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,968 | 40% | 17,360 | 33% | 20,880 | 25% | 28,296 |
| 4 Av local | 36 St | 45 St | 4:30 PM to 5:30 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 3,385 | 42% | 8,050 | 33% | 10,150 | 25% | 13,755 |
| 4 Av local | Union St | 4 Av-9 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,342 | 40% | 10,850 | 33% | 13,050 | 25% | 17,685 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,386 | 73% | 6,000 | 33% | 13,200 | 25% | 17,400 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 3:45 PM to 4:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 18.0 | 7,994 | 38% | 20,790 | 33% | 24,070 | 25% | 32,619 |
| 8 Av express | 125 St | 145 St | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,251 | 65% | 5,040 | 33% | 9,800 | 26% | 12,684 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 7:45 AM to 8:45 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 6,133 | 41% | 14,900 | 33% | 18,500 | 25% | 24,834 |
| Broadway local | 8 St-NYU | Prince St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,174 | 64% | 6,480 | 33% | 12,600 | 26% | 16,308 |
| Culver local | Jay St-MetroTech | Bergen St | 3:45 PM to 4:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,835 | 42% | 9,200 | 33% | 11,600 | 24% | 15,720 |
| White Plains Rd local | Simpson St | Freeman St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,359 | 39% | 11,200 | 33% | 13,200 | 25% | 17,400 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,678 | 42% | 6,440 | 33% | 8,120 | 24% | 11,004 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 11:15 PM to 12:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 2,860 | 87% | 3,300 | 33% | 8,700 | 24% | 11,790 |
| Jerome Av local | Burnside Av | 176 St | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 4,331 | 34% | 12,600 | 33% | 13,200 | 25% | 17,400 |
| 4 Av local | Prospect Av | 4 Av-9 St | 7:45 AM to 8:45 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,276 | 39% | 10,850 | 33% | 13,050 | 24% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,595 | 36% | 10,000 | 33% | 11,000 | 25% | 14,500 |
| 8 Av local | 42 St-PABT | 50 St | 11:15 PM to 12:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 5 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 5,212 | 86% | 6,050 | 33% | 15,950 | 24% | 21,915 |
| Brighton express | Kings Hwy | Newkirk Plaza | 7:00 AM to 8:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,262 | 39% | 10,850 | 33% | 13,050 | 23% | 18,225 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,513 | 39% | 6,500 | 33% | 7,700 | 25% | 10,150 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,648 | 41% | 6,440 | 33% | 8,120 | 24% | 11,004 |
| Culver local | Carroll St | Bergen St | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 7,092 | 37% | 18,950 | 33% | 21,750 | 24% | 29,715 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 6:30 AM to 7:30 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,011 | 39% | 13,000 | 33% | 15,400 | 25% | 20,300 |
| 8 Av local | 81 St | 86 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,359 | 86% | 2,750 | 33% | 7,250 | 23% | 10,125 |
| Pelham express | Hunts Point Av | Parkchester | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,862 | 38% | 7,600 | 33% | 8,800 | 25% | 11,600 |
| Queens Blvd local | Steinway St | 46 St | 11:15 PM to 12:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,658 | 86% | 6,600 | 33% | 17,400 | 24% | 23,580 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,306 | 41% | 15,446 | 32% | 19,476 | 23% | 27,063 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,173 | 40% | 8,000 | 32% | 9,800 | 25% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,204 | 36% | 8,800 | 32% | 9,900 | 25% | 13,050 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,169 | 40% | 8,000 | 32% | 9,800 | 25% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,168 | 40% | 8,000 | 32% | 9,800 | 25% | 12,684 |
| Broadway local | 23 St | 28 St | 12:00 AM to 1:00 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,618 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,777 | 39% | 4,500 | 32% | 5,500 | 25% | 7,250 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 3:45 PM to 4:45 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 3,262 | 41% | 8,050 | 32% | 10,150 | 24% | 13,755 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 11:45 PM to 12:45 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,265 | 66% | 3,430 | 32% | 7,050 | 25% | 9,213 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,766 | 71% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Lexington Av local | 86 St | 96 St | 6:15 AM to 7:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,468 | 71% | 3,500 | 32% | 7,700 | 24% | 10,150 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 11:00 PM to 12:00 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 1,795 | 62% | 2,880 | 32% | 5,600 | 25% | 7,248 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 3:15 PM to 4:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,462 | 70% | 3,500 | 32% | 7,700 | 24% | 10,150 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 11:00 PM to 12:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,235 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,313 | 84% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,588 | 40% | 6,440 | 32% | 8,120 | 24% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,121 | 39% | 8,000 | 32% | 9,800 | 25% | 12,684 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,304 | 36% | 17,600 | 32% | 19,800 | 24% | 26,100 |
| 53 St | 7 Av | 50 St | 7:15 AM to 8:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 6,463 | 32% | 19,900 | 32% | 20,300 | 23% | 27,510 |
| Dyre Av | Morris Park | E 180 St | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,098 | 39% | 5,400 | 32% | 6,600 | 24% | 8,700 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,938 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Flushing express | Mets-Willets Point | Junction Blvd | 9:45 AM to 10:45 AM | 1 ![7X](/src/mta_od_data/bullets/7X.svg) | 1.0 | 384 | 70% | 550 | 32% | 1,210 | 24% | 1,595 |
| 4 Av local | Prospect Av | 25 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,677 | 40% | 9,200 | 32% | 11,600 | 23% | 15,720 |
| Flushing local | 111 St | 103 St-Corona Plaza | 10:00 PM to 11:00 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,218 | 70% | 6,050 | 32% | 13,310 | 24% | 17,545 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 4:15 PM to 5:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,705 | 40% | 14,296 | 32% | 18,026 | 23% | 25,038 |
| Jamaica local | Gates Av | Kosciuszko St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,297 | 38% | 8,680 | 32% | 10,440 | 23% | 14,148 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 3:45 PM to 4:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 5,210 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 11:00 PM to 12:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,473 | 69% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| 6 Av local | 23 St | 34 St-Herald Sq | 11:15 PM to 12:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,286 | 83% | 2,750 | 32% | 7,250 | 23% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 5:15 AM to 6:15 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,051 | 69% | 4,400 | 32% | 9,680 | 24% | 12,760 |
| Brighton local | Parkside Av | Church Av | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,076 | 38% | 8,000 | 31% | 9,800 | 24% | 12,684 |
| 4 Av local | 25 St | Prospect Av | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,094 | 38% | 10,850 | 31% | 13,050 | 23% | 17,685 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 6,238 | 39% | 16,180 | 31% | 19,900 | 23% | 26,646 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,723 | 69% | 2,500 | 31% | 5,500 | 24% | 7,250 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 4:30 PM to 5:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,508 | 38% | 9,280 | 31% | 11,200 | 24% | 14,496 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,754 | 69% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| Astoria | Broadway | 36 Av | 7:15 AM to 8:15 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 12.0 | 5,257 | 33% | 15,840 | 31% | 16,800 | 24% | 21,744 |
| 4 Av local | 4 Av-9 St | Union St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,536 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Culver express | Jay St-MetroTech | 7 Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 454 | 39% | 1,150 | 31% | 1,450 | 23% | 1,965 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,528 | 82% | 5,500 | 31% | 14,500 | 23% | 19,650 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 1,358 | 82% | 1,650 | 31% | 4,350 | 22% | 6,075 |
| Queens Blvd local | 46 St | Northern Blvd | 11:15 PM to 12:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,420 | 82% | 6,600 | 31% | 17,400 | 23% | 23,580 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 11:45 PM to 12:45 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 2,632 | 63% | 4,150 | 31% | 8,450 | 24% | 11,025 |
| Nostrand Av | Sterling St | President St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,814 | 35% | 16,400 | 31% | 18,700 | 24% | 24,650 |
| Fulton St local | Nostrand Av | Franklin Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,800 | 82% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Broadway-7 Av local | 14 St | 18 St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,413 | 68% | 5,000 | 31% | 11,000 | 24% | 14,500 |
| White Plains Rd local | Freeman St | 174 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,096 | 37% | 11,200 | 31% | 13,200 | 24% | 17,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,411 | 34% | 10,000 | 31% | 11,000 | 24% | 14,500 |
| 8 Av local | 86 St | 96 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,242 | 82% | 2,750 | 31% | 7,250 | 22% | 10,125 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 15.0 | 6,094 | 39% | 15,640 | 31% | 19,720 | 23% | 26,724 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,867 | 39% | 7,360 | 31% | 9,280 | 23% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,506 | 39% | 6,440 | 31% | 8,120 | 23% | 11,004 |
| Lexington Av local | 77 St | 86 St | 4:00 PM to 5:00 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 5,090 | 31% | 16,500 | 31% | 16,500 | 23% | 21,750 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 6:30 AM to 7:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,082 | 36% | 14,100 | 31% | 16,500 | 23% | 21,750 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 11:30 PM to 12:30 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 2,033 | 68% | 3,000 | 31% | 6,600 | 23% | 8,700 |
| 6 Av local | 14 St | 23 St | 12:45 AM to 1:45 AM | 3 ![F](/src/mta_od_data/bullets/F.svg) | 3.0 | 1,340 | 81% | 1,650 | 31% | 4,350 | 23% | 5,895 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,499 | 39% | 6,440 | 31% | 8,120 | 23% | 11,004 |
| Concourse local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,671 | 39% | 6,900 | 31% | 8,700 | 22% | 12,150 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 11:00 PM to 12:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,374 | 67% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,687 | 67% | 2,500 | 31% | 5,500 | 23% | 7,250 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,698 | 36% | 7,600 | 31% | 8,800 | 23% | 11,600 |
| Flushing local | Mets-Willets Point | 111 St | 10:00 PM to 11:00 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,069 | 67% | 6,050 | 31% | 13,310 | 23% | 17,545 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,851 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 9:30 PM to 10:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,677 | 67% | 2,500 | 30% | 5,500 | 23% | 7,250 |
| Jerome Av local | Burnside Av | 183 St | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,676 | 67% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| Queens Blvd local | Northern Blvd | 65 St | 11:15 PM to 12:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,291 | 80% | 6,600 | 30% | 17,400 | 22% | 23,580 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,676 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 11:00 PM to 12:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,668 | 67% | 2,500 | 30% | 5,500 | 23% | 7,250 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,268 | 33% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Lexington Av local | 103 St | 96 St | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,663 | 67% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,383 | 36% | 9,280 | 30% | 11,200 | 23% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,988 | 34% | 8,800 | 30% | 9,900 | 23% | 13,050 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,448 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 10:45 PM to 11:45 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,655 | 66% | 2,500 | 30% | 5,500 | 23% | 7,250 |
| 4 Av local | 25 St | 36 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,485 | 38% | 9,200 | 30% | 11,600 | 22% | 15,720 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,642 | 66% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| Lexington Av local | 110 St | 103 St | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,309 | 66% | 3,500 | 30% | 7,700 | 23% | 10,150 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 7,585 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 3:30 PM to 4:30 PM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 4,947 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| 4 Av local | 36 St | 25 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,902 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,241 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 11:15 PM to 12:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,191 | 79% | 6,600 | 30% | 17,400 | 22% | 23,580 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:00 PM to 6:00 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,586 | 37% | 6,900 | 30% | 8,700 | 21% | 12,150 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,723 | 78% | 2,200 | 30% | 5,800 | 21% | 8,100 |
| Eastern Pkwy local | Hoyt St | Nevins St | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,629 | 65% | 2,500 | 30% | 5,500 | 22% | 7,250 |
| Broadway-7 Av local | 28 St | 23 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,909 | 65% | 6,000 | 30% | 13,200 | 22% | 17,400 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 5:15 AM to 6:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,140 | 78% | 6,600 | 30% | 17,400 | 22% | 23,580 |
| Queens Blvd local | 36 St | Queens Plaza | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 3.0 | 1,285 | 78% | 1,650 | 30% | 4,350 | 22% | 5,895 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,424 | 37% | 9,200 | 30% | 11,600 | 21% | 16,200 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,163 | 33% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| 8 Av local | 23 St | 14 St | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,122 | 78% | 6,600 | 29% | 17,400 | 21% | 23,940 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,987 | 78% | 3,850 | 29% | 10,150 | 21% | 14,175 |
| White Plains Rd local | Intervale Av | Prospect Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,232 | 33% | 9,700 | 29% | 11,000 | 22% | 14,500 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 11:00 PM to 12:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,231 | 65% | 5,000 | 29% | 11,000 | 22% | 14,500 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:45 AM to 8:45 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 4,603 | 30% | 15,290 | 29% | 15,730 | 22% | 20,735 |
| Fulton St local | Ralph Av | Utica Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,695 | 77% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,607 | 64% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,890 | 64% | 4,500 | 29% | 9,900 | 22% | 13,050 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:15 AM to 6:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,224 | 57% | 2,160 | 29% | 4,200 | 23% | 5,436 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 3,526 | 64% | 5,500 | 29% | 12,100 | 22% | 15,950 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,702 | 37% | 7,360 | 29% | 9,280 | 21% | 12,576 |
| Broadway local | 14 St-Union Sq | 23 St | 12:15 AM to 1:15 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,445 | 57% | 4,320 | 29% | 8,400 | 22% | 10,872 |
| Nostrand Av | President St | Sterling St | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,920 | 64% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| Culver local | Bergen St | Carroll St | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 5,483 | 35% | 15,450 | 29% | 18,850 | 21% | 25,785 |
| 8 Av local | 34 St-Penn Station | 23 St | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,061 | 77% | 6,600 | 29% | 17,400 | 21% | 23,940 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,951 | 37% | 8,050 | 29% | 10,150 | 21% | 14,175 |
| Astoria | 36 Av | Broadway | 11:15 PM to 12:15 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 1,627 | 56% | 2,880 | 29% | 5,600 | 22% | 7,248 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,049 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,524 | 37% | 6,900 | 29% | 8,700 | 21% | 12,150 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,740 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| 4 Av local | 53 St | 45 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,361 | 37% | 9,200 | 29% | 11,600 | 21% | 15,720 |
| Brighton local | Beverley Rd | Church Av | 7:00 AM to 8:00 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,241 | 35% | 9,280 | 29% | 11,200 | 22% | 14,496 |
| 4 Av local | 45 St | 53 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,326 | 36% | 9,200 | 29% | 11,600 | 21% | 15,720 |
| Lexington Av local | 116 St | 110 St | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,203 | 63% | 3,500 | 29% | 7,700 | 22% | 10,150 |
| Jamaica local | Halsey St | Gates Av | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,986 | 34% | 8,680 | 29% | 10,440 | 21% | 14,148 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,200 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,318 | 36% | 6,440 | 29% | 8,120 | 21% | 11,004 |
| Lexington Av local | 125 St | 116 St | 5:00 AM to 6:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 1,884 | 63% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 9:45 AM to 10:45 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,765 | 63% | 6,000 | 29% | 13,200 | 22% | 17,400 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,136 | 33% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 3:15 PM to 4:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,185 | 62% | 3,500 | 28% | 7,700 | 22% | 10,150 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,047 | 29% | 13,900 | 28% | 14,300 | 21% | 18,850 |
| SAS Phase 1 | 72 St | 86 St | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,563 | 34% | 10,400 | 28% | 12,600 | 22% | 16,308 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 11:00 PM to 12:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) 4 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,790 | 62% | 4,500 | 28% | 9,900 | 21% | 13,050 |
| Concourse local | 145 St | 155 St | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,155 | 55% | 5,760 | 28% | 11,200 | 22% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,099 | 31% | 10,000 | 28% | 11,000 | 21% | 14,500 |
| White Plains Rd local | Simpson St | Intervale Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,098 | 32% | 9,700 | 28% | 11,000 | 21% | 14,500 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,715 | 33% | 11,200 | 28% | 13,200 | 21% | 17,400 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,477 | 62% | 4,000 | 28% | 8,800 | 21% | 11,600 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,039 | 74% | 2,750 | 28% | 7,250 | 20% | 10,125 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 10:45 PM to 11:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,176 | 59% | 5,420 | 28% | 11,300 | 21% | 14,802 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,213 | 35% | 6,246 | 28% | 7,876 | 20% | 10,863 |
| SAS Phase 1 | 86 St | 72 St | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,538 | 33% | 10,840 | 28% | 12,600 | 22% | 16,308 |
| Sea Beach | 18 Av | New Utrecht Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,140 | 34% | 9,280 | 28% | 11,200 | 22% | 14,496 |
| Fulton St local | Rockaway Av | Ralph Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,624 | 74% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Broadway local | Times Sq-42 St | 49 St | 11:30 PM to 12:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 3 ![Q](/src/mta_od_data/bullets/Q.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,944 | 57% | 6,860 | 28% | 14,100 | 21% | 18,426 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,648 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,073 | 32% | 18,950 | 28% | 21,750 | 20% | 29,715 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 7:00 AM to 8:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 6,538 | 33% | 19,530 | 28% | 23,490 | 21% | 31,833 |
| Culver local | Smith-9 Sts | Carroll St | 8:15 AM to 9:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,851 | 33% | 17,925 | 28% | 21,025 | 20% | 28,762 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 4:30 PM to 5:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,114 | 34% | 9,280 | 28% | 11,200 | 21% | 14,496 |
| 8 Av local | 96 St | 103 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,010 | 73% | 2,750 | 28% | 7,250 | 20% | 10,125 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 12:00 AM to 1:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 2 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,132 | 61% | 3,500 | 28% | 7,700 | 21% | 10,150 |
| Nostrand Av | Winthrop St | Sterling St | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,482 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Nassau St | Delancey St-Essex St | Bowery | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,890 | 33% | 8,680 | 28% | 10,440 | 20% | 14,148 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,243 | 35% | 6,440 | 28% | 8,120 | 20% | 11,004 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,091 | 54% | 5,760 | 28% | 11,200 | 21% | 14,496 |
| Broadway local | 49 St | 57 St-7 Av | 11:30 PM to 12:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 3 ![Q](/src/mta_od_data/bullets/Q.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,891 | 57% | 6,860 | 28% | 14,100 | 21% | 18,426 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 4,797 | 30% | 16,200 | 28% | 17,400 | 20% | 23,580 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 9:15 AM to 10:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,557 | 73% | 3,520 | 28% | 9,280 | 20% | 12,576 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,152 | 31% | 16,400 | 28% | 18,700 | 21% | 24,650 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,234 | 35% | 6,440 | 28% | 8,120 | 20% | 11,004 |
| Lexington Av local | 96 St | 103 St | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 4,832 | 27% | 17,600 | 27% | 17,600 | 21% | 23,200 |
| Jamaica local | Myrtle Av | Kosciuszko St | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,546 | 35% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,118 | 31% | 16,400 | 27% | 18,700 | 21% | 24,650 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,065 | 33% | 9,280 | 27% | 11,200 | 21% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 3:15 PM to 4:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,107 | 60% | 3,500 | 27% | 7,700 | 21% | 10,150 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,966 | 72% | 5,500 | 27% | 14,500 | 20% | 19,650 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,415 | 31% | 17,600 | 27% | 19,800 | 21% | 26,100 |
| Sea Beach | New Utrecht Av | 18 Av | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,673 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,599 | 32% | 11,200 | 27% | 13,200 | 21% | 17,400 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 572 | 34% | 1,680 | 27% | 2,100 | 21% | 2,718 |
| Queens Blvd local | Steinway St | 36 St | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,607 | 72% | 3,630 | 27% | 9,570 | 20% | 12,969 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 944 | 71% | 1,320 | 27% | 3,480 | 20% | 4,716 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,919 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 5,643 | 30% | 18,800 | 27% | 20,900 | 20% | 27,550 |
| Brighton local | Church Av | Beverley Rd | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,639 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,184 | 59% | 2,000 | 27% | 4,400 | 20% | 5,800 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,117 | 34% | 9,200 | 27% | 11,600 | 19% | 16,200 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,983 | 27% | 18,560 | 27% | 18,560 | 20% | 25,152 |
| Jerome Av local | 183 St | Fordham Rd | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,360 | 59% | 4,000 | 27% | 8,800 | 20% | 11,600 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,277 | 30% | 17,600 | 27% | 19,800 | 20% | 26,100 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,544 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,161 | 34% | 6,440 | 27% | 8,120 | 20% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,607 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 5:30 AM to 6:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,928 | 70% | 2,750 | 27% | 7,250 | 19% | 10,125 |
| Jamaica express | Marcy Av | Myrtle Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,776 | 32% | 8,680 | 27% | 10,440 | 20% | 14,148 |
| 8 Av local | 50 St | 42 St-PABT | 3:15 PM to 4:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 6,716 | 70% | 9,587 | 27% | 25,276 | 20% | 34,443 |
| Canarsie | 8 Av | 6 Av | 11:30 PM to 12:30 AM | 5 ![L](/src/mta_od_data/bullets/L.svg) | 5.0 | 1,541 | 70% | 2,200 | 27% | 5,800 | 20% | 7,860 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 5:45 AM to 6:45 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 616 | 70% | 880 | 27% | 2,320 | 20% | 3,144 |
| Lexington Av local | Astor Pl | Bleecker St | 3:30 PM to 4:30 PM | 16 ![6](/src/mta_od_data/bullets/6.svg) | 16.0 | 4,661 | 26% | 17,600 | 26% | 17,600 | 20% | 23,200 |
| Lexington Av local | 103 St | 110 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 4,660 | 58% | 8,000 | 26% | 17,600 | 20% | 23,200 |
| Concourse express | Fordham Rd | Tremont Av | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,223 | 33% | 6,720 | 26% | 8,400 | 20% | 10,872 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,070 | 33% | 9,200 | 26% | 11,600 | 19% | 16,200 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,237 | 30% | 17,600 | 26% | 19,800 | 20% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,811 | 29% | 20,100 | 26% | 22,000 | 20% | 29,000 |
| Queens Blvd local | 46 St | Steinway St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,217 | 69% | 3,190 | 26% | 8,410 | 19% | 11,397 |
| Nassau St | Bowery | Canal St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,745 | 32% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| Broadway-7 Av local | 23 St | 18 St | 10:45 PM to 11:45 PM | 6 ![1](/src/mta_od_data/bullets/1.svg) 2 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,308 | 58% | 4,000 | 26% | 8,800 | 20% | 11,600 |
| 8 Av local | 103 St | 110 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,901 | 69% | 2,750 | 26% | 7,250 | 19% | 10,125 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,520 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 550 | 33% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Eastern Pkwy express | Borough Hall | Nevins St | 11:00 PM to 12:00 AM | 6 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,725 | 58% | 3,000 | 26% | 6,600 | 20% | 8,700 |
| Lexington Av local | Bleecker St | Astor Pl | 6:00 PM to 7:00 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 16.0 | 4,600 | 26% | 17,600 | 26% | 17,600 | 20% | 23,200 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,149 | 57% | 2,000 | 26% | 4,400 | 20% | 5,800 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,286 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,814 | 33% | 5,520 | 26% | 6,960 | 19% | 9,432 |
| Broadway-7 Av local | 18 St | 14 St | 10:45 PM to 11:45 PM | 6 ![1](/src/mta_od_data/bullets/1.svg) 2 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,285 | 57% | 4,000 | 26% | 8,800 | 20% | 11,600 |
| Culver local | Carroll St | Smith-9 Sts | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 4,887 | 32% | 15,450 | 26% | 18,850 | 19% | 25,785 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,566 | 29% | 8,800 | 26% | 9,900 | 20% | 13,050 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 11:00 PM to 12:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,422 | 57% | 2,500 | 26% | 5,500 | 20% | 7,250 |
| Myrtle Av | Knickerbocker Av | Central Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,387 | 32% | 7,360 | 26% | 9,280 | 19% | 12,576 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,981 | 30% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 7:00 PM to 8:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,506 | 50% | 5,040 | 26% | 9,800 | 20% | 12,684 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,852 | 67% | 2,750 | 26% | 7,250 | 18% | 10,125 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,058 | 29% | 17,600 | 26% | 19,800 | 19% | 26,100 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 886 | 67% | 1,320 | 25% | 3,480 | 19% | 4,716 |
| Brighton local | Beverley Rd | Cortelyou Rd | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,494 | 31% | 8,000 | 25% | 9,800 | 20% | 12,684 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,358 | 32% | 7,360 | 25% | 9,280 | 19% | 12,576 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 7 ![R](/src/mta_od_data/bullets/R.svg) | 14.0 | 4,637 | 32% | 14,490 | 25% | 18,270 | 19% | 24,759 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,471 | 67% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Jamaica local | Kosciuszko St | Gates Av | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,353 | 32% | 7,360 | 25% | 9,280 | 19% | 12,576 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,837 | 67% | 2,750 | 25% | 7,250 | 18% | 10,125 |
| Queens Blvd local | Northern Blvd | 46 St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,496 | 67% | 3,740 | 25% | 9,860 | 19% | 13,362 |
| Lexington Av local | 116 St | 125 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 4,174 | 56% | 7,500 | 25% | 16,500 | 19% | 21,750 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 5:00 AM to 6:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) 4 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,503 | 56% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,005 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,222 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| White Plains Rd local | Freeman St | Simpson St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,329 | 29% | 11,500 | 25% | 13,200 | 19% | 17,400 |
| 8 Av local | 81 St | 72 St | 4:15 PM to 5:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,544 | 32% | 14,296 | 25% | 18,026 | 18% | 25,038 |
| 8 Av local | 23 St | 34 St-Penn Station | 10:45 PM to 11:45 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) 2 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 3,950 | 66% | 5,946 | 25% | 15,675 | 18% | 21,486 |
| Nostrand Av | Sterling St | Winthrop St | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,663 | 55% | 3,000 | 25% | 6,600 | 19% | 8,700 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,188 | 66% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 4:00 PM to 5:00 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 5,172 | 25% | 20,570 | 25% | 20,570 | 19% | 27,115 |
| Lexington Av local | 110 St | 116 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 4,147 | 55% | 7,500 | 25% | 16,500 | 19% | 21,750 |
| Dyre Av | Pelham Pkwy | Morris Park | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,655 | 31% | 5,400 | 25% | 6,600 | 19% | 8,700 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,032 | 32% | 6,440 | 25% | 8,120 | 18% | 11,004 |
| Sea Beach | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 2,800 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 7:00 AM to 8:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,175 | 32% | 6,900 | 25% | 8,700 | 18% | 12,150 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 3:30 PM to 4:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 16.0 | 4,350 | 32% | 13,800 | 25% | 17,400 | 18% | 23,820 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,098 | 55% | 2,000 | 25% | 4,400 | 19% | 5,800 |
| Nostrand Av | Church Av | Winthrop St | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 4,661 | 28% | 16,400 | 25% | 18,700 | 19% | 24,650 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 5:15 AM to 6:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,463 | 55% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| 8 Av local | 14 St | 23 St | 11:00 PM to 12:00 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 4 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,601 | 65% | 5,500 | 25% | 14,500 | 18% | 19,890 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,729 | 27% | 10,000 | 25% | 11,000 | 19% | 14,500 |
| Pelham local | 3 Av-138 St | Brook Av | 3:15 PM to 4:15 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,909 | 55% | 3,500 | 25% | 7,700 | 19% | 10,150 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 5:15 AM to 6:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,453 | 55% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 520 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 9:45 AM to 10:45 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,261 | 54% | 6,000 | 25% | 13,200 | 19% | 17,400 |
| Jamaica local | Chauncey St | Halsey St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,571 | 30% | 8,680 | 25% | 10,440 | 18% | 14,148 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,249 | 26% | 12,600 | 25% | 13,200 | 19% | 17,400 |
| Jerome Av local | Fordham Rd | 183 St | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,502 | 25% | 13,900 | 24% | 14,300 | 19% | 18,850 |
| Astoria | 30 Av | Broadway | 7:15 AM to 8:15 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 12.0 | 4,113 | 26% | 15,840 | 24% | 16,800 | 19% | 21,744 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,421 | 54% | 4,500 | 24% | 9,900 | 19% | 13,050 |
| Queens Blvd local | 65 St | Northern Blvd | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,396 | 64% | 3,740 | 24% | 9,860 | 18% | 13,362 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 5:15 AM to 6:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 2,666 | 53% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| 8 Av local | Canal St | Chambers St | 10:15 PM to 11:15 PM | 3 ![C](/src/mta_od_data/bullets/C.svg) | 3.0 | 954 | 64% | 1,494 | 24% | 3,938 | 18% | 5,431 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,240 | 30% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| 4 Av local | 53 St | 59 St | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,794 | 30% | 9,200 | 24% | 11,600 | 18% | 15,720 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 5,573 | 27% | 20,800 | 24% | 23,200 | 18% | 31,680 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,739 | 63% | 2,750 | 24% | 7,250 | 17% | 10,125 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,780 | 30% | 9,200 | 24% | 11,600 | 18% | 15,720 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,940 | 30% | 6,440 | 24% | 8,120 | 18% | 11,004 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,767 | 30% | 9,200 | 24% | 11,600 | 17% | 16,200 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,331 | 46% | 2,880 | 24% | 5,600 | 18% | 7,248 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,337 | 62% | 3,740 | 24% | 9,860 | 17% | 13,362 |
| Canarsie | Wilson Av | Halsey St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,390 | 24% | 18,560 | 24% | 18,560 | 17% | 25,152 |
| Culver express | 7 Av | Church Av | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 343 | 30% | 1,150 | 24% | 1,450 | 17% | 1,965 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 3,766 | 62% | 6,050 | 24% | 15,950 | 17% | 21,975 |
| White Plains Rd local | 174 St | Freeman St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,113 | 27% | 11,500 | 24% | 13,200 | 18% | 17,400 |
| Sea Beach | 18 Av | 20 Av | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,309 | 29% | 8,000 | 24% | 9,800 | 18% | 12,684 |
| Jamaica local | Broadway Junction | Chauncey St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,459 | 28% | 8,680 | 24% | 10,440 | 17% | 14,148 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 494 | 29% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 3,545 | 25% | 14,440 | 24% | 15,080 | 17% | 20,436 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,636 | 30% | 5,520 | 24% | 6,960 | 17% | 9,432 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,291 | 29% | 8,000 | 23% | 9,800 | 18% | 12,684 |
| 8 Av local | 135 St | 145 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,029 | 29% | 6,900 | 23% | 8,700 | 17% | 12,150 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,784 | 27% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,881 | 29% | 6,440 | 23% | 8,120 | 17% | 11,004 |
| Jamaica local | Gates Av | Halsey St | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,150 | 29% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,006 | 61% | 3,300 | 23% | 8,700 | 17% | 12,150 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,674 | 26% | 14,350 | 23% | 15,950 | 17% | 21,615 |
| 8 Av local | 86 St | 81 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,146 | 29% | 14,296 | 23% | 18,026 | 17% | 25,038 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 333 | 61% | 550 | 23% | 1,450 | 17% | 1,965 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 800 | 61% | 1,320 | 23% | 3,480 | 17% | 4,716 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:15 AM to 9:15 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 18.0 | 4,983 | 23% | 21,780 | 23% | 21,780 | 17% | 28,710 |
| White Plains Rd local | Bronx Park East | E 180 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,261 | 26% | 8,800 | 23% | 9,900 | 17% | 13,050 |
| 8 Av local | 125 St | 135 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,654 | 60% | 2,750 | 23% | 7,250 | 16% | 10,125 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,582 | 29% | 5,520 | 23% | 6,960 | 17% | 9,432 |
| 8 Av local | 145 St | 135 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 1,973 | 29% | 6,900 | 23% | 8,700 | 16% | 12,150 |
| Myrtle Av | Forest Av | Seneca Av | 7:00 AM to 8:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,104 | 29% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 3:15 PM to 4:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,741 | 50% | 3,500 | 23% | 7,700 | 17% | 10,150 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,836 | 29% | 6,440 | 23% | 8,120 | 17% | 11,004 |
| Culver local | 4 Av-9 St | 7 Av | 3:30 PM to 4:30 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 4,227 | 27% | 15,450 | 22% | 18,850 | 16% | 25,785 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,509 | 27% | 9,280 | 22% | 11,200 | 17% | 14,496 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 21.0 | 6,680 | 25% | 26,690 | 22% | 29,850 | 17% | 39,429 |
| White Plains Rd local | Allerton Av | Burke Av | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,716 | 26% | 6,500 | 22% | 7,700 | 17% | 10,150 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,808 | 28% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 966 | 28% | 3,450 | 22% | 4,350 | 16% | 5,895 |
| 4 Av local | 59 St | 53 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,883 | 27% | 10,850 | 22% | 13,050 | 16% | 17,685 |
| Fulton St local | Utica Av | Ralph Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,602 | 58% | 2,750 | 22% | 7,250 | 16% | 10,125 |
| Astoria | Broadway | 30 Av | 11:15 PM to 12:15 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 1,236 | 43% | 2,880 | 22% | 5,600 | 17% | 7,248 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,153 | 27% | 8,000 | 22% | 9,800 | 17% | 12,684 |
| 8 Av local | Spring St | Canal St | 10:45 PM to 11:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 3,496 | 58% | 6,050 | 22% | 15,950 | 16% | 21,975 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,856 | 26% | 10,850 | 22% | 13,050 | 16% | 17,685 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,885 | 25% | 11,500 | 22% | 13,200 | 17% | 17,400 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 5,519 | 25% | 22,446 | 22% | 25,276 | 16% | 34,443 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,306 | 22% | 19,720 | 22% | 19,720 | 16% | 26,724 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,583 | 58% | 2,750 | 22% | 7,250 | 16% | 10,125 |
| Broadway-7 Av local | Canal St | Houston St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,386 | 48% | 5,000 | 22% | 11,000 | 16% | 14,500 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,252 | 57% | 2,200 | 22% | 5,800 | 16% | 7,860 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,812 | 26% | 10,850 | 22% | 13,050 | 15% | 18,225 |
| Nassau St | Chambers St | Canal St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 999 | 57% | 1,760 | 22% | 4,640 | 16% | 6,288 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 1,997 | 27% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Jamaica local | Halsey St | Chauncey St | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,744 | 27% | 6,440 | 21% | 8,120 | 16% | 11,004 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,495 | 27% | 5,520 | 21% | 6,960 | 16% | 9,432 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,177 | 27% | 8,050 | 21% | 10,150 | 15% | 14,175 |
| Broadway local | 49 St | Times Sq-42 St | 10:45 PM to 11:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,423 | 45% | 5,420 | 21% | 11,300 | 16% | 14,802 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 745 | 56% | 1,320 | 21% | 3,480 | 16% | 4,716 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,118 | 24% | 8,800 | 21% | 9,900 | 16% | 13,050 |
| Broadway local | Prince St | Canal St | 11:30 PM to 12:30 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 1,198 | 42% | 2,880 | 21% | 5,600 | 17% | 7,248 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,113 | 24% | 8,800 | 21% | 9,900 | 16% | 13,050 |
| Pelham local | Brook Av | Cypress Av | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,877 | 25% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Concourse local | 167 St | 170 St | 7:15 PM to 8:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,090 | 41% | 5,040 | 21% | 9,800 | 16% | 12,684 |
| Dyre Av | E 180 St | Morris Park | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,405 | 26% | 5,400 | 21% | 6,600 | 16% | 8,700 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,871 | 25% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Broadway local | Cortlandt St | Rector St | 11:45 PM to 12:45 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 1,189 | 41% | 2,880 | 21% | 5,600 | 16% | 7,248 |
| Canarsie | Halsey St | Wilson Av | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,954 | 23% | 12,960 | 21% | 13,920 | 16% | 18,864 |
| Brighton local | Avenue H | Newkirk Plaza | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,188 | 41% | 2,880 | 21% | 5,600 | 16% | 7,248 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,762 | 25% | 10,850 | 21% | 13,050 | 16% | 17,685 |
| 8 Av local | 96 St | 86 St | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,502 | 27% | 13,146 | 21% | 16,576 | 15% | 23,013 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 3:30 PM to 4:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,625 | 25% | 6,500 | 21% | 7,700 | 16% | 10,150 |
| Jamaica local | Chauncey St | Broadway Junction | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,714 | 27% | 6,440 | 21% | 8,120 | 16% | 11,004 |
| Myrtle Av | Central Av | Knickerbocker Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,713 | 27% | 6,440 | 21% | 8,120 | 16% | 11,004 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,222 | 56% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 442 | 26% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Concourse local | 170 St | 167 St | 4:30 AM to 5:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 884 | 41% | 2,160 | 21% | 4,200 | 16% | 5,436 |
| Canarsie | 6 Av | 8 Av | 3:00 PM to 4:00 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,908 | 55% | 5,280 | 21% | 13,920 | 15% | 18,864 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,832 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,284 | 23% | 10,000 | 21% | 11,000 | 16% | 14,500 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,853 | 21% | 18,560 | 21% | 18,560 | 15% | 25,152 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,204 | 55% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,033 | 25% | 8,000 | 21% | 9,800 | 16% | 12,684 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,597 | 25% | 6,500 | 21% | 7,700 | 16% | 10,150 |
| Broadway local | Canal St | City Hall | 12:00 AM to 1:00 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) | 3.0 | 870 | 40% | 2,160 | 21% | 4,200 | 16% | 5,436 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 434 | 26% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| 8 Av local | 103 St | 96 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,719 | 26% | 14,296 | 21% | 18,026 | 15% | 25,038 |
| Sea Beach | Bay Pkwy | 20 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 2,310 | 25% | 9,280 | 21% | 11,200 | 16% | 14,496 |
| Broadway-7 Av local | Houston St | Canal St | 3:15 PM to 4:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,490 | 45% | 5,500 | 21% | 12,100 | 16% | 15,950 |
| Broadway local | City Hall | Cortlandt St | 11:45 PM to 12:45 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,440 | 40% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Broadway local | Rector St | Whitehall St-South Ferry | 11:45 PM to 12:45 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 1,150 | 40% | 2,880 | 21% | 5,600 | 16% | 7,248 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,187 | 54% | 2,200 | 20% | 5,800 | 15% | 8,100 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,255 | 23% | 14,350 | 20% | 15,950 | 15% | 21,615 |
| 8 Av local | Chambers St | Canal St | 5:30 PM to 6:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,604 | 26% | 6,246 | 20% | 7,876 | 15% | 10,863 |
| Nostrand Av | Winthrop St | Church Av | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,344 | 45% | 3,000 | 20% | 6,600 | 15% | 8,700 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,788 | 24% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Broadway-7 Av local | Franklin St | Chambers St | 11:30 PM to 12:30 AM | 5 ![1](/src/mta_od_data/bullets/1.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 2,233 | 45% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| Fulton St local | Ralph Av | Rockaway Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,469 | 53% | 2,750 | 20% | 7,250 | 15% | 10,125 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,225 | 22% | 10,000 | 20% | 11,000 | 15% | 14,500 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,399 | 25% | 5,520 | 20% | 6,960 | 15% | 9,432 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,363 | 23% | 18,950 | 20% | 21,750 | 15% | 29,715 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,858 | 25% | 7,360 | 20% | 9,280 | 15% | 12,576 |
| Broadway-7 Av local | Canal St | Franklin St | 11:15 PM to 12:15 AM | 5 ![1](/src/mta_od_data/bullets/1.svg) 4 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,978 | 44% | 4,500 | 20% | 9,900 | 15% | 13,050 |
| Broadway-7 Av local | Franklin St | Canal St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,196 | 44% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) 3 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 1,955 | 39% | 5,040 | 20% | 9,800 | 15% | 12,684 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 11:30 PM to 12:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,445 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 1,959 | 44% | 4,500 | 20% | 9,900 | 15% | 13,050 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,521 | 23% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,747 | 21% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 3:45 PM to 4:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,384 | 21% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,726 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Fulton St local | Euclid Av | Shepherd Av | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,137 | 52% | 2,200 | 20% | 5,800 | 14% | 8,100 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 8:30 AM to 9:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,371 | 23% | 10,300 | 20% | 12,100 | 15% | 15,950 |
| Brighton local | Avenue J | Avenue H | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,363 | 38% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,409 | 51% | 2,750 | 19% | 7,250 | 14% | 10,125 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:30 AM to 6:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 673 | 51% | 1,320 | 19% | 3,480 | 14% | 4,716 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,118 | 51% | 2,200 | 19% | 5,800 | 14% | 8,100 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 2,544 | 20% | 12,600 | 19% | 13,200 | 15% | 17,400 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,515 | 23% | 10,850 | 19% | 13,050 | 14% | 17,685 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,117 | 51% | 2,200 | 19% | 5,800 | 14% | 7,860 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 1,954 | 24% | 8,050 | 19% | 10,150 | 14% | 13,755 |
| Brighton local | Newkirk Plaza | Avenue H | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,881 | 24% | 8,000 | 19% | 9,800 | 15% | 12,684 |
| 8 Av local | 110 St | 103 St | 7:45 AM to 8:45 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,177 | 24% | 13,146 | 19% | 16,576 | 14% | 23,013 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,387 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 10:45 PM to 11:45 PM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 3,599 | 50% | 7,150 | 19% | 18,850 | 14% | 25,545 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 21.0 | 5,692 | 21% | 26,690 | 19% | 29,850 | 14% | 39,429 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,643 | 20% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Concourse local | 170 St | 174-175 Sts | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,591 | 37% | 4,320 | 19% | 8,400 | 15% | 10,872 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 3:45 PM to 4:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,091 | 24% | 4,600 | 19% | 5,800 | 13% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 3:45 PM to 4:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,091 | 24% | 4,600 | 19% | 5,800 | 13% | 8,100 |
| Sea Beach | 20 Av | Bay Pkwy | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 1,842 | 23% | 8,000 | 19% | 9,800 | 15% | 12,684 |
| Pelham local | E 149 St | Longwood Av | 3:30 PM to 4:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,445 | 22% | 6,500 | 19% | 7,700 | 14% | 10,150 |
| Concourse express | Tremont Av | Fordham Rd | 4:15 PM to 5:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,569 | 23% | 6,720 | 19% | 8,400 | 14% | 10,872 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,353 | 49% | 2,750 | 19% | 7,250 | 13% | 10,125 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,342 | 49% | 2,750 | 19% | 7,250 | 13% | 10,125 |
| Concourse local | 174-175 Sts | 170 St | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,035 | 36% | 2,880 | 18% | 5,600 | 14% | 7,248 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,072 | 23% | 4,600 | 18% | 5,800 | 13% | 8,100 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,624 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 3:15 PM to 4:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,420 | 41% | 3,500 | 18% | 7,700 | 14% | 10,150 |
| Nostrand Av | Beverly Rd | Church Av | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 3,645 | 21% | 17,600 | 18% | 19,800 | 14% | 26,100 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 7:00 AM to 8:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 4,531 | 22% | 20,850 | 18% | 24,650 | 14% | 33,405 |
| Myrtle Av | Seneca Av | Forest Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,489 | 23% | 6,440 | 18% | 8,120 | 14% | 11,004 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,380 | 22% | 10,850 | 18% | 13,050 | 13% | 17,685 |
| Canarsie | Atlantic Av | Broadway Junction | 7:30 AM to 8:30 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,381 | 18% | 18,560 | 18% | 18,560 | 13% | 25,152 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:15 AM to 6:15 AM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 1,839 | 48% | 3,850 | 18% | 10,150 | 13% | 13,755 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,888 | 20% | 14,350 | 18% | 15,950 | 13% | 21,615 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 262 | 23% | 1,150 | 18% | 1,450 | 13% | 1,965 |
| Broadway local | Prince St | 8 St-NYU | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) 3 ![N](/src/mta_od_data/bullets/N.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,034 | 36% | 5,590 | 18% | 11,250 | 14% | 14,649 |
| Brighton local | Avenue M | Avenue J | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,264 | 35% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:15 PM to 5:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,094 | 23% | 9,200 | 18% | 11,600 | 13% | 15,720 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,009 | 23% | 13,255 | 18% | 16,713 | 13% | 23,227 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,088 | 23% | 9,200 | 18% | 11,600 | 13% | 16,200 |
| Culver local | 7 Av | 15 St-Prospect Park | 3:45 PM to 4:45 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 16.0 | 3,262 | 22% | 14,875 | 18% | 18,125 | 13% | 24,772 |
| Broadway-7 Av local | Chambers St | Franklin St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,977 | 40% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,758 | 22% | 8,000 | 18% | 9,800 | 14% | 12,684 |
| Brighton local | Avenue H | Avenue J | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,756 | 22% | 8,000 | 18% | 9,800 | 14% | 12,684 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:15 AM to 10:15 AM | 16 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 16.0 | 1,877 | 39% | 4,800 | 18% | 10,560 | 13% | 13,920 |
| Nassau St | Canal St | Chambers St | 8:45 AM to 9:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 1,852 | 21% | 8,680 | 18% | 10,440 | 13% | 14,148 |
| Nassau St | Fulton St | Chambers St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 823 | 47% | 1,760 | 18% | 4,640 | 13% | 6,288 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 4,469 | 20% | 22,446 | 18% | 25,276 | 13% | 34,443 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,361 | 21% | 6,500 | 18% | 7,700 | 13% | 10,150 |
| Pelham local | Longwood Av | Hunts Point Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,553 | 20% | 7,600 | 18% | 8,800 | 13% | 11,600 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,163 | 22% | 5,400 | 18% | 6,600 | 13% | 8,700 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 3:30 PM to 4:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,128 | 19% | 11,300 | 18% | 12,100 | 13% | 15,950 |
| Brighton local | Avenue U | Kings Hwy | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,954 | 21% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Concourse local | 174-175 Sts | Tremont Av | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,696 | 34% | 5,040 | 17% | 9,800 | 13% | 12,684 |
| 8 Av local | 116 St | 110 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,110 | 22% | 14,296 | 17% | 18,026 | 12% | 25,038 |
| Canarsie | Sutter Av | Atlantic Av | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,176 | 17% | 18,560 | 17% | 18,560 | 13% | 25,152 |
| Lexington Av local | Bleecker St | Spring St | 1:00 AM to 2:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,318 | 38% | 3,500 | 17% | 7,700 | 13% | 10,150 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 3,719 | 20% | 18,950 | 17% | 21,750 | 13% | 29,715 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:30 PM to 11:30 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) 7 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 3,468 | 45% | 7,700 | 17% | 20,300 | 13% | 27,510 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 4:15 PM to 5:15 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 990 | 22% | 4,600 | 17% | 5,800 | 12% | 8,100 |
| Brighton local | Kings Hwy | Avenue M | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,191 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Concourse local | Tremont Av | 174-175 Sts | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 950 | 33% | 2,880 | 17% | 5,600 | 13% | 7,248 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 7:15 AM to 8:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 737 | 21% | 3,450 | 17% | 4,350 | 12% | 5,895 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,301 | 20% | 6,500 | 17% | 7,700 | 13% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 1,670 | 19% | 8,800 | 17% | 9,900 | 13% | 13,050 |
| Brighton express | Sheepshead Bay | Kings Hwy | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 1,710 | 21% | 8,050 | 17% | 10,150 | 12% | 14,175 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:45 PM to 5:45 PM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,290 | 20% | 6,500 | 17% | 7,700 | 13% | 10,150 |
| Culver local | Ditmas Av | Church Av | 7:30 AM to 8:30 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 10.0 | 2,427 | 19% | 12,500 | 17% | 14,500 | 12% | 19,650 |
| Broadway local | 57 St-7 Av | 49 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 5,218 | 18% | 28,410 | 17% | 31,250 | 13% | 41,241 |
| Pelham local | Parkchester | St Lawrence Av | 5:00 AM to 6:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,469 | 37% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 968 | 44% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 3:15 PM to 4:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 3,226 | 37% | 8,800 | 17% | 19,360 | 13% | 25,520 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,465 | 19% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 241 | 44% | 550 | 17% | 1,450 | 12% | 1,965 |
| Astoria | Astoria Blvd | 30 Av | 7:15 AM to 8:15 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 12.0 | 2,783 | 18% | 15,840 | 17% | 16,800 | 13% | 21,744 |
| Lexington Av local | Spring St | Canal St | 1:00 AM to 2:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,264 | 36% | 3,500 | 16% | 7,700 | 12% | 10,150 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 1,663 | 21% | 8,050 | 16% | 10,150 | 12% | 14,175 |
| White Plains Rd local | Burke Av | Allerton Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,621 | 18% | 8,800 | 16% | 9,900 | 12% | 13,050 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 942 | 43% | 2,200 | 16% | 5,800 | 12% | 8,100 |
| 8 Av local | 125 St | 116 St | 7:30 AM to 8:30 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 2,677 | 20% | 13,146 | 16% | 16,576 | 12% | 23,013 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 698 | 20% | 3,450 | 16% | 4,350 | 12% | 5,895 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 3:45 PM to 4:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 1,940 | 17% | 11,300 | 16% | 12,100 | 12% | 15,950 |
| Lexington Av local | Spring St | Bleecker St | 2:45 PM to 3:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 2,644 | 35% | 7,500 | 16% | 16,500 | 12% | 21,750 |
| Brighton local | Avenue J | Avenue M | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,569 | 20% | 8,000 | 16% | 9,800 | 12% | 12,684 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 3:15 PM to 4:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,228 | 35% | 3,500 | 16% | 7,700 | 12% | 10,150 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,403 | 35% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,150 | 20% | 5,750 | 16% | 7,250 | 11% | 10,125 |
| Pelham local | Whitlock Av | Elder Av | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,216 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,433 | 42% | 8,250 | 16% | 21,750 | 12% | 29,475 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 7:00 AM to 8:00 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 1,824 | 20% | 9,200 | 16% | 11,600 | 12% | 15,720 |
| Fulton St local | Broadway Junction | Liberty Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,137 | 41% | 2,750 | 16% | 7,250 | 11% | 10,125 |
| 8 Av local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,234 | 20% | 6,246 | 16% | 7,876 | 11% | 10,863 |
| Canarsie | Livonia Av | Sutter Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,083 | 16% | 19,720 | 16% | 19,720 | 12% | 26,724 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:15 PM to 12:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 4.0 | 884 | 41% | 2,148 | 16% | 5,663 | 11% | 7,885 |
| Queens Blvd local | 169 St | Parsons Blvd | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 904 | 41% | 2,200 | 16% | 5,800 | 11% | 7,860 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:00 AM to 8:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,443 | 20% | 7,360 | 16% | 9,280 | 11% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 902 | 20% | 4,600 | 16% | 5,800 | 11% | 8,100 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 3:45 PM to 4:45 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 16.0 | 2,815 | 19% | 14,875 | 16% | 18,125 | 11% | 24,772 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 10:00 AM to 11:00 AM | 9 ![7](/src/mta_od_data/bullets/7.svg) 3 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 2,240 | 34% | 6,600 | 15% | 14,520 | 12% | 19,140 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,726 | 19% | 9,280 | 15% | 11,200 | 12% | 14,496 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 7:00 AM to 8:00 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,181 | 18% | 6,500 | 15% | 7,700 | 12% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,180 | 18% | 6,500 | 15% | 7,700 | 12% | 10,150 |
| Brighton local | Kings Hwy | Avenue U | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,497 | 30% | 5,040 | 15% | 9,800 | 12% | 12,684 |
| Culver local | 18 Av | Ditmas Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,417 | 17% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| Sea Beach | Kings Hwy | Bay Pkwy | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,686 | 18% | 9,280 | 15% | 11,200 | 12% | 14,496 |
| Canarsie | Broadway Junction | Atlantic Av | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,095 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 2:30 PM to 3:30 PM | 9 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 3,345 | 40% | 8,435 | 15% | 22,238 | 11% | 30,358 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 4:00 PM to 5:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,981 | 16% | 12,600 | 15% | 13,200 | 11% | 17,400 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 2,965 | 17% | 17,600 | 15% | 19,800 | 11% | 26,100 |
| Queens Blvd local | Parsons Blvd | 169 St | 3:45 PM to 4:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,141 | 17% | 12,500 | 15% | 14,500 | 11% | 19,650 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,296 | 17% | 7,600 | 15% | 8,800 | 11% | 11,600 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 2,977 | 39% | 7,700 | 15% | 20,300 | 11% | 27,510 |
| Nostrand Av | Church Av | Beverly Rd | 9:30 PM to 10:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 967 | 32% | 3,000 | 15% | 6,600 | 11% | 8,700 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,125 | 32% | 3,500 | 15% | 7,700 | 11% | 10,150 |
| Canarsie | Atlantic Av | Sutter Av | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,028 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,009 | 18% | 5,520 | 15% | 6,960 | 11% | 9,432 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,436 | 16% | 8,800 | 15% | 9,900 | 11% | 13,050 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,071 | 15% | 13,900 | 14% | 14,300 | 11% | 18,850 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,358 | 16% | 20,800 | 14% | 23,200 | 11% | 31,680 |
| Brighton local | Avenue M | Kings Hwy | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,416 | 18% | 8,000 | 14% | 9,800 | 11% | 12,684 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 1,676 | 18% | 9,200 | 14% | 11,600 | 11% | 15,720 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,271 | 17% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 4:15 PM to 5:15 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 833 | 18% | 4,600 | 14% | 5,800 | 10% | 8,100 |
| Fulton St local | Liberty Av | Van Siclen Av | 12:15 AM to 1:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 831 | 38% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Astoria | 30 Av | Astoria Blvd | 11:30 PM to 12:30 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 797 | 28% | 2,880 | 14% | 5,600 | 11% | 7,248 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,645 | 18% | 9,200 | 14% | 11,600 | 10% | 16,200 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,085 | 17% | 6,500 | 14% | 7,700 | 11% | 10,150 |
| Concourse local | Tremont Av | 182-183 Sts | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,378 | 27% | 5,040 | 14% | 9,800 | 11% | 12,684 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 3,725 | 15% | 24,296 | 14% | 26,726 | 10% | 36,408 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,612 | 18% | 9,200 | 14% | 11,600 | 10% | 16,200 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 6:15 PM to 7:15 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 764 | 31% | 2,500 | 14% | 5,500 | 11% | 7,250 |
| Sea Beach | Bay Pkwy | Kings Hwy | 4:00 PM to 5:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,552 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,561 | 14% | 18,560 | 14% | 18,560 | 10% | 25,152 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,543 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Canarsie | Sutter Av | Livonia Av | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,916 | 15% | 12,960 | 14% | 13,920 | 10% | 18,864 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 5:45 AM to 6:45 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 954 | 36% | 2,640 | 14% | 6,960 | 10% | 9,432 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,174 | 15% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Concourse local | 182-183 Sts | Tremont Av | 4:30 AM to 5:30 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 760 | 26% | 2,880 | 14% | 5,600 | 10% | 7,248 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:30 AM to 8:30 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,330 | 15% | 8,800 | 13% | 9,900 | 10% | 13,050 |
| Culver local | Bay Pkwy | Avenue I | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,136 | 15% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Fulton St local | Van Siclen Av | Shepherd Av | 12:00 AM to 1:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 968 | 35% | 2,750 | 13% | 7,250 | 10% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 773 | 35% | 2,200 | 13% | 5,800 | 10% | 8,100 |
| Culver local | Church Av | Ditmas Av | 4:00 PM to 5:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 1,521 | 17% | 9,200 | 13% | 11,600 | 10% | 15,720 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 190 | 16% | 1,150 | 13% | 1,450 | 10% | 1,965 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,573 | 14% | 11,300 | 13% | 12,100 | 10% | 15,950 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 750 | 16% | 4,600 | 13% | 5,800 | 9% | 8,100 |
| Brighton local | Neck Rd | Avenue U | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,447 | 16% | 9,280 | 13% | 11,200 | 10% | 14,496 |
| Broadway local | Whitehall St-South Ferry | Rector St | 4:45 AM to 5:45 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) | 3.0 | 542 | 25% | 2,160 | 13% | 4,200 | 10% | 5,436 |
| Nassau St | Chambers St | Fulton St | 6:15 PM to 7:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 894 | 34% | 2,640 | 13% | 6,960 | 9% | 9,432 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,005 | 16% | 6,246 | 13% | 7,876 | 9% | 10,863 |
| Lexington Av local | Canal St | Spring St | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 842 | 28% | 3,000 | 13% | 6,600 | 10% | 8,700 |
| Fulton St local | Shepherd Av | Euclid Av | 12:30 AM to 1:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 924 | 34% | 2,750 | 13% | 7,250 | 9% | 10,125 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 974 | 15% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,245 | 33% | 3,740 | 13% | 9,860 | 9% | 13,362 |
| SAS Phase 1 | 96 St | 86 St | 7:30 AM to 8:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,590 | 15% | 10,840 | 13% | 12,600 | 10% | 16,308 |
| Culver local | Fort Hamilton Pkwy | Church Av | 3:30 PM to 4:30 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 16.0 | 2,284 | 15% | 14,875 | 13% | 18,125 | 9% | 24,772 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 969 | 15% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Broadway local | Rector St | Cortlandt St | 4:45 AM to 5:45 AM | 3 ![N](/src/mta_od_data/bullets/N.svg) | 3.0 | 527 | 24% | 2,160 | 13% | 4,200 | 10% | 5,436 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 1,041 | 33% | 3,190 | 12% | 8,410 | 9% | 11,397 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,131 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,127 | 14% | 15,200 | 12% | 17,600 | 9% | 23,200 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 981 | 15% | 6,440 | 12% | 8,120 | 9% | 11,004 |
| Brighton local | Avenue U | Neck Rd | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,346 | 15% | 9,280 | 12% | 11,200 | 9% | 14,496 |
| Concourse local | 182-183 Sts | Fordham Rd | 7:30 PM to 8:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,176 | 23% | 5,040 | 12% | 9,800 | 9% | 12,684 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 919 | 14% | 6,500 | 12% | 7,700 | 9% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 5:30 AM to 6:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 519 | 31% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Culver local | Ditmas Av | 18 Av | 3:45 PM to 4:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 1,379 | 15% | 9,200 | 12% | 11,600 | 9% | 15,720 |
| Queens Blvd local | Jamaica-179 St | 169 St | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 687 | 31% | 2,200 | 12% | 5,800 | 9% | 7,860 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 3:15 PM to 4:15 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 1,715 | 31% | 5,500 | 12% | 14,500 | 9% | 19,650 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,176 | 15% | 14,900 | 12% | 18,500 | 9% | 24,834 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,144 | 31% | 3,740 | 12% | 9,860 | 9% | 13,362 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 6:00 PM to 7:00 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 128 | 14% | 900 | 12% | 1,100 | 9% | 1,450 |
| Pelham local | Elder Av | Morrison Av-Soundview | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,014 | 13% | 7,600 | 12% | 8,800 | 9% | 11,600 |
| 8 Av local | 145 St | 135 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 905 | 14% | 6,246 | 11% | 7,876 | 8% | 10,863 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,010 | 13% | 7,600 | 11% | 8,800 | 9% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,127 | 13% | 8,800 | 11% | 9,900 | 9% | 13,050 |
| SAS Phase 1 | 86 St | 96 St | 7:00 AM to 8:00 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,100 | 14% | 8,000 | 11% | 9,800 | 9% | 12,684 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 3:30 PM to 4:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,478 | 12% | 12,600 | 11% | 13,200 | 8% | 17,400 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,297 | 14% | 9,200 | 11% | 11,600 | 8% | 16,200 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,782 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 982 | 25% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 646 | 29% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 725 | 24% | 3,000 | 11% | 6,600 | 8% | 8,700 |
| Queens Blvd local | 169 St | Jamaica-179 St | 3:45 PM to 4:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 1,587 | 13% | 12,500 | 11% | 14,500 | 8% | 19,650 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 955 | 13% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| Broadway local | City Hall | Canal St | 3:00 PM to 4:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,170 | 25% | 8,720 | 11% | 20,000 | 8% | 26,592 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 4:00 PM to 5:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 1,542 | 11% | 13,900 | 11% | 14,300 | 8% | 18,850 |
| Broadway local | Canal St | Prince St | 3:15 PM to 4:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,462 | 25% | 9,820 | 11% | 22,900 | 8% | 30,522 |
| Canarsie | East 105 St | New Lots Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,993 | 11% | 18,560 | 11% | 18,560 | 8% | 25,152 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,123 | 12% | 17,600 | 11% | 19,800 | 8% | 26,100 |
| Concourse local | Fordham Rd | 182-183 Sts | 4:15 AM to 5:15 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 449 | 21% | 2,160 | 11% | 4,200 | 8% | 5,436 |
| Sea Beach | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,192 | 13% | 9,280 | 11% | 11,200 | 8% | 14,496 |
| Broadway local | Cortlandt St | City Hall | 5:15 AM to 6:15 AM | 2 ![N](/src/mta_od_data/bullets/N.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) | 4.0 | 604 | 24% | 2,540 | 11% | 5,700 | 8% | 7,554 |
| Culver local | 18 Av | Avenue I | 3:45 PM to 4:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 1,223 | 13% | 9,200 | 11% | 11,600 | 8% | 15,720 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 4:15 PM to 5:15 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 607 | 13% | 4,600 | 10% | 5,800 | 7% | 8,100 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 804 | 12% | 6,500 | 10% | 7,700 | 8% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,022 | 13% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Brighton local | Neck Rd | Sheepshead Bay | 7:15 AM to 8:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 867 | 13% | 6,720 | 10% | 8,400 | 8% | 10,872 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 598 | 13% | 4,600 | 10% | 5,800 | 7% | 8,100 |
| Culver local | Avenue I | Bay Pkwy | 3:45 PM to 4:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 1,190 | 13% | 9,200 | 10% | 11,600 | 8% | 15,720 |
| Pelham local | St Lawrence Av | Parkchester | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 900 | 12% | 7,600 | 10% | 8,800 | 8% | 11,600 |
| Canarsie | Livonia Av | New Lots Av | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,417 | 11% | 12,960 | 10% | 13,920 | 8% | 18,864 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 582 | 26% | 2,200 | 10% | 5,800 | 7% | 8,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 772 | 12% | 6,500 | 10% | 7,700 | 8% | 10,150 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 7:15 AM to 8:15 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 12.0 | 1,673 | 11% | 15,840 | 10% | 16,800 | 8% | 21,744 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,241 | 11% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 865 | 11% | 7,600 | 10% | 8,800 | 7% | 11,600 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,219 | 11% | 10,840 | 10% | 12,600 | 7% | 16,308 |
| Culver local | Bay Pkwy | Avenue N | 3:45 PM to 4:45 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,258 | 12% | 10,850 | 10% | 13,050 | 7% | 17,685 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 838 | 12% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 945 | 11% | 8,800 | 10% | 9,900 | 7% | 13,050 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:00 PM to 5:00 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 834 | 11% | 7,600 | 9% | 8,800 | 7% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 814 | 12% | 6,900 | 9% | 8,700 | 7% | 11,790 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,167 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Culver local | Kings Hwy | Avenue P | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,453 | 10% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 890 | 11% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 889 | 11% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 996 | 10% | 10,000 | 9% | 11,000 | 7% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 988 | 10% | 10,000 | 9% | 11,000 | 7% | 14,500 |
| Dyre Av | Gun Hill Rd | Baychester Av | 5:30 PM to 6:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 691 | 11% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 752 | 17% | 4,320 | 9% | 8,400 | 7% | 10,872 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 519 | 24% | 2,200 | 9% | 5,800 | 6% | 8,100 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 3:45 PM to 4:45 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) | 14.0 | 1,370 | 11% | 13,000 | 9% | 15,400 | 7% | 20,300 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 498 | 11% | 4,600 | 9% | 5,800 | 6% | 8,100 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 7:00 AM to 8:00 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 982 | 11% | 9,200 | 8% | 11,600 | 6% | 16,200 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,056 | 10% | 10,840 | 8% | 12,600 | 6% | 16,308 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 3:30 PM to 4:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 644 | 10% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 483 | 10% | 4,600 | 8% | 5,800 | 6% | 8,100 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 638 | 10% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 650 | 10% | 6,246 | 8% | 7,876 | 6% | 10,863 |
| Culver local | Avenue N | Avenue P | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,067 | 10% | 10,850 | 8% | 13,050 | 6% | 17,685 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 1,969 | 10% | 20,040 | 8% | 24,200 | 6% | 32,508 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 1,474 | 8% | 17,560 | 8% | 18,200 | 6% | 23,556 |
| Canarsie | New Lots Av | East 105 St | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,113 | 9% | 12,960 | 8% | 13,920 | 6% | 18,864 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 3:45 PM to 4:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,055 | 8% | 12,600 | 8% | 13,200 | 6% | 17,400 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 693 | 10% | 6,900 | 8% | 8,700 | 6% | 11,790 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 1,360 | 10% | 13,620 | 8% | 17,100 | 6% | 23,022 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 778 | 10% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 4:30 PM to 5:30 PM | 8 ![B](/src/mta_od_data/bullets/B.svg) 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 15.0 | 1,683 | 10% | 17,200 | 8% | 21,400 | 6% | 28,884 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:00 AM to 8:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 658 | 10% | 6,720 | 8% | 8,400 | 6% | 10,872 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 672 | 10% | 6,900 | 8% | 8,700 | 6% | 11,790 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 6:45 AM to 7:45 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 749 | 9% | 8,800 | 8% | 9,900 | 6% | 13,050 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:15 AM to 8:15 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 743 | 8% | 8,800 | 8% | 9,900 | 6% | 13,050 |
| Nassau St | Broad St | Fulton St | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 680 | 9% | 7,360 | 7% | 9,280 | 5% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 424 | 9% | 4,600 | 7% | 5,800 | 5% | 8,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 643 | 8% | 7,600 | 7% | 8,800 | 6% | 11,600 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,271 | 8% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:00 AM to 8:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 611 | 9% | 6,720 | 7% | 8,400 | 6% | 10,872 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 6:45 AM to 7:45 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 794 | 8% | 10,000 | 7% | 11,000 | 5% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 8:00 AM to 9:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 600 | 9% | 6,720 | 7% | 8,400 | 6% | 10,872 |
| Culver local | Avenue P | Kings Hwy | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,112 | 8% | 14,350 | 7% | 15,950 | 5% | 21,615 |
| Sea Beach | 86 St | Avenue U | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 683 | 9% | 8,000 | 7% | 9,800 | 5% | 12,684 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 766 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Sea Beach | Avenue U | 86 St | 4:00 PM to 5:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 763 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Nassau St | Fulton St | Broad St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 545 | 8% | 6,440 | 7% | 8,120 | 5% | 11,004 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 387 | 18% | 2,200 | 7% | 5,800 | 5% | 8,100 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 995 | 7% | 14,440 | 7% | 15,080 | 5% | 20,436 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 507 | 8% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 577 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 4:00 PM to 5:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 754 | 8% | 9,200 | 6% | 11,600 | 5% | 16,200 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 599 | 7% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 532 | 8% | 6,900 | 6% | 8,700 | 5% | 11,790 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 491 | 8% | 6,440 | 6% | 8,120 | 4% | 11,004 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 7:30 PM to 8:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 504 | 12% | 4,320 | 6% | 8,400 | 5% | 10,872 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 5:15 PM to 6:15 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 5.0 | 428 | 7% | 5,750 | 6% | 7,250 | 4% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 6:00 AM to 7:00 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 452 | 13% | 3,500 | 6% | 7,700 | 4% | 10,150 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 3:30 PM to 4:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 580 | 7% | 8,800 | 6% | 9,900 | 4% | 13,050 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 511 | 7% | 7,600 | 6% | 8,800 | 4% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 3:30 PM to 4:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 441 | 7% | 6,500 | 6% | 7,700 | 4% | 10,150 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 165 | 7% | 2,300 | 6% | 2,900 | 4% | 4,050 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 557 | 7% | 8,000 | 6% | 9,800 | 4% | 12,684 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 325 | 7% | 4,600 | 6% | 5,800 | 4% | 8,100 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 4:00 PM to 5:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 623 | 7% | 9,280 | 6% | 11,200 | 4% | 14,496 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 4:30 PM to 5:30 PM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 423 | 7% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 698 | 6% | 10,850 | 5% | 13,050 | 4% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 443 | 7% | 6,720 | 5% | 8,400 | 4% | 10,872 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 605 | 7% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 7:15 AM to 8:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 509 | 6% | 8,000 | 5% | 9,800 | 4% | 12,684 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 504 | 6% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 390 | 6% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,093 | 5% | 21,750 | 5% | 21,750 | 4% | 29,475 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 549 | 5% | 10,000 | 5% | 11,000 | 4% | 14,500 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:00 AM to 8:00 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 374 | 6% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 141 | 13% | 1,100 | 5% | 2,900 | 3% | 4,050 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 480 | 5% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 7:00 AM to 8:00 AM | 5 ![M](/src/mta_od_data/bullets/M.svg) | 5.0 | 264 | 6% | 4,600 | 5% | 5,800 | 3% | 7,860 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 394 | 6% | 6,900 | 5% | 8,700 | 3% | 11,790 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 516 | 6% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 469 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 342 | 4% | 7,600 | 4% | 8,800 | 3% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 8:15 AM to 9:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 324 | 5% | 6,720 | 4% | 8,400 | 3% | 10,872 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 157 | 5% | 3,450 | 4% | 4,350 | 3% | 5,895 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 90 | 4% | 2,300 | 3% | 2,900 | 2% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 89 | 8% | 1,100 | 3% | 2,900 | 2% | 4,050 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 265 | 3% | 7,600 | 3% | 8,800 | 2% | 11,600 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 235 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 95 | 3% | 3,450 | 2% | 4,350 | 2% | 5,895 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 61 | 3% | 2,300 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 59 | 5% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 46 | 4% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 44 | 2% | 2,300 | 2% | 2,900 | 1% | 4,050 |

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
| ![G](/src/mta_od_data/bullets/G.svg) | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 59% | 45% | 74% | 57% | 42% | 32% | 54% | 42% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) | 45% | 33% | 46% | 34% | 34% | 25% | 39% | 23% |
| ![4](/src/mta_od_data/bullets/4.svg) | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 45% | 32% | 47% | 34% | 34% | 24% | 40% | 31% |
| ![7](/src/mta_od_data/bullets/7.svg) | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 44% | 35% | 45% | 36% | 34% | 27% | 36% | 25% |
| ![2](/src/mta_od_data/bullets/2.svg) | 4:00 PM to 5:00 PM | ![2](/src/mta_od_data/bullets/2.svg) | 42% | 28% | 47% | 32% | 32% | 21% | 37% | 25% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 42% | 31% | 48% | 36% | 32% | 24% | 36% | 25% |
| ![L](/src/mta_od_data/bullets/L.svg) | 7:45 AM to 8:45 AM | ![L](/src/mta_od_data/bullets/L.svg) | 40% | 31% | 40% | 31% | 29% | 23% | 34% | 22% |
| ![5](/src/mta_od_data/bullets/5.svg) | 7:30 AM to 8:30 AM | ![5](/src/mta_od_data/bullets/5.svg) | 39% | 28% | 41% | 29% | 30% | 21% | 37% | 27% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 4:00 PM to 5:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 38% | 36% | 38% | 36% | 29% | 28% | 32% | 25% |
| ![N](/src/mta_od_data/bullets/N.svg) | 5:00 PM to 6:00 PM | ![N](/src/mta_od_data/bullets/N.svg) | 38% | 28% | 43% | 33% | 29% | 22% | 34% | 25% |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:30 PM to 6:30 PM | ![3](/src/mta_od_data/bullets/3.svg) | 34% | 25% | 39% | 29% | 26% | 19% | 34% | 21% |
| ![F](/src/mta_od_data/bullets/F.svg) | 4:45 PM to 5:45 PM | ![F](/src/mta_od_data/bullets/F.svg) | 33% | 22% | 34% | 23% | 25% | 17% | 32% | 22% |
| ![B](/src/mta_od_data/bullets/B.svg) | 5:00 PM to 6:00 PM | ![B](/src/mta_od_data/bullets/B.svg) | 33% | 23% | 40% | 28% | 24% | 16% | 30% | 21% |
| ![6](/src/mta_od_data/bullets/6.svg) | 7:45 AM to 8:45 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 32% | 25% | 33% | 26% | 24% | 19% | 30% | 21% |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 32% | 27% | 32% | 27% | 24% | 20% | 31% | 24% |
| ![A](/src/mta_od_data/bullets/A.svg) | 4:45 PM to 5:45 PM | ![A](/src/mta_od_data/bullets/A.svg) | 31% | 24% | 32% | 25% | 22% | 18% | 32% | 25% |
| ![D](/src/mta_od_data/bullets/D.svg) | 7:45 AM to 8:45 AM | ![D](/src/mta_od_data/bullets/D.svg) | 30% | 23% | 35% | 26% | 23% | 18% | 30% | 22% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | ![W](/src/mta_od_data/bullets/W.svg) | 27% | 20% | 28% | 21% | 21% | 15% | 23% | 14% |
| ![M](/src/mta_od_data/bullets/M.svg) | 5:15 PM to 6:15 PM | ![M](/src/mta_od_data/bullets/M.svg) | 26% | 20% | 32% | 25% | 19% | 15% | 27% | 21% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:45 AM to 8:45 AM | ![Z](/src/mta_od_data/bullets/Z.svg) | 26% | 23% | 30% | 27% | 19% | 17% | 26% | 23% |
| ![J](/src/mta_od_data/bullets/J.svg) | 4:00 PM to 5:00 PM | ![J](/src/mta_od_data/bullets/J.svg) | 24% | 23% | 31% | 29% | 18% | 17% | 20% | 17% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 24% | 23% | 30% | 29% | 18% | 18% | 23% | 21% |
| ![C](/src/mta_od_data/bullets/C.svg) | 5:45 PM to 6:45 PM | ![C](/src/mta_od_data/bullets/C.svg) | 24% | 18% | 30% | 22% | 17% | 13% | 22% | 16% |
| ![R](/src/mta_od_data/bullets/R.svg) | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) | 22% | 16% | 27% | 19% | 16% | 12% | 20% | 15% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4:15 PM to 5:15 PM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5% | 4% | 6% | 5% | 4% | 3% | 4% | 3% |
| **All, each in its peak hour** | | | 36% | 26% | 39% | 29% | 27% | 20% | 33% | 23% |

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
| Crosstown | 4:45 PM to 5:45 PM | ![G](/src/mta_od_data/bullets/G.svg) | 60% | 60% | 76% | 75% | 43% | 43% | 57% | 56% |
| 53 St | 7:45 AM to 8:45 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 56% | 52% | 56% | 52% | 42% | 39% | 49% | 34% |
| Flushing express | 5:00 PM to 6:00 PM | ![7X](/src/mta_od_data/bullets/7X.svg) | 55% | 52% | 58% | 55% | 42% | 39% | 55% | 52% |
| Broadway-7 Av express | 5:00 PM to 6:00 PM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 53% | 50% | 59% | 55% | 41% | 38% | 50% | 46% |
| Queens Blvd express | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 51% | 43% | 51% | 44% | 38% | 32% | 45% | 31% |
| 4 Av express | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 50% | 48% | 57% | 56% | 38% | 37% | 44% | 36% |
| Lexington Av express | 7:30 AM to 8:30 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 49% | 46% | 51% | 48% | 37% | 35% | 46% | 41% |
| Broadway express | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 49% | 47% | 57% | 54% | 38% | 36% | 42% | 39% |
| Jerome Av local | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 44% | 35% | 45% | 36% | 33% | 26% | 39% | 29% |
| Culver express | 7:00 AM to 8:00 AM | ![FX](/src/mta_od_data/bullets/FX.svg) | 44% | 44% | 55% | 55% | 32% | 32% | 44% | 44% |
| Flushing local | 7:00 AM to 8:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 44% | 34% | 45% | 35% | 33% | 26% | 34% | 19% |
| Flushing, other tracks | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 43% | 34% | 43% | 34% | 33% | 26% | 36% | 24% |
| 8 Av express | 8:00 AM to 9:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 43% | 40% | 51% | 47% | 31% | 29% | 34% | 26% |
| Manhattan Bridge | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 41% | 39% | 47% | 45% | 32% | 30% | 36% | 28% |
| Pelham express | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) | 41% | 39% | 44% | 42% | 31% | 30% | 41% | 39% |
| 6 Av express | 5:00 PM to 6:00 PM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 41% | 39% | 49% | 46% | 30% | 29% | 38% | 36% |
| 6 Av local | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 40% | 38% | 46% | 44% | 30% | 28% | 35% | 31% |
| Fulton St express | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) | 40% | 36% | 40% | 36% | 29% | 26% | 36% | 29% |
| 6 Av, other tracks | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) ![M](/src/mta_od_data/bullets/M.svg) | 40% | 37% | 45% | 43% | 29% | 27% | 36% | 33% |
| Canarsie | 7:45 AM to 8:45 AM | ![L](/src/mta_od_data/bullets/L.svg) | 40% | 31% | 40% | 31% | 29% | 23% | 34% | 22% |
| Lenox Av | 7:45 AM to 8:45 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 39% | 27% | 42% | 29% | 29% | 21% | 33% | 21% |
| 63 St | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 39% | 36% | 46% | 43% | 29% | 27% | 34% | 26% |
| Eastern Pkwy express | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 38% | 34% | 41% | 36% | 29% | 26% | 33% | 21% |
| 42 St Shuttle | 4:00 PM to 5:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 38% | 36% | 38% | 36% | 29% | 28% | 32% | 25% |
| Brighton, other tracks | 7:30 AM to 8:30 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 37% | 28% | 43% | 33% | 28% | 21% | 32% | 21% |
| White Plains Rd express | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 37% | 35% | 38% | 36% | 28% | 27% | 37% | 35% |
| Pelham, other tracks | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) ![6](/src/mta_od_data/bullets/6.svg) | 35% | 24% | 35% | 25% | 27% | 18% | 31% | 19% |
| Jamaica express | 7:15 AM to 8:15 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 35% | 33% | 40% | 38% | 26% | 24% | 35% | 33% |
| White Plains Rd, other tracks | 7:15 AM to 8:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 35% | 20% | 36% | 22% | 26% | 16% | 32% | 19% |
| Brighton express | 7:15 AM to 8:15 AM | ![B](/src/mta_od_data/bullets/B.svg) | 34% | 30% | 41% | 36% | 24% | 22% | 30% | 23% |
| Broadway-7 Av local | 5:30 PM to 6:30 PM | ![1](/src/mta_od_data/bullets/1.svg) | 34% | 30% | 34% | 30% | 26% | 23% | 33% | 29% |
| Lexington Av local | 8:00 AM to 9:00 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 34% | 27% | 34% | 27% | 26% | 20% | 31% | 24% |
| West End | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 34% | 27% | 39% | 31% | 26% | 21% | 29% | 19% |
| Lexington Av, other tracks | 7:30 AM to 8:30 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 34% | 30% | 36% | 32% | 25% | 23% | 32% | 26% |
| 8 Av, other tracks | 5:15 PM to 6:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 33% | 21% | 35% | 23% | 24% | 15% | 31% | 21% |
| Pelham local | 5:15 AM to 6:15 AM | ![6](/src/mta_od_data/bullets/6.svg) | 33% | 31% | 73% | 67% | 25% | 23% | 30% | 24% |
| White Plains Rd local | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 33% | 31% | 39% | 37% | 25% | 24% | 26% | 21% |
| Concourse express | 7:30 AM to 8:30 AM | ![D](/src/mta_od_data/bullets/D.svg) | 32% | 29% | 39% | 35% | 25% | 23% | 32% | 29% |
| SAS Phase 1 | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 32% | 26% | 36% | 29% | 25% | 20% | 30% | 24% |
| Queens Blvd, other tracks | 7:00 AM to 8:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg) | 32% | 28% | 35% | 31% | 23% | 21% | 28% | 22% |
| Broadway, other tracks | 8:00 AM to 9:00 AM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 31% | 23% | 34% | 25% | 24% | 17% | 27% | 18% |
| 4 Av local | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 31% | 30% | 36% | 35% | 23% | 22% | 27% | 23% |
| Jamaica local | 7:45 AM to 8:45 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 31% | 28% | 38% | 35% | 23% | 21% | 26% | 17% |
| Broadway-7 Av, other tracks | 7:30 AM to 8:30 AM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 30% | 24% | 31% | 24% | 23% | 18% | 28% | 22% |
| Astoria | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 30% | 25% | 30% | 25% | 23% | 19% | 26% | 15% |
| Fulton St, other tracks | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 30% | 23% | 31% | 24% | 21% | 16% | 26% | 18% |
| Jamaica, other tracks | 7:15 AM to 8:15 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) ![M](/src/mta_od_data/bullets/M.svg) | 29% | 26% | 36% | 32% | 22% | 19% | 26% | 22% |
| 4 Av, other tracks | 7:30 AM to 8:30 AM | ![R](/src/mta_od_data/bullets/R.svg) | 28% | 21% | 34% | 25% | 21% | 16% | 24% | 15% |
| Fulton St local | 11:15 PM to 12:15 AM | ![A](/src/mta_od_data/bullets/A.svg) | 27% | 22% | 72% | 58% | 20% | 16% | 23% | 17% |
| Eastern Pkwy, other tracks | 7:15 AM to 8:15 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 27% | 22% | 31% | 26% | 21% | 17% | 22% | 15% |
| Sea Beach | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) | 26% | 19% | 29% | 22% | 20% | 15% | 23% | 15% |
| Culver local | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 26% | 20% | 29% | 23% | 19% | 15% | 21% | 13% |
| Concourse local | 3:00 PM to 4:00 PM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 25% | 16% | 50% | 33% | 19% | 12% | 22% | 14% |
| Myrtle Av | 7:15 AM to 8:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 25% | 20% | 31% | 26% | 18% | 15% | 21% | 14% |
| Eastern Pkwy local | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 24% | 23% | 27% | 26% | 18% | 17% | 20% | 14% |
| Dyre Av | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 24% | 20% | 29% | 24% | 18% | 15% | 21% | 15% |
| Nostrand Av | 7:30 AM to 8:30 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 24% | 19% | 27% | 21% | 18% | 15% | 21% | 12% |
| Brighton local | 7:15 AM to 8:15 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 24% | 20% | 28% | 23% | 19% | 15% | 20% | 16% |
| Franklin Av Shuttle | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 24% | 23% | 30% | 29% | 18% | 18% | 23% | 21% |
| Queens Blvd local | 7:15 AM to 8:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 22% | 18% | 25% | 20% | 17% | 13% | 20% | 14% |
| 8 Av local | 5:15 PM to 6:15 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![B](/src/mta_od_data/bullets/B.svg) | 22% | 18% | 25% | 21% | 16% | 13% | 21% | 16% |
| Broadway local | 5:15 PM to 6:15 PM | ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg) ![N](/src/mta_od_data/bullets/N.svg) | 21% | 17% | 24% | 19% | 16% | 13% | 20% | 16% |
| Culver, other tracks | 7:30 AM to 8:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 19% | 11% | 23% | 14% | 13% | 8% | 18% | 10% |
| Nassau St | 5:00 PM to 6:00 PM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 17% | 14% | 18% | 16% | 13% | 11% | 15% | 12% |
| Rockaway | 7:00 AM to 8:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 12% | 9% | 14% | 10% | 8% | 6% | 11% | 8% |
| Concourse, other tracks | 4:15 PM to 5:15 PM | ![D](/src/mta_od_data/bullets/D.svg) | 5% | 5% | 7% | 6% | 4% | 4% | 5% | 4% |
| **All, each in its peak hour** | | | 38% | 29% | 42% | 33% | 28% | 22% | 34% | 23% |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,241 | 63% | 41,650 | 62% | 42,050 | 46% | 56,985 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,694 | 46% | 27,800 | 44% | 28,600 | 34% | 37,700 |
| Canarsie | Bedford Av | 1 Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,615 | 52% | 24,360 | 52% | 24,360 | 38% | 33,012 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,411 | 50% | 24,800 | 44% | 28,000 | 34% | 36,240 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 11,549 | 38% | 30,487 | 36% | 32,388 | 26% | 45,073 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,309 | 36% | 31,600 | 33% | 34,000 | 25% | 44,712 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,045 | 32% | 31,460 | 32% | 31,460 | 24% | 41,470 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,885 | 40% | 22,000 | 40% | 22,000 | 31% | 29,000 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,817 | 41% | 21,690 | 34% | 25,650 | 26% | 34,533 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 7,585 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 7,352 | 36% | 20,160 | 32% | 23,200 | 23% | 31,440 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 5,771 | 36% | 16,200 | 33% | 17,400 | 24% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,435 | 29% | 18,800 | 26% | 20,900 | 20% | 27,550 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,798 | 42% | 11,300 | 40% | 12,100 | 30% | 15,950 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,531 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,558 | 38% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 4:15 PM to 5:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 3,374 | 16% | 21,600 | 13% | 25,600 | 10% | 34,320 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,994 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,782 | 22% | 12,500 | 19% | 14,500 | 14% | 19,650 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 338.0 | 153,947 | 37% | 420,637 | 36% | 427,518 | 27% | 571,422 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 24,052 | 67% | 36,100 | 64% | 37,700 | 47% | 51,090 |
| Canarsie | Bedford Av | 1 Av | 7:00 AM to 8:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 8,789 | 55% | 15,920 | 54% | 16,240 | 40% | 22,008 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,333 | 101% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,684 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:30 AM to 9:30 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,613 | 56% | 6,440 | 44% | 8,120 | 33% | 11,004 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,694 | 46% | 27,800 | 44% | 28,600 | 34% | 37,700 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,115 | 91% | 4,500 | 42% | 9,900 | 32% | 13,050 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,485 | 45% | 10,000 | 41% | 11,000 | 31% | 14,500 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,255 | 48% | 6,720 | 39% | 8,400 | 30% | 10,872 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 9:00 AM to 10:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 8,509 | 45% | 18,746 | 38% | 22,376 | 27% | 31,113 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:45 AM to 9:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 7,243 | 45% | 16,050 | 36% | 19,950 | 27% | 26,859 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![W](/src/mta_od_data/bullets/W.svg) | 20.0 | 10,134 | 41% | 24,970 | 36% | 28,450 | 27% | 37,617 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,408 | 38% | 14,350 | 34% | 15,950 | 25% | 21,615 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,968 | 40% | 17,360 | 33% | 20,880 | 25% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 7,585 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,524 | 37% | 6,900 | 29% | 8,700 | 21% | 12,150 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,152 | 31% | 16,400 | 28% | 18,700 | 21% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,225 | 22% | 10,000 | 20% | 11,000 | 15% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,515 | 23% | 10,850 | 19% | 13,050 | 14% | 17,685 |
| **All, in its busiest hour** | | | 7:15 AM to 8:15 AM | | 316.0 | 146,434 | 38% | 389,737 | 37% | 397,718 | 28% | 531,432 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 20,580 | 49% | 41,650 | 49% | 42,050 | 36% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 12,846 | 62% | 20,880 | 62% | 20,880 | 45% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 11,574 | 40% | 29,037 | 37% | 30,938 | 27% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,503 | 53% | 21,680 | 46% | 25,200 | 35% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,483 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 11,288 | 37% | 30,130 | 35% | 32,650 | 26% | 43,053 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 10,174 | 54% | 18,800 | 49% | 20,900 | 37% | 27,550 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,449 | 42% | 20,040 | 35% | 24,200 | 26% | 32,508 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,871 | 42% | 16,200 | 39% | 17,400 | 29% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,079 | 34% | 17,920 | 29% | 20,880 | 21% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 5,646 | 21% | 26,500 | 21% | 27,500 | 16% | 36,250 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,545 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,257 | 30% | 17,600 | 27% | 19,800 | 20% | 26,100 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,340 | 59% | 7,360 | 47% | 9,280 | 35% | 12,576 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,977 | 40% | 10,000 | 36% | 11,000 | 27% | 14,500 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 3,786 | 52% | 7,240 | 24% | 15,600 | 18% | 20,784 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,688 | 25% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,467 | 18% | 13,900 | 17% | 14,300 | 13% | 18,850 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,316 | 19% | 12,500 | 16% | 14,500 | 12% | 19,650 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 322.0 | 140,910 | 35% | 399,047 | 35% | 406,388 | 26% | 542,997 |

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
| Canarsie | 1 Av | Bedford Av | 3:45 PM to 4:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 9,965 | 69% | 14,440 | 66% | 15,080 | 49% | 20,436 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 3:30 PM to 4:30 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 17,193 | 60% | 28,700 | 54% | 31,900 | 40% | 43,230 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 1:00 AM to 2:00 AM | 3 ![7](/src/mta_od_data/bullets/7.svg) | 3.0 | 1,907 | 116% | 1,650 | 53% | 3,630 | 40% | 4,785 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 3:45 PM to 4:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 9,876 | 56% | 17,600 | 50% | 19,800 | 38% | 26,100 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,204 | 125% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,153 | 55% | 20,120 | 47% | 23,800 | 36% | 30,804 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,340 | 59% | 7,360 | 47% | 9,280 | 35% | 12,576 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 3:45 PM to 4:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 9,429 | 52% | 18,137 | 42% | 22,238 | 31% | 30,898 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,558 | 47% | 7,600 | 40% | 8,800 | 31% | 11,600 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 3:15 PM to 4:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 4,652 | 106% | 4,400 | 40% | 11,600 | 30% | 15,720 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 7,777 | 44% | 17,740 | 37% | 21,300 | 27% | 28,458 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 10,628 | 40% | 26,760 | 36% | 29,800 | 27% | 39,276 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,766 | 71% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 3:45 PM to 4:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 5,210 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 7:00 PM to 8:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,091 | 54% | 5,760 | 28% | 11,200 | 21% | 14,496 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 11:00 PM to 12:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,422 | 57% | 2,500 | 26% | 5,500 | 20% | 7,250 |
| Concourse express | 145 St | Tremont Av | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,291 | 29% | 8,000 | 23% | 9,800 | 18% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 3:45 PM to 4:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,384 | 21% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:15 PM to 5:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,094 | 23% | 9,200 | 18% | 11,600 | 13% | 15,720 |
| **All, in its busiest hour** | | | 4:15 PM to 5:15 PM | | 281.0 | 131,959 | 38% | 346,745 | 37% | 356,143 | 28% | 475,838 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,241 | 63% | 41,650 | 62% | 42,050 | 46% | 56,985 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 13,663 | 52% | 26,500 | 50% | 27,500 | 38% | 36,250 |
| Canarsie | Bedford Av | 1 Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,615 | 52% | 24,360 | 52% | 24,360 | 38% | 33,012 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,411 | 50% | 24,800 | 44% | 28,000 | 34% | 36,240 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 11,763 | 55% | 21,300 | 51% | 23,100 | 39% | 30,450 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 11,549 | 38% | 30,487 | 36% | 32,388 | 26% | 45,073 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,488 | 53% | 21,780 | 45% | 25,700 | 33% | 34,746 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,309 | 36% | 31,600 | 33% | 34,000 | 25% | 44,712 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,045 | 32% | 31,460 | 32% | 31,460 | 24% | 41,470 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,965 | 43% | 20,900 | 43% | 20,900 | 33% | 27,550 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,817 | 41% | 21,690 | 34% | 25,650 | 26% | 34,533 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 7,585 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 7,352 | 36% | 20,160 | 32% | 23,200 | 23% | 31,440 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,906 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 4:45 PM to 5:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 2 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,405 | 49% | 13,080 | 42% | 15,400 | 32% | 19,932 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 15.0 | 5,998 | 35% | 17,096 | 29% | 20,926 | 21% | 29,088 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 5,771 | 36% | 16,200 | 33% | 17,400 | 24% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,435 | 29% | 18,800 | 26% | 20,900 | 20% | 27,550 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,782 | 22% | 12,500 | 19% | 14,500 | 14% | 19,650 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 9:15 AM to 10:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,557 | 73% | 3,520 | 28% | 9,280 | 20% | 12,576 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 378.0 | 180,542 | 38% | 476,540 | 38% | 478,944 | 28% | 640,379 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 24,052 | 67% | 36,100 | 64% | 37,700 | 47% | 51,090 |
| Canarsie | Bedford Av | 1 Av | 7:00 AM to 8:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 8,789 | 55% | 15,920 | 54% | 16,240 | 40% | 22,008 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,373 | 116% | 5,500 | 53% | 12,100 | 40% | 15,950 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,370 | 57% | 20,100 | 52% | 22,000 | 39% | 29,000 |
| Lexington Av express | 86 St | 59 St | 2:45 PM to 3:45 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 9,639 | 113% | 8,500 | 52% | 18,700 | 39% | 24,650 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,185 | 63% | 16,050 | 51% | 19,950 | 38% | 26,859 |
| Lexington Av local | 68 St-Hunter College | 59 St | 3:00 PM to 4:00 PM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 7,937 | 106% | 7,500 | 48% | 16,500 | 36% | 21,750 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,333 | 101% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,684 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,598 | 52% | 10,840 | 44% | 12,600 | 34% | 16,308 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 9:00 AM to 10:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 8,509 | 45% | 18,746 | 38% | 22,376 | 27% | 31,113 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:45 AM to 9:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 7,243 | 45% | 16,050 | 36% | 19,950 | 27% | 26,859 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![W](/src/mta_od_data/bullets/W.svg) | 20.0 | 10,134 | 41% | 24,970 | 36% | 28,450 | 27% | 37,617 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,408 | 38% | 14,350 | 34% | 15,950 | 25% | 21,615 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,968 | 40% | 17,360 | 33% | 20,880 | 25% | 28,296 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 4:15 PM to 5:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,705 | 40% | 14,296 | 32% | 18,026 | 23% | 25,038 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 7,585 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 9:15 AM to 10:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,557 | 73% | 3,520 | 28% | 9,280 | 20% | 12,576 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,152 | 31% | 16,400 | 28% | 18,700 | 21% | 24,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,515 | 23% | 10,850 | 19% | 13,050 | 14% | 17,685 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 361.0 | 173,320 | 38% | 454,070 | 38% | 457,194 | 28% | 611,472 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 20,580 | 49% | 41,650 | 49% | 42,050 | 36% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 12,846 | 62% | 20,880 | 62% | 20,880 | 45% | 28,296 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,338 | 49% | 25,200 | 47% | 26,400 | 35% | 34,800 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,826 | 59% | 20,000 | 54% | 22,000 | 41% | 29,000 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 11,574 | 40% | 29,037 | 37% | 30,938 | 27% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,503 | 53% | 21,680 | 46% | 25,200 | 35% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,483 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 11,288 | 37% | 30,130 | 35% | 32,650 | 26% | 43,053 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:45 PM to 5:45 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,992 | 42% | 23,630 | 37% | 27,150 | 27% | 36,771 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,449 | 42% | 20,040 | 35% | 24,200 | 26% | 32,508 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,174 | 44% | 18,700 | 44% | 18,700 | 33% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 6:00 PM to 7:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,182 | 44% | 16,500 | 44% | 16,500 | 33% | 21,750 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,871 | 42% | 16,200 | 39% | 17,400 | 29% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,079 | 34% | 17,920 | 29% | 20,880 | 21% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 5,646 | 21% | 26,500 | 21% | 27,500 | 16% | 36,250 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,327 | 39% | 13,520 | 35% | 15,400 | 27% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,257 | 30% | 17,600 | 27% | 19,800 | 20% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,724 | 33% | 14,296 | 26% | 18,026 | 19% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 9:45 PM to 10:45 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 3,650 | 74% | 4,950 | 28% | 13,050 | 21% | 17,685 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,316 | 19% | 12,500 | 16% | 14,500 | 12% | 19,650 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 356.0 | 168,794 | 38% | 448,810 | 37% | 451,214 | 28% | 603,254 |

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
| Canarsie | 1 Av | Bedford Av | 3:45 PM to 4:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 9,965 | 69% | 14,440 | 66% | 15,080 | 49% | 20,436 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 11:15 PM to 12:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 3,986 | 133% | 3,000 | 60% | 6,600 | 46% | 8,700 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 11,620 | 62% | 18,800 | 56% | 20,900 | 42% | 27,550 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,959 | 62% | 17,600 | 55% | 19,800 | 42% | 26,100 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 3:30 PM to 4:30 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 17,193 | 60% | 28,700 | 54% | 31,900 | 40% | 43,230 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 1:00 AM to 2:00 AM | 3 ![7](/src/mta_od_data/bullets/7.svg) | 3.0 | 1,907 | 116% | 1,650 | 53% | 3,630 | 40% | 4,785 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,176 | 59% | 8,800 | 52% | 9,900 | 40% | 13,050 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,204 | 125% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,153 | 55% | 20,120 | 47% | 23,800 | 36% | 30,804 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 3:45 PM to 4:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 16.0 | 9,429 | 52% | 18,137 | 42% | 22,238 | 31% | 30,898 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 3:15 PM to 4:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 4,652 | 106% | 4,400 | 40% | 11,600 | 30% | 15,720 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,385 | 48% | 17,330 | 39% | 21,350 | 29% | 28,671 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 7:00 AM to 8:00 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,842 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 7,777 | 44% | 17,740 | 37% | 21,300 | 27% | 28,458 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,634 | 96% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 10,628 | 40% | 26,760 | 36% | 29,800 | 27% | 39,276 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 10:45 PM to 11:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,766 | 71% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,588 | 40% | 6,440 | 32% | 8,120 | 24% | 11,004 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 11:00 PM to 12:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,422 | 57% | 2,500 | 26% | 5,500 | 20% | 7,250 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:15 PM to 5:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,094 | 23% | 9,200 | 18% | 11,600 | 13% | 15,720 |
| **All, in its busiest hour** | | | 4:15 PM to 5:15 PM | | 314.0 | 154,816 | 39% | 394,401 | 39% | 399,569 | 29% | 534,284 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,241 | 63% | 41,650 | 62% | 42,050 | 46% | 56,985 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,733 | 58% | 25,200 | 56% | 26,400 | 42% | 34,800 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 13,663 | 52% | 26,500 | 50% | 27,500 | 38% | 36,250 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 11,911 | 59% | 20,100 | 54% | 22,000 | 41% | 29,000 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 11,763 | 55% | 21,300 | 51% | 23,100 | 39% | 30,450 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,488 | 53% | 21,780 | 45% | 25,700 | 33% | 34,746 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 11,309 | 36% | 31,600 | 33% | 34,000 | 25% | 44,712 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,045 | 32% | 31,460 | 32% | 31,460 | 24% | 41,470 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 9,677 | 39% | 24,800 | 35% | 28,000 | 27% | 36,240 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 9,499 | 41% | 23,250 | 35% | 27,050 | 26% | 36,345 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,965 | 43% | 20,900 | 43% | 20,900 | 33% | 27,550 |
| 6 Av local | 23 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 8,192 | 28% | 29,110 | 26% | 31,030 | 19% | 42,051 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,906 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,588 | 82% | 8,000 | 37% | 17,600 | 28% | 23,200 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 4:45 PM to 5:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 2 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,405 | 49% | 13,080 | 42% | 15,400 | 32% | 19,932 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 6,334 | 28% | 22,446 | 25% | 25,276 | 18% | 34,443 |
| 8 Av express | 14 St | 34 St-Penn Station | 4:30 PM to 5:30 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 6,211 | 43% | 14,350 | 39% | 15,950 | 28% | 22,275 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 15.0 | 5,998 | 35% | 17,096 | 29% | 20,926 | 21% | 29,088 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,959 | 32% | 18,850 | 26% | 22,850 | 20% | 30,369 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,210 | 37% | 13,900 | 36% | 14,300 | 28% | 18,850 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 9:15 AM to 10:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,557 | 73% | 3,520 | 28% | 9,280 | 20% | 12,576 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 394.0 | 166,588 | 33% | 500,440 | 33% | 501,164 | 25% | 668,629 |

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
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 13,500 | 72% | 18,800 | 65% | 20,900 | 49% | 27,550 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 24,052 | 67% | 36,100 | 64% | 37,700 | 47% | 51,090 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 11,678 | 62% | 18,800 | 56% | 20,900 | 42% | 27,550 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,373 | 116% | 5,500 | 53% | 12,100 | 40% | 15,950 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,370 | 57% | 20,100 | 52% | 22,000 | 39% | 29,000 |
| Lexington Av express | 86 St | 59 St | 2:45 PM to 3:45 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 9,639 | 113% | 8,500 | 52% | 18,700 | 39% | 24,650 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 10,185 | 63% | 16,050 | 51% | 19,950 | 38% | 26,859 |
| Lexington Av local | 68 St-Hunter College | 59 St | 3:00 PM to 4:00 PM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 7,937 | 106% | 7,500 | 48% | 16,500 | 36% | 21,750 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,519 | 60% | 9,200 | 48% | 11,600 | 34% | 16,200 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,333 | 101% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,598 | 52% | 10,840 | 44% | 12,600 | 34% | 16,308 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,654 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,588 | 82% | 8,000 | 37% | 17,600 | 28% | 23,200 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 7:30 AM to 8:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 9,200 | 42% | 21,680 | 37% | 25,200 | 28% | 32,616 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,162 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![W](/src/mta_od_data/bullets/W.svg) | 20.0 | 10,134 | 41% | 24,970 | 36% | 28,450 | 27% | 37,617 |
| Broadway local | 28 St | 34 St-Herald Sq | 12:00 AM to 1:00 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,814 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 4:15 PM to 5:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,705 | 40% | 14,296 | 32% | 18,026 | 23% | 25,038 |
| 6 Av local | 23 St | 34 St-Herald Sq | 11:15 PM to 12:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,286 | 83% | 2,750 | 32% | 7,250 | 23% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 9:15 AM to 10:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,557 | 73% | 3,520 | 28% | 9,280 | 20% | 12,576 |
| 8 Av local | 23 St | 34 St-Penn Station | 10:45 PM to 11:45 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) 2 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 3,950 | 66% | 5,946 | 25% | 15,675 | 18% | 21,486 |
| **All, in its busiest hour** | | | 3:15 PM to 4:15 PM | | 315.0 | 140,050 | 80% | 174,521 | 35% | 401,467 | 26% | 535,929 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 20,580 | 49% | 41,650 | 49% | 42,050 | 36% | 56,985 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 13,513 | 57% | 23,900 | 53% | 25,300 | 41% | 33,350 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,338 | 49% | 25,200 | 47% | 26,400 | 35% | 34,800 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,826 | 59% | 20,000 | 54% | 22,000 | 41% | 29,000 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,672 | 54% | 21,680 | 46% | 25,200 | 36% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,483 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 11,288 | 37% | 30,130 | 35% | 32,650 | 26% | 43,053 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 10,870 | 50% | 21,600 | 42% | 25,600 | 32% | 34,320 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 10,198 | 48% | 21,300 | 44% | 23,100 | 33% | 30,450 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:45 PM to 5:45 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,992 | 42% | 23,630 | 37% | 27,150 | 27% | 36,771 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,267 | 43% | 21,710 | 37% | 25,230 | 27% | 34,191 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,174 | 44% | 18,700 | 44% | 18,700 | 33% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 6:00 PM to 7:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,182 | 44% | 16,500 | 44% | 16,500 | 33% | 21,750 |
| Lexington Av local | 33 St | 28 St | 4:45 PM to 5:45 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,034 | 34% | 20,900 | 34% | 20,900 | 26% | 27,550 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:45 PM to 5:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,915 | 32% | 21,750 | 32% | 21,750 | 23% | 30,375 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,327 | 39% | 13,520 | 35% | 15,400 | 27% | 19,932 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,243 | 19% | 27,996 | 18% | 29,626 | 13% | 40,338 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,131 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,724 | 33% | 14,296 | 26% | 18,026 | 19% | 25,038 |
| Broadway local | 34 St-Herald Sq | 28 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,540 | 24% | 19,220 | 20% | 22,900 | 15% | 30,522 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 9:45 PM to 10:45 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 3,650 | 74% | 4,950 | 28% | 13,050 | 21% | 17,685 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 378.0 | 180,746 | 38% | 478,825 | 38% | 479,912 | 28% | 640,549 |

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
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 12,615 | 76% | 16,500 | 67% | 18,700 | 51% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 11:15 PM to 12:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 3,986 | 133% | 3,000 | 60% | 6,600 | 46% | 8,700 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 11,620 | 62% | 18,800 | 56% | 20,900 | 42% | 27,550 |
| Lexington Av express | 59 St | 86 St | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,959 | 62% | 17,600 | 55% | 19,800 | 42% | 26,100 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 3:30 PM to 4:30 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 17,193 | 60% | 28,700 | 54% | 31,900 | 40% | 43,230 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 1:00 AM to 2:00 AM | 3 ![7](/src/mta_od_data/bullets/7.svg) | 3.0 | 1,907 | 116% | 1,650 | 53% | 3,630 | 40% | 4,785 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,176 | 59% | 8,800 | 52% | 9,900 | 40% | 13,050 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 10:30 PM to 11:30 PM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 2,146 | 107% | 2,000 | 49% | 4,400 | 37% | 5,800 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,477 | 57% | 20,120 | 48% | 23,800 | 37% | 30,804 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 10,032 | 53% | 18,890 | 44% | 22,750 | 33% | 30,483 |
| 6 Av local | 34 St-Herald Sq | 23 St | 10:30 PM to 11:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 3,722 | 113% | 3,300 | 43% | 8,700 | 32% | 11,790 |
| 8 Av express | 34 St-Penn Station | 14 St | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,908 | 53% | 9,200 | 42% | 11,600 | 30% | 16,200 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,385 | 48% | 17,330 | 39% | 21,350 | 29% | 28,671 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 7:00 AM to 8:00 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,842 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Lexington Av local | 33 St | 28 St | 3:00 PM to 4:00 PM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 6,051 | 81% | 7,500 | 37% | 16,500 | 28% | 21,750 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,634 | 96% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| Broadway local | 34 St-Herald Sq | 28 St | 11:30 PM to 12:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,532 | 70% | 6,480 | 36% | 12,600 | 28% | 16,308 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 10,628 | 40% | 26,760 | 36% | 29,800 | 27% | 39,276 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,386 | 73% | 6,000 | 33% | 13,200 | 25% | 17,400 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,588 | 40% | 6,440 | 32% | 8,120 | 24% | 11,004 |
| 8 Av local | 34 St-Penn Station | 23 St | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,061 | 77% | 6,600 | 29% | 17,400 | 21% | 23,940 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 368.0 | 177,451 | 38% | 466,145 | 38% | 467,232 | 28% | 623,385 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
