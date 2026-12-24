# Peak Loads on Sundays

[Highest](../peak_loads.md) | [Weekday](../weekday/peak_loads.md) | [Monday](../monday/peak_loads.md) | [Tuesday](../tuesday/peak_loads.md) | [Wednesday](../wednesday/peak_loads.md) | [Thursday](../thursday/peak_loads.md) | [Friday](../friday/peak_loads.md) | [Weekend](../weekend/peak_loads.md) | [Saturday](../saturday/peak_loads.md) | **Sunday**

Riders, including fare evaders, are for an average Sunday, based on 4 Sundays, all counted as 2026-10-18, as `raptor assign-range` routes them.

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

(0.0%) 0 of the 147,156 daily train runs between two stops are on no track in `lines.json5`, for example because of reroutes. The track, interstation, and line numbers leave them out.

Produced by `mta-od-data peak-loads --month 2026-10 --each-day --markdown-out src/mta_od_data/ridership/2026-10/peak_loads.md`.

<details>
<summary><h2>By Route</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Route | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,386 | 97% | 6,600 | 37% | 17,400 | 27% | 23,580 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,689 | 71% | 6,600 | 27% | 17,400 | 20% | 23,580 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,693 | 99% | 5,760 | 51% | 11,200 | 39% | 14,496 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 14 St-Union Sq | 34 St-Herald Sq | 2:15 PM to 3:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| ![7](/src/mta_od_data/bullets/7.svg) | 5 Av | Grand Central-42 St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,606 | 85% | 6,600 | 39% | 14,520 | 29% | 19,140 |
| ![7](/src/mta_od_data/bullets/7.svg) | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,711 | 86% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| ![F](/src/mta_od_data/bullets/F.svg) | 14 St | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 5,462 | 166% | 3,300 | 63% | 8,700 | 46% | 11,790 |
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | W 4 St-Wash Sq | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,847 | 176% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,058 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,916 | 98% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,633 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,953 | 79% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,545 | 129% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 4,093 | 102% | 4,000 | 47% | 8,800 | 35% | 11,600 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,818 | 95% | 4,000 | 43% | 8,800 | 33% | 11,600 |
| ![C](/src/mta_od_data/bullets/C.svg) | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,476 | 140% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | 34 St-Penn Station | 42 St-PABT | 6:15 PM to 7:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 3,217 | 108% | 2,987 | 41% | 7,876 | 30% | 10,863 |
| ![D](/src/mta_od_data/bullets/D.svg) | 47-50 Sts-Rockefeller Ctr | 7 Av | 3:45 PM to 4:45 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,449 | 80% | 4,320 | 41% | 8,400 | 32% | 10,872 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,746 | 76% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 3,377 | 78% | 4,320 | 40% | 8,400 | 31% | 10,872 |
| ![N](/src/mta_od_data/bullets/N.svg) | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 3,236 | 75% | 4,320 | 39% | 8,400 | 30% | 10,872 |
| ![4](/src/mta_od_data/bullets/4.svg) | Brooklyn Bridge-City Hall | Fulton St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,321 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,994 | 75% | 4,000 | 34% | 8,800 | 26% | 11,600 |
| ![A](/src/mta_od_data/bullets/A.svg) | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,236 | 98% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| ![A](/src/mta_od_data/bullets/A.svg) | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,609 | 79% | 3,300 | 30% | 8,700 | 21% | 12,150 |
| ![R](/src/mta_od_data/bullets/R.svg) | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,893 | 105% | 2,750 | 40% | 7,250 | 29% | 9,825 |
| ![R](/src/mta_od_data/bullets/R.svg) | Times Sq-42 St | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,551 | 93% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| ![3](/src/mta_od_data/bullets/3.svg) | Times Sq-42 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,745 | 92% | 3,000 | 42% | 6,600 | 32% | 8,700 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,529 | 72% | 3,500 | 33% | 7,700 | 25% | 10,150 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,019 | 67% | 3,000 | 31% | 6,600 | 23% | 8,700 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 4:30 PM to 5:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,011 | 57% | 3,500 | 26% | 7,700 | 20% | 10,150 |
| ![J](/src/mta_od_data/bullets/J.svg) | Bowery | Delancey St-Essex St | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,966 | 56% | 3,520 | 21% | 9,280 | 16% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | 10:30 AM to 11:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,787 | 58% | 3,080 | 22% | 8,120 | 16% | 11,004 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,853 | 51% | 3,600 | 23% | 7,920 | 18% | 10,440 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 2:45 PM to 3:45 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,293 | 36% | 3,600 | 16% | 7,920 | 12% | 10,440 |
| ![G](/src/mta_od_data/bullets/G.svg) | Nassau Av | Metropolitan Av | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,540 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Hoyt-Schermerhorn Sts | Fulton St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,478 | 67% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| ![M](/src/mta_od_data/bullets/M.svg) | Marcy Av | Hewes St | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 879 | 29% | 3,080 | 11% | 8,120 | 8% | 11,004 |
| ![M](/src/mta_od_data/bullets/M.svg) | Central Av | Myrtle Av | 10:45 AM to 11:45 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 637 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 357 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 2:15 PM to 3:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 334 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 8:15 AM to 9:15 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 93 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 68 | 8% | 825 | 3% | 2,175 | 2% | 3,038 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | 2 Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,035 | 183% | 2,750 | 69% | 7,250 | 51% | 9,825 |
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | W 4 St-Wash Sq | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,847 | 176% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,545 | 129% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| ![7](/src/mta_od_data/bullets/7.svg) | Queensboro Plaza | 33 St-Rawson St | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,930 | 119% | 3,300 | 54% | 7,260 | 41% | 9,570 |
| ![7](/src/mta_od_data/bullets/7.svg) | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,701 | 95% | 4,950 | 43% | 10,890 | 33% | 14,355 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,296 | 105% | 5,040 | 54% | 9,800 | 42% | 12,684 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,997 | 69% | 4,320 | 36% | 8,400 | 28% | 10,872 |
| ![C](/src/mta_od_data/bullets/C.svg) | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,476 | 140% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | 14 St | 23 St | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,214 | 129% | 2,489 | 49% | 6,563 | 36% | 9,052 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | 5:30 PM to 6:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,379 | 109% | 4,000 | 50% | 8,800 | 38% | 11,600 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 6:45 PM to 7:45 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,330 | 108% | 4,000 | 49% | 8,800 | 37% | 11,600 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 3,692 | 105% | 3,500 | 48% | 7,700 | 36% | 10,150 |
| ![2](/src/mta_od_data/bullets/2.svg) | 3 Av-149 St | 149 St-Hostos | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 2,091 | 105% | 2,000 | 48% | 4,400 | 36% | 5,800 |
| ![D](/src/mta_od_data/bullets/D.svg) | 47-50 Sts-Rockefeller Ctr | 7 Av | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,312 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,746 | 76% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| ![4](/src/mta_od_data/bullets/4.svg) | 125 St | 86 St | 6:00 AM to 7:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,875 | 94% | 2,000 | 43% | 4,400 | 32% | 5,800 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 6:30 PM to 7:30 PM | 6 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 2,528 | 84% | 3,000 | 38% | 6,600 | 29% | 8,700 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | 28 St | 4:00 PM to 5:00 PM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 2,385 | 83% | 2,880 | 43% | 5,600 | 33% | 7,248 |
| ![N](/src/mta_od_data/bullets/N.svg) | Lexington Av/59 St | Queensboro Plaza | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,862 | 79% | 3,600 | 41% | 7,000 | 32% | 9,060 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,633 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | 6:30 PM to 7:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,835 | 81% | 3,500 | 37% | 7,700 | 28% | 10,150 |
| ![3](/src/mta_od_data/bullets/3.svg) | Times Sq-42 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,745 | 92% | 3,000 | 42% | 6,600 | 32% | 8,700 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | Times Sq-42 St | 5:30 PM to 6:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,480 | 83% | 3,000 | 38% | 6,600 | 29% | 8,700 |
| ![R](/src/mta_od_data/bullets/R.svg) | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,893 | 105% | 2,750 | 40% | 7,250 | 29% | 9,825 |
| ![R](/src/mta_od_data/bullets/R.svg) | Times Sq-42 St | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,551 | 93% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 6:15 PM to 7:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,234 | 101% | 6,160 | 38% | 16,240 | 28% | 22,008 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 9:45 AM to 10:45 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 3,517 | 80% | 4,400 | 30% | 11,600 | 22% | 15,720 |
| ![A](/src/mta_od_data/bullets/A.svg) | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,236 | 98% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| ![A](/src/mta_od_data/bullets/A.svg) | 34 St-Penn Station | 42 St-PABT | 7:45 PM to 8:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,192 | 80% | 2,750 | 30% | 7,250 | 22% | 10,125 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,019 | 67% | 3,000 | 31% | 6,600 | 23% | 8,700 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 59 St | 4:00 PM to 5:00 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,923 | 64% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| ![G](/src/mta_od_data/bullets/G.svg) | Nassau Av | Metropolitan Av | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,540 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Hoyt-Schermerhorn Sts | Fulton St | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,313 | 68% | 1,925 | 26% | 5,075 | 19% | 7,088 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | 9:30 AM to 10:30 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,398 | 64% | 2,200 | 24% | 5,800 | 18% | 7,860 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 11:00 PM to 12:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,068 | 61% | 1,760 | 23% | 4,640 | 17% | 6,288 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,853 | 51% | 3,600 | 23% | 7,920 | 18% | 10,440 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 2:45 PM to 3:45 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,293 | 36% | 3,600 | 16% | 7,920 | 12% | 10,440 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 357 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 2:15 PM to 3:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 334 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 859 | 33% | 2,640 | 12% | 6,960 | 9% | 9,432 |
| ![M](/src/mta_od_data/bullets/M.svg) | Central Av | Myrtle Av | 10:45 AM to 11:45 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 637 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 8:15 AM to 9:15 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 93 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 68 | 8% | 825 | 3% | 2,175 | 2% | 3,038 |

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
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,454 | 69% | 9,360 | 35% | 18,200 | 27% | 23,556 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 11:15 AM to 12:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 4,869 | 52% | 9,360 | 27% | 18,200 | 21% | 23,556 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,423 | 92% | 7,000 | 42% | 15,400 | 32% | 20,300 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,743 | 82% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,386 | 97% | 6,600 | 37% | 17,400 | 27% | 23,580 |
| Canarsie | 1 Av | 3 Av | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,689 | 71% | 6,600 | 27% | 17,400 | 20% | 23,580 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,270 | 89% | 7,070 | 40% | 15,650 | 30% | 20,697 |
| Broadway local | 49 St | Times Sq-42 St | 3:45 PM to 4:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,375 | 76% | 7,070 | 34% | 15,650 | 26% | 20,697 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,840 | 111% | 5,239 | 42% | 13,813 | 31% | 18,877 |
| 8 Av local | 50 St | 42 St-PABT | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,041 | 96% | 5,239 | 36% | 13,813 | 27% | 18,877 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,693 | 99% | 5,760 | 51% | 11,200 | 39% | 14,496 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 2:15 PM to 3:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,606 | 85% | 6,600 | 39% | 14,520 | 29% | 19,140 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,711 | 86% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 5,462 | 166% | 3,300 | 63% | 8,700 | 46% | 11,790 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,847 | 176% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,077 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,671 | 67% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,058 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,916 | 98% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,035 | 183% | 2,750 | 69% | 7,250 | 51% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,564 | 166% | 2,750 | 63% | 7,250 | 46% | 9,825 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,009 | 87% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 10:15 AM to 11:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,354 | 75% | 5,789 | 29% | 15,263 | 21% | 21,202 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 4,980 | 65% | 7,620 | 29% | 17,100 | 22% | 23,022 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,487 | 65% | 6,900 | 29% | 15,700 | 21% | 21,210 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 4:15 PM to 5:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 4,861 | 68% | 7,150 | 31% | 15,730 | 23% | 20,735 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:15 AM to 10:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,662 | 85% | 5,500 | 39% | 12,100 | 29% | 15,950 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,803 | 83% | 5,789 | 31% | 15,263 | 23% | 21,202 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,586 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Lexington Av local | 51 St | Grand Central-42 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,633 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| Lexington Av local | Grand Central-42 St | 51 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,953 | 79% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,422 | 63% | 7,000 | 29% | 15,400 | 22% | 20,300 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,291 | 61% | 7,000 | 28% | 15,400 | 21% | 20,300 |
| Queens Blvd local | 36 St | Steinway St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,400 | 73% | 6,050 | 28% | 15,950 | 20% | 21,615 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 2:00 PM to 3:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,022 | 55% | 5,500 | 21% | 14,500 | 15% | 19,650 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,394 | 76% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 10:15 AM to 11:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,224 | 56% | 5,760 | 29% | 11,200 | 22% | 14,496 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,367 | 159% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,254 | 61% | 7,000 | 28% | 15,400 | 21% | 20,300 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,846 | 51% | 7,500 | 23% | 16,500 | 18% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,189 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 10:30 AM to 11:30 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,732 | 55% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| 4 Av express | 36 St | Atlantic Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,013 | 56% | 7,200 | 29% | 14,000 | 22% | 18,120 |
| 4 Av express | Atlantic Av | 36 St | 5:45 PM to 6:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 3,980 | 50% | 7,920 | 26% | 15,400 | 20% | 19,932 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,761 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,545 | 129% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 10:15 AM to 11:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,531 | 128% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,318 | 121% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,495 | 50% | 7,000 | 23% | 15,400 | 17% | 20,300 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,999 | 43% | 7,000 | 19% | 15,400 | 15% | 20,300 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,486 | 127% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,039 | 110% | 2,750 | 42% | 7,250 | 31% | 9,825 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 3:45 PM to 4:45 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,449 | 80% | 4,320 | 41% | 8,400 | 32% | 10,872 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 1:15 PM to 2:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,373 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,316 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 1:00 PM to 2:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,229 | 56% | 5,760 | 29% | 11,200 | 22% | 14,496 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,309 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,746 | 76% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 1:45 PM to 2:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,306 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,862 | 41% | 7,000 | 19% | 15,400 | 14% | 20,300 |
| Brighton local | Prospect Park | Parkside Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,285 | 57% | 5,760 | 29% | 11,200 | 23% | 14,496 |
| Brighton local | Parkside Av | Prospect Park | 9:30 AM to 10:30 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,382 | 47% | 5,040 | 24% | 9,800 | 19% | 12,684 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,271 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,232 | 46% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,213 | 56% | 5,760 | 29% | 11,200 | 22% | 14,496 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,027 | 53% | 5,760 | 27% | 11,200 | 21% | 14,496 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,170 | 45% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 1:45 PM to 2:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,813 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,859 | 41% | 7,000 | 19% | 15,400 | 14% | 20,300 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,799 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Culver local | Carroll St | Bergen St | 12:30 PM to 1:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,854 | 58% | 4,950 | 22% | 13,050 | 16% | 17,925 |
| Culver local | Bergen St | Carroll St | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,793 | 53% | 5,225 | 20% | 13,775 | 15% | 18,878 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,586 | 72% | 3,600 | 37% | 7,000 | 29% | 9,060 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,233 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 14.0 | 2,464 | 40% | 6,160 | 15% | 16,240 | 11% | 22,008 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 10:30 AM to 11:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 2,185 | 38% | 5,720 | 14% | 15,080 | 11% | 20,436 |
| 4 Av local | Atlantic Av | Union St | 6:45 PM to 7:45 PM | 6 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 2,429 | 74% | 3,300 | 28% | 8,700 | 21% | 11,790 |
| 4 Av local | Union St | Atlantic Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,910 | 69% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,403 | 73% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 10:15 AM to 11:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,203 | 67% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,396 | 34% | 7,000 | 16% | 15,400 | 12% | 20,300 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,347 | 34% | 7,000 | 15% | 15,400 | 12% | 20,300 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,262 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 2:45 PM to 3:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,097 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:30 PM to 5:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,260 | 52% | 4,320 | 27% | 8,400 | 21% | 10,872 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 11:00 AM to 12:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,917 | 44% | 4,320 | 23% | 8,400 | 18% | 10,872 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,257 | 56% | 4,000 | 26% | 8,800 | 19% | 11,600 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 1:30 PM to 2:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,838 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,158 | 50% | 4,320 | 26% | 8,400 | 20% | 10,872 |
| Concourse local | 155 St | 145 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,902 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Jamaica local | Marcy Av | Hewes St | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 2,145 | 37% | 5,720 | 14% | 15,080 | 10% | 20,436 |
| Jamaica local | Hewes St | Marcy Av | 10:30 AM to 11:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 1,896 | 36% | 5,280 | 14% | 13,920 | 10% | 18,864 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:15 PM to 6:15 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 2,078 | 31% | 6,600 | 14% | 14,520 | 11% | 19,140 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 3:45 PM to 4:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 1,716 | 26% | 6,600 | 12% | 14,520 | 9% | 19,140 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,072 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,523 | 30% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,018 | 81% | 2,489 | 31% | 6,563 | 22% | 9,052 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,961 | 79% | 2,489 | 30% | 6,563 | 22% | 9,052 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:30 AM to 8:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,976 | 79% | 2,500 | 36% | 5,500 | 27% | 7,250 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,839 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 6:00 PM to 7:00 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,974 | 66% | 3,000 | 30% | 6,600 | 23% | 8,700 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,905 | 48% | 4,000 | 22% | 8,800 | 16% | 11,600 |
| Nassau St | Bowery | Delancey St-Essex St | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,966 | 56% | 3,520 | 21% | 9,280 | 16% | 12,576 |
| Nassau St | Bowery | Canal St | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,562 | 44% | 3,520 | 17% | 9,280 | 12% | 12,576 |
| Nostrand Av | President St | Sterling St | 6:15 PM to 7:15 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,926 | 64% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| Nostrand Av | Sterling St | President St | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,801 | 45% | 4,000 | 20% | 8,800 | 16% | 11,600 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 1,892 | 44% | 4,320 | 23% | 8,400 | 17% | 10,872 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,681 | 47% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,863 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,661 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,853 | 51% | 3,600 | 23% | 7,920 | 18% | 10,440 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 2:45 PM to 3:45 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,293 | 36% | 3,600 | 16% | 7,920 | 12% | 10,440 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:30 PM to 7:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,824 | 47% | 3,850 | 18% | 10,150 | 13% | 14,175 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,684 | 51% | 3,300 | 19% | 8,700 | 14% | 12,150 |
| Eastern Pkwy express | Borough Hall | Nevins St | 5:45 PM to 6:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,808 | 45% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Eastern Pkwy express | Nevins St | Borough Hall | 10:30 AM to 11:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,604 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,790 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,759 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,779 | 65% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 10:15 AM to 11:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,448 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,726 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 8:45 AM to 9:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,007 | 29% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,622 | 59% | 2,750 | 22% | 7,250 | 17% | 9,825 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 10:30 AM to 11:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,356 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,549 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Pelham local | Brook Av | 3 Av-138 St | 8:45 AM to 9:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 938 | 27% | 3,500 | 12% | 7,700 | 9% | 10,150 |
| Crosstown | Nassau Av | Metropolitan Av | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,540 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,478 | 67% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 2:15 PM to 3:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,461 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,351 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,192 | 54% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 961 | 44% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 7:00 PM to 8:00 PM | 6 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 1,142 | 35% | 3,300 | 13% | 8,700 | 10% | 11,790 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,060 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 12:45 PM to 1:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,137 | 30% | 3,850 | 11% | 10,150 | 8% | 14,175 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,117 | 34% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:45 PM to 5:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,104 | 31% | 3,520 | 12% | 9,280 | 9% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:30 AM to 8:30 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,039 | 47% | 2,200 | 18% | 5,800 | 13% | 7,860 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 6:15 PM to 7:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 819 | 23% | 3,500 | 11% | 7,700 | 8% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 1:15 PM to 2:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 789 | 23% | 3,500 | 10% | 7,700 | 8% | 10,150 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 3:45 PM to 4:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 766 | 22% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 4:45 PM to 5:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 702 | 23% | 3,080 | 9% | 8,120 | 6% | 11,004 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 714 | 20% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Myrtle Av | Central Av | Myrtle Av | 10:45 AM to 11:45 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 637 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 2:00 PM to 3:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 706 | 12% | 5,760 | 6% | 11,200 | 5% | 14,496 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 699 | 12% | 5,760 | 6% | 11,200 | 5% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 588 | 36% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 415 | 25% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 459 | 17% | 2,750 | 6% | 7,250 | 5% | 9,825 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 10:00 AM to 11:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 349 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 2:15 PM to 3:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 453 | 14% | 3,300 | 5% | 8,700 | 4% | 11,790 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 295 | 9% | 3,300 | 3% | 8,700 | 3% | 11,790 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 450 | 9% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 9:15 AM to 10:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 352 | 9% | 4,000 | 4% | 8,800 | 3% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:00 AM to 9:00 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 435 | 15% | 3,000 | 7% | 6,600 | 5% | 8,700 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 389 | 10% | 4,000 | 4% | 8,800 | 3% | 11,600 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 401 | 7% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 10:45 AM to 11:45 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 300 | 6% | 5,040 | 3% | 9,800 | 2% | 12,684 |
| Dyre Av | E 180 St | Morris Park | 3:45 PM to 4:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 390 | 11% | 3,500 | 5% | 7,700 | 4% | 10,150 |
| Dyre Av | Morris Park | E 180 St | 10:15 AM to 11:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 302 | 9% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 357 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 2:15 PM to 3:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 334 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 234 | 9% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 116 | 4% | 2,750 | 2% | 7,250 | 1% | 9,825 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:45 PM to 5:45 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 218 | 5% | 4,320 | 3% | 8,400 | 2% | 10,872 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 12:30 PM to 1:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 184 | 5% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 8:15 AM to 9:15 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 93 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 68 | 8% | 825 | 3% | 2,175 | 2% | 3,038 |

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
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,035 | 183% | 2,750 | 69% | 7,250 | 51% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,564 | 166% | 2,750 | 63% | 7,250 | 46% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,906 | 178% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,847 | 176% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,367 | 159% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,930 | 119% | 3,300 | 54% | 7,260 | 41% | 9,570 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,701 | 95% | 4,950 | 43% | 10,890 | 33% | 14,355 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,296 | 105% | 5,040 | 54% | 9,800 | 42% | 12,684 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 2:15 PM to 3:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,476 | 140% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,840 | 111% | 5,239 | 42% | 13,813 | 31% | 18,877 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,761 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,545 | 129% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:30 PM to 6:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,379 | 109% | 4,000 | 50% | 8,800 | 38% | 11,600 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 6:45 PM to 7:45 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,330 | 108% | 4,000 | 49% | 8,800 | 37% | 11,600 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 10:15 AM to 11:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,531 | 128% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,318 | 121% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 8:45 AM to 9:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 2,814 | 128% | 2,200 | 49% | 5,800 | 36% | 7,860 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,039 | 110% | 2,750 | 42% | 7,250 | 31% | 9,825 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 2,091 | 105% | 2,000 | 48% | 4,400 | 36% | 5,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 11:45 PM to 12:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,276 | 64% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,312 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 1:15 PM to 2:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,373 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,309 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,746 | 76% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 10:45 PM to 11:45 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,333 | 101% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 1:30 PM to 2:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,135 | 94% | 4,400 | 43% | 9,680 | 32% | 12,760 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,909 | 95% | 2,000 | 43% | 4,400 | 33% | 5,800 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 11:45 PM to 12:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,217 | 61% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| Lexington Av express | 125 St | 86 St | 6:00 AM to 7:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,875 | 94% | 2,000 | 43% | 4,400 | 32% | 5,800 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 7:00 PM to 8:00 PM | 6 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,112 | 69% | 6,000 | 31% | 13,200 | 24% | 17,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 6:30 PM to 7:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,738 | 93% | 4,000 | 42% | 8,800 | 32% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 8:45 AM to 9:45 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 2,024 | 67% | 3,000 | 31% | 6,600 | 23% | 8,700 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 6,065 | 93% | 6,500 | 42% | 14,300 | 32% | 18,850 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,508 | 85% | 6,500 | 39% | 14,300 | 29% | 18,850 |
| Lexington Av local | 51 St | Grand Central-42 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,633 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| Lexington Av local | Grand Central-42 St | 51 St | 6:30 PM to 7:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,835 | 81% | 3,500 | 37% | 7,700 | 28% | 10,150 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,849 | 92% | 2,000 | 42% | 4,400 | 32% | 5,800 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 12:00 AM to 1:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 869 | 58% | 1,500 | 26% | 3,300 | 20% | 4,350 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 6:30 AM to 7:30 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,774 | 89% | 2,000 | 40% | 4,400 | 31% | 5,800 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 8:00 AM to 9:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 981 | 49% | 2,000 | 22% | 4,400 | 17% | 5,800 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,726 | 90% | 6,350 | 40% | 14,250 | 30% | 18,885 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,727 | 84% | 5,630 | 37% | 12,850 | 28% | 17,073 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,907 | 78% | 5,040 | 40% | 9,800 | 31% | 12,684 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,979 | 69% | 4,320 | 35% | 8,400 | 27% | 10,872 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 6:00 AM to 7:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,715 | 86% | 2,000 | 39% | 4,400 | 30% | 5,800 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 7:30 PM to 8:30 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,482 | 59% | 2,500 | 27% | 5,500 | 20% | 7,250 |
| Canarsie | 14 St-Union Sq | 3 Av | 6:15 PM to 7:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,234 | 101% | 6,160 | 38% | 16,240 | 28% | 22,008 |
| Canarsie | 1 Av | 3 Av | 9:45 AM to 10:45 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 3,517 | 80% | 4,400 | 30% | 11,600 | 22% | 15,720 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,236 | 98% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 7:45 PM to 8:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,192 | 80% | 2,750 | 30% | 7,250 | 22% | 10,125 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,586 | 72% | 3,600 | 37% | 7,000 | 29% | 9,060 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,233 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,454 | 69% | 9,360 | 35% | 18,200 | 27% | 23,556 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 4,763 | 60% | 7,920 | 31% | 15,400 | 24% | 19,932 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Culver local | Bergen St | Jay St-MetroTech | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,417 | 88% | 2,750 | 33% | 7,250 | 25% | 9,825 |
| Culver local | Jay St-MetroTech | Bergen St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,024 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,383 | 87% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| 4 Av local | Union St | Atlantic Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,910 | 69% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,009 | 87% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 10:15 AM to 11:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,354 | 75% | 5,789 | 29% | 15,263 | 21% | 21,202 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,262 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 2:45 PM to 3:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,097 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,339 | 85% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 2,764 | 84% | 3,300 | 32% | 8,700 | 23% | 11,790 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 6:15 PM to 7:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,759 | 70% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 10:30 AM to 11:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,567 | 63% | 2,500 | 28% | 5,500 | 22% | 7,250 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 6:00 PM to 7:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 4,170 | 70% | 6,000 | 32% | 13,200 | 24% | 17,400 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 7:30 AM to 8:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,387 | 69% | 2,000 | 32% | 4,400 | 24% | 5,800 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,803 | 83% | 5,789 | 31% | 15,263 | 23% | 21,202 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,586 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,018 | 81% | 2,489 | 31% | 6,563 | 22% | 9,052 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,961 | 79% | 2,489 | 30% | 6,563 | 22% | 9,052 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,971 | 59% | 5,040 | 30% | 9,800 | 23% | 12,684 |
| Brighton local | Parkside Av | Prospect Park | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,050 | 47% | 4,320 | 24% | 8,400 | 19% | 10,872 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,316 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 1:30 PM to 2:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,872 | 57% | 5,040 | 29% | 9,800 | 23% | 12,684 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,267 | 65% | 3,500 | 29% | 7,700 | 22% | 10,150 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 8:30 AM to 9:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,761 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Nostrand Av | President St | Sterling St | 6:15 PM to 7:15 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,926 | 64% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| Nostrand Av | Sterling St | President St | 10:30 AM to 11:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,491 | 60% | 2,500 | 27% | 5,500 | 21% | 7,250 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 7:30 AM to 8:30 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,599 | 64% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 7:45 AM to 8:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,214 | 61% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 7:30 AM to 8:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,270 | 63% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:45 PM to 6:45 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 2,896 | 53% | 5,500 | 24% | 12,100 | 18% | 15,950 |
| 4 Av express | 36 St | Atlantic Av | 9:30 AM to 10:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 4 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,632 | 56% | 6,480 | 29% | 12,600 | 22% | 16,308 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,664 | 51% | 7,200 | 26% | 14,000 | 20% | 18,120 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 10:30 AM to 11:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,415 | 56% | 4,320 | 29% | 8,400 | 22% | 10,872 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,725 | 54% | 5,040 | 28% | 9,800 | 21% | 12,684 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 7:15 AM to 8:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,262 | 63% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 6:00 PM to 7:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,998 | 55% | 5,500 | 25% | 12,100 | 19% | 15,950 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,403 | 73% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 10:15 AM to 11:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,203 | 67% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Concourse local | 145 St | 155 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,928 | 54% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| Concourse local | 155 St | 145 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,902 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,925 | 53% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,806 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,863 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,661 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| Crosstown | Nassau Av | Metropolitan Av | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,540 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,313 | 68% | 1,925 | 26% | 5,075 | 19% | 7,088 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,790 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,759 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,779 | 65% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 10:15 AM to 11:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,448 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:45 PM to 7:45 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,337 | 53% | 2,500 | 24% | 5,500 | 18% | 7,250 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 6:00 AM to 7:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 669 | 45% | 1,500 | 20% | 3,300 | 15% | 4,350 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,681 | 47% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Sea Beach | 59 St | 8 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,636 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,853 | 51% | 3,600 | 23% | 7,920 | 18% | 10,440 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 2:45 PM to 3:45 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,293 | 36% | 3,600 | 16% | 7,920 | 12% | 10,440 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 6:45 AM to 7:45 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,009 | 61% | 1,650 | 23% | 4,350 | 17% | 5,895 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,351 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,622 | 59% | 2,750 | 22% | 7,250 | 17% | 9,825 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 10:30 AM to 11:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,356 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Nassau St | Delancey St-Essex St | Bowery | 2:00 PM to 3:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,498 | 57% | 2,640 | 22% | 6,960 | 16% | 9,432 |
| Nassau St | Canal St | Bowery | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,740 | 57% | 3,080 | 21% | 8,120 | 16% | 11,004 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 971 | 55% | 1,760 | 21% | 4,640 | 15% | 6,288 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 7:15 AM to 8:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,142 | 52% | 2,200 | 20% | 5,800 | 15% | 7,860 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,192 | 54% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 961 | 44% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 11:15 PM to 12:15 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 1,082 | 43% | 2,500 | 20% | 5,500 | 15% | 7,250 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 811 | 41% | 2,000 | 18% | 4,400 | 14% | 5,800 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,684 | 51% | 3,300 | 19% | 8,700 | 14% | 12,150 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,677 | 51% | 3,300 | 19% | 8,700 | 14% | 12,150 |
| Jamaica local | Lorimer St | Hewes St | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 898 | 51% | 1,760 | 19% | 4,640 | 14% | 6,288 |
| Jamaica local | Marcy Av | Hewes St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 893 | 51% | 1,760 | 19% | 4,640 | 14% | 6,288 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,072 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 9:45 AM to 10:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 1,362 | 39% | 3,500 | 18% | 7,700 | 13% | 10,150 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 2:45 PM to 3:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 1,767 | 40% | 4,400 | 18% | 9,680 | 14% | 12,760 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 1:15 PM to 2:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 1,644 | 37% | 4,400 | 17% | 9,680 | 13% | 12,760 |
| Pelham local | 3 Av-138 St | Brook Av | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 798 | 40% | 2,000 | 18% | 4,400 | 14% | 5,800 |
| Pelham local | Brook Av | 3 Av-138 St | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 767 | 38% | 2,000 | 17% | 4,400 | 13% | 5,800 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 838 | 48% | 1,760 | 18% | 4,640 | 13% | 6,288 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 3:30 PM to 4:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,049 | 34% | 3,080 | 13% | 8,120 | 10% | 11,004 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 357 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 2:15 PM to 3:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 334 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,115 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,060 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 994 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,117 | 34% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 588 | 36% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 415 | 25% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 579 | 29% | 2,000 | 13% | 4,400 | 10% | 5,800 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 5:30 PM to 6:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 791 | 26% | 3,000 | 12% | 6,600 | 9% | 8,700 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 8:30 AM to 9:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 516 | 29% | 1,760 | 11% | 4,640 | 8% | 6,288 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 675 | 26% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 6:00 PM to 7:00 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 672 | 25% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Myrtle Av | Central Av | Myrtle Av | 10:45 AM to 11:45 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 637 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 340 | 17% | 2,000 | 8% | 4,400 | 6% | 5,800 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 8:45 AM to 9:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 242 | 12% | 2,000 | 5% | 4,400 | 4% | 5,800 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 11:00 AM to 12:00 PM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 545 | 13% | 4,320 | 6% | 8,400 | 5% | 10,872 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 625 | 12% | 5,040 | 6% | 9,800 | 5% | 12,684 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 459 | 17% | 2,750 | 6% | 7,250 | 5% | 9,825 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 10:00 AM to 11:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 349 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Dyre Av | E 180 St | Morris Park | 4:45 PM to 5:45 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 333 | 13% | 2,500 | 6% | 5,500 | 5% | 7,250 |
| Dyre Av | Morris Park | E 180 St | 6:30 AM to 7:30 AM | 3 ![5](/src/mta_od_data/bullets/5.svg) | 3.0 | 180 | 12% | 1,500 | 5% | 3,300 | 4% | 4,350 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:45 AM to 8:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 338 | 15% | 2,200 | 6% | 5,800 | 4% | 7,860 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 259 | 9% | 2,750 | 4% | 7,250 | 3% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 6:15 AM to 7:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 254 | 13% | 2,000 | 6% | 4,400 | 4% | 5,800 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 7:45 AM to 8:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 201 | 10% | 2,000 | 5% | 4,400 | 3% | 5,800 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 8:15 AM to 9:15 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 93 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 68 | 8% | 825 | 3% | 2,175 | 2% | 3,038 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 8:30 AM to 9:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 298 | 8% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 2:15 PM to 3:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 351 | 7% | 5,040 | 4% | 9,800 | 3% | 12,684 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 234 | 9% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 116 | 4% | 2,750 | 2% | 7,250 | 1% | 9,825 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 199 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 12:30 PM to 1:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 184 | 5% | 3,600 | 3% | 7,000 | 2% | 9,060 |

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
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,454 | 69% | 9,360 | 35% | 18,200 | 27% | 23,556 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,423 | 92% | 7,000 | 42% | 15,400 | 32% | 20,300 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,386 | 97% | 6,600 | 37% | 17,400 | 27% | 23,580 |
| Canarsie | 3 Av | 1 Av | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,345 | 96% | 6,600 | 36% | 17,400 | 27% | 23,580 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,270 | 89% | 7,070 | 40% | 15,650 | 30% | 20,697 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,020 | 86% | 7,000 | 39% | 15,400 | 30% | 20,300 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,914 | 84% | 7,000 | 38% | 15,400 | 29% | 20,300 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,840 | 111% | 5,239 | 42% | 13,813 | 31% | 18,877 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 6:15 PM to 7:15 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 5,806 | 101% | 5,737 | 38% | 15,126 | 28% | 20,688 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,750 | 87% | 6,600 | 33% | 17,400 | 24% | 23,580 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,743 | 82% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,693 | 99% | 5,760 | 51% | 11,200 | 39% | 14,496 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,674 | 81% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,667 | 81% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,606 | 85% | 6,600 | 39% | 14,520 | 29% | 19,140 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 5,462 | 166% | 3,300 | 63% | 8,700 | 46% | 11,790 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,376 | 85% | 6,350 | 38% | 14,250 | 28% | 18,885 |
| Broadway local | 49 St | Times Sq-42 St | 3:45 PM to 4:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,375 | 76% | 7,070 | 34% | 15,650 | 26% | 20,697 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,308 | 75% | 7,070 | 34% | 15,650 | 26% | 20,697 |
| Broadway local | 23 St | 28 St | 4:00 PM to 5:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,194 | 73% | 7,070 | 33% | 15,650 | 25% | 20,697 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 4:30 PM to 5:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,141 | 78% | 6,600 | 35% | 14,520 | 27% | 19,140 |
| Canarsie | Bedford Av | Lorimer St | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,109 | 77% | 6,600 | 29% | 17,400 | 22% | 23,580 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,077 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,058 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| 8 Av local | 50 St | 42 St-PABT | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,041 | 96% | 5,239 | 36% | 13,813 | 27% | 18,877 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,035 | 183% | 2,750 | 69% | 7,250 | 51% | 9,825 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,028 | 87% | 5,760 | 45% | 11,200 | 35% | 14,496 |
| Broadway express | 14 St-Union Sq | Canal St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,025 | 87% | 5,760 | 45% | 11,200 | 35% | 14,496 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,009 | 87% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 4,980 | 65% | 7,620 | 29% | 17,100 | 22% | 23,022 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,916 | 98% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Broadway-7 Av express | 14 St | Chambers St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,915 | 70% | 7,000 | 32% | 15,400 | 24% | 20,300 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,906 | 178% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 11:15 AM to 12:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 4,869 | 52% | 9,360 | 27% | 18,200 | 21% | 23,556 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 4:15 PM to 5:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 4,861 | 68% | 7,150 | 31% | 15,730 | 23% | 20,735 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,847 | 176% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| Broadway-7 Av express | 96 St | 72 St | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,840 | 69% | 7,000 | 31% | 15,400 | 24% | 20,300 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:30 PM to 5:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,811 | 73% | 6,600 | 33% | 14,520 | 25% | 19,140 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,803 | 83% | 5,789 | 31% | 15,263 | 23% | 21,202 |
| 6 Av local | 34 St-Herald Sq | 23 St | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,774 | 174% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Broadway local | 14 St-Union Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,771 | 75% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,753 | 91% | 5,239 | 34% | 13,813 | 25% | 18,877 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,711 | 86% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| Broadway local | 34 St-Herald Sq | 28 St | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,708 | 67% | 7,070 | 30% | 15,650 | 23% | 20,697 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,701 | 74% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Canarsie | 1 Av | 3 Av | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,689 | 71% | 6,600 | 27% | 17,400 | 20% | 23,580 |
| Broadway local | 23 St | 14 St-Union Sq | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,682 | 66% | 7,070 | 30% | 15,650 | 23% | 20,697 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,679 | 94% | 5,000 | 43% | 11,000 | 32% | 14,500 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,677 | 94% | 5,000 | 43% | 11,000 | 32% | 14,500 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,671 | 67% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:15 AM to 10:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,662 | 85% | 5,500 | 39% | 12,100 | 29% | 15,950 |
| Lexington Av express | Grand Central-42 St | 59 St | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,641 | 66% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Canarsie | 3 Av | 14 St-Union Sq | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,639 | 70% | 6,600 | 27% | 17,400 | 20% | 23,580 |
| Lexington Av local | 51 St | Grand Central-42 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,633 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| Canarsie | Lorimer St | Graham Av | 5:45 PM to 6:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,632 | 70% | 6,600 | 27% | 17,400 | 20% | 23,580 |
| 8 Av local | 14 St | 23 St | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,626 | 88% | 5,239 | 33% | 13,813 | 25% | 18,877 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,605 | 88% | 5,239 | 33% | 13,813 | 24% | 18,877 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,586 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,564 | 166% | 2,750 | 63% | 7,250 | 46% | 9,825 |
| Broadway-7 Av express | 72 St | 96 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,564 | 65% | 7,000 | 30% | 15,400 | 22% | 20,300 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,540 | 78% | 5,789 | 30% | 15,263 | 21% | 21,202 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,539 | 165% | 2,750 | 63% | 7,250 | 46% | 9,825 |
| 6 Av local | 23 St | 14 St | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,534 | 165% | 2,750 | 63% | 7,250 | 46% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Broadway local | 57 St-7 Av | 49 St | 1:45 PM to 2:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,508 | 64% | 7,070 | 29% | 15,650 | 22% | 20,697 |
| Canarsie | Bedford Av | 1 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,504 | 68% | 6,600 | 26% | 17,400 | 19% | 23,580 |
| Broadway-7 Av express | Chambers St | 14 St | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,490 | 64% | 7,000 | 29% | 15,400 | 22% | 20,300 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,487 | 65% | 6,900 | 29% | 15,700 | 21% | 21,210 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,487 | 78% | 5,789 | 29% | 15,263 | 21% | 21,202 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,482 | 68% | 6,600 | 26% | 17,400 | 19% | 23,580 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,465 | 162% | 2,750 | 62% | 7,250 | 45% | 9,825 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,422 | 63% | 7,000 | 29% | 15,400 | 22% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,416 | 80% | 5,500 | 36% | 12,100 | 28% | 15,950 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,415 | 63% | 7,000 | 29% | 15,400 | 22% | 20,300 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 1:15 PM to 2:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,408 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,406 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Queens Blvd local | 36 St | Steinway St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,400 | 73% | 6,050 | 28% | 15,950 | 20% | 21,615 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:15 PM to 11:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 4,399 | 73% | 6,050 | 28% | 15,950 | 20% | 21,615 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,394 | 76% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 9:15 AM to 10:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,393 | 80% | 5,500 | 36% | 12,100 | 28% | 15,950 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 11:00 AM to 12:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,374 | 76% | 5,789 | 29% | 15,263 | 21% | 21,202 |
| Lexington Av local | 33 St | 28 St | 12:00 PM to 1:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,369 | 87% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Broadway local | 28 St | 23 St | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,368 | 69% | 6,350 | 31% | 14,250 | 23% | 18,885 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,367 | 159% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 10:15 AM to 11:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,354 | 75% | 5,789 | 29% | 15,263 | 21% | 21,202 |
| Broadway-7 Av local | 72 St | 79 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,354 | 87% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,352 | 69% | 6,350 | 31% | 14,250 | 23% | 18,885 |
| 53 St | 7 Av | 5 Av/53 St | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,347 | 158% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,346 | 75% | 5,789 | 28% | 15,263 | 20% | 21,202 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 1:15 PM to 2:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,335 | 87% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Lexington Av local | Grand Central-42 St | 33 St | 12:00 PM to 1:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,332 | 87% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 5:30 PM to 6:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,329 | 62% | 7,000 | 28% | 15,400 | 21% | 20,300 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,323 | 68% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| Lexington Av local | 28 St | 23 St-Baruch College | 12:00 PM to 1:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,322 | 86% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Queens Blvd local | Steinway St | 46 St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,312 | 71% | 6,050 | 27% | 15,950 | 20% | 21,615 |
| Canarsie | Graham Av | Grand St | 5:45 PM to 6:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,301 | 65% | 6,600 | 25% | 17,400 | 18% | 23,580 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 5:30 PM to 6:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,294 | 65% | 6,600 | 30% | 14,520 | 22% | 19,140 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,291 | 61% | 7,000 | 28% | 15,400 | 21% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 4:00 PM to 5:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 4,281 | 60% | 7,150 | 27% | 15,730 | 21% | 20,735 |
| Lexington Av express | 59 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,276 | 61% | 7,000 | 28% | 15,400 | 21% | 20,300 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,254 | 61% | 7,000 | 28% | 15,400 | 21% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,246 | 77% | 5,500 | 35% | 12,100 | 27% | 15,950 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,241 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,225 | 77% | 5,500 | 35% | 12,100 | 26% | 15,950 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,223 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 5:30 PM to 6:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,209 | 64% | 6,600 | 29% | 14,520 | 22% | 19,140 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,201 | 153% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,193 | 152% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 8 Av local | 34 St-Penn Station | 23 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,191 | 80% | 5,239 | 30% | 13,813 | 22% | 18,877 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,189 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:15 PM to 6:15 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,171 | 63% | 6,600 | 29% | 14,520 | 22% | 19,140 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,165 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Queens Blvd local | 46 St | Northern Blvd | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,162 | 76% | 5,500 | 29% | 14,500 | 21% | 19,650 |
| Broadway-7 Av local | 79 St | 86 St | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,156 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Canarsie | Grand St | Montrose Av | 6:15 PM to 7:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 4,143 | 67% | 6,160 | 26% | 16,240 | 19% | 22,008 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,134 | 150% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 10:30 AM to 11:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,132 | 65% | 6,350 | 29% | 14,250 | 22% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 5:15 PM to 6:15 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,107 | 62% | 6,600 | 28% | 14,520 | 21% | 19,140 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 4:45 PM to 5:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,103 | 62% | 6,600 | 28% | 14,520 | 21% | 19,140 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,103 | 149% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,079 | 58% | 7,000 | 26% | 15,400 | 20% | 20,300 |
| Queens Blvd local | Northern Blvd | 65 St | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,063 | 74% | 5,500 | 28% | 14,500 | 21% | 19,650 |
| 8 Av local | 23 St | 14 St | 4:30 PM to 5:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,047 | 77% | 5,239 | 29% | 13,813 | 21% | 18,877 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,046 | 64% | 6,350 | 28% | 14,250 | 21% | 18,885 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 1:30 PM to 2:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,040 | 64% | 6,350 | 28% | 14,250 | 21% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 8:45 AM to 9:45 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,032 | 67% | 6,050 | 30% | 13,310 | 23% | 17,545 |
| 4 Av express | 36 St | Atlantic Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,013 | 56% | 7,200 | 29% | 14,000 | 22% | 18,120 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,011 | 63% | 6,350 | 28% | 14,250 | 21% | 18,885 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,990 | 57% | 7,000 | 26% | 15,400 | 20% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 3,986 | 72% | 5,500 | 33% | 12,100 | 25% | 15,950 |
| Canarsie | Lorimer St | Bedford Av | 12:45 PM to 1:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,986 | 60% | 6,600 | 23% | 17,400 | 17% | 23,580 |
| 4 Av express | Atlantic Av | 36 St | 5:45 PM to 6:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 3,980 | 50% | 7,920 | 26% | 15,400 | 20% | 19,932 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 1:15 PM to 2:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,975 | 80% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| Lexington Av local | Grand Central-42 St | 51 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,953 | 79% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,940 | 56% | 7,000 | 26% | 15,400 | 19% | 20,300 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,929 | 79% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| Canarsie | Montrose Av | Morgan Av | 6:30 PM to 7:30 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,928 | 64% | 6,160 | 24% | 16,240 | 18% | 22,008 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 3,925 | 71% | 5,500 | 32% | 12,100 | 25% | 15,950 |
| Canarsie | 14 St-Union Sq | 6 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,910 | 59% | 6,600 | 22% | 17,400 | 17% | 23,580 |
| Lexington Av local | 28 St | 33 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,906 | 78% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,899 | 61% | 6,350 | 27% | 14,250 | 21% | 18,885 |
| 6 Av local | 23 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,892 | 142% | 2,750 | 54% | 7,250 | 40% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 10:00 PM to 11:00 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,888 | 101% | 3,850 | 46% | 8,470 | 35% | 11,165 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,887 | 67% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 3,884 | 71% | 5,500 | 32% | 12,100 | 24% | 15,950 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 9:15 AM to 10:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 3,881 | 71% | 5,500 | 32% | 12,100 | 24% | 15,950 |
| Lexington Av local | 33 St | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,878 | 78% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Lexington Av local | 23 St-Baruch College | 28 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,864 | 77% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Broadway local | Prince St | 8 St-NYU | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 3,862 | 55% | 7,070 | 25% | 15,650 | 19% | 20,697 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,846 | 51% | 7,500 | 23% | 16,500 | 18% | 21,750 |
| Lexington Av local | 68 St-Hunter College | 59 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,845 | 77% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 3,812 | 58% | 6,600 | 26% | 14,520 | 20% | 19,140 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 2:15 PM to 3:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 4:30 PM to 5:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,792 | 72% | 5,239 | 27% | 13,813 | 20% | 18,877 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 8:30 AM to 9:30 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 3,783 | 63% | 6,050 | 28% | 13,310 | 22% | 17,545 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,778 | 76% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,761 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Broadway-7 Av local | 79 St | 72 St | 2:00 PM to 3:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,758 | 75% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,752 | 68% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| Broadway-7 Av local | 86 St | 96 St | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,748 | 75% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 6:15 PM to 7:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 3,741 | 113% | 3,300 | 43% | 8,700 | 32% | 11,790 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Lexington Av express | 86 St | 59 St | 2:00 PM to 3:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,725 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 10:30 AM to 11:30 AM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 3,716 | 75% | 4,950 | 34% | 10,890 | 26% | 14,355 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,674 | 134% | 2,750 | 51% | 7,250 | 37% | 9,825 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,655 | 63% | 5,760 | 33% | 11,200 | 25% | 14,496 |
| 6 Av local | 14 St | 23 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,627 | 132% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 12:30 PM to 1:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,615 | 52% | 7,000 | 23% | 15,400 | 18% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 4:45 PM to 5:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 3,610 | 55% | 6,600 | 25% | 14,520 | 19% | 19,140 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 4:45 PM to 5:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 3,610 | 55% | 6,600 | 25% | 14,520 | 19% | 19,140 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 10:15 AM to 11:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,604 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Canarsie | Graham Av | Lorimer St | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,597 | 54% | 6,600 | 21% | 17,400 | 15% | 23,580 |
| Broadway express | Canal St | 14 St-Union Sq | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,587 | 62% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Canarsie | Morgan Av | Jefferson St | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,570 | 54% | 6,600 | 21% | 17,400 | 15% | 23,580 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,562 | 62% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 8:30 AM to 9:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 3,548 | 65% | 5,500 | 29% | 12,100 | 22% | 15,950 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,545 | 129% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,537 | 61% | 5,760 | 32% | 11,200 | 24% | 14,496 |
| Flushing local | 61 St-Woodside | 69 St | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,536 | 92% | 3,850 | 42% | 8,470 | 32% | 11,165 |
| Flushing local | 69 St | 74 St-Broadway | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,536 | 92% | 3,850 | 42% | 8,470 | 32% | 11,165 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,535 | 71% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 10:15 AM to 11:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,531 | 128% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,519 | 78% | 4,500 | 36% | 9,900 | 27% | 13,050 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,495 | 50% | 7,000 | 23% | 15,400 | 17% | 20,300 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,495 | 127% | 2,750 | 48% | 7,250 | 36% | 9,825 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,495 | 61% | 5,760 | 31% | 11,200 | 24% | 14,496 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,486 | 127% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| Lexington Av express | 86 St | 125 St | 5:30 PM to 6:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,485 | 46% | 7,500 | 21% | 16,500 | 16% | 21,750 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,476 | 140% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,450 | 125% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 3:45 PM to 4:45 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,449 | 80% | 4,320 | 41% | 8,400 | 32% | 10,872 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,430 | 125% | 2,750 | 47% | 7,250 | 35% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,422 | 124% | 2,750 | 47% | 7,250 | 35% | 9,825 |
| Canarsie | Grand St | Graham Av | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,412 | 52% | 6,600 | 20% | 17,400 | 14% | 23,580 |
| Lexington Av local | 59 St | 68 St-Hunter College | 1:15 PM to 2:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,402 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,397 | 49% | 7,000 | 22% | 15,400 | 17% | 20,300 |
| Broadway-7 Av local | 23 St | 28 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,394 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,386 | 65% | 5,239 | 25% | 13,813 | 18% | 18,877 |
| Lexington Av local | 51 St | 59 St | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,383 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,378 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 12:15 PM to 1:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,374 | 67% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Canarsie | Jefferson St | DeKalb Av | 6:30 PM to 7:30 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,370 | 55% | 6,160 | 21% | 16,240 | 15% | 22,008 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,367 | 122% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| 53 St | Queens Plaza | Court Sq-23 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,363 | 122% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| Broadway local | 8 St-NYU | Prince St | 3:30 PM to 4:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 3,360 | 48% | 7,070 | 21% | 15,650 | 16% | 20,697 |
| Canarsie | Montrose Av | Grand St | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,329 | 50% | 6,600 | 19% | 17,400 | 14% | 23,580 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,318 | 121% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,316 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| Lexington Av local | 59 St | 51 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,313 | 66% | 5,000 | 30% | 11,000 | 23% | 14,500 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,310 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,309 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 1:45 PM to 2:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,306 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:30 AM to 9:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,288 | 60% | 5,500 | 23% | 14,500 | 17% | 19,650 |
| Brighton local | Prospect Park | Parkside Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,285 | 57% | 5,760 | 29% | 11,200 | 23% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,284 | 119% | 2,750 | 45% | 7,250 | 33% | 9,825 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 10:15 PM to 11:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,276 | 60% | 5,500 | 23% | 14,500 | 17% | 19,650 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,275 | 65% | 5,000 | 30% | 11,000 | 23% | 14,500 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,271 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Flushing local | 69 St | 61 St-Woodside | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 3,264 | 59% | 5,500 | 27% | 12,100 | 20% | 15,950 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,264 | 59% | 5,500 | 23% | 14,500 | 17% | 19,650 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,236 | 98% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,232 | 46% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 1:00 PM to 2:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,229 | 56% | 5,760 | 29% | 11,200 | 22% | 14,496 |
| Flushing local | 74 St-Broadway | 69 St | 7:45 AM to 8:45 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 3,228 | 59% | 5,500 | 27% | 12,100 | 20% | 15,950 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 10:15 AM to 11:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,224 | 56% | 5,760 | 29% | 11,200 | 22% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,215 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| Eastern Pkwy local | Hoyt St | Nevins St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,215 | 46% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,213 | 56% | 5,760 | 29% | 11,200 | 22% | 14,496 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,211 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 5:30 PM to 6:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,198 | 49% | 6,500 | 22% | 14,300 | 17% | 18,850 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 11:45 AM to 12:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,188 | 55% | 5,760 | 28% | 11,200 | 22% | 14,496 |
| Canarsie | Morgan Av | Montrose Av | 11:15 AM to 12:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,185 | 48% | 6,600 | 18% | 17,400 | 14% | 23,580 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,180 | 96% | 3,300 | 37% | 8,700 | 26% | 12,150 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,170 | 45% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 5:30 PM to 6:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 3,169 | 48% | 6,600 | 22% | 14,520 | 17% | 19,140 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,169 | 45% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,166 | 58% | 5,500 | 22% | 14,500 | 16% | 19,650 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,165 | 88% | 3,600 | 45% | 7,000 | 35% | 9,060 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 9:15 AM to 10:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 3,164 | 58% | 5,500 | 26% | 12,100 | 20% | 15,950 |
| Lexington Av local | 77 St | 68 St-Hunter College | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,145 | 63% | 5,000 | 29% | 11,000 | 22% | 14,500 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,120 | 72% | 4,320 | 37% | 8,400 | 29% | 10,872 |
| Brighton local | Parkside Av | Church Av | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,118 | 54% | 5,760 | 28% | 11,200 | 22% | 14,496 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,114 | 44% | 7,000 | 20% | 15,400 | 15% | 20,300 |
| Broadway-7 Av local | 18 St | 23 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,107 | 62% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,107 | 94% | 3,300 | 36% | 8,700 | 26% | 12,150 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 3,088 | 51% | 6,000 | 23% | 13,200 | 18% | 17,400 |
| Broadway-7 Av local | 86 St | 79 St | 12:45 PM to 1:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,064 | 61% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,039 | 110% | 2,750 | 42% | 7,250 | 31% | 9,825 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,027 | 53% | 5,760 | 27% | 11,200 | 21% | 14,496 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 2:00 PM to 3:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,022 | 55% | 5,500 | 21% | 14,500 | 15% | 19,650 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,016 | 121% | 2,489 | 46% | 6,563 | 33% | 9,052 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,999 | 43% | 7,000 | 19% | 15,400 | 15% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,993 | 43% | 7,000 | 19% | 15,400 | 15% | 20,300 |
| Lexington Av local | Bleecker St | Astor Pl | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,981 | 60% | 5,000 | 27% | 11,000 | 21% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,961 | 59% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,944 | 59% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| Lexington Av local | Astor Pl | Bleecker St | 1:00 PM to 2:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,942 | 59% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,930 | 107% | 2,750 | 40% | 7,250 | 30% | 9,825 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 2:00 PM to 3:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,925 | 53% | 5,500 | 20% | 14,500 | 15% | 19,650 |
| Broadway-7 Av local | 14 St | 18 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,923 | 58% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 4:00 PM to 5:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,905 | 67% | 4,320 | 35% | 8,400 | 27% | 10,872 |
| Lexington Av local | 68 St-Hunter College | 77 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,899 | 58% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,897 | 58% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 4:00 PM to 5:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,892 | 55% | 5,239 | 21% | 13,813 | 15% | 18,877 |
| Canarsie | Jefferson St | Morgan Av | 1:00 PM to 2:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,888 | 44% | 6,600 | 17% | 17,400 | 12% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,883 | 58% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,867 | 41% | 7,000 | 19% | 15,400 | 14% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,862 | 41% | 7,000 | 19% | 15,400 | 14% | 20,300 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,859 | 41% | 7,000 | 19% | 15,400 | 14% | 20,300 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 10:15 PM to 11:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,859 | 52% | 5,500 | 20% | 14,500 | 15% | 19,650 |
| Culver local | Carroll St | Bergen St | 12:30 PM to 1:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,854 | 58% | 4,950 | 22% | 13,050 | 16% | 17,925 |
| 8 Av local | 81 St | 72 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,833 | 114% | 2,489 | 43% | 6,563 | 31% | 9,052 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 2:00 PM to 3:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,831 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Broadway-7 Av local | 28 St | 23 St | 10:45 AM to 11:45 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,821 | 56% | 5,000 | 26% | 11,000 | 19% | 14,500 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 1:45 PM to 2:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,813 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 5:45 PM to 6:45 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 2,812 | 47% | 6,000 | 21% | 13,200 | 16% | 17,400 |
| Lexington Av express | 125 St | 86 St | 1:45 PM to 2:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,802 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,799 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Culver local | Bergen St | Carroll St | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,793 | 53% | 5,225 | 20% | 13,775 | 15% | 18,878 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 10:30 AM to 11:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,786 | 48% | 5,760 | 25% | 11,200 | 19% | 14,496 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,781 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Culver local | Bergen St | Jay St-MetroTech | 11:30 AM to 12:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 2,779 | 84% | 3,300 | 32% | 8,700 | 24% | 11,790 |
| Eastern Pkwy local | Nevins St | Hoyt St | 2:00 PM to 3:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,777 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 1:00 PM to 2:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,772 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,771 | 111% | 2,489 | 42% | 6,563 | 31% | 9,052 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 2,764 | 84% | 3,300 | 32% | 8,700 | 23% | 11,790 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 6:45 PM to 7:45 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 2,763 | 46% | 6,000 | 21% | 13,200 | 16% | 17,400 |
| 8 Av local | Canal St | Spring St | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,761 | 53% | 5,239 | 20% | 13,813 | 15% | 18,877 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 2:00 PM to 3:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,761 | 39% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,758 | 42% | 6,600 | 16% | 17,400 | 12% | 23,580 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,746 | 76% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 10:30 AM to 11:30 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,732 | 55% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,731 | 39% | 7,000 | 18% | 15,400 | 13% | 20,300 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,721 | 99% | 2,750 | 38% | 7,250 | 28% | 9,825 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,704 | 75% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Canarsie | DeKalb Av | Jefferson St | 1:00 PM to 2:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,684 | 41% | 6,600 | 15% | 17,400 | 11% | 23,580 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,663 | 81% | 3,300 | 31% | 8,700 | 22% | 12,150 |
| Broadway-7 Av local | 96 St | 86 St | 10:15 AM to 11:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,652 | 59% | 4,500 | 27% | 9,900 | 20% | 13,050 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 12:30 PM to 1:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,630 | 38% | 7,000 | 17% | 15,400 | 13% | 20,300 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,623 | 105% | 2,489 | 40% | 6,563 | 29% | 9,052 |
| Brighton local | Church Av | Beverley Rd | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,618 | 45% | 5,760 | 23% | 11,200 | 18% | 14,496 |
| Flushing local | 103 St-Corona Plaza | 111 St | 4:00 PM to 5:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 2,614 | 40% | 6,600 | 18% | 14,520 | 14% | 19,140 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,611 | 50% | 5,239 | 19% | 13,813 | 14% | 18,877 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 1:30 PM to 2:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,609 | 52% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| Canarsie | 8 Av | 6 Av | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,594 | 39% | 6,600 | 15% | 17,400 | 11% | 23,580 |
| 8 Av express | Canal St | Chambers St | 6:15 PM to 7:15 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,587 | 67% | 3,850 | 25% | 10,150 | 18% | 14,175 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,586 | 72% | 3,600 | 37% | 7,000 | 29% | 9,060 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,560 | 78% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,555 | 37% | 7,000 | 17% | 15,400 | 13% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,545 | 36% | 7,000 | 17% | 15,400 | 13% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 2,528 | 63% | 4,000 | 29% | 8,800 | 22% | 11,600 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,528 | 46% | 5,500 | 17% | 14,500 | 13% | 19,650 |
| 53 St | 5 Av/53 St | 7 Av | 2:15 PM to 3:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,525 | 92% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,524 | 76% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Flushing local | 111 St | 103 St-Corona Plaza | 2:15 PM to 3:15 PM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 2,520 | 46% | 5,500 | 21% | 12,100 | 16% | 15,950 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,520 | 76% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| 8 Av express | 125 St | 145 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,511 | 76% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 10:15 AM to 11:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,508 | 91% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 2:15 PM to 3:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,476 | 45% | 5,500 | 17% | 14,500 | 13% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 10:00 AM to 11:00 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,470 | 55% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,465 | 35% | 7,000 | 16% | 15,400 | 12% | 20,300 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 14.0 | 2,464 | 40% | 6,160 | 15% | 16,240 | 11% | 22,008 |
| Broadway-7 Av local | 23 St | 18 St | 11:30 AM to 12:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,455 | 49% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| Brighton local | Beverley Rd | Cortelyou Rd | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,446 | 42% | 5,760 | 22% | 11,200 | 17% | 14,496 |
| 4 Av local | Atlantic Av | Union St | 6:45 PM to 7:45 PM | 6 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 2,429 | 74% | 3,300 | 28% | 8,700 | 21% | 11,790 |
| Culver local | Smith-9 Sts | Carroll St | 1:00 PM to 2:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,423 | 49% | 4,950 | 19% | 13,050 | 14% | 17,925 |
| Lexington Av local | 86 St | 96 St | 6:00 PM to 7:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,415 | 48% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,408 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 10:00 AM to 11:00 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,406 | 53% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,403 | 73% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| 8 Av local | Spring St | Canal St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,399 | 46% | 5,239 | 17% | 13,813 | 13% | 18,877 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,396 | 34% | 7,000 | 16% | 15,400 | 12% | 20,300 |
| Brighton local | Parkside Av | Prospect Park | 9:30 AM to 10:30 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,382 | 47% | 5,040 | 24% | 9,800 | 19% | 12,684 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 1:00 PM to 2:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,377 | 36% | 6,600 | 14% | 17,400 | 10% | 23,580 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 1:15 PM to 2:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,373 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| Lexington Av local | Spring St | Bleecker St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,369 | 47% | 5,000 | 22% | 11,000 | 16% | 14,500 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 3:45 PM to 4:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,364 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,361 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,347 | 34% | 7,000 | 15% | 15,400 | 12% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,343 | 47% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 2,343 | 35% | 6,600 | 16% | 14,520 | 12% | 19,140 |
| White Plains Rd local | Prospect Av | Jackson Av | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,341 | 33% | 7,000 | 15% | 15,400 | 12% | 20,300 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 11:45 AM to 12:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,340 | 47% | 4,950 | 18% | 13,050 | 13% | 17,925 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,340 | 45% | 5,225 | 17% | 13,775 | 12% | 18,878 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,339 | 85% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| Lexington Av local | 77 St | 86 St | 6:15 PM to 7:15 PM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,338 | 52% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 10:30 AM to 11:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,328 | 52% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,324 | 46% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Fulton St express | Nostrand Av | Utica Av | 6:30 PM to 7:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,313 | 60% | 3,850 | 23% | 10,150 | 16% | 14,175 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,313 | 33% | 7,000 | 15% | 15,400 | 11% | 20,300 |
| 8 Av express | Chambers St | Canal St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,310 | 70% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| 8 Av express | 14 St | 34 St-Penn Station | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,307 | 70% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| Culver local | Jay St-MetroTech | Bergen St | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 2,306 | 70% | 3,300 | 27% | 8,700 | 20% | 11,790 |
| Culver local | Carroll St | Smith-9 Sts | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,289 | 46% | 4,950 | 18% | 13,050 | 13% | 17,925 |
| Flushing local | 111 St | Mets-Willets Point | 3:30 PM to 4:30 PM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 2,285 | 42% | 5,500 | 19% | 12,100 | 14% | 15,950 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 10:30 PM to 11:30 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,281 | 41% | 5,500 | 16% | 14,500 | 12% | 19,650 |
| 8 Av express | 145 St | 125 St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,276 | 69% | 3,300 | 26% | 8,700 | 19% | 12,150 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 5:45 PM to 6:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,269 | 32% | 7,000 | 15% | 15,400 | 11% | 20,300 |
| 8 Av local | Chambers St | Canal St | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,266 | 91% | 2,489 | 35% | 6,563 | 25% | 9,052 |
| Flushing local | Mets-Willets Point | 111 St | 3:00 PM to 4:00 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 2,263 | 37% | 6,050 | 17% | 13,310 | 13% | 17,545 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,262 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:30 PM to 5:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,260 | 52% | 4,320 | 27% | 8,400 | 21% | 10,872 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,257 | 56% | 4,000 | 26% | 8,800 | 19% | 11,600 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,249 | 32% | 7,000 | 15% | 15,400 | 11% | 20,300 |
| Broadway-7 Av local | 18 St | 14 St | 11:15 AM to 12:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,236 | 45% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,233 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,229 | 39% | 5,760 | 20% | 11,200 | 15% | 14,496 |
| 8 Av local | 72 St | 81 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,218 | 89% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| 8 Av express | 145 St | 168 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,217 | 67% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 10:15 AM to 11:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,203 | 67% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,202 | 29% | 7,500 | 13% | 16,500 | 10% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 1:15 PM to 2:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,192 | 61% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 1:15 PM to 2:15 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,186 | 57% | 3,850 | 22% | 10,150 | 15% | 14,175 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 10:30 AM to 11:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 2,185 | 38% | 5,720 | 14% | 15,080 | 11% | 20,436 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,184 | 66% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| SAS Phase 1 | 86 St | 72 St | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,183 | 38% | 5,760 | 19% | 11,200 | 15% | 14,496 |
| White Plains Rd local | Intervale Av | Prospect Av | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,180 | 31% | 7,000 | 14% | 15,400 | 11% | 20,300 |
| Astoria | 36 Av | Broadway | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,168 | 60% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,158 | 50% | 4,320 | 26% | 8,400 | 20% | 10,872 |
| Brighton local | Church Av | Parkside Av | 11:30 AM to 12:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,157 | 37% | 5,760 | 19% | 11,200 | 15% | 14,496 |
| Jamaica local | Marcy Av | Hewes St | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 2,145 | 37% | 5,720 | 14% | 15,080 | 10% | 20,436 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,133 | 59% | 3,600 | 30% | 7,000 | 24% | 9,060 |
| 4 Av local | Union St | 4 Av-9 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,130 | 77% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| White Plains Rd local | Simpson St | Intervale Av | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,104 | 30% | 7,000 | 14% | 15,400 | 10% | 20,300 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 2:45 PM to 3:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,097 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Lexington Av local | 86 St | 77 St | 9:45 AM to 10:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,094 | 52% | 4,000 | 24% | 8,800 | 18% | 11,600 |
| Jamaica local | Hewes St | Lorimer St | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 2,093 | 37% | 5,720 | 14% | 15,080 | 10% | 20,436 |
| 4 Av express | 59 St | 36 St | 9:00 AM to 10:00 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,084 | 48% | 4,320 | 25% | 8,400 | 19% | 10,872 |
| SAS Phase 1 | 72 St | 86 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,082 | 36% | 5,760 | 19% | 11,200 | 14% | 14,496 |
| Canarsie | 6 Av | 8 Av | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,079 | 32% | 6,600 | 12% | 17,400 | 9% | 23,580 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:15 PM to 6:15 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 2,078 | 31% | 6,600 | 14% | 14,520 | 11% | 19,140 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,072 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| White Plains Rd local | Prospect Av | Intervale Av | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,058 | 27% | 7,500 | 12% | 16,500 | 9% | 21,750 |
| Broadway-7 Av local | Canal St | Houston St | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,050 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 1:30 PM to 2:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,049 | 29% | 7,000 | 13% | 15,400 | 10% | 20,300 |
| Queens Blvd local | 36 St | Queens Plaza | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,047 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 1:15 PM to 2:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,042 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,041 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Queens Blvd local | Steinway St | 36 St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,031 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| 8 Av local | Canal St | Chambers St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,018 | 81% | 2,489 | 31% | 6,563 | 22% | 9,052 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,018 | 81% | 2,489 | 31% | 6,563 | 22% | 9,052 |
| Fulton St express | Utica Av | Broadway Junction | 6:30 PM to 7:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,016 | 52% | 3,850 | 20% | 10,150 | 14% | 14,175 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:30 PM to 11:30 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,006 | 36% | 5,500 | 14% | 14,500 | 10% | 19,650 |
| Jamaica local | Lorimer St | Flushing Av | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 2,003 | 35% | 5,720 | 13% | 15,080 | 10% | 20,436 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,996 | 73% | 2,750 | 28% | 7,250 | 20% | 9,825 |
| Culver local | 7 Av | 4 Av-9 St | 12:30 PM to 1:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,992 | 40% | 4,950 | 15% | 13,050 | 11% | 17,925 |
| 53 St | 7 Av | 50 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,988 | 72% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| 4 Av express | 36 St | 59 St | 6:15 PM to 7:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 1,987 | 46% | 4,320 | 24% | 8,400 | 18% | 10,872 |
| 8 Av express | 125 St | 145 St | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,979 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:30 AM to 8:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,976 | 79% | 2,500 | 36% | 5,500 | 27% | 7,250 |
| Lexington Av local | 96 St | 103 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,974 | 39% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 6:00 PM to 7:00 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,974 | 66% | 3,000 | 30% | 6,600 | 23% | 8,700 |
| Queens Blvd local | 46 St | Steinway St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,973 | 72% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| Nassau St | Bowery | Delancey St-Essex St | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,966 | 56% | 3,520 | 21% | 9,280 | 16% | 12,576 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,961 | 79% | 2,489 | 30% | 6,563 | 22% | 9,052 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,957 | 49% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Nassau St | Canal St | Bowery | 5:30 PM to 6:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,948 | 55% | 3,520 | 21% | 9,280 | 15% | 12,576 |
| White Plains Rd local | Intervale Av | Simpson St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,936 | 28% | 7,000 | 13% | 15,400 | 10% | 20,300 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,935 | 78% | 2,489 | 29% | 6,563 | 21% | 9,052 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 4:30 PM to 5:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,930 | 45% | 4,320 | 23% | 8,400 | 18% | 10,872 |
| Concourse local | 145 St | 155 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,928 | 54% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| 8 Av express | 168 St | 145 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,927 | 58% | 3,300 | 22% | 8,700 | 16% | 12,150 |
| Nostrand Av | President St | Sterling St | 6:15 PM to 7:15 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,926 | 64% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| Lexington Av local | Bleecker St | Spring St | 12:15 PM to 1:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,918 | 38% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 11:00 AM to 12:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,917 | 44% | 4,320 | 23% | 8,400 | 18% | 10,872 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,916 | 48% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| 4 Av local | Union St | Atlantic Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,910 | 69% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,905 | 48% | 4,000 | 22% | 8,800 | 16% | 11,600 |
| Brighton local | Beverley Rd | Church Av | 10:15 AM to 11:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,905 | 33% | 5,760 | 17% | 11,200 | 13% | 14,496 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 1,904 | 31% | 6,050 | 12% | 15,950 | 9% | 21,615 |
| Concourse local | 155 St | 145 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,902 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Jamaica local | Flushing Av | Myrtle Av | 5:30 PM to 6:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 14.0 | 1,902 | 31% | 6,160 | 12% | 16,240 | 9% | 22,008 |
| Jamaica local | Hewes St | Marcy Av | 10:30 AM to 11:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 1,896 | 36% | 5,280 | 14% | 13,920 | 10% | 18,864 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 1,892 | 44% | 4,320 | 23% | 8,400 | 17% | 10,872 |
| Brighton local | Newkirk Plaza | Avenue H | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,890 | 33% | 5,760 | 17% | 11,200 | 13% | 14,496 |
| Lexington Av local | 96 St | 86 St | 10:00 AM to 11:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,886 | 47% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,884 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,882 | 76% | 2,489 | 29% | 6,563 | 21% | 9,052 |
| Brighton local | Avenue H | Avenue J | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,880 | 33% | 5,760 | 17% | 11,200 | 13% | 14,496 |
| 4 Av local | 36 St | 45 St | 10:30 PM to 11:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,879 | 30% | 6,350 | 13% | 14,250 | 10% | 18,885 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,868 | 47% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,863 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Fulton St express | Utica Av | Nostrand Av | 10:00 AM to 11:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,862 | 56% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,853 | 51% | 3,600 | 23% | 7,920 | 18% | 10,440 |
| Astoria | Broadway | 36 Av | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,846 | 51% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,839 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 1:30 PM to 2:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,838 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| 8 Av local | 81 St | 86 St | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,837 | 74% | 2,489 | 28% | 6,563 | 20% | 9,052 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,837 | 37% | 4,950 | 14% | 13,050 | 10% | 17,925 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 10:30 AM to 11:30 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,836 | 37% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,835 | 67% | 2,750 | 25% | 7,250 | 19% | 9,825 |
| 8 Av local | 86 St | 81 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,828 | 73% | 2,489 | 28% | 6,563 | 20% | 9,052 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:30 PM to 7:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,824 | 47% | 3,850 | 18% | 10,150 | 13% | 14,175 |
| Queens Blvd local | Northern Blvd | 46 St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,816 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Jamaica local | Lorimer St | Hewes St | 10:30 AM to 11:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 1,815 | 34% | 5,280 | 13% | 13,920 | 10% | 18,864 |
| 4 Av local | Prospect Av | 25 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,813 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Eastern Pkwy express | Borough Hall | Nevins St | 5:45 PM to 6:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,808 | 45% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Nostrand Av | Sterling St | President St | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,801 | 45% | 4,000 | 20% | 8,800 | 16% | 11,600 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 1,800 | 30% | 6,050 | 11% | 15,950 | 8% | 21,615 |
| Broadway-7 Av local | Franklin St | Canal St | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,798 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,790 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,790 | 45% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,788 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 1,788 | 33% | 5,500 | 15% | 12,100 | 11% | 15,950 |
| Brighton local | Cortelyou Rd | Beverley Rd | 10:15 AM to 11:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,788 | 31% | 5,760 | 16% | 11,200 | 12% | 14,496 |
| 4 Av local | 45 St | 53 St | 10:30 PM to 11:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,783 | 28% | 6,350 | 13% | 14,250 | 9% | 18,885 |
| White Plains Rd local | Freeman St | Simpson St | 2:00 PM to 3:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,779 | 25% | 7,000 | 12% | 15,400 | 9% | 20,300 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,779 | 65% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Culver local | 15 St-Prospect Park | 7 Av | 11:45 AM to 12:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,773 | 34% | 5,225 | 13% | 13,775 | 9% | 18,878 |
| Brighton local | Avenue J | Avenue M | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,767 | 31% | 5,760 | 16% | 11,200 | 12% | 14,496 |
| Lexington Av local | 103 St | 110 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,766 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,759 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 9:30 AM to 10:30 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,756 | 41% | 4,320 | 21% | 8,400 | 16% | 10,872 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 4:45 PM to 5:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 1,753 | 41% | 4,320 | 21% | 8,400 | 16% | 10,872 |
| White Plains Rd local | Simpson St | Freeman St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,729 | 25% | 7,000 | 11% | 15,400 | 9% | 20,300 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,726 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 10:00 AM to 11:00 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,721 | 43% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 3:45 PM to 4:45 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 1,716 | 26% | 6,600 | 12% | 14,520 | 9% | 19,140 |
| 4 Av local | Prospect Av | 4 Av-9 St | 9:45 AM to 10:45 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,715 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,713 | 34% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| 8 Av express | 145 St | 125 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,711 | 48% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,708 | 62% | 2,750 | 24% | 7,250 | 17% | 10,125 |
| 4 Av local | 25 St | 36 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,699 | 62% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| 4 Av local | 4 Av-9 St | Union St | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,691 | 61% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Fulton St local | Franklin Av | Nostrand Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,689 | 61% | 2,750 | 23% | 7,250 | 17% | 10,125 |
| White Plains Rd local | 174 St | Freeman St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,685 | 24% | 7,000 | 11% | 15,400 | 8% | 20,300 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,684 | 51% | 3,300 | 19% | 8,700 | 14% | 12,150 |
| Concourse local | 167 St | 170 St | 4:30 PM to 5:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,682 | 39% | 4,320 | 20% | 8,400 | 15% | 10,872 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,681 | 47% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Jamaica local | Flushing Av | Lorimer St | 10:45 AM to 11:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 1,674 | 32% | 5,280 | 12% | 13,920 | 9% | 18,864 |
| Queens Blvd local | 65 St | Northern Blvd | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,669 | 61% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Jerome Av local | 167 St | 170 St | 5:15 PM to 6:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,669 | 42% | 4,000 | 19% | 8,800 | 14% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,661 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,652 | 41% | 4,000 | 19% | 8,800 | 14% | 11,600 |
| Broadway-7 Av local | Chambers St | Franklin St | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,652 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Astoria | Broadway | 30 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,650 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| White Plains Rd local | Freeman St | 174 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,648 | 24% | 7,000 | 11% | 15,400 | 8% | 20,300 |
| Nostrand Av | Sterling St | Winthrop St | 6:15 PM to 7:15 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,644 | 55% | 3,000 | 25% | 6,600 | 19% | 8,700 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,643 | 46% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 9:15 AM to 10:15 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,642 | 33% | 5,040 | 17% | 9,800 | 13% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,639 | 41% | 4,000 | 19% | 8,800 | 14% | 11,600 |
| Brighton local | Avenue M | Kings Hwy | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,637 | 28% | 5,760 | 15% | 11,200 | 11% | 14,496 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 8:45 AM to 9:45 AM | 6 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,624 | 54% | 3,000 | 25% | 6,600 | 19% | 8,700 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:00 PM to 6:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,624 | 38% | 4,320 | 19% | 8,400 | 15% | 10,872 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,622 | 59% | 2,750 | 22% | 7,250 | 17% | 9,825 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 10:30 AM to 11:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,622 | 41% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,620 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Jamaica local | Myrtle Av | Flushing Av | 10:15 AM to 11:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 1,620 | 31% | 5,280 | 12% | 13,920 | 9% | 18,864 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,616 | 59% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| 8 Av local | 96 St | 86 St | 12:15 PM to 1:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,607 | 65% | 2,489 | 24% | 6,563 | 18% | 9,052 |
| Lexington Av local | Canal St | Spring St | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,605 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Eastern Pkwy express | Nevins St | Borough Hall | 10:30 AM to 11:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,604 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Lexington Av local | 103 St | 96 St | 10:15 AM to 11:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 1,595 | 35% | 4,500 | 16% | 9,900 | 12% | 13,050 |
| 8 Av local | 86 St | 96 St | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,594 | 64% | 2,489 | 24% | 6,563 | 18% | 9,052 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 10:45 AM to 11:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,587 | 64% | 2,489 | 24% | 6,563 | 18% | 9,052 |
| Fulton St express | Broadway Junction | Utica Av | 9:30 AM to 10:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,583 | 48% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| 4 Av local | 25 St | Prospect Av | 9:45 AM to 10:45 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,581 | 57% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Nostrand Av | Winthrop St | Sterling St | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,581 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 10:30 AM to 11:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,578 | 39% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,571 | 22% | 7,000 | 10% | 15,400 | 8% | 20,300 |
| Nassau St | Bowery | Canal St | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,562 | 44% | 3,520 | 17% | 9,280 | 12% | 12,576 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,559 | 24% | 6,600 | 9% | 17,400 | 7% | 23,580 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,559 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,558 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,557 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,549 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| 4 Av local | 53 St | 59 St | 10:30 PM to 11:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,540 | 24% | 6,350 | 11% | 14,250 | 8% | 18,885 |
| Crosstown | Nassau Av | Metropolitan Av | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,540 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Nassau St | Delancey St-Essex St | Bowery | 3:45 PM to 4:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,540 | 44% | 3,520 | 17% | 9,280 | 12% | 12,576 |
| Fulton St local | Nostrand Av | Franklin Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,528 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,523 | 30% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| 4 Av local | 45 St | 36 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,522 | 55% | 2,750 | 21% | 7,250 | 15% | 9,825 |
| Jerome Av local | 170 St | Mt Eden Av | 5:15 PM to 6:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,518 | 38% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,513 | 22% | 7,000 | 10% | 15,400 | 7% | 20,300 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 10:30 AM to 11:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,506 | 38% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Lexington Av local | 110 St | 116 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,497 | 30% | 5,000 | 14% | 11,000 | 10% | 14,500 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,479 | 37% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,478 | 67% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,477 | 41% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Jerome Av local | 170 St | 167 St | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,471 | 37% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| 4 Av local | 36 St | 25 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,470 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,463 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 2:15 PM to 3:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,461 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Crosstown | Metropolitan Av | Broadway | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,454 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 2:00 PM to 3:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,453 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 10:15 AM to 11:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,448 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 2:00 PM to 3:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,447 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,445 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,445 | 40% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Crosstown | Broadway | Metropolitan Av | 1:30 PM to 2:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,442 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Concourse local | 170 St | 174-175 Sts | 5:45 PM to 6:45 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,439 | 33% | 4,320 | 17% | 8,400 | 13% | 10,872 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,438 | 29% | 4,950 | 11% | 13,050 | 8% | 17,925 |
| Pelham local | Brook Av | Cypress Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,433 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,432 | 20% | 7,000 | 9% | 15,400 | 7% | 20,300 |
| 8 Av local | 103 St | 96 St | 12:15 PM to 1:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,426 | 57% | 2,489 | 22% | 6,563 | 16% | 9,052 |
| Broadway-7 Av local | Houston St | Canal St | 10:15 AM to 11:15 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,418 | 35% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,415 | 20% | 7,000 | 9% | 15,400 | 7% | 20,300 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,415 | 51% | 2,750 | 20% | 7,250 | 14% | 10,125 |
| Concourse local | 170 St | 167 St | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,412 | 39% | 3,600 | 20% | 7,000 | 16% | 9,060 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,407 | 64% | 2,200 | 24% | 5,800 | 17% | 8,100 |
| Sea Beach | New Utrecht Av | 18 Av | 6:00 PM to 7:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 1,401 | 32% | 4,320 | 17% | 8,400 | 13% | 10,872 |
| Astoria | 30 Av | Broadway | 10:45 AM to 11:45 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,394 | 39% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,393 | 39% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,392 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 2:15 PM to 3:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,390 | 51% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,389 | 21% | 6,600 | 8% | 17,400 | 6% | 23,580 |
| Crosstown | Metropolitan Av | Nassau Av | 3:00 PM to 4:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,389 | 63% | 2,200 | 24% | 5,800 | 17% | 8,100 |
| Brighton local | Avenue H | Newkirk Plaza | 11:00 AM to 12:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,386 | 24% | 5,760 | 12% | 11,200 | 10% | 14,496 |
| Crosstown | Broadway | Flushing Av | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,386 | 63% | 2,200 | 24% | 5,800 | 17% | 8,100 |
| Crosstown | Flushing Av | Broadway | 1:45 PM to 2:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,386 | 63% | 2,200 | 24% | 5,800 | 17% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,374 | 27% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 6:15 PM to 7:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,372 | 27% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,368 | 38% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| 8 Av local | 96 St | 103 St | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,367 | 55% | 2,489 | 21% | 6,563 | 15% | 9,052 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,367 | 62% | 2,200 | 24% | 5,800 | 17% | 8,100 |
| Lexington Av local | 110 St | 103 St | 5:15 AM to 6:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 3 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 1,357 | 45% | 3,000 | 21% | 6,600 | 16% | 8,700 |
| Crosstown | Nassau Av | Greenpoint Av | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,357 | 62% | 2,200 | 23% | 5,800 | 17% | 8,100 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 10:30 AM to 11:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,356 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,351 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Crosstown | 21 St | Greenpoint Av | 2:45 PM to 3:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,351 | 61% | 2,200 | 23% | 5,800 | 17% | 8,100 |
| Crosstown | Greenpoint Av | Nassau Av | 2:15 PM to 3:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,349 | 61% | 2,200 | 23% | 5,800 | 17% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,343 | 37% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Lexington Av local | 116 St | 125 St | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,343 | 27% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,342 | 41% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| Jerome Av local | Mt Eden Av | 170 St | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,341 | 34% | 4,000 | 15% | 8,800 | 12% | 11,600 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,340 | 34% | 4,000 | 15% | 8,800 | 12% | 11,600 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,338 | 33% | 4,000 | 15% | 8,800 | 12% | 11,600 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,335 | 61% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Brighton local | Avenue J | Avenue H | 9:30 AM to 10:30 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,333 | 26% | 5,040 | 14% | 9,800 | 11% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,332 | 37% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 1:45 PM to 2:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,332 | 61% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 10:45 AM to 11:45 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,326 | 27% | 4,950 | 10% | 13,050 | 7% | 17,925 |
| Broadway local | Canal St | Prince St | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,325 | 48% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Brighton local | Avenue M | Avenue J | 10:00 AM to 11:00 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,323 | 23% | 5,760 | 12% | 11,200 | 9% | 14,496 |
| Lexington Av local | Spring St | Canal St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,322 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Lexington Av local | 116 St | 110 St | 5:15 AM to 6:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 3 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 1,316 | 44% | 3,000 | 20% | 6,600 | 15% | 8,700 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,314 | 60% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Crosstown | Greenpoint Av | 21 St | 3:30 PM to 4:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,312 | 60% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,310 | 40% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| Crosstown | Court Sq | 21 St | 2:45 PM to 3:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,308 | 59% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Crosstown | Clinton-Washington Avs | Fulton St | 2:15 PM to 3:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,307 | 59% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 2:15 PM to 3:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,306 | 59% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Lexington Av local | 125 St | 116 St | 5:15 AM to 6:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 3 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 1,306 | 44% | 3,000 | 20% | 6,600 | 15% | 8,700 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,305 | 47% | 2,750 | 18% | 7,250 | 13% | 10,125 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 12:00 PM to 1:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,300 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Broadway local | Prince St | Canal St | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,300 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,297 | 36% | 3,600 | 19% | 7,000 | 14% | 9,060 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 2:45 PM to 3:45 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,293 | 36% | 3,600 | 16% | 7,920 | 12% | 10,440 |
| Nostrand Av | Winthrop St | Church Av | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,292 | 43% | 3,000 | 20% | 6,600 | 15% | 8,700 |
| Pelham local | E 149 St | Longwood Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,291 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Canarsie | Halsey St | Wilson Av | 6:15 PM to 7:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,289 | 20% | 6,600 | 7% | 17,400 | 5% | 23,580 |
| 8 Av local | 110 St | 103 St | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,288 | 52% | 2,489 | 20% | 6,563 | 14% | 9,052 |
| Fulton St local | Ralph Av | Utica Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,286 | 58% | 2,200 | 22% | 5,800 | 16% | 8,100 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 8:15 AM to 9:15 AM | 4 ![3](/src/mta_od_data/bullets/3.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,284 | 32% | 4,000 | 15% | 8,800 | 11% | 11,600 |
| Fulton St express | Broadway Junction | Euclid Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,283 | 39% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,279 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| 4 Av local | 53 St | 45 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,277 | 46% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,276 | 58% | 2,200 | 22% | 5,800 | 16% | 8,100 |
| Fulton St express | Euclid Av | Broadway Junction | 8:00 AM to 9:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,268 | 38% | 3,300 | 15% | 8,700 | 10% | 12,150 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,261 | 46% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Brighton local | Kings Hwy | Avenue U | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,260 | 22% | 5,760 | 11% | 11,200 | 9% | 14,496 |
| Nostrand Av | Church Av | Winthrop St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,258 | 31% | 4,000 | 14% | 8,800 | 11% | 11,600 |
| Jerome Av local | 176 St | Mt Eden Av | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,256 | 31% | 4,000 | 14% | 8,800 | 11% | 11,600 |
| Crosstown | 21 St | Court Sq | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,253 | 57% | 2,200 | 22% | 5,800 | 15% | 8,100 |
| Broadway-7 Av local | Canal St | Franklin St | 10:45 AM to 11:45 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 1,249 | 28% | 4,500 | 13% | 9,900 | 10% | 13,050 |
| Pelham local | Longwood Av | Hunts Point Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,248 | 25% | 5,000 | 11% | 11,000 | 9% | 14,500 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,248 | 45% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 8:00 AM to 9:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,246 | 31% | 4,000 | 14% | 8,800 | 11% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 2:00 PM to 3:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,245 | 25% | 5,000 | 11% | 11,000 | 9% | 14,500 |
| Sea Beach | 18 Av | New Utrecht Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,243 | 35% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Crosstown | Classon Av | Clinton-Washington Avs | 2:45 PM to 3:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,235 | 56% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 8:15 AM to 9:15 AM | 4 ![3](/src/mta_od_data/bullets/3.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,233 | 31% | 4,000 | 14% | 8,800 | 11% | 11,600 |
| Broadway local | City Hall | Canal St | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,232 | 45% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,232 | 25% | 4,950 | 9% | 13,050 | 7% | 17,925 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 1:30 PM to 2:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,229 | 56% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 3:45 PM to 4:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,226 | 56% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Fulton St local | Rockaway Av | Ralph Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,225 | 56% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Broadway local | Canal St | City Hall | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,221 | 44% | 2,750 | 17% | 7,250 | 12% | 9,825 |
| Fulton St local | Utica Av | Ralph Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,217 | 37% | 3,248 | 14% | 8,563 | 10% | 11,935 |
| Broadway-7 Av local | Franklin St | Chambers St | 10:30 AM to 11:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 1,216 | 27% | 4,500 | 12% | 9,900 | 9% | 13,050 |
| Concourse local | 174-175 Sts | 170 St | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,214 | 34% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| 8 Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,210 | 49% | 2,489 | 18% | 6,563 | 13% | 9,052 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,209 | 24% | 5,000 | 11% | 11,000 | 8% | 14,500 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 4:45 PM to 5:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,201 | 40% | 3,000 | 18% | 6,600 | 14% | 8,700 |
| Brighton local | Kings Hwy | Avenue M | 11:45 AM to 12:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,196 | 21% | 5,760 | 11% | 11,200 | 8% | 14,496 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,192 | 54% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,188 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Canarsie | Wilson Av | Halsey St | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,187 | 18% | 6,600 | 7% | 17,400 | 5% | 23,580 |
| Broadway local | Cortlandt St | City Hall | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,177 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Concourse local | 174-175 Sts | Tremont Av | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,170 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Broadway local | City Hall | Cortlandt St | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,166 | 42% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 7:00 PM to 8:00 PM | 6 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 1,142 | 35% | 3,300 | 13% | 8,700 | 10% | 11,790 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 12:45 PM to 1:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,137 | 30% | 3,850 | 11% | 10,150 | 8% | 14,175 |
| Nassau St | Chambers St | Canal St | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,127 | 32% | 3,520 | 12% | 9,280 | 9% | 12,576 |
| Jerome Av local | Burnside Av | 176 St | 1:30 PM to 2:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,121 | 28% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,117 | 34% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Broadway local | Cortlandt St | Rector St | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,117 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Jerome Av local | Burnside Av | 183 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,116 | 28% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:30 AM to 9:30 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) 5 ![G](/src/mta_od_data/bullets/G.svg) | 10.0 | 1,112 | 27% | 4,125 | 10% | 10,875 | 7% | 14,888 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,111 | 17% | 6,600 | 6% | 17,400 | 5% | 23,580 |
| Concourse local | Tremont Av | 174-175 Sts | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,109 | 31% | 3,600 | 16% | 7,000 | 12% | 9,060 |
| Fulton St local | Broadway Junction | Rockaway Av | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,107 | 50% | 2,200 | 19% | 5,800 | 14% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:45 PM to 5:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,104 | 31% | 3,520 | 12% | 9,280 | 9% | 12,576 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,088 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 8:00 AM to 9:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,086 | 25% | 4,320 | 13% | 8,400 | 10% | 10,872 |
| Pelham local | Hunts Point Av | Whitlock Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,085 | 22% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 2:00 PM to 3:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,082 | 22% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Brighton local | Avenue U | Neck Rd | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,082 | 19% | 5,760 | 10% | 11,200 | 7% | 14,496 |
| Broadway local | Rector St | Cortlandt St | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,079 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Sea Beach | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,078 | 30% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 1:45 PM to 2:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,078 | 16% | 6,600 | 6% | 17,400 | 5% | 23,580 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 5:30 PM to 6:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,078 | 31% | 3,500 | 14% | 7,700 | 11% | 10,150 |
| Astoria | 30 Av | Astoria Blvd | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,074 | 30% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Fulton St local | Ralph Av | Rockaway Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,070 | 39% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:30 PM to 6:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,066 | 30% | 3,520 | 11% | 9,280 | 8% | 12,576 |
| Pelham local | Whitlock Av | Elder Av | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,063 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Nassau St | Canal St | Chambers St | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,061 | 30% | 3,520 | 11% | 9,280 | 8% | 12,576 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,060 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 1:15 PM to 2:15 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,059 | 35% | 3,000 | 16% | 6,600 | 12% | 8,700 |
| 8 Av local | 116 St | 110 St | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,059 | 43% | 2,489 | 16% | 6,563 | 12% | 9,052 |
| Sea Beach | 20 Av | 18 Av | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,058 | 29% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,052 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 3:30 PM to 4:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,049 | 34% | 3,080 | 13% | 8,120 | 10% | 11,004 |
| Broadway local | Rector St | Whitehall St-South Ferry | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,042 | 38% | 2,750 | 14% | 7,250 | 11% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:30 AM to 8:30 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,039 | 47% | 2,200 | 18% | 5,800 | 13% | 7,860 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,035 | 16% | 6,600 | 6% | 17,400 | 4% | 23,580 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 4:45 PM to 5:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,032 | 29% | 3,520 | 11% | 9,280 | 8% | 12,576 |
| 4 Av local | 59 St | 53 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,024 | 37% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,012 | 37% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Nassau St | Fulton St | Chambers St | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,010 | 29% | 3,520 | 11% | 9,280 | 8% | 12,576 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 2:30 PM to 3:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,009 | 15% | 6,600 | 6% | 17,400 | 4% | 23,580 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 8:45 AM to 9:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,007 | 29% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,006 | 37% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Jerome Av local | 183 St | Burnside Av | 1:45 PM to 2:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,004 | 25% | 4,000 | 11% | 8,800 | 9% | 11,600 |
| Brighton local | Avenue U | Kings Hwy | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,004 | 17% | 5,760 | 9% | 11,200 | 7% | 14,496 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,001 | 45% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| Culver local | Fort Hamilton Pkwy | Church Av | 5:45 PM to 6:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 999 | 21% | 4,675 | 8% | 12,325 | 6% | 16,912 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 997 | 28% | 3,520 | 11% | 9,280 | 8% | 12,576 |
| Broadway local | Whitehall St-South Ferry | Rector St | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 997 | 36% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 993 | 30% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 993 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Jerome Av local | 183 St | Fordham Rd | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 991 | 25% | 4,000 | 11% | 8,800 | 9% | 11,600 |
| 8 Av local | 125 St | 116 St | 9:45 AM to 10:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 986 | 40% | 2,489 | 15% | 6,563 | 11% | 9,052 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 2:00 PM to 3:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 985 | 30% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Concourse local | Tremont Av | 182-183 Sts | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 984 | 27% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 981 | 36% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 12:00 PM to 1:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 981 | 20% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Pelham local | Elder Av | Morrison Av-Soundview | 5:30 PM to 6:30 PM | 11 ![6](/src/mta_od_data/bullets/6.svg) | 11.0 | 978 | 18% | 5,500 | 8% | 12,100 | 6% | 15,950 |
| Brighton local | Neck Rd | Sheepshead Bay | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 974 | 17% | 5,760 | 9% | 11,200 | 7% | 14,496 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 972 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 967 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 961 | 44% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 961 | 27% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| White Plains Rd local | Bronx Park East | E 180 St | 8:45 AM to 9:45 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 960 | 32% | 3,000 | 15% | 6,600 | 11% | 8,700 |
| Nostrand Av | Beverly Rd | Church Av | 12:30 PM to 1:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 959 | 24% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| Fulton St local | Liberty Av | Broadway Junction | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 959 | 44% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| 8 Av local | 125 St | 135 St | 11:15 PM to 12:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 957 | 35% | 2,698 | 13% | 7,113 | 10% | 9,910 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 948 | 43% | 2,200 | 16% | 5,800 | 12% | 8,100 |
| Concourse local | 182-183 Sts | Fordham Rd | 4:15 PM to 5:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 944 | 22% | 4,320 | 11% | 8,400 | 9% | 10,872 |
| Astoria | Astoria Blvd | 30 Av | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 944 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 2:00 PM to 3:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 942 | 19% | 5,000 | 9% | 11,000 | 6% | 14,500 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 8:00 PM to 9:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 941 | 27% | 3,500 | 12% | 7,700 | 9% | 10,150 |
| Pelham local | Brook Av | 3 Av-138 St | 8:45 AM to 9:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 938 | 27% | 3,500 | 12% | 7,700 | 9% | 10,150 |
| Pelham local | Cypress Av | Brook Av | 7:15 AM to 8:15 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 938 | 31% | 3,000 | 14% | 6,600 | 11% | 8,700 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 9:15 AM to 10:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 938 | 36% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 6:30 AM to 7:30 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 933 | 37% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 12:00 PM to 1:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 932 | 34% | 2,750 | 13% | 7,250 | 9% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 930 | 26% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Concourse local | 182-183 Sts | Tremont Av | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 923 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Sea Beach | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 923 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Culver local | Ditmas Av | Church Av | 1:15 PM to 2:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 918 | 28% | 3,300 | 11% | 8,700 | 8% | 11,790 |
| Fulton St local | Van Siclen Av | Liberty Av | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 912 | 41% | 2,200 | 16% | 5,800 | 11% | 8,100 |
| Sea Beach | Bay Pkwy | 20 Av | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 912 | 25% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Nostrand Av | Church Av | Beverly Rd | 6:45 PM to 7:45 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 903 | 30% | 3,000 | 14% | 6,600 | 10% | 8,700 |
| Fulton St local | Shepherd Av | Van Siclen Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 901 | 41% | 2,200 | 16% | 5,800 | 11% | 8,100 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 8:30 AM to 9:30 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 899 | 30% | 3,000 | 14% | 6,600 | 10% | 8,700 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 11:45 AM to 12:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 899 | 18% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Brighton local | Neck Rd | Avenue U | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 898 | 16% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Nassau St | Chambers St | Fulton St | 3:45 PM to 4:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 897 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 6:15 AM to 7:15 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 895 | 36% | 2,500 | 16% | 5,500 | 12% | 7,250 |
| Jamaica local | Kosciuszko St | Gates Av | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 893 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| 8 Av local | 135 St | 145 St | 11:15 PM to 12:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 892 | 33% | 2,698 | 13% | 7,113 | 9% | 9,910 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 891 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Jamaica local | Kosciuszko St | Myrtle Av | 11:00 AM to 12:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 887 | 34% | 2,640 | 13% | 6,960 | 9% | 9,432 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 883 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 880 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 870 | 17% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Jerome Av local | Fordham Rd | 183 St | 1:45 PM to 2:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 870 | 22% | 4,000 | 10% | 8,800 | 8% | 11,600 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 6:45 PM to 7:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 865 | 22% | 3,850 | 9% | 10,150 | 6% | 14,175 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 10:45 PM to 11:45 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 865 | 20% | 4,400 | 7% | 11,600 | 5% | 15,720 |
| Pelham local | Hunts Point Av | Longwood Av | 8:45 AM to 9:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 860 | 25% | 3,500 | 11% | 7,700 | 8% | 10,150 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 860 | 31% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 2:30 PM to 3:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 859 | 28% | 3,080 | 11% | 8,120 | 8% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 9:00 AM to 10:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 859 | 33% | 2,640 | 12% | 6,960 | 9% | 9,432 |
| 8 Av local | 135 St | 125 St | 9:45 AM to 10:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 855 | 34% | 2,489 | 13% | 6,563 | 9% | 9,052 |
| Fulton St local | Euclid Av | Shepherd Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 851 | 39% | 2,200 | 15% | 5,800 | 11% | 8,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 851 | 31% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 1:15 PM to 2:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 849 | 21% | 4,000 | 10% | 8,800 | 7% | 11,600 |
| Brighton local | Sheepshead Bay | Neck Rd | 2:00 PM to 3:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 847 | 15% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 6:45 PM to 7:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 839 | 22% | 3,850 | 8% | 10,150 | 6% | 14,175 |
| White Plains Rd local | E 180 St | Bronx Park East | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 835 | 21% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Pelham local | Elder Av | Whitlock Av | 7:15 AM to 8:15 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 834 | 28% | 3,000 | 13% | 6,600 | 10% | 8,700 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 834 | 25% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 833 | 24% | 3,500 | 11% | 7,700 | 8% | 10,150 |
| Pelham local | Whitlock Av | Hunts Point Av | 9:15 AM to 10:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 833 | 21% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 6:00 PM to 7:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 825 | 30% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| 8 Av local | 145 St | 135 St | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 822 | 37% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 6:15 PM to 7:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 819 | 23% | 3,500 | 11% | 7,700 | 8% | 10,150 |
| Pelham local | Longwood Av | E 149 St | 7:30 AM to 8:30 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 817 | 27% | 3,000 | 12% | 6,600 | 9% | 8,700 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 814 | 16% | 5,000 | 7% | 11,000 | 6% | 14,500 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 10:30 PM to 11:30 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 805 | 18% | 4,400 | 7% | 11,600 | 5% | 15,720 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 802 | 29% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 801 | 22% | 3,600 | 11% | 7,000 | 9% | 9,060 |
| Jamaica local | Gates Av | Kosciuszko St | 8:30 AM to 9:30 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 798 | 36% | 2,200 | 14% | 5,800 | 10% | 7,860 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 6:00 PM to 7:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 798 | 16% | 5,000 | 7% | 11,000 | 6% | 14,500 |
| Culver local | 18 Av | Ditmas Av | 8:15 AM to 9:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 794 | 29% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 794 | 23% | 3,520 | 9% | 9,280 | 6% | 12,576 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 1:15 PM to 2:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 789 | 23% | 3,500 | 10% | 7,700 | 8% | 10,150 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 789 | 20% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Concourse local | Fordham Rd | 182-183 Sts | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 788 | 22% | 3,600 | 11% | 7,000 | 9% | 9,060 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 787 | 20% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Culver local | Church Av | Ditmas Av | 5:00 PM to 6:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 784 | 24% | 3,300 | 9% | 8,700 | 7% | 11,790 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 781 | 22% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| SAS Phase 1 | 96 St | 86 St | 12:30 PM to 1:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 780 | 14% | 5,760 | 7% | 11,200 | 5% | 14,496 |
| SAS Phase 1 | 86 St | 96 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 779 | 14% | 5,760 | 7% | 11,200 | 5% | 14,496 |
| Sea Beach | Bay Pkwy | Kings Hwy | 4:30 PM to 5:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 778 | 18% | 4,320 | 9% | 8,400 | 7% | 10,872 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 12:15 PM to 1:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 776 | 19% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 3:45 PM to 4:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 766 | 22% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 2:15 PM to 3:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 763 | 25% | 3,080 | 9% | 8,120 | 7% | 11,004 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 762 | 28% | 2,750 | 11% | 7,250 | 8% | 10,125 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 8:00 AM to 9:00 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 759 | 34% | 2,200 | 13% | 5,800 | 10% | 7,860 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 758 | 15% | 5,000 | 7% | 11,000 | 5% | 14,500 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 753 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 751 | 27% | 2,750 | 10% | 7,250 | 8% | 9,825 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 750 | 23% | 3,248 | 9% | 8,563 | 6% | 11,935 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 746 | 21% | 3,600 | 11% | 7,000 | 8% | 9,060 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 739 | 18% | 4,000 | 8% | 8,800 | 6% | 11,600 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 738 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Jamaica local | Gates Av | Halsey St | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 734 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Pelham local | St Lawrence Av | Parkchester | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 731 | 15% | 5,000 | 7% | 11,000 | 5% | 14,500 |
| Culver local | Avenue I | 18 Av | 8:15 AM to 9:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 727 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Pelham local | Morrison Av-Soundview | Elder Av | 7:15 AM to 8:15 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 722 | 24% | 3,000 | 11% | 6,600 | 8% | 8,700 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 721 | 20% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 4:45 PM to 5:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 718 | 23% | 3,080 | 9% | 8,120 | 7% | 11,004 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 7:00 PM to 8:00 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 718 | 24% | 3,000 | 11% | 6,600 | 8% | 8,700 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 11:00 AM to 12:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 715 | 14% | 5,000 | 7% | 11,000 | 5% | 14,500 |
| Jamaica local | Halsey St | Gates Av | 8:15 AM to 9:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 715 | 33% | 2,200 | 12% | 5,800 | 9% | 7,860 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 714 | 20% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Fulton St local | Shepherd Av | Euclid Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 708 | 22% | 3,248 | 8% | 8,563 | 6% | 11,935 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 708 | 18% | 4,000 | 8% | 8,800 | 6% | 11,600 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 708 | 20% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| 8 Av local | 155 St | 145 St | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 707 | 32% | 2,200 | 12% | 5,800 | 9% | 8,100 |
| Culver local | Bay Pkwy | Avenue I | 9:00 AM to 10:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 706 | 21% | 3,300 | 8% | 8,700 | 6% | 11,790 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 2:00 PM to 3:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 706 | 12% | 5,760 | 6% | 11,200 | 5% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 2:00 PM to 3:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 705 | 14% | 5,000 | 6% | 11,000 | 5% | 14,500 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 4:45 PM to 5:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 702 | 23% | 3,080 | 9% | 8,120 | 6% | 11,004 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 699 | 12% | 5,760 | 6% | 11,200 | 5% | 14,496 |
| Canarsie | Broadway Junction | Atlantic Av | 7:00 PM to 8:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 696 | 12% | 5,720 | 5% | 15,080 | 3% | 20,436 |
| 8 Av local | 145 St | 155 St | 11:45 PM to 12:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 695 | 32% | 2,200 | 12% | 5,800 | 9% | 8,100 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 693 | 20% | 3,520 | 7% | 9,280 | 6% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 5:45 PM to 6:45 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 693 | 22% | 3,080 | 9% | 8,120 | 6% | 11,004 |
| Culver local | Avenue N | Bay Pkwy | 8:00 AM to 9:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 690 | 25% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 689 | 20% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Queens Blvd local | 169 St | Parsons Blvd | 8:30 AM to 9:30 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 681 | 25% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 11:00 AM to 12:00 PM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 679 | 15% | 4,500 | 7% | 9,900 | 5% | 13,050 |
| Jamaica local | Chauncey St | Halsey St | 4:45 PM to 5:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 679 | 19% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 678 | 19% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Canarsie | Atlantic Av | Sutter Av | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 678 | 10% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 3:45 PM to 4:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 677 | 22% | 3,080 | 8% | 8,120 | 6% | 11,004 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 12:30 PM to 1:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 675 | 20% | 3,300 | 8% | 8,700 | 6% | 12,150 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 674 | 19% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Myrtle Av | Central Av | Knickerbocker Av | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 673 | 19% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Jamaica local | Broadway Junction | Chauncey St | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 671 | 19% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 6:15 PM to 7:15 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 670 | 17% | 3,850 | 7% | 10,150 | 5% | 14,175 |
| Culver local | Ditmas Av | 18 Av | 5:15 PM to 6:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 668 | 20% | 3,300 | 8% | 8,700 | 6% | 11,790 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 663 | 19% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Canarsie | Atlantic Av | Broadway Junction | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 659 | 10% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Sea Beach | Kings Hwy | Bay Pkwy | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 657 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 3:00 PM to 4:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 657 | 19% | 3,500 | 9% | 7,700 | 6% | 10,150 |
| White Plains Rd local | Burke Av | Allerton Av | 8:15 AM to 9:15 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 656 | 22% | 3,000 | 10% | 6,600 | 8% | 8,700 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:45 PM to 12:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 656 | 30% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Canarsie | Sutter Av | Atlantic Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 655 | 10% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 653 | 16% | 4,000 | 7% | 8,800 | 6% | 11,600 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 1:45 PM to 2:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 651 | 16% | 4,000 | 7% | 8,800 | 6% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 1:15 PM to 2:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 651 | 19% | 3,500 | 8% | 7,700 | 6% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 650 | 15% | 4,320 | 8% | 8,400 | 6% | 10,872 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 649 | 18% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Fulton St local | Broadway Junction | Liberty Av | 11:00 PM to 12:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 649 | 24% | 2,698 | 9% | 7,113 | 7% | 9,910 |
| Jamaica local | Chauncey St | Broadway Junction | 5:30 PM to 6:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 649 | 18% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Canarsie | Sutter Av | Livonia Av | 4:15 PM to 5:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 648 | 10% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Jamaica local | Halsey St | Chauncey St | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 646 | 18% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 641 | 13% | 5,000 | 6% | 11,000 | 4% | 14,500 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 8:30 AM to 9:30 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 638 | 18% | 3,500 | 8% | 7,700 | 6% | 10,150 |
| Myrtle Av | Central Av | Myrtle Av | 10:45 AM to 11:45 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 637 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 635 | 29% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Myrtle Av | Knickerbocker Av | Central Av | 3:15 PM to 4:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 632 | 21% | 3,080 | 8% | 8,120 | 6% | 11,004 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 631 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 6:15 AM to 7:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 4.0 | 627 | 29% | 2,148 | 11% | 5,663 | 8% | 7,885 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 6:00 PM to 7:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 612 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Canarsie | Livonia Av | Sutter Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 603 | 9% | 6,600 | 3% | 17,400 | 3% | 23,580 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 600 | 17% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Myrtle Av | Seneca Av | Forest Av | 6:00 PM to 7:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 598 | 19% | 3,080 | 7% | 8,120 | 5% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 598 | 17% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 8:30 AM to 9:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 597 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 595 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 594 | 17% | 3,600 | 8% | 7,000 | 7% | 9,060 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 588 | 36% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 586 | 17% | 3,520 | 6% | 9,280 | 5% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 584 | 35% | 1,650 | 13% | 4,350 | 10% | 6,075 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 2:00 PM to 3:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 581 | 12% | 5,000 | 5% | 11,000 | 4% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 579 | 35% | 1,650 | 13% | 4,350 | 10% | 6,075 |
| Pelham local | Parkchester | St Lawrence Av | 9:00 AM to 10:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 573 | 14% | 4,000 | 7% | 8,800 | 5% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 6:30 PM to 7:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 572 | 16% | 3,500 | 7% | 7,700 | 6% | 10,150 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 2:30 PM to 3:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 572 | 22% | 2,640 | 8% | 6,960 | 6% | 9,432 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 8:00 AM to 9:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 569 | 13% | 4,500 | 6% | 9,900 | 4% | 13,050 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 10:15 AM to 11:15 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 568 | 22% | 2,640 | 8% | 6,960 | 6% | 9,432 |
| White Plains Rd local | Allerton Av | Burke Av | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 561 | 14% | 4,000 | 6% | 8,800 | 5% | 11,600 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 559 | 16% | 3,600 | 8% | 7,000 | 6% | 9,060 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 555 | 14% | 4,000 | 6% | 8,800 | 5% | 11,600 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 6:00 AM to 7:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 4.0 | 552 | 26% | 2,148 | 10% | 5,663 | 7% | 7,885 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 2:00 PM to 3:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 545 | 14% | 4,000 | 6% | 8,800 | 5% | 11,600 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 544 | 14% | 4,000 | 6% | 8,800 | 5% | 11,600 |
| Culver local | Bay Pkwy | Avenue N | 5:30 PM to 6:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 537 | 16% | 3,300 | 6% | 8,700 | 5% | 11,790 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 2:45 PM to 3:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 535 | 9% | 5,760 | 5% | 11,200 | 4% | 14,496 |
| Culver local | Avenue P | Avenue N | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 532 | 19% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Culver local | 18 Av | Avenue I | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 529 | 19% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 7:00 PM to 8:00 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 517 | 17% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Sea Beach | Kings Hwy | Avenue U | 6:30 PM to 7:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 511 | 12% | 4,320 | 6% | 8,400 | 5% | 10,872 |
| Culver local | Avenue I | Bay Pkwy | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 507 | 18% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 504 | 13% | 4,000 | 6% | 8,800 | 4% | 11,600 |
| Queens Blvd local | 169 St | Jamaica-179 St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 499 | 18% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Culver local | Kings Hwy | Avenue P | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 487 | 18% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 2:45 PM to 3:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 483 | 8% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 480 | 10% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Queens Blvd local | Jamaica-179 St | 169 St | 8:30 AM to 9:30 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 478 | 17% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 2:45 PM to 3:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 472 | 8% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Canarsie | Livonia Av | New Lots Av | 4:00 PM to 5:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 469 | 7% | 6,600 | 3% | 17,400 | 2% | 23,580 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 5:00 PM to 6:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 462 | 15% | 3,000 | 7% | 6,600 | 5% | 8,700 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 461 | 12% | 4,000 | 5% | 8,800 | 4% | 11,600 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 459 | 17% | 2,750 | 6% | 7,250 | 5% | 9,825 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 2:15 PM to 3:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 453 | 14% | 3,300 | 5% | 8,700 | 4% | 11,790 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 450 | 9% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 5:30 PM to 6:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 443 | 10% | 4,320 | 5% | 8,400 | 4% | 10,872 |
| Myrtle Av | Forest Av | Seneca Av | 10:15 AM to 11:15 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 436 | 17% | 2,640 | 6% | 6,960 | 5% | 9,432 |
| Canarsie | New Lots Av | Livonia Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 435 | 7% | 6,600 | 3% | 17,400 | 2% | 23,580 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 8:00 AM to 9:00 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 435 | 15% | 3,000 | 7% | 6,600 | 5% | 8,700 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 2:15 PM to 3:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 431 | 14% | 3,000 | 7% | 6,600 | 5% | 8,700 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 2:45 PM to 3:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 424 | 7% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Sea Beach | Avenue U | Kings Hwy | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 423 | 12% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 2:30 PM to 3:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 423 | 15% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 415 | 25% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 415 | 25% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| Culver local | Avenue N | Avenue P | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 408 | 15% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 401 | 7% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Sea Beach | Avenue U | 86 St | 5:45 PM to 6:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 401 | 9% | 4,320 | 5% | 8,400 | 4% | 10,872 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 396 | 24% | 1,650 | 9% | 4,350 | 7% | 6,075 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 393 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 3:00 PM to 4:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 392 | 12% | 3,300 | 5% | 8,700 | 3% | 11,790 |
| Dyre Av | E 180 St | Morris Park | 3:45 PM to 4:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 390 | 11% | 3,500 | 5% | 7,700 | 4% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 389 | 10% | 4,000 | 4% | 8,800 | 3% | 11,600 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 12:00 PM to 1:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 378 | 11% | 3,300 | 4% | 8,700 | 3% | 12,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 3:45 PM to 4:45 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 375 | 11% | 3,500 | 5% | 7,700 | 4% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 8:00 AM to 9:00 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 374 | 12% | 3,000 | 6% | 6,600 | 4% | 8,700 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 373 | 9% | 4,000 | 4% | 8,800 | 3% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 369 | 10% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| Canarsie | New Lots Av | East 105 St | 4:00 PM to 5:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 367 | 6% | 6,600 | 2% | 17,400 | 2% | 23,580 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 5:30 PM to 6:30 PM | 11 ![6](/src/mta_od_data/bullets/6.svg) | 11.0 | 359 | 7% | 5,500 | 3% | 12,100 | 2% | 15,950 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 357 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 9:15 AM to 10:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 352 | 9% | 4,000 | 4% | 8,800 | 3% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 352 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 10:00 AM to 11:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 349 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:45 PM to 6:45 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 348 | 11% | 3,080 | 4% | 8,120 | 3% | 11,004 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 12:30 PM to 1:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 348 | 10% | 3,500 | 5% | 7,700 | 3% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 343 | 7% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 11:00 AM to 12:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 338 | 7% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 338 | 10% | 3,300 | 4% | 8,700 | 3% | 12,150 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 2:15 PM to 3:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 334 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| Culver local | Avenue P | Kings Hwy | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 333 | 12% | 2,750 | 5% | 7,250 | 3% | 9,825 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 333 | 8% | 4,000 | 4% | 8,800 | 3% | 11,600 |
| Canarsie | East 105 St | New Lots Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 332 | 5% | 6,600 | 2% | 17,400 | 1% | 23,580 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 325 | 9% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 8:45 AM to 9:45 AM | 6 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 322 | 11% | 3,000 | 5% | 6,600 | 4% | 8,700 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 4:00 PM to 5:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 321 | 30% | 1,080 | 15% | 2,100 | 12% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 316 | 19% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Dyre Av | Morris Park | Pelham Pkwy | 4:45 PM to 5:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 315 | 11% | 3,000 | 5% | 6,600 | 4% | 8,700 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 5:30 PM to 6:30 PM | 11 ![6](/src/mta_od_data/bullets/6.svg) | 11.0 | 314 | 6% | 5,500 | 3% | 12,100 | 2% | 15,950 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 8:30 PM to 9:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 310 | 11% | 2,750 | 4% | 7,250 | 3% | 9,825 |
| Dyre Av | Morris Park | E 180 St | 10:15 AM to 11:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 302 | 9% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 10:45 AM to 11:45 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 300 | 6% | 5,040 | 3% | 9,800 | 2% | 12,684 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 2:15 PM to 3:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 300 | 28% | 1,080 | 14% | 2,100 | 11% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 6:45 AM to 7:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 296 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 5:45 PM to 6:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 295 | 4% | 7,040 | 2% | 18,560 | 1% | 25,152 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 295 | 9% | 3,300 | 3% | 8,700 | 3% | 11,790 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 295 | 8% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 1:00 PM to 2:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 279 | 6% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 5:15 PM to 6:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 274 | 8% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 4:30 PM to 5:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 272 | 8% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 8:45 AM to 9:45 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 270 | 9% | 3,000 | 4% | 6,600 | 3% | 8,700 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 268 | 4% | 6,600 | 2% | 17,400 | 1% | 23,580 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 10:00 AM to 11:00 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 268 | 10% | 2,640 | 4% | 6,960 | 3% | 9,432 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 261 | 16% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 260 | 6% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:30 PM to 6:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 255 | 8% | 3,300 | 3% | 8,700 | 2% | 11,790 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 255 | 24% | 1,080 | 12% | 2,100 | 9% | 2,718 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 12:15 PM to 1:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 249 | 7% | 3,500 | 3% | 7,700 | 2% | 10,150 |
| Dyre Av | Pelham Pkwy | Morris Park | 9:00 AM to 10:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 247 | 8% | 3,000 | 4% | 6,600 | 3% | 8,700 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 244 | 5% | 5,000 | 2% | 11,000 | 2% | 14,500 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 244 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 244 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 234 | 9% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 5:45 PM to 6:45 PM | 11 ![6](/src/mta_od_data/bullets/6.svg) | 11.0 | 234 | 4% | 5,500 | 2% | 12,100 | 1% | 15,950 |
| Sea Beach | 86 St | Avenue U | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 233 | 6% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 1:00 PM to 2:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 233 | 8% | 3,000 | 4% | 6,600 | 3% | 8,700 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:15 PM to 6:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 230 | 8% | 3,000 | 3% | 6,600 | 3% | 8,700 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 229 | 6% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 227 | 21% | 1,080 | 11% | 2,100 | 8% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 219 | 13% | 1,650 | 5% | 4,350 | 4% | 6,075 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:45 PM to 5:45 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 218 | 5% | 4,320 | 3% | 8,400 | 2% | 10,872 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:45 AM to 8:45 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 214 | 10% | 2,200 | 4% | 5,800 | 3% | 7,860 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:45 AM to 7:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 212 | 13% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 8:45 AM to 9:45 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 210 | 7% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:45 AM to 8:45 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 204 | 7% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 201 | 12% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 6:00 PM to 7:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 201 | 7% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 200 | 7% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 198 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 198 | 12% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 187 | 5% | 4,000 | 2% | 8,800 | 2% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 187 | 4% | 5,000 | 2% | 11,000 | 1% | 14,500 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 3:00 PM to 4:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 186 | 5% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 12:30 PM to 1:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 184 | 5% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 184 | 4% | 5,000 | 2% | 11,000 | 1% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 6:00 PM to 7:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 183 | 4% | 5,000 | 2% | 11,000 | 1% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 180 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:45 AM to 7:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 178 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Dyre Av | Gun Hill Rd | Baychester Av | 3:45 PM to 4:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 174 | 5% | 3,500 | 2% | 7,700 | 2% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:00 PM to 6:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 173 | 6% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 168 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 166 | 4% | 4,000 | 2% | 8,800 | 1% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 2:45 PM to 3:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 165 | 6% | 2,750 | 2% | 7,250 | 2% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 161 | 3% | 5,000 | 1% | 11,000 | 1% | 14,500 |
| Nassau St | Fulton St | Broad St | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 158 | 4% | 3,520 | 2% | 9,280 | 1% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 1:15 PM to 2:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 156 | 4% | 4,320 | 2% | 8,400 | 1% | 10,872 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 1:00 PM to 2:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 155 | 5% | 3,000 | 2% | 6,600 | 2% | 8,700 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 11:00 AM to 12:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 155 | 3% | 5,000 | 1% | 11,000 | 1% | 14,500 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 2:45 PM to 3:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 154 | 6% | 2,750 | 2% | 7,250 | 2% | 9,825 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 153 | 4% | 4,000 | 2% | 8,800 | 1% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 150 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 6:30 AM to 7:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 150 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Nassau St | Broad St | Fulton St | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 147 | 4% | 3,520 | 2% | 9,280 | 1% | 12,576 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:00 AM to 8:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 145 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 145 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 6:30 AM to 7:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 140 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:30 PM to 6:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 133 | 4% | 3,500 | 2% | 7,700 | 1% | 10,150 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 12:00 PM to 1:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 129 | 4% | 3,000 | 2% | 6,600 | 1% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 6:30 AM to 7:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 126 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 8:30 AM to 9:30 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 126 | 4% | 3,000 | 2% | 6,600 | 1% | 8,700 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 125 | 4% | 3,520 | 1% | 9,280 | 1% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 124 | 3% | 3,600 | 2% | 7,000 | 1% | 9,060 |
| Dyre Av | Baychester Av | Gun Hill Rd | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 122 | 3% | 3,500 | 2% | 7,700 | 1% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 121 | 2% | 5,000 | 1% | 11,000 | 1% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 116 | 7% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 116 | 4% | 2,750 | 2% | 7,250 | 1% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 108 | 2% | 5,000 | 1% | 11,000 | 1% | 14,500 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 104 | 3% | 3,500 | 1% | 7,700 | 1% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 101 | 3% | 4,000 | 1% | 8,800 | 1% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 6:30 AM to 7:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 100 | 6% | 1,650 | 2% | 4,350 | 2% | 6,075 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 2:00 PM to 3:00 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 94 | 4% | 2,640 | 1% | 6,960 | 1% | 9,432 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 8:15 AM to 9:15 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 93 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 1:30 PM to 2:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 74 | 2% | 3,500 | 1% | 7,700 | 1% | 10,150 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 68 | 8% | 825 | 3% | 2,175 | 2% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 3:15 PM to 4:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 46 | 6% | 825 | 2% | 2,175 | 2% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:30 PM to 5:30 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 42 | 5% | 825 | 2% | 2,175 | 1% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 3:15 PM to 4:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 34 | 4% | 825 | 2% | 2,175 | 1% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:45 PM to 5:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 33 | 4% | 825 | 1% | 2,175 | 1% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 2:45 PM to 3:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 30 | 4% | 825 | 1% | 2,175 | 1% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 4:30 PM to 5:30 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 27 | 3% | 825 | 1% | 2,175 | 1% | 3,038 |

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
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,035 | 183% | 2,750 | 69% | 7,250 | 51% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,906 | 178% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,847 | 176% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 23 St | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,774 | 174% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 3:45 PM to 4:45 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 3,792 | 172% | 2,200 | 65% | 5,800 | 48% | 7,860 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,564 | 166% | 2,750 | 63% | 7,250 | 46% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,539 | 165% | 2,750 | 63% | 7,250 | 46% | 9,825 |
| 6 Av local | 23 St | 14 St | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,534 | 165% | 2,750 | 63% | 7,250 | 46% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,465 | 162% | 2,750 | 62% | 7,250 | 45% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,367 | 159% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 53 St | 7 Av | 5 Av/53 St | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,347 | 158% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,241 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,201 | 153% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,193 | 152% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,134 | 150% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,103 | 149% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,930 | 119% | 3,300 | 54% | 7,260 | 41% | 9,570 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,296 | 105% | 5,040 | 54% | 9,800 | 42% | 12,684 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,908 | 118% | 3,300 | 54% | 7,260 | 41% | 9,570 |
| 6 Av local | 23 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,892 | 142% | 2,750 | 54% | 7,250 | 40% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,476 | 140% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,761 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,766 | 114% | 3,300 | 52% | 7,260 | 39% | 9,570 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,674 | 134% | 2,750 | 51% | 7,250 | 37% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:45 AM to 9:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 2,929 | 133% | 2,200 | 51% | 5,800 | 37% | 7,860 |
| 6 Av local | 14 St | 23 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,627 | 132% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:30 PM to 6:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,379 | 109% | 4,000 | 50% | 8,800 | 38% | 11,600 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,582 | 109% | 3,300 | 49% | 7,260 | 37% | 9,570 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 6:45 PM to 7:45 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,330 | 108% | 4,000 | 49% | 8,800 | 37% | 11,600 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,545 | 129% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 10:15 AM to 11:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,531 | 128% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,518 | 128% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 8:45 AM to 9:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 2,814 | 128% | 2,200 | 49% | 5,800 | 36% | 7,860 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,495 | 127% | 2,750 | 48% | 7,250 | 36% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 10:15 PM to 11:15 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,494 | 106% | 3,300 | 48% | 7,260 | 37% | 9,570 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 10:15 PM to 11:15 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,494 | 106% | 3,300 | 48% | 7,260 | 37% | 9,570 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,450 | 125% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 2,091 | 105% | 2,000 | 48% | 4,400 | 36% | 5,800 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,312 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,430 | 125% | 2,750 | 47% | 7,250 | 35% | 9,825 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,309 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 6:15 PM to 7:15 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,154 | 104% | 4,000 | 47% | 8,800 | 36% | 11,600 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,422 | 124% | 2,750 | 47% | 7,250 | 35% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,420 | 104% | 3,300 | 47% | 7,260 | 36% | 9,570 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,391 | 103% | 3,300 | 47% | 7,260 | 35% | 9,570 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:00 PM to 11:00 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,390 | 103% | 3,300 | 47% | 7,260 | 35% | 9,570 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,367 | 122% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 6:45 PM to 7:45 PM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 3,574 | 102% | 3,500 | 46% | 7,700 | 35% | 10,150 |
| 53 St | Queens Plaza | Court Sq-23 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,363 | 122% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| Broadway express | 14 St-Union Sq | Canal St | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,541 | 90% | 5,040 | 46% | 9,800 | 36% | 12,684 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,016 | 121% | 2,489 | 46% | 6,563 | 33% | 9,052 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 10:45 PM to 11:45 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,333 | 101% | 3,300 | 46% | 7,260 | 35% | 9,570 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,318 | 121% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 6:45 PM to 7:45 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,005 | 100% | 4,000 | 46% | 8,800 | 35% | 11,600 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,284 | 119% | 2,750 | 45% | 7,250 | 33% | 9,825 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,438 | 88% | 5,040 | 45% | 9,800 | 35% | 12,684 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,165 | 88% | 3,600 | 45% | 7,000 | 35% | 9,060 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,215 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,211 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| Flushing local | 61 St-Woodside | 69 St | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,178 | 96% | 3,300 | 44% | 7,260 | 33% | 9,570 |
| Flushing local | 69 St | 74 St-Broadway | 10:30 PM to 11:30 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,178 | 96% | 3,300 | 44% | 7,260 | 33% | 9,570 |
| Broadway-7 Av local | 72 St | 79 St | 7:00 PM to 8:00 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,848 | 96% | 4,000 | 44% | 8,800 | 33% | 11,600 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,315 | 96% | 4,500 | 44% | 9,900 | 33% | 13,050 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 7:00 PM to 8:00 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,833 | 96% | 4,000 | 44% | 8,800 | 33% | 11,600 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,909 | 95% | 2,000 | 43% | 4,400 | 33% | 5,800 |
| 8 Av local | 81 St | 72 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,833 | 114% | 2,489 | 43% | 6,563 | 31% | 9,052 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,701 | 95% | 4,950 | 43% | 10,890 | 33% | 14,355 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 10:45 PM to 11:45 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,103 | 94% | 3,300 | 43% | 7,260 | 32% | 9,570 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 1:30 PM to 2:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,135 | 94% | 4,400 | 43% | 9,680 | 32% | 12,760 |
| Lexington Av express | 125 St | 86 St | 6:00 AM to 7:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,875 | 94% | 2,000 | 43% | 4,400 | 32% | 5,800 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 6:30 PM to 7:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,738 | 93% | 4,000 | 42% | 8,800 | 32% | 11,600 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 6,065 | 93% | 6,500 | 42% | 14,300 | 32% | 18,850 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,840 | 111% | 5,239 | 42% | 13,813 | 31% | 18,877 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,771 | 111% | 2,489 | 42% | 6,563 | 31% | 9,052 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 10:00 PM to 11:00 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,059 | 93% | 3,300 | 42% | 7,260 | 32% | 9,570 |
| Lexington Av local | 51 St | Grand Central-42 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,633 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,849 | 92% | 2,000 | 42% | 4,400 | 32% | 5,800 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,039 | 110% | 2,750 | 42% | 7,250 | 31% | 9,825 |
| Lexington Av express | 86 St | 59 St | 6:45 AM to 7:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,820 | 91% | 2,000 | 41% | 4,400 | 31% | 5,800 |
| White Plains Rd local | Prospect Av | Jackson Av | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,805 | 90% | 2,000 | 41% | 4,400 | 31% | 5,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 11:00 AM to 12:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,943 | 90% | 4,400 | 41% | 9,680 | 31% | 12,760 |
| Lexington Av local | Grand Central-42 St | 33 St | 10:15 AM to 11:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,567 | 89% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| Broadway-7 Av local | 79 St | 86 St | 7:00 PM to 8:00 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,567 | 89% | 4,000 | 41% | 8,800 | 31% | 11,600 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 6:15 PM to 7:15 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,559 | 89% | 4,000 | 40% | 8,800 | 31% | 11,600 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,930 | 107% | 2,750 | 40% | 7,250 | 30% | 9,825 |
| Lexington Av local | 33 St | 28 St | 10:15 AM to 11:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 3,105 | 89% | 3,500 | 40% | 7,700 | 31% | 10,150 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 6:30 AM to 7:30 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,774 | 89% | 2,000 | 40% | 4,400 | 31% | 5,800 |
| Lexington Av local | 28 St | 23 St-Baruch College | 10:15 AM to 11:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,544 | 89% | 4,000 | 40% | 8,800 | 31% | 11,600 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,726 | 90% | 6,350 | 40% | 14,250 | 30% | 18,885 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,406 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,623 | 105% | 2,489 | 40% | 6,563 | 29% | 9,052 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,907 | 78% | 5,040 | 40% | 9,800 | 31% | 12,684 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 2,221 | 77% | 2,880 | 40% | 5,600 | 31% | 7,248 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,452 | 104% | 5,239 | 39% | 13,813 | 29% | 18,877 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 1:30 PM to 2:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,818 | 87% | 4,400 | 39% | 9,680 | 30% | 12,760 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,746 | 76% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,606 | 86% | 6,500 | 39% | 14,300 | 30% | 18,850 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,020 | 86% | 7,000 | 39% | 15,400 | 30% | 20,300 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 6:00 AM to 7:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,715 | 86% | 2,000 | 39% | 4,400 | 30% | 5,800 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,704 | 75% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,508 | 85% | 6,500 | 39% | 14,300 | 29% | 18,850 |
| White Plains Rd local | Intervale Av | Prospect Av | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,689 | 84% | 2,000 | 38% | 4,400 | 29% | 5,800 |
| Canarsie | 14 St-Union Sq | 3 Av | 6:15 PM to 7:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,234 | 101% | 6,160 | 38% | 16,240 | 28% | 22,008 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 6:30 PM to 7:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,372 | 84% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Canarsie | 3 Av | 1 Av | 6:45 PM to 7:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 5,321 | 101% | 5,280 | 38% | 13,920 | 28% | 18,864 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 5:30 PM to 6:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,578 | 83% | 5,500 | 38% | 12,100 | 29% | 15,950 |
| Lexington Av express | 59 St | Grand Central-42 St | 6:45 AM to 7:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,663 | 83% | 2,000 | 38% | 4,400 | 29% | 5,800 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,376 | 85% | 6,350 | 38% | 14,250 | 28% | 18,885 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 1:00 PM to 2:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,380 | 83% | 6,500 | 38% | 14,300 | 29% | 18,850 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 11:00 AM to 12:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,642 | 83% | 4,400 | 38% | 9,680 | 29% | 12,760 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,721 | 99% | 2,750 | 38% | 7,250 | 28% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 10:45 AM to 11:45 AM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,059 | 82% | 4,950 | 37% | 10,890 | 28% | 14,355 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,236 | 98% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 10:45 AM to 11:45 AM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,040 | 82% | 4,950 | 37% | 10,890 | 28% | 14,355 |
| White Plains Rd local | Simpson St | Intervale Av | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,632 | 82% | 2,000 | 37% | 4,400 | 28% | 5,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 11:00 AM to 12:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,590 | 82% | 4,400 | 37% | 9,680 | 28% | 12,760 |
| Broadway-7 Av local | 86 St | 96 St | 7:00 PM to 8:00 PM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 2,849 | 81% | 3,500 | 37% | 7,700 | 28% | 10,150 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,586 | 72% | 3,600 | 37% | 7,000 | 29% | 9,060 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 10:45 AM to 11:45 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,570 | 81% | 4,400 | 37% | 9,680 | 28% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 10:00 PM to 11:00 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 2,676 | 81% | 3,300 | 37% | 7,260 | 28% | 9,570 |
| Lexington Av local | Grand Central-42 St | 51 St | 6:30 PM to 7:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,835 | 81% | 3,500 | 37% | 7,700 | 28% | 10,150 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,727 | 84% | 5,630 | 37% | 12,850 | 28% | 17,073 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,180 | 96% | 3,300 | 37% | 8,700 | 26% | 12,150 |
| 8 Av local | 50 St | 42 St-PABT | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,041 | 96% | 5,239 | 36% | 13,813 | 27% | 18,877 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:15 AM to 8:15 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,605 | 80% | 2,000 | 36% | 4,400 | 28% | 5,800 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 1:15 PM to 2:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,975 | 80% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| Broadway local | 23 St | 28 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,134 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,516 | 70% | 5,040 | 36% | 9,800 | 28% | 12,684 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,929 | 79% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,107 | 94% | 3,300 | 36% | 8,700 | 26% | 12,150 |
| Lexington Av local | 68 St-Hunter College | 59 St | 5:45 PM to 6:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,129 | 78% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,519 | 78% | 4,500 | 36% | 9,900 | 27% | 13,050 |
| Broadway-7 Av local | 79 St | 72 St | 9:45 AM to 10:45 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,127 | 78% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Lexington Av local | 28 St | 33 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,906 | 78% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,979 | 69% | 4,320 | 35% | 8,400 | 27% | 10,872 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,454 | 69% | 9,360 | 35% | 18,200 | 27% | 23,556 |
| Canarsie | 1 Av | Bedford Av | 6:45 PM to 7:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 4,914 | 93% | 5,280 | 35% | 13,920 | 26% | 18,864 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 10:45 AM to 11:45 AM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 3,844 | 78% | 4,950 | 35% | 10,890 | 27% | 14,355 |
| Lexington Av local | 33 St | Grand Central-42 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,878 | 78% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 10:45 PM to 11:45 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 2,558 | 78% | 3,300 | 35% | 7,260 | 27% | 9,570 |
| Lexington Av local | 23 St-Baruch College | 28 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,864 | 77% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 6:30 PM to 7:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,696 | 77% | 3,500 | 35% | 7,700 | 27% | 10,150 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 1:15 PM to 2:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,385 | 77% | 4,400 | 35% | 9,680 | 27% | 12,760 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 3:30 PM to 4:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,444 | 68% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| Broadway local | 49 St | Times Sq-42 St | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,970 | 78% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| 53 St | 5 Av/53 St | 7 Av | 2:15 PM to 3:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,525 | 92% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 10:15 AM to 11:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,508 | 91% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| 8 Av local | Chambers St | Canal St | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,266 | 91% | 2,489 | 35% | 6,563 | 25% | 9,052 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,753 | 91% | 5,239 | 34% | 13,813 | 25% | 18,877 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,408 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 6:30 PM to 7:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,021 | 76% | 4,000 | 34% | 8,800 | 26% | 11,600 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 10:45 AM to 11:45 AM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 3,723 | 75% | 4,950 | 34% | 10,890 | 26% | 14,355 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 2:15 PM to 3:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 1:15 PM to 2:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,373 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| 8 Av local | 72 St | 81 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,218 | 89% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 3:45 PM to 4:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,364 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,361 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| 8 Av local | 14 St | 23 St | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,626 | 88% | 5,239 | 33% | 13,813 | 25% | 18,877 |
| Broadway local | 14 St-Union Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,771 | 75% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Culver local | Bergen St | Jay St-MetroTech | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,417 | 88% | 2,750 | 33% | 7,250 | 25% | 9,825 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,605 | 88% | 5,239 | 33% | 13,813 | 24% | 18,877 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 10:45 AM to 11:45 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,216 | 73% | 4,400 | 33% | 9,680 | 25% | 12,760 |
| Broadway-7 Av express | 14 St | Chambers St | 5:45 PM to 6:45 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 4,375 | 73% | 6,000 | 33% | 13,200 | 25% | 17,400 |
| Broadway-7 Av local | 86 St | 79 St | 9:45 AM to 10:45 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 2,913 | 73% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| Broadway express | Canal St | 14 St-Union Sq | 1:30 PM to 2:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,239 | 64% | 5,040 | 33% | 9,800 | 26% | 12,684 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 10:30 AM to 11:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,907 | 73% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,701 | 74% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,383 | 87% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,009 | 87% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,655 | 63% | 5,760 | 33% | 11,200 | 25% | 14,496 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 PM to 7:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,860 | 71% | 4,000 | 32% | 8,800 | 25% | 11,600 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,182 | 63% | 5,040 | 32% | 9,800 | 25% | 12,684 |
| Broadway local | 34 St-Herald Sq | 28 St | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,164 | 74% | 5,630 | 32% | 12,850 | 24% | 17,073 |
| White Plains Rd local | Freeman St | Simpson St | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,425 | 71% | 2,000 | 32% | 4,400 | 25% | 5,800 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,262 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,339 | 85% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,155 | 63% | 5,040 | 32% | 9,800 | 25% | 12,684 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 2,833 | 71% | 4,000 | 32% | 8,800 | 24% | 11,600 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 10:45 AM to 11:45 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,108 | 71% | 4,400 | 32% | 9,680 | 24% | 12,760 |
| Broadway-7 Av express | 96 St | 72 St | 9:15 AM to 10:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 3,519 | 70% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 6:15 PM to 7:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,759 | 70% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Lexington Av local | 51 St | 59 St | 6:30 PM to 7:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,808 | 70% | 4,000 | 32% | 8,800 | 24% | 11,600 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,233 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 2,764 | 84% | 3,300 | 32% | 8,700 | 23% | 11,790 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:00 AM to 10:00 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 2,093 | 70% | 3,000 | 32% | 6,600 | 24% | 8,700 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 6:00 PM to 7:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 4,170 | 70% | 6,000 | 32% | 13,200 | 24% | 17,400 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,537 | 61% | 5,760 | 32% | 11,200 | 24% | 14,496 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 7:30 AM to 8:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,387 | 69% | 2,000 | 32% | 4,400 | 24% | 5,800 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 6:45 AM to 7:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,385 | 69% | 2,000 | 31% | 4,400 | 24% | 5,800 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,803 | 83% | 5,789 | 31% | 15,263 | 23% | 21,202 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 1:15 PM to 2:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,192 | 61% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Lexington Av local | Bleecker St | Astor Pl | 6:30 PM to 7:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,748 | 69% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,264 | 82% | 2,750 | 31% | 7,250 | 23% | 9,825 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 7:00 PM to 8:00 PM | 6 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,112 | 69% | 6,000 | 31% | 13,200 | 24% | 17,400 |
| Astoria | 36 Av | Broadway | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,168 | 60% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 4,763 | 60% | 7,920 | 31% | 15,400 | 24% | 19,932 |
| Broadway-7 Av local | 23 St | 28 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,394 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 7:15 AM to 8:15 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,355 | 68% | 2,000 | 31% | 4,400 | 23% | 5,800 |
| 8 Av local | Canal St | Chambers St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,018 | 81% | 2,489 | 31% | 6,563 | 22% | 9,052 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,018 | 81% | 2,489 | 31% | 6,563 | 22% | 9,052 |
| Lexington Av local | 59 St | 51 St | 5:45 PM to 6:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,705 | 68% | 4,000 | 31% | 8,800 | 23% | 11,600 |
| Canarsie | Bedford Av | Lorimer St | 6:30 PM to 7:30 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 4,632 | 81% | 5,720 | 31% | 15,080 | 23% | 20,436 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,579 | 60% | 4,320 | 31% | 8,400 | 24% | 10,872 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 8:45 AM to 9:45 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 2,024 | 67% | 3,000 | 31% | 6,600 | 23% | 8,700 |
| Broadway local | 28 St | 23 St | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,368 | 69% | 6,350 | 31% | 14,250 | 23% | 18,885 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,663 | 81% | 3,300 | 31% | 8,700 | 22% | 12,150 |
| White Plains Rd local | 174 St | Freeman St | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,346 | 67% | 2,000 | 31% | 4,400 | 23% | 5,800 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,352 | 69% | 6,350 | 31% | 14,250 | 23% | 18,885 |
| Lexington Av express | Grand Central-42 St | 59 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,363 | 67% | 6,500 | 31% | 14,300 | 23% | 18,850 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,133 | 59% | 3,600 | 30% | 7,000 | 24% | 9,060 |
| Broadway-7 Av local | 28 St | 23 St | 9:30 AM to 10:30 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 2,006 | 67% | 3,000 | 30% | 6,600 | 23% | 8,700 |
| Broadway local | 23 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,329 | 68% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| Broadway-7 Av local | 96 St | 86 St | 7:00 AM to 8:00 AM | 4 ![1](/src/mta_od_data/bullets/1.svg) | 4.0 | 1,335 | 67% | 2,000 | 30% | 4,400 | 23% | 5,800 |
| 8 Av local | 34 St-Penn Station | 23 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,191 | 80% | 5,239 | 30% | 13,813 | 22% | 18,877 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,323 | 68% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| Queens Blvd local | Steinway St | 46 St | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 3,958 | 80% | 4,950 | 30% | 13,050 | 22% | 17,685 |
| Canarsie | 1 Av | 3 Av | 9:45 AM to 10:45 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 3,517 | 80% | 4,400 | 30% | 11,600 | 22% | 15,720 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,971 | 59% | 5,040 | 30% | 9,800 | 23% | 12,684 |
| Queens Blvd local | 36 St | Steinway St | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,393 | 80% | 5,500 | 30% | 14,500 | 22% | 19,650 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 7:30 AM to 8:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,331 | 67% | 2,000 | 30% | 4,400 | 23% | 5,800 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 7:45 PM to 8:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,192 | 80% | 2,750 | 30% | 7,250 | 22% | 10,125 |
| Flushing local | 69 St | 61 St-Woodside | 1:45 PM to 2:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,912 | 66% | 4,400 | 30% | 9,680 | 23% | 12,760 |
| Lexington Av local | 68 St-Hunter College | 77 St | 10:45 PM to 11:45 PM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,323 | 66% | 2,000 | 30% | 4,400 | 23% | 5,800 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,586 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Broadway-7 Av express | Chambers St | 14 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 4,290 | 66% | 6,500 | 30% | 14,300 | 23% | 18,850 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 2:45 PM to 3:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,097 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,961 | 79% | 2,489 | 30% | 6,563 | 22% | 9,052 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 6:30 PM to 7:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 2,625 | 66% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 8:45 AM to 9:45 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 1,968 | 66% | 3,000 | 30% | 6,600 | 23% | 8,700 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,676 | 68% | 6,900 | 30% | 15,700 | 22% | 21,210 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,540 | 78% | 5,789 | 30% | 15,263 | 21% | 21,202 |
| Canarsie | 3 Av | 14 St-Union Sq | 9:45 AM to 10:45 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 3,450 | 78% | 4,400 | 30% | 11,600 | 22% | 15,720 |
| Flushing local | 74 St-Broadway | 69 St | 1:45 PM to 2:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,876 | 65% | 4,400 | 30% | 9,680 | 23% | 12,760 |
| Broadway-7 Av express | 72 St | 96 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,564 | 65% | 7,000 | 30% | 15,400 | 22% | 20,300 |
| Canarsie | Bedford Av | 1 Av | 10:00 AM to 11:00 AM | 11 ![L](/src/mta_od_data/bullets/L.svg) | 11.0 | 3,779 | 78% | 4,840 | 30% | 12,760 | 22% | 17,292 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,316 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| 8 Av express | 14 St | 34 St-Penn Station | 7:45 PM to 8:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,139 | 78% | 2,750 | 29% | 7,250 | 21% | 10,125 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,935 | 78% | 2,489 | 29% | 6,563 | 21% | 9,052 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,267 | 65% | 3,500 | 29% | 7,700 | 22% | 10,150 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,560 | 78% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,487 | 78% | 5,789 | 29% | 15,263 | 21% | 21,202 |
| 4 Av local | Union St | 4 Av-9 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,130 | 77% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| Queens Blvd local | 46 St | Northern Blvd | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 3,830 | 77% | 4,950 | 29% | 13,050 | 22% | 17,685 |
| Canarsie | Lorimer St | Graham Av | 7:00 PM to 8:00 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 4,085 | 77% | 5,280 | 29% | 13,920 | 22% | 18,864 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 1:30 PM to 2:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,872 | 57% | 5,040 | 29% | 9,800 | 23% | 12,684 |
| 8 Av local | 23 St | 14 St | 4:30 PM to 5:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,047 | 77% | 5,239 | 29% | 13,813 | 21% | 18,877 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,460 | 57% | 4,320 | 29% | 8,400 | 23% | 10,872 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 8:45 AM to 9:45 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 1,932 | 64% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| Nostrand Av | President St | Sterling St | 6:15 PM to 7:15 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,926 | 64% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 1:15 PM to 2:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,042 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 1:15 PM to 2:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,822 | 64% | 4,400 | 29% | 9,680 | 22% | 12,760 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 6:45 AM to 7:45 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 959 | 64% | 1,500 | 29% | 3,300 | 22% | 4,350 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 7:30 AM to 8:30 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,599 | 64% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,524 | 76% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 10:30 AM to 11:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,132 | 65% | 6,350 | 29% | 14,250 | 22% | 18,885 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 11:45 PM to 12:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,276 | 64% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| Lexington Av local | 77 St | 68 St-Hunter College | 5:45 PM to 6:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,226 | 64% | 3,500 | 29% | 7,700 | 22% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 6:45 AM to 7:45 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 953 | 64% | 1,500 | 29% | 3,300 | 22% | 4,350 |
| 8 Av express | 125 St | 145 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,511 | 76% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 7:30 AM to 8:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,270 | 63% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| 4 Av express | 36 St | Atlantic Av | 9:30 AM to 10:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 4 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,632 | 56% | 6,480 | 29% | 12,600 | 22% | 16,308 |
| Broadway local | 57 St-7 Av | 49 St | 1:45 PM to 2:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,508 | 64% | 7,070 | 29% | 15,650 | 22% | 20,697 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 10:30 AM to 11:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,415 | 56% | 4,320 | 29% | 8,400 | 22% | 10,872 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 7:15 AM to 8:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,262 | 63% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,882 | 76% | 2,489 | 29% | 6,563 | 21% | 9,052 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,415 | 63% | 7,000 | 29% | 15,400 | 22% | 20,300 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 11:00 AM to 12:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,374 | 76% | 5,789 | 29% | 15,263 | 21% | 21,202 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,207 | 63% | 3,500 | 29% | 7,700 | 22% | 10,150 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:45 PM to 6:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,467 | 63% | 5,500 | 29% | 12,100 | 22% | 15,950 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,487 | 65% | 6,900 | 29% | 15,700 | 21% | 21,210 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 7:45 AM to 8:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 1,570 | 63% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 7:30 AM to 8:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,255 | 63% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 10:15 AM to 11:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,354 | 75% | 5,789 | 29% | 15,263 | 21% | 21,202 |
| Lexington Av local | 77 St | 86 St | 10:45 PM to 11:45 PM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,254 | 63% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 10:30 AM to 11:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,567 | 63% | 2,500 | 28% | 5,500 | 22% | 7,250 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 6:45 AM to 7:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,253 | 63% | 2,000 | 28% | 4,400 | 22% | 5,800 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,346 | 75% | 5,789 | 28% | 15,263 | 20% | 21,202 |
| 8 Av express | Canal St | Chambers St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,472 | 75% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,046 | 64% | 6,350 | 28% | 14,250 | 21% | 18,885 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 1:30 PM to 2:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,040 | 64% | 6,350 | 28% | 14,250 | 21% | 18,885 |
| 8 Av express | 125 St | 145 St | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,979 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Broadway-7 Av local | 18 St | 23 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,107 | 62% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| Queens Blvd local | 36 St | Queens Plaza | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,047 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 6:30 PM to 7:30 PM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,788 | 62% | 4,500 | 28% | 9,900 | 21% | 13,050 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,011 | 63% | 6,350 | 28% | 14,250 | 21% | 18,885 |
| Brighton local | Parkside Av | Church Av | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,756 | 55% | 5,040 | 28% | 9,800 | 22% | 12,684 |
| Lexington Av local | Astor Pl | Bleecker St | 10:30 AM to 11:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,474 | 62% | 4,000 | 28% | 8,800 | 21% | 11,600 |
| Queens Blvd local | Northern Blvd | 65 St | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,063 | 74% | 5,500 | 28% | 14,500 | 21% | 19,650 |
| Queens Blvd local | Steinway St | 36 St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,031 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| 8 Av local | 81 St | 86 St | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,837 | 74% | 2,489 | 28% | 6,563 | 20% | 9,052 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,230 | 62% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| Culver local | Jay St-MetroTech | Bergen St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,024 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| Broadway-7 Av local | 23 St | 18 St | 9:00 AM to 10:00 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 1,842 | 61% | 3,000 | 28% | 6,600 | 21% | 8,700 |
| 8 Av local | 86 St | 81 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,828 | 73% | 2,489 | 28% | 6,563 | 20% | 9,052 |
| 4 Av express | 59 St | 36 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,949 | 54% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 7:30 AM to 8:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,225 | 61% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,725 | 54% | 5,040 | 28% | 9,800 | 21% | 12,684 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,139 | 61% | 3,500 | 28% | 7,700 | 21% | 10,150 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 11:45 PM to 12:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,217 | 61% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,403 | 73% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 7:45 AM to 8:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,214 | 61% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:15 PM to 11:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 4,399 | 73% | 6,050 | 28% | 15,950 | 20% | 21,615 |
| Canarsie | Lorimer St | Bedford Av | 10:00 AM to 11:00 AM | 11 ![L](/src/mta_od_data/bullets/L.svg) | 11.0 | 3,516 | 73% | 4,840 | 28% | 12,760 | 20% | 17,292 |
| Concourse local | 145 St | 155 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,928 | 54% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,996 | 73% | 2,750 | 28% | 7,250 | 20% | 9,825 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,925 | 53% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 4:30 PM to 5:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,792 | 72% | 5,239 | 27% | 13,813 | 20% | 18,877 |
| 53 St | 7 Av | 50 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,988 | 72% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,899 | 61% | 6,350 | 27% | 14,250 | 21% | 18,885 |
| Canarsie | Graham Av | Grand St | 7:00 PM to 8:00 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 3,799 | 72% | 5,280 | 27% | 13,920 | 20% | 18,864 |
| Queens Blvd local | 46 St | Steinway St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,973 | 72% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| Concourse local | 155 St | 145 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,902 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,901 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Nostrand Av | Sterling St | President St | 10:30 AM to 11:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,491 | 60% | 2,500 | 27% | 5,500 | 21% | 7,250 |
| Canarsie | Grand St | Montrose Av | 6:45 PM to 7:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 4,073 | 71% | 5,720 | 27% | 15,080 | 20% | 20,436 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 2:45 PM to 3:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,611 | 59% | 4,400 | 27% | 9,680 | 20% | 12,760 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 7:30 PM to 8:30 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,482 | 59% | 2,500 | 27% | 5,500 | 20% | 7,250 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 3,852 | 59% | 6,500 | 27% | 14,300 | 20% | 18,850 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,884 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:45 PM to 6:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,249 | 59% | 5,500 | 27% | 12,100 | 20% | 15,950 |
| Lexington Av local | 96 St | 86 St | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,181 | 59% | 2,000 | 27% | 4,400 | 20% | 5,800 |
| 8 Av express | 145 St | 125 St | 9:45 AM to 10:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,938 | 70% | 2,750 | 27% | 7,250 | 19% | 10,125 |
| Lexington Av local | 86 St | 96 St | 11:00 PM to 12:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,176 | 59% | 2,000 | 27% | 4,400 | 20% | 5,800 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,863 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Broadway-7 Av local | 14 St | 18 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,923 | 58% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| Crosstown | Nassau Av | Metropolitan Av | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,540 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| 8 Av express | Chambers St | Canal St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,310 | 70% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| Astoria | Broadway | 36 Av | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,846 | 51% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Fulton St local | Nostrand Av | Franklin Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,528 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| 4 Av local | Union St | Atlantic Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,910 | 69% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 12:00 AM to 1:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 869 | 58% | 1,500 | 26% | 3,300 | 20% | 4,350 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,897 | 58% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| Broadway local | Prince St | 8 St-NYU | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,746 | 59% | 6,350 | 26% | 14,250 | 20% | 18,885 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,664 | 51% | 7,200 | 26% | 14,000 | 20% | 18,120 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,514 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Broadway-7 Av local | 18 St | 14 St | 9:00 AM to 10:00 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 1,720 | 57% | 3,000 | 26% | 6,600 | 20% | 8,700 |
| Canarsie | Graham Av | Lorimer St | 9:30 AM to 10:30 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 3,011 | 68% | 4,400 | 26% | 11,600 | 19% | 15,720 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,313 | 68% | 1,925 | 26% | 5,075 | 19% | 7,088 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,752 | 68% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| Crosstown | Fulton St | Clinton-Washington Avs | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,310 | 68% | 1,925 | 26% | 5,075 | 18% | 7,088 |
| Eastern Pkwy local | Nevins St | Hoyt St | 7:45 AM to 8:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 1,420 | 57% | 2,500 | 26% | 5,500 | 20% | 7,250 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,806 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,482 | 68% | 6,600 | 26% | 17,400 | 19% | 23,580 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,854 | 67% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,790 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,968 | 56% | 3,500 | 26% | 7,700 | 19% | 10,150 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,122 | 56% | 2,000 | 25% | 4,400 | 19% | 5,800 |
| 8 Av express | 145 St | 168 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,217 | 67% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Canarsie | Montrose Av | Morgan Av | 6:45 PM to 7:45 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 3,830 | 67% | 5,720 | 25% | 15,080 | 19% | 20,436 |
| 4 Av express | 36 St | 59 St | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,775 | 49% | 3,600 | 25% | 7,000 | 20% | 9,060 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 10:15 AM to 11:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,203 | 67% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,835 | 67% | 2,750 | 25% | 7,250 | 19% | 9,825 |
| Crosstown | Broadway | Metropolitan Av | 1:45 PM to 2:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,282 | 67% | 1,925 | 25% | 5,075 | 18% | 7,088 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,658 | 67% | 2,489 | 25% | 6,563 | 18% | 9,052 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 10:00 AM to 11:00 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 2,222 | 56% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,463 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,759 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,184 | 66% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Lexington Av local | 96 St | 103 St | 11:00 PM to 12:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,104 | 55% | 2,000 | 25% | 4,400 | 19% | 5,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 276 | 55% | 500 | 25% | 1,100 | 19% | 1,450 |
| Crosstown | Metropolitan Av | Broadway | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,454 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Queens Blvd local | Northern Blvd | 46 St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,816 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 6:45 AM to 7:45 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 2,176 | 66% | 3,300 | 25% | 8,700 | 18% | 11,790 |
| 4 Av local | Prospect Av | 25 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,813 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Lexington Av local | 86 St | 77 St | 7:00 AM to 8:00 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 1,373 | 55% | 2,500 | 25% | 5,500 | 19% | 7,250 |
| Nostrand Av | Sterling St | Winthrop St | 6:15 PM to 7:15 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,644 | 55% | 3,000 | 25% | 6,600 | 19% | 8,700 |
| Fulton St express | Nostrand Av | Utica Av | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,166 | 66% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Canarsie | Grand St | Graham Av | 9:30 AM to 10:30 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 2,887 | 66% | 4,400 | 25% | 11,600 | 18% | 15,720 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:30 PM to 7:30 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,369 | 55% | 2,500 | 25% | 5,500 | 19% | 7,250 |
| White Plains Rd local | Jackson Av | Prospect Av | 12:00 AM to 1:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 820 | 55% | 1,500 | 25% | 3,300 | 19% | 4,350 |
| Crosstown | Metropolitan Av | Nassau Av | 1:45 PM to 2:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,258 | 65% | 1,925 | 25% | 5,075 | 18% | 7,088 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 6:00 PM to 7:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,998 | 55% | 5,500 | 25% | 12,100 | 19% | 15,950 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,724 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 7:15 AM to 8:15 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,081 | 54% | 2,000 | 25% | 4,400 | 19% | 5,800 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,779 | 65% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,386 | 65% | 5,239 | 25% | 13,813 | 18% | 18,877 |
| Fulton St local | Franklin Av | Nostrand Av | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,608 | 65% | 2,489 | 24% | 6,563 | 18% | 9,052 |
| 8 Av local | 96 St | 86 St | 12:15 PM to 1:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,607 | 65% | 2,489 | 24% | 6,563 | 18% | 9,052 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 7:15 AM to 8:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,152 | 54% | 4,000 | 24% | 8,800 | 19% | 11,600 |
| 8 Av express | 145 St | 125 St | 5:30 AM to 6:30 AM | 3 ![D](/src/mta_od_data/bullets/D.svg) | 3.0 | 1,026 | 48% | 2,160 | 24% | 4,200 | 19% | 5,436 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 7:45 AM to 8:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 2 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,149 | 54% | 4,000 | 24% | 8,800 | 19% | 11,600 |
| Lexington Av local | 103 St | 96 St | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,074 | 54% | 2,000 | 24% | 4,400 | 19% | 5,800 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 6:45 AM to 7:45 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 3 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 2,123 | 64% | 3,300 | 24% | 8,700 | 18% | 11,790 |
| Brighton local | Parkside Av | Prospect Park | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,050 | 47% | 4,320 | 24% | 8,400 | 19% | 10,872 |
| Jerome Av local | 170 St | 167 St | 6:45 AM to 7:45 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,342 | 54% | 2,500 | 24% | 5,500 | 19% | 7,250 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 7:15 AM to 8:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,144 | 54% | 4,000 | 24% | 8,800 | 18% | 11,600 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:00 AM to 9:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 2 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,409 | 54% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:45 PM to 7:45 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,337 | 53% | 2,500 | 24% | 5,500 | 18% | 7,250 |
| Canarsie | Montrose Av | Grand St | 9:30 AM to 10:30 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 2,819 | 64% | 4,400 | 24% | 11,600 | 18% | 15,720 |
| 8 Av local | 86 St | 96 St | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,594 | 64% | 2,489 | 24% | 6,563 | 18% | 9,052 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,407 | 64% | 2,200 | 24% | 5,800 | 17% | 8,100 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 7:45 PM to 8:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,753 | 64% | 2,750 | 24% | 7,250 | 17% | 10,125 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 7:45 PM to 8:45 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,324 | 53% | 2,500 | 24% | 5,500 | 18% | 7,250 |
| Crosstown | 21 St | Greenpoint Av | 4:15 PM to 5:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,220 | 63% | 1,925 | 24% | 5,075 | 17% | 7,088 |
| Crosstown | Clinton-Washington Avs | Classon Av | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,220 | 63% | 1,925 | 24% | 5,075 | 17% | 7,088 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,681 | 47% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Flushing local | 111 St | 103 St-Corona Plaza | 1:15 PM to 2:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,323 | 53% | 4,400 | 24% | 9,680 | 18% | 12,760 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:45 PM to 6:45 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 2,896 | 53% | 5,500 | 24% | 12,100 | 18% | 15,950 |
| Crosstown | Broadway | Flushing Av | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,386 | 63% | 2,200 | 24% | 5,800 | 17% | 8,100 |
| Crosstown | Flushing Av | Broadway | 1:45 PM to 2:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,386 | 63% | 2,200 | 24% | 5,800 | 17% | 8,100 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 7:30 PM to 8:30 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,313 | 53% | 2,500 | 24% | 5,500 | 18% | 7,250 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 7:15 AM to 8:15 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,046 | 52% | 2,000 | 24% | 4,400 | 18% | 5,800 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 6:00 PM to 7:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,873 | 52% | 5,500 | 24% | 12,100 | 18% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,661 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 6:45 AM to 7:45 AM | 4 ![1](/src/mta_od_data/bullets/1.svg) | 4.0 | 1,041 | 52% | 2,000 | 24% | 4,400 | 18% | 5,800 |
| 4 Av local | Prospect Av | 4 Av-9 St | 9:45 AM to 10:45 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,715 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Canarsie | Morgan Av | Jefferson St | 6:45 PM to 7:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 3,289 | 62% | 5,280 | 24% | 13,920 | 17% | 18,864 |
| Astoria | Broadway | 30 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,650 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,367 | 62% | 2,200 | 24% | 5,800 | 17% | 8,100 |
| Lexington Av local | 103 St | 110 St | 11:00 PM to 12:00 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 1,296 | 52% | 2,500 | 24% | 5,500 | 18% | 7,250 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,643 | 46% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 6:00 PM to 7:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,839 | 52% | 5,500 | 23% | 12,100 | 18% | 15,950 |
| 4 Av local | 25 St | 36 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,699 | 62% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 6:45 AM to 7:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) 3 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 2,375 | 62% | 3,850 | 23% | 10,150 | 17% | 13,755 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,853 | 51% | 3,600 | 23% | 7,920 | 18% | 10,440 |
| Crosstown | Nassau Av | Greenpoint Av | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,357 | 62% | 2,200 | 23% | 5,800 | 17% | 8,100 |
| Sea Beach | 59 St | 8 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,636 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Brighton local | Church Av | Beverley Rd | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,618 | 45% | 5,760 | 23% | 11,200 | 18% | 14,496 |
| Flushing local | 103 St-Corona Plaza | 111 St | 2:45 PM to 3:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,261 | 51% | 4,400 | 23% | 9,680 | 18% | 12,760 |
| Lexington Av express | 86 St | 125 St | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 3,338 | 51% | 6,500 | 23% | 14,300 | 18% | 18,850 |
| 4 Av local | 4 Av-9 St | Union St | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,691 | 61% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 6:45 PM to 7:45 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,280 | 51% | 2,500 | 23% | 5,500 | 18% | 7,250 |
| Crosstown | Greenpoint Av | Nassau Av | 2:15 PM to 3:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,349 | 61% | 2,200 | 23% | 5,800 | 17% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 6:30 PM to 7:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 2,043 | 51% | 4,000 | 23% | 8,800 | 18% | 11,600 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 6:45 AM to 7:45 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,009 | 61% | 1,650 | 23% | 4,350 | 17% | 5,895 |
| Broadway local | 8 St-NYU | Prince St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,304 | 52% | 6,350 | 23% | 14,250 | 17% | 18,885 |
| Nostrand Av | Winthrop St | Sterling St | 10:30 AM to 11:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,275 | 51% | 2,500 | 23% | 5,500 | 18% | 7,250 |
| Canarsie | Jefferson St | Morgan Av | 5:45 AM to 6:45 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 806 | 61% | 1,320 | 23% | 3,480 | 17% | 4,716 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,620 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 1:15 PM to 2:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,175 | 61% | 1,925 | 23% | 5,075 | 17% | 7,088 |
| Crosstown | Court Sq | 21 St | 4:15 PM to 5:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,174 | 61% | 1,925 | 23% | 5,075 | 17% | 7,088 |
| Lexington Av local | 110 St | 103 St | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,018 | 51% | 2,000 | 23% | 4,400 | 18% | 5,800 |
| Canarsie | Morgan Av | Montrose Av | 9:30 AM to 10:30 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 2,680 | 61% | 4,400 | 23% | 11,600 | 17% | 15,720 |
| 4 Av local | 36 St | 45 St | 5:45 PM to 6:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,670 | 61% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Queens Blvd local | 65 St | Northern Blvd | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,669 | 61% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 2:45 PM to 3:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,156 | 60% | 1,925 | 23% | 5,075 | 16% | 7,088 |
| White Plains Rd local | Prospect Av | Intervale Av | 12:00 AM to 1:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 751 | 50% | 1,500 | 23% | 3,300 | 17% | 4,350 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 6:00 PM to 7:00 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 2,997 | 50% | 6,000 | 23% | 13,200 | 17% | 17,400 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,314 | 60% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Crosstown | Greenpoint Av | 21 St | 3:30 PM to 4:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,312 | 60% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 6:00 PM to 7:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 2,985 | 50% | 6,000 | 23% | 13,200 | 17% | 17,400 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,147 | 60% | 1,925 | 23% | 5,075 | 16% | 7,088 |
| Culver local | Carroll St | Bergen St | 12:00 PM to 1:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,782 | 60% | 4,675 | 23% | 12,325 | 16% | 16,912 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 7:15 AM to 8:15 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 992 | 50% | 2,000 | 23% | 4,400 | 17% | 5,800 |
| Crosstown | Clinton-Washington Avs | Fulton St | 2:15 PM to 3:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,307 | 59% | 2,200 | 23% | 5,800 | 16% | 8,100 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,264 | 59% | 5,500 | 23% | 14,500 | 17% | 19,650 |
| Brighton local | Church Av | Parkside Av | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,891 | 44% | 4,320 | 23% | 8,400 | 17% | 10,872 |
| Fulton St express | Utica Av | Broadway Junction | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,957 | 59% | 3,300 | 22% | 8,700 | 16% | 12,150 |
| Canarsie | 14 St-Union Sq | 6 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,910 | 59% | 6,600 | 22% | 17,400 | 17% | 23,580 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,572 | 44% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Eastern Pkwy local | Hoyt St | Nevins St | 6:00 PM to 7:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 2,962 | 49% | 6,000 | 22% | 13,200 | 17% | 17,400 |
| Jerome Av local | Mt Eden Av | 170 St | 6:45 AM to 7:45 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,232 | 49% | 2,500 | 22% | 5,500 | 17% | 7,250 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,622 | 59% | 2,750 | 22% | 7,250 | 17% | 9,825 |
| Brighton local | Beverley Rd | Cortelyou Rd | 6:15 PM to 7:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,192 | 44% | 5,040 | 22% | 9,800 | 17% | 12,684 |
| Crosstown | 21 St | Court Sq | 4:00 PM to 5:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,135 | 59% | 1,925 | 22% | 5,075 | 16% | 7,088 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 8:00 AM to 9:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 981 | 49% | 2,000 | 22% | 4,400 | 17% | 5,800 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,616 | 59% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 6:30 PM to 7:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,696 | 49% | 5,500 | 22% | 12,100 | 17% | 15,950 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,559 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,558 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,557 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,555 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Fulton St local | Ralph Av | Utica Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,286 | 58% | 2,200 | 22% | 5,800 | 16% | 8,100 |
| 8 Av express | 168 St | 145 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,927 | 58% | 3,300 | 22% | 8,700 | 16% | 12,150 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 1:45 PM to 2:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,113 | 58% | 1,925 | 22% | 5,075 | 16% | 7,088 |
| Canarsie | DeKalb Av | Jefferson St | 5:45 AM to 6:45 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 762 | 58% | 1,320 | 22% | 3,480 | 16% | 4,716 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 4:15 PM to 5:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,110 | 58% | 1,925 | 22% | 5,075 | 16% | 7,088 |
| Fulton St express | Utica Av | Nostrand Av | 6:30 AM to 7:30 AM | 1 ![A](/src/mta_od_data/bullets/A.svg) | 1.0 | 317 | 58% | 550 | 22% | 1,450 | 16% | 2,025 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,166 | 58% | 5,500 | 22% | 14,500 | 16% | 19,650 |
| 4 Av local | 25 St | Prospect Av | 9:45 AM to 10:45 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,581 | 57% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| 8 Av local | 103 St | 96 St | 12:15 PM to 1:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,426 | 57% | 2,489 | 22% | 6,563 | 16% | 9,052 |
| White Plains Rd local | Intervale Av | Simpson St | 12:00 AM to 1:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 716 | 48% | 1,500 | 22% | 3,300 | 16% | 4,350 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 9:15 AM to 10:15 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,214 | 42% | 2,880 | 22% | 5,600 | 17% | 7,248 |
| Crosstown | Classon Av | Clinton-Washington Avs | 2:15 PM to 3:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,096 | 57% | 1,925 | 22% | 5,075 | 15% | 7,088 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 6:45 AM to 7:45 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 939 | 57% | 1,650 | 22% | 4,350 | 16% | 5,895 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 6:30 PM to 7:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,612 | 47% | 5,500 | 22% | 12,100 | 16% | 15,950 |
| Lexington Av local | Spring St | Bleecker St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,369 | 47% | 5,000 | 22% | 11,000 | 16% | 14,500 |
| Nassau St | Delancey St-Essex St | Bowery | 2:00 PM to 3:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,498 | 57% | 2,640 | 22% | 6,960 | 16% | 9,432 |
| Nassau St | Bowery | Canal St | 2:00 PM to 3:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,495 | 57% | 2,640 | 21% | 6,960 | 16% | 9,432 |
| Nassau St | Canal St | Bowery | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,740 | 57% | 3,080 | 21% | 8,120 | 16% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 6:45 AM to 7:45 AM | 4 ![1](/src/mta_od_data/bullets/1.svg) | 4.0 | 942 | 47% | 2,000 | 21% | 4,400 | 16% | 5,800 |
| Lexington Av local | 110 St | 116 St | 11:00 PM to 12:00 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 1,177 | 47% | 2,500 | 21% | 5,500 | 16% | 7,250 |
| Fulton St express | Utica Av | Nostrand Av | 10:00 AM to 11:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,862 | 56% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| Nassau St | Bowery | Delancey St-Essex St | 5:30 PM to 6:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,727 | 56% | 3,080 | 21% | 8,120 | 16% | 11,004 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,324 | 46% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Fulton St local | Rockaway Av | Ralph Av | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,225 | 56% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 7:30 AM to 8:30 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,160 | 46% | 2,500 | 21% | 5,500 | 16% | 7,250 |
| Flushing local | 111 St | Mets-Willets Point | 2:45 PM to 3:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,041 | 46% | 4,400 | 21% | 9,680 | 16% | 12,760 |
| Jerome Av local | 167 St | 170 St | 7:45 PM to 8:45 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,159 | 46% | 2,500 | 21% | 5,500 | 16% | 7,250 |
| Canarsie | Jefferson St | DeKalb Av | 7:00 PM to 8:00 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,930 | 55% | 5,280 | 21% | 13,920 | 16% | 18,864 |
| Lexington Av local | 116 St | 110 St | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 926 | 46% | 2,000 | 21% | 4,400 | 16% | 5,800 |
| Flushing local | Mets-Willets Point | 111 St | 1:15 PM to 2:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,035 | 46% | 4,400 | 21% | 9,680 | 16% | 12,760 |
| 4 Av local | 45 St | 36 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,522 | 55% | 2,750 | 21% | 7,250 | 15% | 9,825 |
| Jerome Av local | 176 St | Mt Eden Av | 6:30 AM to 7:30 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 922 | 46% | 2,000 | 21% | 4,400 | 16% | 5,800 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 4:00 PM to 5:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,892 | 55% | 5,239 | 21% | 13,813 | 15% | 18,877 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 971 | 55% | 1,760 | 21% | 4,640 | 15% | 6,288 |
| Culver local | Bergen St | Carroll St | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,724 | 55% | 4,950 | 21% | 13,050 | 15% | 17,925 |
| 8 Av local | 96 St | 103 St | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,367 | 55% | 2,489 | 21% | 6,563 | 15% | 9,052 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 7:45 AM to 8:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 908 | 45% | 2,000 | 21% | 4,400 | 16% | 5,800 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,445 | 40% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Lexington Av local | 125 St | 116 St | 5:30 AM to 6:30 AM | 3 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,133 | 45% | 2,500 | 21% | 5,500 | 16% | 7,250 |
| Concourse local | 167 St | 170 St | 4:45 PM to 5:45 PM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,151 | 40% | 2,880 | 21% | 5,600 | 16% | 7,248 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,192 | 54% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| SAS Phase 1 | 86 St | 72 St | 10:15 AM to 11:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,725 | 40% | 4,320 | 21% | 8,400 | 16% | 10,872 |
| Fulton St local | Broadway Junction | Rockaway Av | 6:00 AM to 7:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 886 | 54% | 1,650 | 20% | 4,350 | 15% | 6,075 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 6:15 PM to 7:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,993 | 40% | 5,040 | 20% | 9,800 | 16% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 6:30 PM to 7:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,787 | 45% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| 4 Av local | 36 St | 25 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,470 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 6:00 AM to 7:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 669 | 45% | 1,500 | 20% | 3,300 | 15% | 4,350 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 5:45 AM to 6:45 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 702 | 53% | 1,320 | 20% | 3,480 | 15% | 4,716 |
| Concourse local | 170 St | 167 St | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,412 | 39% | 3,600 | 20% | 7,000 | 16% | 9,060 |
| Eastern Pkwy express | Nevins St | Borough Hall | 6:15 AM to 7:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 663 | 44% | 1,500 | 20% | 3,300 | 15% | 4,350 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 8:30 AM to 9:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 3 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,761 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| 8 Av local | Canal St | Spring St | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,761 | 53% | 5,239 | 20% | 13,813 | 15% | 18,877 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 10:15 AM to 11:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,448 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Astoria | 30 Av | Broadway | 10:45 AM to 11:45 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,394 | 39% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,393 | 39% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 9:15 AM to 10:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 1,313 | 44% | 3,000 | 20% | 6,600 | 15% | 8,700 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 6:45 AM to 7:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) 3 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 2,010 | 52% | 3,850 | 20% | 10,150 | 15% | 13,755 |
| Fulton St express | Euclid Av | Broadway Junction | 6:15 AM to 7:15 AM | 1 ![A](/src/mta_od_data/bullets/A.svg) | 1.0 | 286 | 52% | 550 | 20% | 1,450 | 14% | 2,025 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 6:15 AM to 7:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 651 | 43% | 1,500 | 20% | 3,300 | 15% | 4,350 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 7:15 AM to 8:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,142 | 52% | 2,200 | 20% | 5,800 | 15% | 7,860 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 11:15 PM to 12:15 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 1,082 | 43% | 2,500 | 20% | 5,500 | 15% | 7,250 |
| Fulton St express | Broadway Junction | Utica Av | 6:45 AM to 7:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 855 | 52% | 1,650 | 20% | 4,350 | 14% | 6,075 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,375 | 38% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| 8 Av local | 110 St | 103 St | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,288 | 52% | 2,489 | 20% | 6,563 | 14% | 9,052 |
| Nostrand Av | Winthrop St | Church Av | 6:45 PM to 7:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,078 | 43% | 2,500 | 20% | 5,500 | 15% | 7,250 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,368 | 38% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,415 | 51% | 2,750 | 20% | 7,250 | 14% | 10,125 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 6:00 AM to 7:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 642 | 43% | 1,500 | 19% | 3,300 | 15% | 4,350 |
| 4 Av local | 45 St | 53 St | 5:45 PM to 6:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,411 | 51% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Brighton local | Beverley Rd | Church Av | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,633 | 38% | 4,320 | 19% | 8,400 | 15% | 10,872 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 8:15 AM to 9:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 2 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,280 | 43% | 3,000 | 19% | 6,600 | 15% | 8,700 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,684 | 51% | 3,300 | 19% | 8,700 | 14% | 12,150 |
| Jamaica local | Lorimer St | Hewes St | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 898 | 51% | 1,760 | 19% | 4,640 | 14% | 6,288 |
| White Plains Rd local | Simpson St | Freeman St | 12:00 AM to 1:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 638 | 43% | 1,500 | 19% | 3,300 | 15% | 4,350 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:45 AM to 8:45 AM | 4 ![5](/src/mta_od_data/bullets/5.svg) | 4.0 | 848 | 42% | 2,000 | 19% | 4,400 | 15% | 5,800 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,677 | 51% | 3,300 | 19% | 8,700 | 14% | 12,150 |
| Jamaica local | Marcy Av | Hewes St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 893 | 51% | 1,760 | 19% | 4,640 | 14% | 6,288 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 6:45 AM to 7:45 AM | 4 ![1](/src/mta_od_data/bullets/1.svg) | 4.0 | 846 | 42% | 2,000 | 19% | 4,400 | 15% | 5,800 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,343 | 37% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Culver local | Smith-9 Sts | Carroll St | 12:00 PM to 1:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,360 | 50% | 4,675 | 19% | 12,325 | 14% | 16,912 |
| Lexington Av local | 116 St | 125 St | 11:00 PM to 12:00 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 1,053 | 42% | 2,500 | 19% | 5,500 | 15% | 7,250 |
| Jamaica local | Hewes St | Lorimer St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 887 | 50% | 1,760 | 19% | 4,640 | 14% | 6,288 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,332 | 37% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Jerome Av local | 170 St | Mt Eden Av | 7:45 PM to 8:45 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,046 | 42% | 2,500 | 19% | 5,500 | 14% | 7,250 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 7:15 AM to 8:15 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 837 | 42% | 2,000 | 19% | 4,400 | 14% | 5,800 |
| Jamaica local | Flushing Av | Lorimer St | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 881 | 50% | 1,760 | 19% | 4,640 | 14% | 6,288 |
| Jamaica local | Hewes St | Marcy Av | 7:15 AM to 8:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,098 | 50% | 2,200 | 19% | 5,800 | 14% | 7,860 |
| Jamaica local | Lorimer St | Flushing Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 877 | 50% | 1,760 | 19% | 4,640 | 14% | 6,288 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,611 | 50% | 5,239 | 19% | 13,813 | 14% | 18,877 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 7:00 PM to 8:00 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,038 | 42% | 2,500 | 19% | 5,500 | 14% | 7,250 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,072 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 9:15 AM to 10:15 AM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,052 | 37% | 2,880 | 19% | 5,600 | 15% | 7,248 |
| Nostrand Av | Church Av | Winthrop St | 10:30 AM to 11:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,031 | 41% | 2,500 | 19% | 5,500 | 14% | 7,250 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 6:30 AM to 7:30 AM | 4 ![1](/src/mta_od_data/bullets/1.svg) | 4.0 | 825 | 41% | 2,000 | 19% | 4,400 | 14% | 5,800 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 10:30 AM to 11:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,356 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 1:00 PM to 2:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,297 | 49% | 4,675 | 19% | 12,325 | 14% | 16,912 |
| Broadway-7 Av local | Canal St | Houston St | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,050 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,351 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| SAS Phase 1 | 72 St | 86 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,082 | 36% | 5,760 | 19% | 11,200 | 14% | 14,496 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,297 | 36% | 3,600 | 19% | 7,000 | 14% | 9,060 |
| Jerome Av local | Burnside Av | 176 St | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 815 | 41% | 2,000 | 19% | 4,400 | 14% | 5,800 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 811 | 41% | 2,000 | 18% | 4,400 | 14% | 5,800 |
| 8 Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,210 | 49% | 2,489 | 18% | 6,563 | 13% | 9,052 |
| Brighton local | Cortelyou Rd | Beverley Rd | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,548 | 36% | 4,320 | 18% | 8,400 | 14% | 10,872 |
| Jamaica local | Flushing Av | Myrtle Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 854 | 49% | 1,760 | 18% | 4,640 | 14% | 6,288 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 7:00 PM to 8:00 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,546 | 48% | 5,280 | 18% | 13,920 | 13% | 18,864 |
| Broadway local | Canal St | Prince St | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,325 | 48% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 2:45 PM to 3:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 1,767 | 40% | 4,400 | 18% | 9,680 | 14% | 12,760 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 4:45 PM to 5:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,201 | 40% | 3,000 | 18% | 6,600 | 14% | 8,700 |
| Pelham local | 3 Av-138 St | Brook Av | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 798 | 40% | 2,000 | 18% | 4,400 | 14% | 5,800 |
| Concourse local | 170 St | 174-175 Sts | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,268 | 35% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,051 | 48% | 2,200 | 18% | 5,800 | 13% | 8,100 |
| Jamaica local | Myrtle Av | Flushing Av | 7:00 AM to 8:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 839 | 48% | 1,760 | 18% | 4,640 | 13% | 6,288 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 838 | 48% | 1,760 | 18% | 4,640 | 13% | 6,288 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,309 | 48% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Culver local | Carroll St | Smith-9 Sts | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,224 | 48% | 4,675 | 18% | 12,325 | 13% | 16,912 |
| Broadway local | Prince St | Canal St | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,300 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:30 AM to 8:30 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,039 | 47% | 2,200 | 18% | 5,800 | 13% | 7,860 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 10:00 AM to 11:00 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,371 | 39% | 3,500 | 18% | 7,700 | 14% | 10,150 |
| Fulton St local | Liberty Av | Broadway Junction | 6:00 AM to 7:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 773 | 47% | 1,650 | 18% | 4,350 | 13% | 6,075 |
| Sea Beach | 18 Av | New Utrecht Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,243 | 35% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Sea Beach | New Utrecht Av | 18 Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,239 | 34% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 9:45 AM to 10:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 1,362 | 39% | 3,500 | 18% | 7,700 | 13% | 10,150 |
| 4 Av local | 53 St | 45 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,277 | 46% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Lexington Av local | Bleecker St | Spring St | 10:30 AM to 11:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,544 | 39% | 4,000 | 18% | 8,800 | 13% | 11,600 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 8:15 AM to 9:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 2 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,157 | 39% | 3,000 | 18% | 6,600 | 13% | 8,700 |
| Brighton local | Newkirk Plaza | Avenue H | 6:15 PM to 7:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,712 | 34% | 5,040 | 17% | 9,800 | 13% | 12,684 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,528 | 46% | 5,500 | 17% | 14,500 | 13% | 19,650 |
| Pelham local | Brook Av | 3 Av-138 St | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 767 | 38% | 2,000 | 17% | 4,400 | 13% | 5,800 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,261 | 46% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Fulton St express | Euclid Av | Broadway Junction | 6:45 AM to 7:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 756 | 46% | 1,650 | 17% | 4,350 | 12% | 6,075 |
| 8 Av local | Spring St | Canal St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,399 | 46% | 5,239 | 17% | 13,813 | 13% | 18,877 |
| Concourse local | 174-175 Sts | 170 St | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,214 | 34% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,001 | 45% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| Pelham local | Cypress Av | Brook Av | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 757 | 38% | 2,000 | 17% | 4,400 | 13% | 5,800 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,248 | 45% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Broadway-7 Av local | Houston St | Canal St | 9:15 AM to 10:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 1,131 | 38% | 3,000 | 17% | 6,600 | 13% | 8,700 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 795 | 45% | 1,760 | 17% | 4,640 | 13% | 6,288 |
| White Plains Rd local | Bronx Park East | E 180 St | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 752 | 38% | 2,000 | 17% | 4,400 | 13% | 5,800 |
| Jerome Av local | Mt Eden Av | 176 St | 8:15 PM to 9:15 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 938 | 38% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 357 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| Broadway local | City Hall | Canal St | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,232 | 45% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 748 | 37% | 2,000 | 17% | 4,400 | 13% | 5,800 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,340 | 45% | 5,225 | 17% | 13,775 | 12% | 18,878 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 1:15 PM to 2:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 1,644 | 37% | 4,400 | 17% | 9,680 | 13% | 12,760 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 6:30 AM to 7:30 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 933 | 37% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,188 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Fulton St local | Van Siclen Av | Liberty Av | 6:00 AM to 7:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 738 | 45% | 1,650 | 17% | 4,350 | 12% | 6,075 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 6:30 PM to 7:30 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,483 | 37% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Broadway local | Canal St | City Hall | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,221 | 44% | 2,750 | 17% | 7,250 | 12% | 9,825 |
| Brighton local | Avenue H | Avenue J | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,880 | 33% | 5,760 | 17% | 11,200 | 13% | 14,496 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 9:15 AM to 10:15 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,642 | 33% | 5,040 | 17% | 9,800 | 13% | 12,684 |
| Pelham local | Brook Av | Cypress Av | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 737 | 37% | 2,000 | 17% | 4,400 | 13% | 5,800 |
| Concourse local | 174-175 Sts | Tremont Av | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,170 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| White Plains Rd local | Freeman St | 174 St | 12:00 AM to 1:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 733 | 37% | 2,000 | 17% | 4,400 | 13% | 5,800 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 961 | 44% | 2,200 | 17% | 5,800 | 12% | 8,100 |
| Pelham local | Longwood Av | E 149 St | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 726 | 36% | 2,000 | 16% | 4,400 | 13% | 5,800 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 948 | 43% | 2,200 | 16% | 5,800 | 12% | 8,100 |
| Broadway-7 Av local | Franklin St | Canal St | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,798 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Pelham local | Hunts Point Av | Longwood Av | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 719 | 36% | 2,000 | 16% | 4,400 | 12% | 5,800 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 2:45 PM to 3:45 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,293 | 36% | 3,600 | 16% | 7,920 | 12% | 10,440 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 6:30 AM to 7:30 AM | 3 ![F](/src/mta_od_data/bullets/F.svg) | 3.0 | 710 | 43% | 1,650 | 16% | 4,350 | 12% | 5,895 |
| Broadway local | Cortlandt St | City Hall | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,177 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 714 | 36% | 2,000 | 16% | 4,400 | 12% | 5,800 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 6:45 AM to 7:45 AM | 4 ![1](/src/mta_od_data/bullets/1.svg) | 4.0 | 712 | 36% | 2,000 | 16% | 4,400 | 12% | 5,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 2,343 | 35% | 6,600 | 16% | 14,520 | 12% | 19,140 |
| 8 Av local | 116 St | 110 St | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,059 | 43% | 2,489 | 16% | 6,563 | 12% | 9,052 |
| Broadway local | City Hall | Cortlandt St | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,166 | 42% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 746 | 42% | 1,760 | 16% | 4,640 | 12% | 6,288 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 7:30 PM to 8:30 PM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 1,235 | 35% | 3,500 | 16% | 7,700 | 12% | 10,150 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 6:30 PM to 7:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,057 | 35% | 3,000 | 16% | 6,600 | 12% | 8,700 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 704 | 35% | 2,000 | 16% | 4,400 | 12% | 5,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 11:15 AM to 12:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 1,545 | 35% | 4,400 | 16% | 9,680 | 12% | 12,760 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 701 | 35% | 2,000 | 16% | 4,400 | 12% | 5,800 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 2:15 PM to 3:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 334 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| Pelham local | Whitlock Av | Hunts Point Av | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 700 | 35% | 2,000 | 16% | 4,400 | 12% | 5,800 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 6:45 AM to 7:45 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 874 | 35% | 2,500 | 16% | 5,500 | 12% | 7,250 |
| Concourse local | Tremont Av | 174-175 Sts | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,109 | 31% | 3,600 | 16% | 7,000 | 12% | 9,060 |
| Brighton local | Avenue J | Avenue M | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,767 | 31% | 5,760 | 16% | 11,200 | 12% | 14,496 |
| Broadway-7 Av local | Canal St | Franklin St | 9:45 AM to 10:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 1,212 | 35% | 3,500 | 16% | 7,700 | 12% | 10,150 |
| Pelham local | Elder Av | Whitlock Av | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 690 | 34% | 2,000 | 16% | 4,400 | 12% | 5,800 |
| 4 Av local | 53 St | 59 St | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,133 | 41% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 1,717 | 34% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Fulton St local | Utica Av | Ralph Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,130 | 41% | 2,750 | 16% | 7,250 | 11% | 10,125 |
| Culver local | 7 Av | 4 Av-9 St | 12:15 PM to 1:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,919 | 41% | 4,675 | 16% | 12,325 | 11% | 16,912 |
| Fulton St local | Shepherd Av | Van Siclen Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 901 | 41% | 2,200 | 16% | 5,800 | 11% | 8,100 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,342 | 41% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| Sea Beach | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,078 | 30% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Broadway local | Cortlandt St | Rector St | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,117 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,115 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Astoria | 30 Av | Astoria Blvd | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,074 | 30% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 4:00 PM to 5:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 321 | 30% | 1,080 | 15% | 2,100 | 12% | 2,718 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,338 | 33% | 4,000 | 15% | 8,800 | 12% | 11,600 |
| Broadway-7 Av local | Chambers St | Franklin St | 11:00 AM to 12:00 PM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 1,504 | 33% | 4,500 | 15% | 9,900 | 12% | 13,050 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 12:00 AM to 1:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 667 | 33% | 2,000 | 15% | 4,400 | 12% | 5,800 |
| Sea Beach | 20 Av | 18 Av | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,058 | 29% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,310 | 40% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| 8 Av local | 125 St | 116 St | 9:45 AM to 10:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 986 | 40% | 2,489 | 15% | 6,563 | 11% | 9,052 |
| Pelham local | E 149 St | Longwood Av | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 661 | 33% | 2,000 | 15% | 4,400 | 11% | 5,800 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,088 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| 8 Av local | 125 St | 135 St | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 869 | 40% | 2,200 | 15% | 5,800 | 11% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 695 | 39% | 1,760 | 15% | 4,640 | 11% | 6,288 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,047 | 29% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Canarsie | 8 Av | 6 Av | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,594 | 39% | 6,600 | 15% | 17,400 | 11% | 23,580 |
| Broadway local | Rector St | Cortlandt St | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,079 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Jamaica local | Kosciuszko St | Myrtle Av | 8:30 AM to 9:30 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 860 | 39% | 2,200 | 15% | 5,800 | 11% | 7,860 |
| Fulton St local | Ralph Av | Rockaway Av | 11:45 PM to 12:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 860 | 39% | 2,200 | 15% | 5,800 | 11% | 8,100 |
| Fulton St express | Broadway Junction | Euclid Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,283 | 39% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| Brighton local | Avenue M | Kings Hwy | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,442 | 29% | 5,040 | 15% | 9,800 | 11% | 12,684 |
| Brighton local | Avenue H | Newkirk Plaza | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,236 | 29% | 4,320 | 15% | 8,400 | 11% | 10,872 |
| Fulton St local | Euclid Av | Shepherd Av | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 851 | 39% | 2,200 | 15% | 5,800 | 11% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,060 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Lexington Av local | Canal St | Spring St | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,605 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| 8 Av local | 135 St | 125 St | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 843 | 38% | 2,200 | 15% | 5,800 | 10% | 8,100 |
| Nostrand Av | Church Av | Beverly Rd | 6:30 PM to 7:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 795 | 32% | 2,500 | 14% | 5,500 | 11% | 7,250 |
| Culver local | 4 Av-9 St | 7 Av | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,778 | 38% | 4,675 | 14% | 12,325 | 11% | 16,912 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 6:30 AM to 7:30 AM | 3 ![F](/src/mta_od_data/bullets/F.svg) | 3.0 | 627 | 38% | 1,650 | 14% | 4,350 | 11% | 5,895 |
| Pelham local | Longwood Av | Hunts Point Av | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 633 | 32% | 2,000 | 14% | 4,400 | 11% | 5,800 |
| Broadway local | Rector St | Whitehall St-South Ferry | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,042 | 38% | 2,750 | 14% | 7,250 | 11% | 9,825 |
| Broadway-7 Av local | Franklin St | Chambers St | 10:15 AM to 11:15 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 1,106 | 32% | 3,500 | 14% | 7,700 | 11% | 10,150 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 2:15 PM to 3:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 300 | 28% | 1,080 | 14% | 2,100 | 11% | 2,718 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 12:15 AM to 1:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 625 | 31% | 2,000 | 14% | 4,400 | 11% | 5,800 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 824 | 37% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Jamaica local | Myrtle Av | Kosciuszko St | 10:45 PM to 11:45 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 824 | 37% | 2,200 | 14% | 5,800 | 10% | 7,860 |
| Brighton local | Avenue J | Avenue H | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,193 | 28% | 4,320 | 14% | 8,400 | 11% | 10,872 |
| 8 Av local | 145 St | 135 St | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 822 | 37% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 12:30 AM to 1:30 AM | 2 ![4](/src/mta_od_data/bullets/4.svg) | 2.0 | 311 | 31% | 1,000 | 14% | 2,200 | 11% | 2,900 |
| 4 Av local | 59 St | 53 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,024 | 37% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Concourse local | Tremont Av | 182-183 Sts | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 984 | 27% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 6:00 AM to 7:00 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 488 | 37% | 1,320 | 14% | 3,480 | 10% | 4,716 |
| Jamaica local | Gates Av | Kosciuszko St | 7:45 AM to 8:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 648 | 37% | 1,760 | 14% | 4,640 | 10% | 6,288 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,012 | 37% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 6:45 PM to 7:45 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,226 | 31% | 4,000 | 14% | 8,800 | 11% | 11,600 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 6:45 PM to 7:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 919 | 31% | 3,000 | 14% | 6,600 | 11% | 8,700 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,006 | 37% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 6:45 AM to 7:45 AM | 4 ![1](/src/mta_od_data/bullets/1.svg) | 4.0 | 610 | 30% | 2,000 | 14% | 4,400 | 11% | 5,800 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:30 PM to 11:30 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,006 | 36% | 5,500 | 14% | 14,500 | 10% | 19,650 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:45 PM to 12:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 799 | 36% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Broadway local | Whitehall St-South Ferry | Rector St | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 997 | 36% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 961 | 27% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 994 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Pelham local | Morrison Av-Soundview | Elder Av | 6:15 AM to 7:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 602 | 30% | 2,000 | 14% | 4,400 | 10% | 5,800 |
| Nostrand Av | Beverly Rd | Church Av | 10:15 AM to 11:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 751 | 30% | 2,500 | 14% | 5,500 | 10% | 7,250 |
| Jerome Av local | Fordham Rd | 183 St | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 600 | 30% | 2,000 | 14% | 4,400 | 10% | 5,800 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 588 | 36% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 593 | 30% | 2,000 | 13% | 4,400 | 10% | 5,800 |
| Astoria | Astoria Blvd | 30 Av | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 944 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 584 | 35% | 1,650 | 13% | 4,350 | 10% | 6,075 |
| Nassau St | Chambers St | Canal St | 1:30 PM to 2:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 933 | 35% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 972 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Brighton local | Avenue M | Avenue J | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,124 | 26% | 4,320 | 13% | 8,400 | 10% | 10,872 |
| Jerome Av local | Burnside Av | 183 St | 8:00 PM to 9:00 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 735 | 29% | 2,500 | 13% | 5,500 | 10% | 7,250 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 967 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 579 | 35% | 1,650 | 13% | 4,350 | 10% | 6,075 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 12:30 AM to 1:30 AM | 2 ![4](/src/mta_od_data/bullets/4.svg) | 2.0 | 290 | 29% | 1,000 | 13% | 2,200 | 10% | 2,900 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 7:30 AM to 8:30 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 580 | 29% | 2,000 | 13% | 4,400 | 10% | 5,800 |
| Concourse local | 182-183 Sts | Tremont Av | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 923 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Nassau St | Canal St | Chambers St | 2:30 PM to 3:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 917 | 35% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| Sea Beach | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 923 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 579 | 29% | 2,000 | 13% | 4,400 | 10% | 5,800 |
| Sea Beach | Bay Pkwy | 20 Av | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 912 | 25% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 603 | 34% | 1,760 | 13% | 4,640 | 10% | 6,288 |
| Canarsie | 6 Av | 8 Av | 10:45 AM to 11:45 AM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,806 | 34% | 5,280 | 13% | 13,920 | 10% | 18,864 |
| Nassau St | Fulton St | Chambers St | 1:45 PM to 2:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 901 | 34% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 3:30 PM to 4:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,049 | 34% | 3,080 | 13% | 8,120 | 10% | 11,004 |
| Culver local | 15 St-Prospect Park | 7 Av | 11:45 AM to 12:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,773 | 34% | 5,225 | 13% | 13,775 | 9% | 18,878 |
| Jamaica local | Halsey St | Gates Av | 7:45 AM to 8:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 597 | 34% | 1,760 | 13% | 4,640 | 9% | 6,288 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 12:00 PM to 1:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 932 | 34% | 2,750 | 13% | 7,250 | 9% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,117 | 34% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Pelham local | Hunts Point Av | Whitlock Av | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 560 | 28% | 2,000 | 13% | 4,400 | 10% | 5,800 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,659 | 34% | 4,950 | 13% | 13,050 | 9% | 17,685 |
| Culver local | Ditmas Av | Church Av | 8:15 AM to 9:15 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 736 | 33% | 2,200 | 13% | 5,800 | 9% | 7,860 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 3:30 PM to 4:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 882 | 33% | 2,640 | 13% | 6,960 | 9% | 9,432 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 8:00 AM to 9:00 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 418 | 28% | 1,500 | 13% | 3,300 | 10% | 4,350 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 550 | 33% | 1,650 | 13% | 4,350 | 9% | 6,075 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 586 | 33% | 1,760 | 13% | 4,640 | 9% | 6,288 |
| 8 Av local | 155 St | 145 St | 5:45 AM to 6:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 548 | 33% | 1,650 | 13% | 4,350 | 9% | 6,075 |
| Jamaica local | Kosciuszko St | Gates Av | 10:45 PM to 11:45 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 728 | 33% | 2,200 | 13% | 5,800 | 9% | 7,860 |
| Brighton local | Kings Hwy | Avenue M | 9:00 AM to 10:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,052 | 24% | 4,320 | 13% | 8,400 | 10% | 10,872 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 6:00 AM to 7:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 544 | 33% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 1,795 | 33% | 5,500 | 12% | 14,500 | 9% | 19,650 |
| Concourse local | 182-183 Sts | Fordham Rd | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 852 | 24% | 3,600 | 12% | 7,000 | 9% | 9,060 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 255 | 24% | 1,080 | 12% | 2,100 | 9% | 2,718 |
| Pelham local | Whitlock Av | Elder Av | 11:30 PM to 12:30 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 667 | 27% | 2,500 | 12% | 5,500 | 9% | 7,250 |
| Canarsie | Wilson Av | Halsey St | 6:00 AM to 7:00 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 422 | 32% | 1,320 | 12% | 3,480 | 9% | 4,716 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:15 AM to 9:15 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) 4 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,051 | 32% | 3,300 | 12% | 8,700 | 9% | 11,910 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 3:30 PM to 4:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 840 | 32% | 2,640 | 12% | 6,960 | 9% | 9,432 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 6:15 AM to 7:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 530 | 27% | 2,000 | 12% | 4,400 | 9% | 5,800 |
| Lexington Av local | Spring St | Canal St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,322 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 5:30 PM to 6:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 791 | 26% | 3,000 | 12% | 6,600 | 9% | 8,700 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 866 | 31% | 2,750 | 12% | 7,250 | 9% | 10,125 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:30 PM to 12:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 519 | 31% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 12:00 PM to 1:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,300 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 6:15 AM to 7:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 512 | 31% | 1,650 | 12% | 4,350 | 9% | 5,895 |
| Jamaica local | Chauncey St | Halsey St | 7:45 AM to 8:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 545 | 31% | 1,760 | 12% | 4,640 | 9% | 6,288 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 8:00 AM to 9:00 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 388 | 26% | 1,500 | 12% | 3,300 | 9% | 4,350 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 851 | 31% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 6:30 AM to 7:30 AM | 4 ![1](/src/mta_od_data/bullets/1.svg) | 4.0 | 513 | 26% | 2,000 | 12% | 4,400 | 9% | 5,800 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 6:30 PM to 7:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 635 | 25% | 2,500 | 12% | 5,500 | 9% | 7,250 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 3:30 PM to 4:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 802 | 30% | 2,640 | 12% | 6,960 | 9% | 9,432 |
| White Plains Rd local | Burke Av | Allerton Av | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 506 | 25% | 2,000 | 12% | 4,400 | 9% | 5,800 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 6:00 AM to 7:00 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 399 | 30% | 1,320 | 11% | 3,480 | 8% | 4,716 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 801 | 22% | 3,600 | 11% | 7,000 | 9% | 9,060 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 530 | 30% | 1,760 | 11% | 4,640 | 8% | 6,288 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 993 | 30% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Jerome Av local | 183 St | Fordham Rd | 8:00 PM to 9:00 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 628 | 25% | 2,500 | 11% | 5,500 | 9% | 7,250 |
| Brighton local | Kings Hwy | Avenue U | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,117 | 22% | 5,040 | 11% | 9,800 | 9% | 12,684 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 6:00 PM to 7:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 825 | 30% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Culver local | 18 Av | Ditmas Av | 8:00 AM to 9:00 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 656 | 30% | 2,200 | 11% | 5,800 | 8% | 7,860 |
| Concourse local | Fordham Rd | 182-183 Sts | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 788 | 22% | 3,600 | 11% | 7,000 | 9% | 9,060 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,384 | 30% | 4,675 | 11% | 12,325 | 8% | 16,912 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 9:45 AM to 10:45 AM | 6 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 736 | 25% | 3,000 | 11% | 6,600 | 8% | 8,700 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:45 AM to 8:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 490 | 25% | 2,000 | 11% | 4,400 | 8% | 5,800 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 8:30 AM to 9:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 516 | 29% | 1,760 | 11% | 4,640 | 8% | 6,288 |
| Fulton St local | Broadway Junction | Liberty Av | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 642 | 29% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 802 | 29% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Jamaica local | Broadway Junction | Chauncey St | 7:45 AM to 8:45 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 638 | 29% | 2,200 | 11% | 5,800 | 8% | 7,860 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 7:45 AM to 8:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 383 | 29% | 1,320 | 11% | 3,480 | 8% | 4,716 |
| Jamaica local | Gates Av | Halsey St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 509 | 29% | 1,760 | 11% | 4,640 | 8% | 6,288 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 635 | 29% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 7:45 AM to 8:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 380 | 29% | 1,320 | 11% | 3,480 | 8% | 4,716 |
| Queens Blvd local | 169 St | Parsons Blvd | 6:30 AM to 7:30 AM | 3 ![F](/src/mta_od_data/bullets/F.svg) | 3.0 | 475 | 29% | 1,650 | 11% | 4,350 | 8% | 5,895 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 5:45 AM to 6:45 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 378 | 29% | 1,320 | 11% | 3,480 | 8% | 4,716 |
| White Plains Rd local | E 180 St | Bronx Park East | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 595 | 24% | 2,500 | 11% | 5,500 | 8% | 7,250 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 227 | 21% | 1,080 | 11% | 2,100 | 8% | 2,718 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 3:30 PM to 4:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 752 | 28% | 2,640 | 11% | 6,960 | 8% | 9,432 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) 4 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 938 | 28% | 3,300 | 11% | 8,700 | 8% | 11,910 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 474 | 24% | 2,000 | 11% | 4,400 | 8% | 5,800 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 5:45 AM to 6:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 465 | 28% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 746 | 21% | 3,600 | 11% | 7,000 | 8% | 9,060 |
| Fulton St local | Liberty Av | Van Siclen Av | 12:00 AM to 1:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 616 | 28% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 464 | 23% | 2,000 | 11% | 4,400 | 8% | 5,800 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 764 | 28% | 2,750 | 11% | 7,250 | 8% | 10,125 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 7:45 AM to 8:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 364 | 28% | 1,320 | 10% | 3,480 | 8% | 4,716 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 11:15 PM to 12:15 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 724 | 27% | 2,640 | 10% | 6,960 | 8% | 9,432 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 751 | 27% | 2,750 | 10% | 7,250 | 8% | 9,825 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 455 | 23% | 2,000 | 10% | 4,400 | 8% | 5,800 |
| Culver local | Avenue I | 18 Av | 8:00 AM to 9:00 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 600 | 27% | 2,200 | 10% | 5,800 | 8% | 7,860 |
| Pelham local | Parkchester | St Lawrence Av | 6:15 AM to 7:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 454 | 23% | 2,000 | 10% | 4,400 | 8% | 5,800 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 7:30 AM to 8:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 453 | 23% | 2,000 | 10% | 4,400 | 8% | 5,800 |
| Nassau St | Chambers St | Fulton St | 2:30 PM to 3:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 717 | 27% | 2,640 | 10% | 6,960 | 8% | 9,432 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 562 | 22% | 2,500 | 10% | 5,500 | 8% | 7,250 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 9:45 AM to 10:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 783 | 22% | 3,500 | 10% | 7,700 | 8% | 10,150 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 883 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 470 | 27% | 1,760 | 10% | 4,640 | 7% | 6,288 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 880 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Culver local | Bay Pkwy | Avenue I | 8:00 AM to 9:00 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 584 | 27% | 2,200 | 10% | 5,800 | 7% | 7,860 |
| Sea Beach | Bay Pkwy | Kings Hwy | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 703 | 20% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 8:00 AM to 9:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 463 | 26% | 1,760 | 10% | 4,640 | 7% | 6,288 |
| Fulton St local | Van Siclen Av | Shepherd Av | 12:00 AM to 1:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 578 | 26% | 2,200 | 10% | 5,800 | 7% | 8,100 |
| Pelham local | Elder Av | Morrison Av-Soundview | 11:30 PM to 12:30 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 547 | 22% | 2,500 | 10% | 5,500 | 8% | 7,250 |
| Brighton local | Avenue U | Kings Hwy | 9:00 AM to 10:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 833 | 19% | 4,320 | 10% | 8,400 | 8% | 10,872 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 5:30 PM to 6:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 655 | 22% | 3,000 | 10% | 6,600 | 8% | 8,700 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 3:45 PM to 4:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 686 | 26% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 3:30 PM to 4:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 685 | 26% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 7:45 AM to 8:45 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 324 | 22% | 1,500 | 10% | 3,300 | 7% | 4,350 |
| Brighton local | Avenue U | Neck Rd | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 960 | 19% | 5,040 | 10% | 9,800 | 8% | 12,684 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,204 | 26% | 4,675 | 10% | 12,325 | 7% | 16,912 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 675 | 26% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 673 | 25% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 6:00 PM to 7:00 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 672 | 25% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Culver local | Church Av | Ditmas Av | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 695 | 25% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 834 | 25% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 8:00 AM to 9:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 444 | 25% | 1,760 | 10% | 4,640 | 7% | 6,288 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 415 | 25% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 415 | 25% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 7:15 AM to 8:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 443 | 25% | 1,760 | 10% | 4,640 | 7% | 6,288 |
| Culver local | Avenue N | Bay Pkwy | 8:00 AM to 9:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 690 | 25% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 827 | 25% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Fulton St local | Shepherd Av | Euclid Av | 12:00 AM to 1:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 548 | 25% | 2,200 | 9% | 5,800 | 7% | 8,100 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 655 | 25% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 819 | 25% | 3,300 | 9% | 8,700 | 7% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 7:45 AM to 8:45 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 310 | 21% | 1,500 | 9% | 3,300 | 7% | 4,350 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 3:45 PM to 4:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 654 | 25% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| Sea Beach | Kings Hwy | Bay Pkwy | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 657 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 6:30 AM to 7:30 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 309 | 21% | 1,500 | 9% | 3,300 | 7% | 4,350 |
| Myrtle Av | Myrtle Av | Central Av | 6:30 PM to 7:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 642 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| Myrtle Av | Central Av | Myrtle Av | 10:45 AM to 11:45 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 637 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 3:45 PM to 4:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 704 | 20% | 3,500 | 9% | 7,700 | 7% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 396 | 24% | 1,650 | 9% | 4,350 | 7% | 6,075 |
| Jamaica local | Halsey St | Chauncey St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 422 | 24% | 1,760 | 9% | 4,640 | 7% | 6,288 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 631 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 1:30 PM to 2:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 651 | 24% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| Canarsie | Atlantic Av | Broadway Junction | 5:45 AM to 6:45 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 311 | 24% | 1,320 | 9% | 3,480 | 7% | 4,716 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 12:00 PM to 1:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 981 | 20% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 392 | 20% | 2,000 | 9% | 4,400 | 7% | 5,800 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 6:30 AM to 7:30 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 292 | 19% | 1,500 | 9% | 3,300 | 7% | 4,350 |
| Culver local | Avenue P | Avenue N | 8:00 AM to 9:00 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 511 | 23% | 2,200 | 9% | 5,800 | 7% | 7,860 |
| Canarsie | Sutter Av | Atlantic Av | 5:30 AM to 6:30 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 304 | 23% | 1,320 | 9% | 3,480 | 6% | 4,716 |
| Brighton local | Neck Rd | Sheepshead Bay | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 856 | 17% | 5,040 | 9% | 9,800 | 7% | 12,684 |
| Canarsie | Halsey St | Wilson Av | 11:15 PM to 12:15 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 608 | 23% | 2,640 | 9% | 6,960 | 6% | 9,432 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 5:00 PM to 6:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 671 | 19% | 3,500 | 9% | 7,700 | 7% | 10,150 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 380 | 19% | 2,000 | 9% | 4,400 | 7% | 5,800 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 8:30 AM to 9:30 AM | 5 ![M](/src/mta_od_data/bullets/M.svg) | 5.0 | 501 | 23% | 2,200 | 9% | 5,800 | 6% | 7,860 |
| Myrtle Av | Knickerbocker Av | Central Av | 2:30 PM to 3:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 599 | 23% | 2,640 | 9% | 6,960 | 6% | 9,432 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 600 | 17% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 598 | 17% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Jamaica local | Chauncey St | Broadway Junction | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 396 | 23% | 1,760 | 9% | 4,640 | 6% | 6,288 |
| Myrtle Av | Central Av | Knickerbocker Av | 6:30 PM to 7:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 593 | 22% | 2,640 | 9% | 6,960 | 6% | 9,432 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 594 | 17% | 3,600 | 8% | 7,000 | 7% | 9,060 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 6:00 PM to 7:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 612 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 6:30 PM to 7:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 462 | 18% | 2,500 | 8% | 5,500 | 6% | 7,250 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 8:45 AM to 9:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 370 | 18% | 2,000 | 8% | 4,400 | 6% | 5,800 |
| Brighton local | Neck Rd | Avenue U | 9:00 AM to 10:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 695 | 16% | 4,320 | 8% | 8,400 | 6% | 10,872 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 2:30 PM to 3:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 572 | 22% | 2,640 | 8% | 6,960 | 6% | 9,432 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 595 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Culver local | Fort Hamilton Pkwy | Church Av | 5:45 PM to 6:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 999 | 21% | 4,675 | 8% | 12,325 | 6% | 16,912 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 5:00 PM to 6:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 534 | 18% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 6:15 PM to 7:15 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 563 | 21% | 2,640 | 8% | 6,960 | 6% | 9,432 |
| Culver local | Ditmas Av | 18 Av | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 586 | 21% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 4 ![L](/src/mta_od_data/bullets/L.svg) | 4.0 | 371 | 21% | 1,760 | 8% | 4,640 | 6% | 6,288 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 560 | 16% | 3,600 | 8% | 7,000 | 6% | 9,060 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 559 | 16% | 3,600 | 8% | 7,000 | 6% | 9,060 |
| SAS Phase 1 | 96 St | 86 St | 10:15 AM to 11:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 668 | 15% | 4,320 | 8% | 8,400 | 6% | 10,872 |
| Canarsie | Livonia Av | Sutter Av | 5:30 AM to 6:30 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 275 | 21% | 1,320 | 8% | 3,480 | 6% | 4,716 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 7:45 AM to 8:45 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 260 | 17% | 1,500 | 8% | 3,300 | 6% | 4,350 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 571 | 21% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 7:15 AM to 8:15 AM | 4 ![L](/src/mta_od_data/bullets/L.svg) | 4.0 | 364 | 21% | 1,760 | 8% | 4,640 | 6% | 6,288 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 9:45 AM to 10:45 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 517 | 17% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Culver local | Kings Hwy | Avenue P | 7:45 AM to 8:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 451 | 21% | 2,200 | 8% | 5,800 | 6% | 7,860 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 12:30 PM to 1:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 675 | 20% | 3,300 | 8% | 8,700 | 6% | 12,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 340 | 17% | 2,000 | 8% | 4,400 | 6% | 5,800 |
| Canarsie | Broadway Junction | Atlantic Av | 7:15 AM to 8:15 AM | 4 ![L](/src/mta_od_data/bullets/L.svg) | 4.0 | 358 | 20% | 1,760 | 8% | 4,640 | 6% | 6,288 |
| Queens Blvd local | Jamaica-179 St | 169 St | 6:30 AM to 7:30 AM | 3 ![F](/src/mta_od_data/bullets/F.svg) | 3.0 | 335 | 20% | 1,650 | 8% | 4,350 | 6% | 5,895 |
| Myrtle Av | Seneca Av | Forest Av | 6:15 PM to 7:15 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 529 | 20% | 2,640 | 8% | 6,960 | 6% | 9,432 |
| Brighton local | Sheepshead Bay | Neck Rd | 2:00 PM to 3:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 847 | 15% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| White Plains Rd local | Allerton Av | Burke Av | 8:45 AM to 9:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 331 | 17% | 2,000 | 8% | 4,400 | 6% | 5,800 |
| Canarsie | Atlantic Av | Sutter Av | 7:15 AM to 8:15 AM | 4 ![L](/src/mta_od_data/bullets/L.svg) | 4.0 | 347 | 20% | 1,760 | 7% | 4,640 | 6% | 6,288 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:45 AM to 8:45 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 409 | 16% | 2,500 | 7% | 5,500 | 6% | 7,250 |
| Culver local | 18 Av | Avenue I | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 529 | 19% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 316 | 19% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 5:30 AM to 6:30 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 3 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 479 | 16% | 3,000 | 7% | 6,600 | 6% | 8,700 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 503 | 14% | 3,600 | 7% | 7,000 | 6% | 9,060 |
| Canarsie | Sutter Av | Livonia Av | 7:15 AM to 8:15 AM | 4 ![L](/src/mta_od_data/bullets/L.svg) | 4.0 | 331 | 19% | 1,760 | 7% | 4,640 | 5% | 6,288 |
| Pelham local | St Lawrence Av | Parkchester | 11:30 PM to 12:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 314 | 16% | 2,000 | 7% | 4,400 | 5% | 5,800 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 616 | 19% | 3,300 | 7% | 8,700 | 5% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 6:30 AM to 7:30 AM | 2 ![A](/src/mta_od_data/bullets/A.svg) | 2.0 | 203 | 18% | 1,100 | 7% | 2,900 | 5% | 4,050 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 5:00 PM to 6:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 462 | 15% | 3,000 | 7% | 6,600 | 5% | 8,700 |
| Canarsie | New Lots Av | Livonia Av | 5:30 AM to 6:30 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 243 | 18% | 1,320 | 7% | 3,480 | 5% | 4,716 |
| Culver local | Avenue I | Bay Pkwy | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 507 | 18% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 307 | 15% | 2,000 | 7% | 4,400 | 5% | 5,800 |
| SAS Phase 1 | 86 St | 96 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 779 | 14% | 5,760 | 7% | 11,200 | 5% | 14,496 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 8:45 AM to 9:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 306 | 15% | 2,000 | 7% | 4,400 | 5% | 5,800 |
| Queens Blvd local | 169 St | Jamaica-179 St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 499 | 18% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 6:45 AM to 7:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 296 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Myrtle Av | Forest Av | Seneca Av | 8:30 AM to 9:30 AM | 5 ![M](/src/mta_od_data/bullets/M.svg) | 5.0 | 392 | 18% | 2,200 | 7% | 5,800 | 5% | 7,860 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 6:30 AM to 7:30 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 223 | 15% | 1,500 | 7% | 3,300 | 5% | 4,350 |
| Culver local | Bay Pkwy | Avenue N | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 479 | 17% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 362 | 14% | 2,500 | 7% | 5,500 | 5% | 7,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 286 | 14% | 2,000 | 7% | 4,400 | 5% | 5,800 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 11:00 AM to 12:00 PM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 545 | 13% | 4,320 | 6% | 8,400 | 5% | 10,872 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 625 | 12% | 5,040 | 6% | 9,800 | 5% | 12,684 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 459 | 17% | 2,750 | 6% | 7,250 | 5% | 9,825 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 544 | 14% | 4,000 | 6% | 8,800 | 5% | 11,600 |
| Canarsie | Livonia Av | New Lots Av | 7:15 AM to 8:15 AM | 4 ![L](/src/mta_od_data/bullets/L.svg) | 4.0 | 284 | 16% | 1,760 | 6% | 4,640 | 5% | 6,288 |
| Dyre Av | E 180 St | Morris Park | 4:45 PM to 5:45 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 333 | 13% | 2,500 | 6% | 5,500 | 5% | 7,250 |
| Sea Beach | Avenue U | Kings Hwy | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 423 | 12% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 261 | 16% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:45 AM to 8:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 338 | 15% | 2,200 | 6% | 5,800 | 4% | 7,860 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 6:15 AM to 7:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 254 | 13% | 2,000 | 6% | 4,400 | 4% | 5,800 |
| Canarsie | East 105 St | New Lots Av | 5:30 AM to 6:30 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 201 | 15% | 1,320 | 6% | 3,480 | 4% | 4,716 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 253 | 13% | 2,000 | 6% | 4,400 | 4% | 5,800 |
| Culver local | Avenue N | Avenue P | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 408 | 15% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 393 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 244 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 393 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 244 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 8:45 AM to 9:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 242 | 12% | 2,000 | 5% | 4,400 | 4% | 5,800 |
| Dyre Av | Morris Park | E 180 St | 6:30 AM to 7:30 AM | 3 ![5](/src/mta_od_data/bullets/5.svg) | 3.0 | 180 | 12% | 1,500 | 5% | 3,300 | 4% | 4,350 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 8:00 AM to 9:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 376 | 10% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| Canarsie | New Lots Av | East 105 St | 7:15 AM to 8:15 AM | 4 ![L](/src/mta_od_data/bullets/L.svg) | 4.0 | 247 | 14% | 1,760 | 5% | 4,640 | 4% | 6,288 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 2:30 PM to 3:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 386 | 14% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 369 | 10% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 5:00 PM to 6:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 347 | 12% | 3,000 | 5% | 6,600 | 4% | 8,700 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 8:00 AM to 9:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 283 | 11% | 2,500 | 5% | 5,500 | 4% | 7,250 |
| Sea Beach | Avenue U | 86 St | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 359 | 10% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:30 AM to 7:30 AM | 2 ![A](/src/mta_od_data/bullets/A.svg) | 2.0 | 148 | 13% | 1,100 | 5% | 2,900 | 4% | 4,050 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 221 | 11% | 2,000 | 5% | 4,400 | 4% | 5,800 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 219 | 13% | 1,650 | 5% | 4,350 | 4% | 6,075 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 7:30 AM to 8:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 352 | 10% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 5:30 AM to 6:30 AM | 3 ![L](/src/mta_od_data/bullets/L.svg) | 3.0 | 174 | 13% | 1,320 | 5% | 3,480 | 4% | 4,716 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 3:30 PM to 4:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 483 | 10% | 5,040 | 5% | 9,800 | 4% | 12,684 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 7:30 AM to 8:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 213 | 13% | 1,650 | 5% | 4,350 | 4% | 5,895 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:45 AM to 7:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 212 | 13% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 352 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 7:45 AM to 8:45 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 159 | 11% | 1,500 | 5% | 3,300 | 4% | 4,350 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 10:00 AM to 11:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 349 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Dyre Av | Pelham Pkwy | Morris Park | 6:30 AM to 7:30 AM | 3 ![5](/src/mta_od_data/bullets/5.svg) | 3.0 | 158 | 11% | 1,500 | 5% | 3,300 | 4% | 4,350 |
| Dyre Av | Morris Park | Pelham Pkwy | 4:45 PM to 5:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 315 | 11% | 3,000 | 5% | 6,600 | 4% | 8,700 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 8:45 AM to 9:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 210 | 11% | 2,000 | 5% | 4,400 | 4% | 5,800 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 6:15 PM to 7:15 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 324 | 12% | 2,640 | 5% | 6,960 | 3% | 9,432 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 325 | 9% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 201 | 12% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Culver local | Avenue P | Kings Hwy | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 333 | 12% | 2,750 | 5% | 7,250 | 3% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 7:45 AM to 8:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 201 | 10% | 2,000 | 5% | 4,400 | 3% | 5,800 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 330 | 12% | 2,750 | 5% | 7,250 | 3% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 198 | 12% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 3:30 PM to 4:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 436 | 9% | 5,040 | 4% | 9,800 | 3% | 12,684 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 338 | 10% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 8:30 AM to 9:30 AM | 5 ![M](/src/mta_od_data/bullets/M.svg) | 5.0 | 255 | 12% | 2,200 | 4% | 5,800 | 3% | 7,860 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 12:00 PM to 1:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 378 | 11% | 3,300 | 4% | 8,700 | 3% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:30 AM to 7:30 AM | 2 ![A](/src/mta_od_data/bullets/A.svg) | 2.0 | 125 | 11% | 1,100 | 4% | 2,900 | 3% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 8:15 AM to 9:15 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 93 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 8:30 AM to 9:30 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 298 | 8% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 6:30 AM to 7:30 AM | 3 ![5](/src/mta_od_data/bullets/5.svg) | 3.0 | 140 | 9% | 1,500 | 4% | 3,300 | 3% | 4,350 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 8:45 AM to 9:45 AM | 3 ![5](/src/mta_od_data/bullets/5.svg) | 3.0 | 140 | 9% | 1,500 | 4% | 3,300 | 3% | 4,350 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 295 | 8% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 180 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:45 AM to 7:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 178 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 7:30 AM to 8:30 AM | 5 ![L](/src/mta_od_data/bullets/L.svg) | 5.0 | 236 | 11% | 2,200 | 4% | 5,800 | 3% | 7,860 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 6:15 AM to 7:15 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 221 | 9% | 2,500 | 4% | 5,500 | 3% | 7,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 8:45 AM to 9:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 177 | 9% | 2,000 | 4% | 4,400 | 3% | 5,800 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 176 | 9% | 2,000 | 4% | 4,400 | 3% | 5,800 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 338 | 10% | 3,300 | 4% | 8,700 | 3% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 168 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 5:00 PM to 6:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 250 | 8% | 3,000 | 4% | 6,600 | 3% | 8,700 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 7:45 AM to 8:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 164 | 8% | 2,000 | 4% | 4,400 | 3% | 5,800 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 8:30 AM to 9:30 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 245 | 8% | 3,000 | 4% | 6,600 | 3% | 8,700 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:45 AM to 8:45 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 214 | 10% | 2,200 | 4% | 5,800 | 3% | 7,860 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 9:00 AM to 10:00 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 198 | 8% | 2,500 | 4% | 5,500 | 3% | 7,250 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 2:15 PM to 3:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 351 | 7% | 5,040 | 4% | 9,800 | 3% | 12,684 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 259 | 9% | 2,750 | 4% | 7,250 | 3% | 9,825 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:15 PM to 6:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 230 | 8% | 3,000 | 3% | 6,600 | 3% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 150 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 6:30 AM to 7:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 150 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 7:15 AM to 8:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 151 | 8% | 2,000 | 3% | 4,400 | 3% | 5,800 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 6:15 AM to 7:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 149 | 7% | 2,000 | 3% | 4,400 | 3% | 5,800 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:00 AM to 8:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 145 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 145 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Sea Beach | 86 St | Avenue U | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 233 | 6% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 144 | 7% | 2,000 | 3% | 4,400 | 2% | 5,800 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 229 | 6% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 234 | 9% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 6:30 AM to 7:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 140 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 68 | 8% | 825 | 3% | 2,175 | 2% | 3,038 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 6:15 AM to 7:15 AM | 2 ![A](/src/mta_od_data/bullets/A.svg) | 2.0 | 89 | 8% | 1,100 | 3% | 2,900 | 2% | 4,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 215 | 8% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 6:30 AM to 7:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 126 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 7:15 AM to 8:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 127 | 6% | 2,000 | 3% | 4,400 | 2% | 5,800 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 199 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 198 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:00 AM to 8:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 123 | 6% | 2,000 | 3% | 4,400 | 2% | 5,800 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 6:00 PM to 7:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 201 | 7% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 200 | 7% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 8:15 AM to 9:15 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 90 | 6% | 1,500 | 3% | 3,300 | 2% | 4,350 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 6:00 PM to 7:00 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 148 | 6% | 2,500 | 3% | 5,500 | 2% | 7,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 116 | 7% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 6:15 AM to 7:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 117 | 6% | 2,000 | 3% | 4,400 | 2% | 5,800 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 3:00 PM to 4:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 186 | 5% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Dyre Av | Baychester Av | Gun Hill Rd | 6:30 AM to 7:30 AM | 3 ![5](/src/mta_od_data/bullets/5.svg) | 3.0 | 87 | 6% | 1,500 | 3% | 3,300 | 2% | 4,350 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 12:30 PM to 1:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 184 | 5% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:00 PM to 6:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 173 | 6% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 7:15 AM to 8:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 112 | 6% | 2,000 | 3% | 4,400 | 2% | 5,800 |
| Dyre Av | Gun Hill Rd | Baychester Av | 4:15 PM to 5:15 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 163 | 5% | 3,000 | 2% | 6,600 | 2% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 6:15 AM to 7:15 AM | 2 ![A](/src/mta_od_data/bullets/A.svg) | 2.0 | 71 | 6% | 1,100 | 2% | 2,900 | 2% | 4,050 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 8:45 AM to 9:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 105 | 5% | 2,000 | 2% | 4,400 | 2% | 5,800 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 8:00 AM to 9:00 AM | 3 ![F](/src/mta_od_data/bullets/F.svg) | 3.0 | 102 | 6% | 1,650 | 2% | 4,350 | 2% | 5,895 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 6:30 AM to 7:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 100 | 6% | 1,650 | 2% | 4,350 | 2% | 6,075 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 100 | 5% | 2,000 | 2% | 4,400 | 2% | 5,800 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 6:15 AM to 7:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 99 | 5% | 2,000 | 2% | 4,400 | 2% | 5,800 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 8:45 AM to 9:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 95 | 5% | 2,000 | 2% | 4,400 | 2% | 5,800 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 2:45 PM to 3:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 154 | 6% | 2,750 | 2% | 7,250 | 2% | 9,825 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 3:15 PM to 4:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 46 | 6% | 825 | 2% | 2,175 | 2% | 3,038 |
| Nassau St | Fulton St | Broad St | 2:45 PM to 3:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 140 | 5% | 2,640 | 2% | 6,960 | 1% | 9,432 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 8:45 AM to 9:45 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 108 | 4% | 2,500 | 2% | 5,500 | 1% | 7,250 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:30 PM to 5:30 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 42 | 5% | 825 | 2% | 2,175 | 1% | 3,038 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 4:30 PM to 5:30 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 103 | 4% | 2,500 | 2% | 5,500 | 1% | 7,250 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 1:15 PM to 2:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 156 | 4% | 4,320 | 2% | 8,400 | 1% | 10,872 |
| Nassau St | Broad St | Fulton St | 12:30 PM to 1:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 126 | 5% | 2,640 | 2% | 6,960 | 1% | 9,432 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 124 | 3% | 3,600 | 2% | 7,000 | 1% | 9,060 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 7:15 AM to 8:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 75 | 4% | 2,000 | 2% | 4,400 | 1% | 5,800 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 8:45 AM to 9:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 74 | 4% | 2,000 | 2% | 4,400 | 1% | 5,800 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 8:30 AM to 9:30 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 109 | 4% | 3,000 | 2% | 6,600 | 1% | 8,700 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 116 | 4% | 2,750 | 2% | 7,250 | 1% | 9,825 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 3:15 PM to 4:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 34 | 4% | 825 | 2% | 2,175 | 1% | 3,038 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 6:15 AM to 7:15 AM | 3 ![5](/src/mta_od_data/bullets/5.svg) | 3.0 | 51 | 3% | 1,500 | 2% | 3,300 | 1% | 4,350 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:45 PM to 5:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 33 | 4% | 825 | 1% | 2,175 | 1% | 3,038 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 6:15 PM to 7:15 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 103 | 4% | 2,640 | 1% | 6,960 | 1% | 9,432 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 8:45 AM to 9:45 AM | 4 ![5](/src/mta_od_data/bullets/5.svg) | 4.0 | 65 | 3% | 2,000 | 1% | 4,400 | 1% | 5,800 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 2:45 PM to 3:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 30 | 4% | 825 | 1% | 2,175 | 1% | 3,038 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 2:00 PM to 3:00 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 94 | 4% | 2,640 | 1% | 6,960 | 1% | 9,432 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 5:00 AM to 6:00 AM | 3 ![6](/src/mta_od_data/bullets/6.svg) | 3.0 | 44 | 3% | 1,500 | 1% | 3,300 | 1% | 4,350 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 4:30 PM to 5:30 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 27 | 3% | 825 | 1% | 2,175 | 1% | 3,038 |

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
| ![E](/src/mta_od_data/bullets/E.svg) | 5:15 PM to 6:15 PM | ![E](/src/mta_od_data/bullets/E.svg) | 41% | 31% | 108% | 83% | 30% | 23% | 34% | 26% |
| ![F](/src/mta_od_data/bullets/F.svg) | 4:00 PM to 5:00 PM | ![F](/src/mta_od_data/bullets/F.svg) | 39% | 26% | 103% | 69% | 29% | 19% | 40% | 25% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 4:45 PM to 5:45 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 35% | 26% | 68% | 51% | 27% | 20% | 30% | 22% |
| ![C](/src/mta_od_data/bullets/C.svg) | 2:00 PM to 3:00 PM | ![C](/src/mta_od_data/bullets/C.svg) | 33% | 23% | 86% | 59% | 24% | 16% | 29% | 20% |
| ![1](/src/mta_od_data/bullets/1.svg) | 4:45 PM to 5:45 PM | ![1](/src/mta_od_data/bullets/1.svg) | 30% | 22% | 66% | 49% | 23% | 17% | 28% | 20% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12:15 PM to 1:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 28% | 23% | 62% | 51% | 21% | 18% | 23% | 18% |
| ![7](/src/mta_od_data/bullets/7.svg) | 4:45 PM to 5:45 PM | ![7](/src/mta_od_data/bullets/7.svg) | 28% | 25% | 61% | 55% | 21% | 19% | 24% | 21% |
| ![N](/src/mta_od_data/bullets/N.svg) | 4:15 PM to 5:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 26% | 22% | 51% | 42% | 20% | 17% | 26% | 21% |
| ![4](/src/mta_od_data/bullets/4.svg) | 3:45 PM to 4:45 PM | ![4](/src/mta_od_data/bullets/4.svg) | 26% | 20% | 57% | 44% | 20% | 15% | 25% | 19% |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:30 PM to 6:30 PM | ![L](/src/mta_od_data/bullets/L.svg) | 26% | 16% | 67% | 43% | 19% | 12% | 22% | 14% |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:15 PM to 6:15 PM | ![3](/src/mta_od_data/bullets/3.svg) | 25% | 18% | 56% | 39% | 19% | 14% | 24% | 16% |
| ![A](/src/mta_od_data/bullets/A.svg) | 4:00 PM to 5:00 PM | ![A](/src/mta_od_data/bullets/A.svg) | 25% | 19% | 66% | 50% | 18% | 14% | 23% | 18% |
| ![2](/src/mta_od_data/bullets/2.svg) | 2:30 PM to 3:30 PM | ![2](/src/mta_od_data/bullets/2.svg) | 24% | 18% | 54% | 40% | 19% | 14% | 24% | 18% |
| ![6](/src/mta_od_data/bullets/6.svg) | 4:15 PM to 5:15 PM | ![6](/src/mta_od_data/bullets/6.svg) | 24% | 16% | 53% | 36% | 18% | 12% | 24% | 14% |
| ![D](/src/mta_od_data/bullets/D.svg) | 4:30 PM to 5:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 23% | 18% | 45% | 35% | 18% | 14% | 24% | 18% |
| ![G](/src/mta_od_data/bullets/G.svg) | 4:15 PM to 5:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 22% | 18% | 58% | 48% | 16% | 13% | 22% | 18% |
| ![R](/src/mta_od_data/bullets/R.svg) | 4:00 PM to 5:00 PM | ![R](/src/mta_od_data/bullets/R.svg) | 21% | 18% | 55% | 48% | 15% | 13% | 21% | 18% |
| ![5](/src/mta_od_data/bullets/5.svg) | 4:00 PM to 5:00 PM | ![5](/src/mta_od_data/bullets/5.svg) | 20% | 14% | 43% | 31% | 15% | 11% | 19% | 13% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 3:45 PM to 4:45 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 17% | 14% | 33% | 28% | 13% | 11% | 16% | 13% |
| ![J](/src/mta_od_data/bullets/J.svg) | 5:00 PM to 6:00 PM | ![J](/src/mta_od_data/bullets/J.svg) | 13% | 11% | 34% | 29% | 10% | 8% | 12% | 10% |
| ![M](/src/mta_od_data/bullets/M.svg) | 5:30 PM to 6:30 PM | ![M](/src/mta_od_data/bullets/M.svg) | 11% | 8% | 30% | 22% | 8% | 6% | 10% | 7% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 1:15 PM to 2:15 PM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3% | 3% | 8% | 7% | 2% | 2% | 3% | 2% |
| **All, each in its peak hour** | | | 28% | 20% | 65% | 45% | 21% | 15% | 26% | 18% |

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
| 6 Av local | 4:45 PM to 5:45 PM | ![F](/src/mta_od_data/bullets/F.svg) | 61% | 60% | 160% | 158% | 45% | 44% | 58% | 56% |
| 53 St | 5:00 PM to 6:00 PM | ![E](/src/mta_od_data/bullets/E.svg) | 59% | 58% | 157% | 153% | 44% | 43% | 48% | 43% |
| 63 St | 9:30 AM to 10:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 49% | 44% | 126% | 111% | 37% | 33% | 41% | 30% |
| 6 Av, other tracks | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) | 47% | 42% | 119% | 105% | 35% | 32% | 44% | 40% |
| Broadway express | 4:30 PM to 5:30 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 45% | 43% | 88% | 84% | 35% | 33% | 40% | 37% |
| Queens Blvd, other tracks | 9:15 AM to 10:15 AM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) | 42% | 32% | 110% | 85% | 31% | 24% | 35% | 21% |
| 6 Av express | 4:00 PM to 5:00 PM | ![D](/src/mta_od_data/bullets/D.svg) | 40% | 39% | 78% | 76% | 31% | 30% | 37% | 36% |
| Broadway-7 Av express | 4:15 PM to 5:15 PM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 39% | 35% | 85% | 76% | 29% | 26% | 37% | 34% |
| Queens Blvd express | 5:15 PM to 6:15 PM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 36% | 32% | 96% | 85% | 27% | 24% | 31% | 26% |
| Broadway-7 Av local | 4:15 PM to 5:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 35% | 31% | 77% | 69% | 27% | 24% | 32% | 28% |
| Manhattan Bridge | 5:00 PM to 6:00 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) | 34% | 32% | 66% | 62% | 26% | 25% | 28% | 25% |
| 8 Av local | 4:30 PM to 5:30 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 32% | 25% | 85% | 65% | 23% | 18% | 32% | 24% |
| Brighton, other tracks | 6:15 PM to 7:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 32% | 20% | 62% | 39% | 25% | 15% | 26% | 16% |
| Broadway local | 5:15 PM to 6:15 PM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) | 30% | 27% | 69% | 63% | 23% | 21% | 28% | 25% |
| Lexington Av express | 3:45 PM to 4:45 PM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 30% | 27% | 65% | 59% | 22% | 20% | 29% | 26% |
| Astoria | 5:15 PM to 6:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 30% | 25% | 58% | 50% | 23% | 20% | 25% | 20% |
| Flushing, other tracks | 4:45 PM to 5:45 PM | ![7](/src/mta_od_data/bullets/7.svg) | 29% | 26% | 63% | 57% | 22% | 20% | 25% | 21% |
| Flushing local | 9:15 AM to 10:15 AM | ![7](/src/mta_od_data/bullets/7.svg) | 29% | 26% | 63% | 58% | 22% | 20% | 24% | 20% |
| 4 Av express | 9:15 AM to 10:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 28% | 28% | 55% | 55% | 22% | 22% | 24% | 18% |
| Lexington Av local | 4:15 PM to 5:15 PM | ![6](/src/mta_od_data/bullets/6.svg) | 28% | 24% | 62% | 53% | 21% | 18% | 28% | 22% |
| 42 St Shuttle | 12:15 PM to 1:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 28% | 23% | 62% | 51% | 21% | 18% | 23% | 18% |
| 8 Av express | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 27% | 27% | 66% | 65% | 20% | 20% | 26% | 24% |
| 8 Av, other tracks | 4:15 PM to 5:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 27% | 20% | 71% | 53% | 19% | 15% | 24% | 19% |
| Broadway, other tracks | 1:30 PM to 2:30 PM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) | 27% | 23% | 60% | 53% | 20% | 17% | 23% | 20% |
| 4 Av local | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) | 26% | 25% | 68% | 65% | 19% | 18% | 23% | 21% |
| Canarsie | 5:30 PM to 6:30 PM | ![L](/src/mta_od_data/bullets/L.svg) | 26% | 16% | 67% | 43% | 19% | 12% | 22% | 14% |
| Fulton St express | 4:30 PM to 5:30 PM | ![A](/src/mta_od_data/bullets/A.svg) | 24% | 22% | 63% | 59% | 17% | 16% | 21% | 18% |
| Crosstown | 4:15 PM to 5:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 24% | 23% | 63% | 61% | 17% | 17% | 24% | 23% |
| Queens Blvd local | 10:15 PM to 11:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) | 24% | 18% | 62% | 48% | 17% | 13% | 20% | 12% |
| SAS Phase 1 | 1:15 PM to 2:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 23% | 19% | 45% | 37% | 18% | 15% | 22% | 18% |
| Broadway-7 Av, other tracks | 4:45 PM to 5:45 PM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 23% | 17% | 50% | 37% | 17% | 13% | 21% | 15% |
| Fulton St, other tracks | 4:45 PM to 5:45 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 23% | 15% | 60% | 40% | 16% | 11% | 20% | 13% |
| Lexington Av, other tracks | 4:00 PM to 5:00 PM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 23% | 18% | 50% | 41% | 17% | 14% | 21% | 18% |
| Lenox Av | 2:15 PM to 3:15 PM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 23% | 17% | 50% | 38% | 17% | 13% | 20% | 14% |
| Eastern Pkwy, other tracks | 4:30 PM to 5:30 PM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 21% | 16% | 46% | 35% | 16% | 12% | 18% | 14% |
| West End | 9:00 AM to 10:00 AM | ![D](/src/mta_od_data/bullets/D.svg) | 21% | 15% | 40% | 30% | 16% | 12% | 17% | 10% |
| Nostrand Av | 6:15 PM to 7:15 PM | ![2](/src/mta_od_data/bullets/2.svg) | 21% | 17% | 45% | 37% | 16% | 13% | 17% | 13% |
| Concourse local | 4:30 PM to 5:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 20% | 17% | 39% | 34% | 16% | 13% | 17% | 14% |
| Brighton local | 6:15 PM to 7:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 20% | 17% | 39% | 33% | 15% | 13% | 17% | 13% |
| Jerome Av local | 4:30 PM to 5:30 PM | ![4](/src/mta_od_data/bullets/4.svg) | 20% | 15% | 44% | 32% | 15% | 11% | 17% | 12% |
| Culver local | 11:30 AM to 12:30 PM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 19% | 13% | 51% | 34% | 14% | 9% | 16% | 10% |
| Eastern Pkwy local | 1:45 PM to 2:45 PM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 19% | 18% | 42% | 39% | 15% | 13% | 17% | 15% |
| Fulton St local | 11:00 PM to 12:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 18% | 15% | 49% | 40% | 13% | 11% | 16% | 12% |
| Sea Beach | 5:30 PM to 6:30 PM | ![N](/src/mta_od_data/bullets/N.svg) | 18% | 14% | 35% | 26% | 14% | 10% | 15% | 10% |
| Nassau St | 5:15 PM to 6:15 PM | ![J](/src/mta_od_data/bullets/J.svg) | 18% | 14% | 48% | 36% | 13% | 10% | 16% | 12% |
| 4 Av, other tracks | 5:15 PM to 6:15 PM | ![R](/src/mta_od_data/bullets/R.svg) | 18% | 13% | 46% | 34% | 13% | 10% | 15% | 11% |
| Franklin Av Shuttle | 3:45 PM to 4:45 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 17% | 14% | 33% | 28% | 13% | 11% | 16% | 13% |
| Eastern Pkwy express | 4:15 PM to 5:15 PM | ![4](/src/mta_od_data/bullets/4.svg) | 16% | 15% | 36% | 32% | 12% | 11% | 14% | 13% |
| White Plains Rd, other tracks | 4:45 PM to 5:45 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 16% | 9% | 35% | 21% | 12% | 7% | 14% | 9% |
| Jamaica local | 6:15 PM to 7:15 PM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) | 14% | 12% | 36% | 31% | 10% | 9% | 12% | 10% |
| White Plains Rd local | 1:15 PM to 2:15 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 13% | 11% | 28% | 25% | 10% | 8% | 11% | 9% |
| Pelham, other tracks | 4:30 PM to 5:30 PM | ![6](/src/mta_od_data/bullets/6.svg) | 13% | 6% | 28% | 12% | 10% | 4% | 10% | 4% |
| Jamaica, other tracks | 5:00 PM to 6:00 PM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) | 12% | 10% | 33% | 28% | 9% | 8% | 11% | 10% |
| Pelham local | 5:00 PM to 6:00 PM | ![6](/src/mta_od_data/bullets/6.svg) | 12% | 11% | 26% | 24% | 9% | 8% | 10% | 8% |
| Culver, other tracks | 2:45 PM to 3:45 PM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 9% | 8% | 25% | 20% | 7% | 6% | 11% | 7% |
| Rockaway | 3:15 PM to 4:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 9% | 5% | 23% | 14% | 6% | 4% | 7% | 5% |
| Myrtle Av | 5:30 PM to 6:30 PM | ![M](/src/mta_od_data/bullets/M.svg) | 7% | 6% | 20% | 16% | 6% | 5% | 7% | 5% |
| Dyre Av | 4:30 PM to 5:30 PM | ![5](/src/mta_od_data/bullets/5.svg) | 4% | 4% | 9% | 8% | 3% | 3% | 4% | 3% |
| Concourse, other tracks | 4:45 PM to 5:45 PM | ![D](/src/mta_od_data/bullets/D.svg) | 3% | 3% | 5% | 5% | 2% | 2% | 2% | 2% |
| **All, each in its peak hour** | | | 29% | 20% | 68% | 47% | 22% | 15% | 26% | 18% |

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
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 11:15 AM to 12:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 4,869 | 52% | 9,360 | 27% | 18,200 | 21% | 23,556 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,711 | 86% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,586 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Canarsie | Bedford Av | 1 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,504 | 68% | 6,600 | 26% | 17,400 | 19% | 23,580 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,367 | 159% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,215 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,999 | 43% | 7,000 | 19% | 15,400 | 15% | 20,300 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 1:45 PM to 2:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,813 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 10:30 AM to 11:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 2,185 | 38% | 5,720 | 14% | 15,080 | 11% | 20,436 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:30 AM to 8:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,976 | 79% | 2,500 | 36% | 5,500 | 27% | 7,250 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 11:00 AM to 12:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,917 | 44% | 4,320 | 23% | 8,400 | 18% | 10,872 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,884 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 10:30 AM to 11:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,622 | 41% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 8:45 AM to 9:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,007 | 29% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 851 | 31% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 2:00 PM to 3:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 705 | 14% | 5,000 | 6% | 11,000 | 5% | 14,500 |
| **All, in its busiest hour** | | | 10:30 AM to 11:30 AM | | 157.0 | 48,381 | 57% | 84,979 | 25% | 195,313 | 19% | 260,051 |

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
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,367 | 159% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,215 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,909 | 95% | 2,000 | 43% | 4,400 | 33% | 5,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,701 | 95% | 4,950 | 43% | 10,890 | 33% | 14,355 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 6:30 AM to 7:30 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,774 | 89% | 2,000 | 40% | 4,400 | 31% | 5,800 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 4,763 | 60% | 7,920 | 31% | 15,400 | 24% | 19,932 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,586 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Canarsie | Bedford Av | 1 Av | 10:00 AM to 11:00 AM | 11 ![L](/src/mta_od_data/bullets/L.svg) | 11.0 | 3,779 | 78% | 4,840 | 30% | 12,760 | 22% | 17,292 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 7:30 AM to 8:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,270 | 63% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,884 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,806 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 6:15 AM to 7:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 651 | 43% | 1,500 | 20% | 3,300 | 15% | 4,350 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 7:15 AM to 8:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,142 | 52% | 2,200 | 20% | 5,800 | 15% | 7,860 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 6:30 AM to 7:30 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 811 | 41% | 2,000 | 18% | 4,400 | 14% | 5,800 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 851 | 31% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 6:30 AM to 7:30 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 292 | 19% | 1,500 | 9% | 3,300 | 7% | 4,350 |
| **All, in its busiest hour** | | | 9:30 AM to 10:30 AM | | 141.0 | 45,578 | 59% | 77,059 | 26% | 177,113 | 19% | 235,879 |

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
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,454 | 69% | 9,360 | 35% | 18,200 | 27% | 23,556 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,750 | 87% | 6,600 | 33% | 17,400 | 24% | 23,580 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:30 PM to 5:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,811 | 73% | 6,600 | 33% | 14,520 | 25% | 19,140 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,803 | 83% | 5,789 | 31% | 15,263 | 23% | 21,202 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,495 | 50% | 7,000 | 23% | 15,400 | 17% | 20,300 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,284 | 119% | 2,750 | 45% | 7,250 | 33% | 9,825 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,170 | 45% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 14.0 | 2,464 | 40% | 6,160 | 15% | 16,240 | 11% | 22,008 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:30 PM to 5:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,260 | 52% | 4,320 | 27% | 8,400 | 21% | 10,872 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,158 | 50% | 4,320 | 26% | 8,400 | 20% | 10,872 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,868 | 47% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,839 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,726 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 967 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 6:00 PM to 7:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 798 | 16% | 5,000 | 7% | 11,000 | 6% | 14,500 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 169.0 | 57,166 | 63% | 91,279 | 27% | 209,573 | 20% | 278,953 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:00 PM to 11:00 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,390 | 103% | 3,300 | 47% | 7,260 | 35% | 9,570 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,284 | 119% | 2,750 | 45% | 7,250 | 33% | 9,825 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,454 | 69% | 9,360 | 35% | 18,200 | 27% | 23,556 |
| Canarsie | 1 Av | Bedford Av | 6:45 PM to 7:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 4,914 | 93% | 5,280 | 35% | 13,920 | 26% | 18,864 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,803 | 83% | 5,789 | 31% | 15,263 | 23% | 21,202 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 11:45 PM to 12:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,217 | 61% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,925 | 53% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,901 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:30 PM to 7:30 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,369 | 55% | 2,500 | 25% | 5,500 | 19% | 7,250 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:45 PM to 6:45 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 2,896 | 53% | 5,500 | 24% | 12,100 | 18% | 15,950 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 8:00 AM to 9:00 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 981 | 49% | 2,000 | 22% | 4,400 | 17% | 5,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 971 | 55% | 1,760 | 21% | 4,640 | 15% | 6,288 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 11:15 PM to 12:15 AM | 5 ![6](/src/mta_od_data/bullets/6.svg) | 5.0 | 1,082 | 43% | 2,500 | 20% | 5,500 | 15% | 7,250 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 967 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 7:45 AM to 8:45 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) | 3.0 | 310 | 21% | 1,500 | 9% | 3,300 | 7% | 4,350 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 167.0 | 56,624 | 63% | 89,999 | 27% | 207,133 | 21% | 275,813 |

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
| Broadway-7 Av express | 72 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,743 | 82% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 11:15 AM to 12:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 4,869 | 52% | 9,360 | 27% | 18,200 | 21% | 23,556 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,711 | 86% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,586 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Canarsie | Bedford Av | 1 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,504 | 68% | 6,600 | 26% | 17,400 | 19% | 23,580 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,487 | 65% | 6,900 | 29% | 15,700 | 21% | 21,210 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 1:15 PM to 2:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,335 | 87% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Lexington Av local | 68 St-Hunter College | 59 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,845 | 77% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Lexington Av express | 86 St | 59 St | 2:00 PM to 3:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,725 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 10:15 AM to 11:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,604 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,476 | 140% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 1:00 PM to 2:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,229 | 56% | 5,760 | 29% | 11,200 | 22% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,215 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,999 | 43% | 7,000 | 19% | 15,400 | 15% | 20,300 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 10:30 AM to 11:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 2,185 | 38% | 5,720 | 14% | 15,080 | 11% | 20,436 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 11:00 AM to 12:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,917 | 44% | 4,320 | 23% | 8,400 | 18% | 10,872 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 10:30 AM to 11:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,622 | 41% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 851 | 31% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| **All, in its busiest hour** | | | 1:00 PM to 2:00 PM | | 186.0 | 66,918 | 66% | 101,749 | 29% | 233,276 | 22% | 310,927 |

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
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,476 | 140% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:45 AM to 9:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 2,929 | 133% | 2,200 | 51% | 5,800 | 37% | 7,860 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:00 PM to 2:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,215 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,315 | 96% | 4,500 | 44% | 9,900 | 33% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,701 | 95% | 4,950 | 43% | 10,890 | 33% | 14,355 |
| Lexington Av express | 86 St | 59 St | 6:45 AM to 7:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,820 | 91% | 2,000 | 41% | 4,400 | 31% | 5,800 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 1:00 PM to 2:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,380 | 83% | 6,500 | 38% | 14,300 | 29% | 18,850 |
| Lexington Av local | 68 St-Hunter College | 59 St | 5:45 PM to 6:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,129 | 78% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 4,763 | 60% | 7,920 | 31% | 15,400 | 24% | 19,932 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,586 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Canarsie | Bedford Av | 1 Av | 10:00 AM to 11:00 AM | 11 ![L](/src/mta_od_data/bullets/L.svg) | 11.0 | 3,779 | 78% | 4,840 | 30% | 12,760 | 22% | 17,292 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 1:30 PM to 2:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,872 | 57% | 5,040 | 29% | 9,800 | 23% | 12,684 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 7:30 AM to 8:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,270 | 63% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,487 | 65% | 6,900 | 29% | 15,700 | 21% | 21,210 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,806 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 6:15 AM to 7:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 651 | 43% | 1,500 | 20% | 3,300 | 15% | 4,350 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 7:15 AM to 8:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,142 | 52% | 2,200 | 20% | 5,800 | 15% | 7,860 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 851 | 31% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| **All, in its busiest hour** | | | 1:15 PM to 2:15 PM | | 185.0 | 66,854 | 66% | 100,809 | 29% | 231,576 | 22% | 308,753 |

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
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,454 | 69% | 9,360 | 35% | 18,200 | 27% | 23,556 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,914 | 84% | 7,000 | 38% | 15,400 | 29% | 20,300 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,750 | 87% | 6,600 | 33% | 17,400 | 24% | 23,580 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 4,980 | 65% | 7,620 | 29% | 17,100 | 22% | 23,022 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:30 PM to 5:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,811 | 73% | 6,600 | 33% | 14,520 | 25% | 19,140 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,803 | 83% | 5,789 | 31% | 15,263 | 23% | 21,202 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,679 | 94% | 5,000 | 43% | 11,000 | 32% | 14,500 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,415 | 63% | 7,000 | 29% | 15,400 | 22% | 20,300 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,495 | 50% | 7,000 | 23% | 15,400 | 17% | 20,300 |
| Lexington Av local | 59 St | 68 St-Hunter College | 1:15 PM to 2:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,402 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,316 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,284 | 119% | 2,750 | 45% | 7,250 | 33% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,211 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,771 | 111% | 2,489 | 42% | 6,563 | 31% | 9,052 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 14.0 | 2,464 | 40% | 6,160 | 15% | 16,240 | 11% | 22,008 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:30 PM to 5:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,260 | 52% | 4,320 | 27% | 8,400 | 21% | 10,872 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,868 | 47% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 967 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 192.0 | 74,750 | 71% | 104,549 | 31% | 240,196 | 23% | 320,211 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:00 PM to 11:00 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,390 | 103% | 3,300 | 47% | 7,260 | 35% | 9,570 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 6:45 PM to 7:45 PM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 3,574 | 102% | 3,500 | 46% | 7,700 | 35% | 10,150 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,284 | 119% | 2,750 | 45% | 7,250 | 33% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,211 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,771 | 111% | 2,489 | 42% | 6,563 | 31% | 9,052 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,606 | 86% | 6,500 | 39% | 14,300 | 30% | 18,850 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 6,454 | 69% | 9,360 | 35% | 18,200 | 27% | 23,556 |
| Canarsie | 1 Av | Bedford Av | 6:45 PM to 7:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 4,914 | 93% | 5,280 | 35% | 13,920 | 26% | 18,864 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 PM to 7:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,860 | 71% | 4,000 | 32% | 8,800 | 25% | 11,600 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,803 | 83% | 5,789 | 31% | 15,263 | 23% | 21,202 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,676 | 68% | 6,900 | 30% | 15,700 | 22% | 21,210 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,316 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,415 | 63% | 7,000 | 29% | 15,400 | 22% | 20,300 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,925 | 53% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:30 PM to 7:30 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,369 | 55% | 2,500 | 25% | 5,500 | 19% | 7,250 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:45 PM to 6:45 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 2,896 | 53% | 5,500 | 24% | 12,100 | 18% | 15,950 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 971 | 55% | 1,760 | 21% | 4,640 | 15% | 6,288 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 967 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 192.0 | 74,750 | 71% | 104,549 | 31% | 240,196 | 23% | 320,211 |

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
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,020 | 86% | 7,000 | 39% | 15,400 | 30% | 20,300 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 12:15 PM to 1:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,743 | 82% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,376 | 85% | 6,350 | 38% | 14,250 | 28% | 18,885 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,753 | 91% | 5,239 | 34% | 13,813 | 25% | 18,877 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,711 | 86% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,671 | 67% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,487 | 65% | 6,900 | 29% | 15,700 | 21% | 21,210 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 1:15 PM to 2:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,335 | 87% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Lexington Av local | 28 St | 33 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,906 | 78% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| 6 Av local | 23 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,892 | 142% | 2,750 | 54% | 7,250 | 40% | 9,825 |
| Lexington Av local | 68 St-Hunter College | 59 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,845 | 77% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 2:15 PM to 3:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Lexington Av express | 86 St | 59 St | 2:00 PM to 3:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,725 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 10:15 AM to 11:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,604 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,535 | 71% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,476 | 140% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 1:00 PM to 2:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,229 | 56% | 5,760 | 29% | 11,200 | 22% | 14,496 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,120 | 72% | 4,320 | 37% | 8,400 | 29% | 10,872 |
| 8 Av express | 14 St | 34 St-Penn Station | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,307 | 70% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| **All, in its busiest hour** | | | 2:15 PM to 3:15 PM | | 190.0 | 78,411 | 75% | 105,179 | 33% | 237,206 | 25% | 315,284 |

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
| 6 Av local | 23 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,892 | 142% | 2,750 | 54% | 7,250 | 40% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,476 | 140% | 2,489 | 53% | 6,563 | 38% | 9,052 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:45 AM to 9:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 2,929 | 133% | 2,200 | 51% | 5,800 | 37% | 7,860 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 10:30 AM to 11:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,468 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,315 | 96% | 4,500 | 44% | 9,900 | 33% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,701 | 95% | 4,950 | 43% | 10,890 | 33% | 14,355 |
| Lexington Av express | 86 St | 59 St | 6:45 AM to 7:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,820 | 91% | 2,000 | 41% | 4,400 | 31% | 5,800 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 2,221 | 77% | 2,880 | 40% | 5,600 | 31% | 7,248 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,020 | 86% | 7,000 | 39% | 15,400 | 30% | 20,300 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,376 | 85% | 6,350 | 38% | 14,250 | 28% | 18,885 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 1:00 PM to 2:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,380 | 83% | 6,500 | 38% | 14,300 | 29% | 18,850 |
| Lexington Av local | 68 St-Hunter College | 59 St | 5:45 PM to 6:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,129 | 78% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Lexington Av local | 28 St | 33 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,906 | 78% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,986 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,753 | 91% | 5,239 | 34% | 13,813 | 25% | 18,877 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 2:15 PM to 3:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 2,833 | 71% | 4,000 | 32% | 8,800 | 24% | 11,600 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 7:00 PM to 8:00 PM | 6 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,112 | 69% | 6,000 | 31% | 13,200 | 24% | 17,400 |
| 8 Av express | 14 St | 34 St-Penn Station | 7:45 PM to 8:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,139 | 78% | 2,750 | 29% | 7,250 | 21% | 10,125 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 1:30 PM to 2:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,872 | 57% | 5,040 | 29% | 9,800 | 23% | 12,684 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,487 | 65% | 6,900 | 29% | 15,700 | 21% | 21,210 |
| **All, in its busiest hour** | | | 2:15 PM to 3:15 PM | | 190.0 | 78,411 | 75% | 105,179 | 33% | 237,206 | 25% | 315,284 |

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
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,914 | 84% | 7,000 | 38% | 15,400 | 29% | 20,300 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,693 | 99% | 5,760 | 51% | 11,200 | 39% | 14,496 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,674 | 81% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,077 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 4,980 | 65% | 7,620 | 29% | 17,100 | 22% | 23,022 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:30 PM to 5:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,811 | 73% | 6,600 | 33% | 14,520 | 25% | 19,140 |
| 6 Av local | 34 St-Herald Sq | 23 St | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,774 | 174% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Broadway local | 34 St-Herald Sq | 28 St | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,708 | 67% | 7,070 | 30% | 15,650 | 23% | 20,697 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,679 | 94% | 5,000 | 43% | 11,000 | 32% | 14,500 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,415 | 63% | 7,000 | 29% | 15,400 | 22% | 20,300 |
| Lexington Av local | 33 St | 28 St | 12:00 PM to 1:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,369 | 87% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| 8 Av local | 34 St-Penn Station | 23 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,191 | 80% | 5,239 | 30% | 13,813 | 22% | 18,877 |
| Lexington Av local | 59 St | 68 St-Hunter College | 1:15 PM to 2:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,402 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,316 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,236 | 98% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,211 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,944 | 59% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,771 | 111% | 2,489 | 42% | 6,563 | 31% | 9,052 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,133 | 59% | 3,600 | 30% | 7,000 | 24% | 9,060 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 194.0 | 85,894 | 80% | 107,599 | 35% | 242,346 | 27% | 322,026 |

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
| 6 Av local | 34 St-Herald Sq | 23 St | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,774 | 174% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,526 | 165% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,296 | 105% | 5,040 | 54% | 9,800 | 42% | 12,684 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:00 PM to 11:00 PM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,390 | 103% | 3,300 | 47% | 7,260 | 35% | 9,570 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 6:45 PM to 7:45 PM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 3,574 | 102% | 3,500 | 46% | 7,700 | 35% | 10,150 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,211 | 117% | 2,750 | 44% | 7,250 | 33% | 9,825 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,771 | 111% | 2,489 | 42% | 6,563 | 31% | 9,052 |
| Lexington Av local | 33 St | 28 St | 10:15 AM to 11:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 3,105 | 89% | 3,500 | 40% | 7,700 | 31% | 10,150 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,606 | 86% | 6,500 | 39% | 14,300 | 30% | 18,850 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 5:30 PM to 6:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,578 | 83% | 5,500 | 38% | 12,100 | 29% | 15,950 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,236 | 98% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:15 AM to 8:15 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,605 | 80% | 2,000 | 36% | 4,400 | 28% | 5,800 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,834 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Lexington Av local | 59 St | 68 St-Hunter College | 6:30 PM to 7:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,860 | 71% | 4,000 | 32% | 8,800 | 25% | 11,600 |
| Broadway local | 34 St-Herald Sq | 28 St | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,164 | 74% | 5,630 | 32% | 12,850 | 24% | 17,073 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 9:00 AM to 10:00 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 2,093 | 70% | 3,000 | 32% | 6,600 | 24% | 8,700 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,133 | 59% | 3,600 | 30% | 7,000 | 24% | 9,060 |
| 8 Av local | 34 St-Penn Station | 23 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,191 | 80% | 5,239 | 30% | 13,813 | 22% | 18,877 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,676 | 68% | 6,900 | 30% | 15,700 | 22% | 21,210 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,316 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,415 | 63% | 7,000 | 29% | 15,400 | 22% | 20,300 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 194.0 | 85,894 | 80% | 107,599 | 35% | 242,346 | 27% | 322,026 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
