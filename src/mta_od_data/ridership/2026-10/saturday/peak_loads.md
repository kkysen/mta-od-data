# Peak Loads on Saturdays

[Highest](../peak_loads.md) | [Weekday](../weekday/peak_loads.md) | [Monday](../monday/peak_loads.md) | [Tuesday](../tuesday/peak_loads.md) | [Wednesday](../wednesday/peak_loads.md) | [Thursday](../thursday/peak_loads.md) | [Friday](../friday/peak_loads.md) | [Weekend](../weekend/peak_loads.md) | **Saturday** | [Sunday](../sunday/peak_loads.md)

Riders, including fare evaders, are for an average Saturday, based on 5 Saturdays, all counted as 2026-10-17, as `raptor assign-range` routes them.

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

(0.0%) 0 of the 161,330 daily train runs between two stops are on no track in `lines.json5`, for example because of reroutes. The track, interstation, and line numbers leave them out.

Produced by `mta-od-data peak-loads --month 2026-10 --each-day --markdown-out src/mta_od_data/ridership/2026-10/peak_loads.md`.

<details>
<summary><h2>By Route</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Route | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 8,527 | 129% | 6,600 | 49% | 17,400 | 36% | 23,580 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 2:30 PM to 3:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,278 | 95% | 6,600 | 36% | 17,400 | 27% | 23,580 |
| ![7](/src/mta_od_data/bullets/7.svg) | 74 St-Broadway | 82 St-Jackson Hts | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 8,085 | 98% | 8,250 | 45% | 18,150 | 34% | 23,925 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | 9:00 AM to 10:00 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 6,526 | 99% | 6,600 | 45% | 14,520 | 34% | 19,140 |
| ![F](/src/mta_od_data/bullets/F.svg) | 2 Av | Broadway-Lafayette St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,847 | 249% | 2,750 | 94% | 7,250 | 70% | 9,825 |
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,606 | 240% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,706 | 134% | 5,000 | 61% | 11,000 | 46% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,153 | 123% | 5,000 | 56% | 11,000 | 42% | 14,500 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 6,003 | 104% | 5,760 | 54% | 11,200 | 41% | 14,496 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,086 | 88% | 5,760 | 45% | 11,200 | 35% | 14,496 |
| ![6](/src/mta_od_data/bullets/6.svg) | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,923 | 118% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 33 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,523 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 5,355 | 134% | 4,000 | 61% | 8,800 | 46% | 11,600 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 1:45 PM to 2:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 4,687 | 117% | 4,000 | 53% | 8,800 | 40% | 11,600 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 5,252 | 131% | 4,000 | 60% | 8,800 | 45% | 11,600 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,813 | 120% | 4,000 | 55% | 8,800 | 41% | 11,600 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 7:15 PM to 8:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,975 | 151% | 3,300 | 57% | 8,700 | 42% | 11,790 |
| ![E](/src/mta_od_data/bullets/E.svg) | Queens Plaza | Court Sq-23 St | 8:30 AM to 9:30 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,375 | 133% | 3,300 | 50% | 8,700 | 37% | 11,790 |
| ![N](/src/mta_od_data/bullets/N.svg) | 23 St | 14 St-Union Sq | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 4,890 | 113% | 4,320 | 58% | 8,400 | 45% | 10,872 |
| ![N](/src/mta_od_data/bullets/N.svg) | 23 St | 28 St | 6:00 PM to 7:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 3,879 | 90% | 4,320 | 46% | 8,400 | 36% | 10,872 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,787 | 192% | 2,489 | 73% | 6,563 | 53% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | 14 St | 23 St | 7:00 PM to 8:00 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 4,101 | 137% | 2,987 | 52% | 7,876 | 38% | 10,863 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,476 | 124% | 3,600 | 64% | 7,000 | 49% | 9,060 |
| ![D](/src/mta_od_data/bullets/D.svg) | 47-50 Sts-Rockefeller Ctr | 7 Av | 6:30 PM to 7:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,406 | 95% | 3,600 | 49% | 7,000 | 38% | 9,060 |
| ![R](/src/mta_od_data/bullets/R.svg) | 34 St-Herald Sq | Times Sq-42 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 4,248 | 154% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| ![R](/src/mta_od_data/bullets/R.svg) | Times Sq-42 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 3,149 | 115% | 2,750 | 43% | 7,250 | 32% | 9,825 |
| ![3](/src/mta_od_data/bullets/3.svg) | Times Sq-42 St | 34 St-Penn Station | 6:45 PM to 7:45 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 4,175 | 119% | 3,500 | 54% | 7,700 | 41% | 10,150 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 3,940 | 113% | 3,500 | 51% | 7,700 | 39% | 10,150 |
| ![A](/src/mta_od_data/bullets/A.svg) | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 4,124 | 125% | 3,300 | 47% | 8,700 | 34% | 12,150 |
| ![A](/src/mta_od_data/bullets/A.svg) | 14 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,405 | 103% | 3,300 | 39% | 8,700 | 28% | 12,150 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 6:15 PM to 7:15 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 3,309 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 6:00 PM to 7:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,905 | 83% | 3,500 | 38% | 7,700 | 29% | 10,150 |
| ![J](/src/mta_od_data/bullets/J.svg) | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,625 | 75% | 3,520 | 28% | 9,280 | 21% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | 1:30 PM to 2:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,214 | 63% | 3,520 | 24% | 9,280 | 18% | 12,576 |
| ![G](/src/mta_od_data/bullets/G.svg) | Hoyt-Schermerhorn Sts | Fulton St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,086 | 95% | 2,200 | 36% | 5,800 | 26% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Nassau Av | Metropolitan Av | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,047 | 93% | 2,200 | 35% | 5,800 | 25% | 8,100 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,818 | 51% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 1:00 PM to 2:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,468 | 41% | 3,600 | 19% | 7,920 | 14% | 10,440 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Marcy Av | 8:30 PM to 9:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 1,073 | 41% | 2,640 | 15% | 6,960 | 11% | 9,432 |
| ![M](/src/mta_od_data/bullets/M.svg) | Myrtle-Wyckoff Avs | Knickerbocker Av | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 887 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 434 | 40% | 1,080 | 21% | 2,100 | 16% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 358 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 114 | 10% | 1,100 | 4% | 2,900 | 3% | 4,050 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 99 | 9% | 1,100 | 3% | 2,900 | 2% | 4,050 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | 2 Av | Broadway-Lafayette St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,847 | 249% | 2,750 | 94% | 7,250 | 70% | 9,825 |
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,606 | 240% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,787 | 192% | 2,489 | 73% | 6,563 | 53% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 59 St-Columbus Circle | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,609 | 145% | 2,489 | 55% | 6,563 | 40% | 9,052 |
| ![2](/src/mta_od_data/bullets/2.svg) | Times Sq-42 St | 72 St | 12:15 AM to 1:15 AM | 1 ![2](/src/mta_od_data/bullets/2.svg) | 1.0 | 753 | 151% | 500 | 68% | 1,100 | 52% | 1,450 |
| ![2](/src/mta_od_data/bullets/2.svg) | Times Sq-42 St | 72 St | 11:00 PM to 12:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 3,663 | 147% | 2,500 | 67% | 5,500 | 51% | 7,250 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 3,733 | 124% | 3,000 | 57% | 6,600 | 43% | 8,700 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| ![E](/src/mta_od_data/bullets/E.svg) | Queens Plaza | Court Sq-23 St | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,038 | 147% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| ![7](/src/mta_od_data/bullets/7.svg) | 5 Av | Grand Central-42 St | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,281 | 143% | 4,400 | 65% | 9,680 | 49% | 12,760 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | 9:30 AM to 10:30 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 6,218 | 103% | 6,050 | 47% | 13,310 | 35% | 17,545 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,476 | 124% | 3,600 | 64% | 7,000 | 49% | 9,060 |
| ![D](/src/mta_od_data/bullets/D.svg) | 47-50 Sts-Rockefeller Ctr | 7 Av | 6:30 PM to 7:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,406 | 95% | 3,600 | 49% | 7,000 | 38% | 9,060 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | 28 St | 4:00 PM to 5:00 PM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 3,505 | 122% | 2,880 | 63% | 5,600 | 48% | 7,248 |
| ![N](/src/mta_od_data/bullets/N.svg) | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 3,766 | 105% | 3,600 | 54% | 7,000 | 42% | 9,060 |
| ![3](/src/mta_od_data/bullets/3.svg) | Times Sq-42 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 4,088 | 136% | 3,000 | 62% | 6,600 | 47% | 8,700 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 7:45 PM to 8:45 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 2,876 | 115% | 2,500 | 52% | 5,500 | 40% | 7,250 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 4,752 | 136% | 3,500 | 62% | 7,700 | 47% | 10,150 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 4:00 PM to 5:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 4,270 | 122% | 3,500 | 55% | 7,700 | 42% | 10,150 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,706 | 134% | 5,000 | 61% | 11,000 | 46% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,153 | 123% | 5,000 | 56% | 11,000 | 42% | 14,500 |
| ![R](/src/mta_od_data/bullets/R.svg) | 34 St-Herald Sq | Times Sq-42 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 4,248 | 154% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| ![R](/src/mta_od_data/bullets/R.svg) | Times Sq-42 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 3,149 | 115% | 2,750 | 43% | 7,250 | 32% | 9,825 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,377 | 107% | 5,040 | 55% | 9,800 | 42% | 12,684 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,086 | 88% | 5,760 | 45% | 11,200 | 35% | 14,496 |
| ![6](/src/mta_od_data/bullets/6.svg) | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,923 | 118% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 33 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,523 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| ![A](/src/mta_od_data/bullets/A.svg) | 34 St-Penn Station | 23 St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,893 | 142% | 2,750 | 54% | 7,250 | 38% | 10,125 |
| ![A](/src/mta_od_data/bullets/A.svg) | 59 St-Columbus Circle | 72 St | 11:00 PM to 12:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 2,447 | 111% | 2,200 | 42% | 5,800 | 30% | 8,100 |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 11:00 PM to 12:00 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 5,231 | 132% | 3,960 | 50% | 10,440 | 37% | 14,148 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 11:30 AM to 12:30 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,530 | 97% | 5,720 | 37% | 15,080 | 27% | 20,436 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | 7:15 PM to 8:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,740 | 66% | 2,640 | 25% | 6,960 | 18% | 9,432 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,745 | 91% | 3,000 | 42% | 6,600 | 32% | 8,700 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 4:45 PM to 5:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,654 | 88% | 3,000 | 40% | 6,600 | 31% | 8,700 |
| ![G](/src/mta_od_data/bullets/G.svg) | Fulton St | Clinton-Washington Avs | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,797 | 109% | 1,650 | 41% | 4,350 | 30% | 6,075 |
| ![G](/src/mta_od_data/bullets/G.svg) | Nassau Av | Metropolitan Av | 7:15 PM to 8:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,581 | 96% | 1,650 | 36% | 4,350 | 26% | 6,075 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,818 | 51% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 9:30 PM to 10:30 PM | 6 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 6.0 | 891 | 50% | 1,800 | 23% | 3,960 | 17% | 5,220 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 434 | 40% | 1,080 | 21% | 2,100 | 16% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 358 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Marcy Av | 9:00 PM to 10:00 PM | 5 ![M](/src/mta_od_data/bullets/M.svg) | 5.0 | 1,070 | 49% | 2,200 | 18% | 5,800 | 14% | 7,860 |
| ![M](/src/mta_od_data/bullets/M.svg) | Myrtle-Wyckoff Avs | Knickerbocker Av | 6:30 PM to 7:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 729 | 28% | 2,640 | 10% | 6,960 | 8% | 9,432 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 6:45 AM to 7:45 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 91 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 7:45 PM to 8:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 76 | 9% | 825 | 3% | 2,175 | 3% | 3,038 |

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
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 8,547 | 122% | 7,000 | 56% | 15,400 | 42% | 20,300 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 8,336 | 119% | 7,000 | 54% | 15,400 | 41% | 20,300 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 8,527 | 129% | 6,600 | 49% | 17,400 | 36% | 23,580 |
| Canarsie | 1 Av | 3 Av | 2:30 PM to 3:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,278 | 95% | 6,600 | 36% | 17,400 | 27% | 23,580 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 8,085 | 98% | 8,250 | 45% | 18,150 | 34% | 23,925 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:00 AM to 10:00 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 6,526 | 99% | 6,600 | 45% | 14,520 | 34% | 19,140 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| Broadway local | 23 St | 14 St-Union Sq | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,625 | 108% | 7,070 | 49% | 15,650 | 37% | 20,697 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,611 | 109% | 7,000 | 49% | 15,400 | 37% | 20,300 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,558 | 108% | 7,000 | 49% | 15,400 | 37% | 20,300 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,474 | 80% | 9,360 | 41% | 18,200 | 32% | 23,556 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 12.0 | 6,274 | 73% | 8,640 | 37% | 16,800 | 29% | 21,744 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:45 PM to 5:45 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 7,333 | 89% | 8,250 | 40% | 18,150 | 31% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 3:30 PM to 4:30 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 5,768 | 70% | 8,250 | 32% | 18,150 | 24% | 23,925 |
| 8 Av local | 42 St-PABT | 50 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 7,263 | 139% | 5,239 | 53% | 13,813 | 38% | 18,877 |
| 8 Av local | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,889 | 112% | 5,239 | 43% | 13,813 | 31% | 18,877 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,847 | 249% | 2,750 | 94% | 7,250 | 70% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,606 | 240% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,706 | 134% | 5,000 | 61% | 11,000 | 46% | 14,500 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,153 | 123% | 5,000 | 56% | 11,000 | 42% | 14,500 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 6,661 | 115% | 5,789 | 44% | 15,263 | 31% | 21,202 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,084 | 88% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 6:45 PM to 7:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 6,621 | 201% | 3,300 | 76% | 8,700 | 56% | 11,790 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,544 | 238% | 2,750 | 90% | 7,250 | 67% | 9,825 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 6,255 | 108% | 5,789 | 41% | 15,263 | 30% | 21,202 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,339 | 92% | 5,789 | 35% | 15,263 | 25% | 21,202 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,190 | 88% | 7,000 | 40% | 15,400 | 30% | 20,300 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,401 | 77% | 7,000 | 35% | 15,400 | 27% | 20,300 |
| Queens Blvd local | 36 St | Steinway St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,170 | 102% | 6,050 | 39% | 15,950 | 29% | 21,615 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 8:15 AM to 9:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 4,441 | 73% | 6,050 | 28% | 15,950 | 21% | 21,615 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,089 | 87% | 7,000 | 40% | 15,400 | 30% | 20,300 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:00 PM to 6:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,902 | 84% | 7,000 | 38% | 15,400 | 29% | 20,300 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 6,003 | 104% | 5,760 | 54% | 11,200 | 41% | 14,496 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,086 | 88% | 5,760 | 45% | 11,200 | 35% | 14,496 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,923 | 118% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| Lexington Av local | Grand Central-42 St | 33 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,523 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,703 | 83% | 6,900 | 36% | 15,700 | 27% | 21,210 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,521 | 80% | 6,900 | 35% | 15,700 | 26% | 21,210 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:45 PM to 6:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,417 | 98% | 5,500 | 37% | 14,500 | 28% | 19,650 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,249 | 77% | 5,500 | 29% | 14,500 | 22% | 19,650 |
| 4 Av express | Atlantic Av | 36 St | 5:45 PM to 6:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,977 | 63% | 7,920 | 32% | 15,400 | 25% | 19,932 |
| 4 Av express | 36 St | Atlantic Av | 10:15 AM to 11:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 4,947 | 62% | 7,920 | 32% | 15,400 | 25% | 19,932 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 7:15 PM to 8:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,975 | 151% | 3,300 | 57% | 8,700 | 42% | 11,790 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:30 AM to 9:30 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,375 | 133% | 3,300 | 50% | 8,700 | 37% | 11,790 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,970 | 86% | 5,760 | 44% | 11,200 | 34% | 14,496 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,828 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,930 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,817 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,914 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,889 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,476 | 124% | 3,600 | 64% | 7,000 | 49% | 9,060 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,371 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,370 | 76% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,919 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,256 | 74% | 5,760 | 38% | 11,200 | 29% | 14,496 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,934 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,245 | 61% | 7,000 | 28% | 15,400 | 21% | 20,300 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:45 AM to 8:45 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,137 | 59% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 6:30 PM to 7:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,232 | 60% | 7,000 | 27% | 15,400 | 21% | 20,300 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,302 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,161 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,720 | 74% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,126 | 59% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 2:30 PM to 3:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,728 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,092 | 58% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,687 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Culver local | Bergen St | Carroll St | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,906 | 79% | 4,950 | 30% | 13,050 | 22% | 17,925 |
| Culver local | Carroll St | Bergen St | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,827 | 73% | 5,225 | 28% | 13,775 | 20% | 18,878 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:30 AM to 8:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,845 | 55% | 7,000 | 25% | 15,400 | 19% | 20,300 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,759 | 54% | 7,000 | 24% | 15,400 | 19% | 20,300 |
| Brighton local | Prospect Park | Parkside Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,810 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Brighton local | Parkside Av | Prospect Park | 9:30 AM to 10:30 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,932 | 58% | 5,040 | 30% | 9,800 | 23% | 12,684 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,711 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 6:30 PM to 7:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,406 | 95% | 3,600 | 49% | 7,000 | 38% | 9,060 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,368 | 48% | 7,000 | 22% | 15,400 | 17% | 20,300 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 8:00 AM to 9:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,348 | 48% | 7,000 | 22% | 15,400 | 16% | 20,300 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,311 | 120% | 2,750 | 46% | 7,250 | 33% | 10,125 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,386 | 96% | 2,489 | 36% | 6,563 | 26% | 9,052 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 7:15 PM to 8:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 3,263 | 57% | 5,720 | 22% | 15,080 | 16% | 20,436 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 2:45 PM to 3:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,808 | 40% | 7,040 | 15% | 18,560 | 11% | 25,152 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,177 | 96% | 3,300 | 37% | 8,700 | 26% | 12,150 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,758 | 84% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,065 | 77% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:30 AM to 8:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,618 | 65% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 3,046 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 2:00 PM to 3:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,756 | 77% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| 4 Av local | 36 St | 45 St | 10:30 PM to 11:30 PM | 6 ![R](/src/mta_od_data/bullets/R.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 3,017 | 44% | 6,900 | 19% | 15,700 | 14% | 20,850 |
| 4 Av local | Union St | Atlantic Av | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,308 | 84% | 2,750 | 32% | 7,250 | 23% | 9,825 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 4:45 PM to 5:45 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 2,971 | 36% | 8,250 | 16% | 18,150 | 12% | 23,925 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 2,730 | 33% | 8,250 | 15% | 18,150 | 11% | 23,925 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 3:45 PM to 4:45 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,946 | 68% | 4,320 | 35% | 8,400 | 27% | 10,872 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,834 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,877 | 58% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,094 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Concourse local | 145 St | 155 St | 5:00 PM to 6:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,848 | 66% | 4,320 | 34% | 8,400 | 26% | 10,872 |
| Concourse local | 155 St | 145 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,306 | 64% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,734 | 68% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,396 | 60% | 4,000 | 27% | 8,800 | 21% | 11,600 |
| Jamaica local | Marcy Av | Hewes St | 6:45 PM to 7:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 14.0 | 2,722 | 44% | 6,160 | 17% | 16,240 | 12% | 22,008 |
| Jamaica local | Hewes St | Marcy Av | 1:15 PM to 2:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,407 | 34% | 7,040 | 13% | 18,560 | 10% | 25,152 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,625 | 75% | 3,520 | 28% | 9,280 | 21% | 12,576 |
| Nassau St | Bowery | Canal St | 2:30 PM to 3:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,050 | 58% | 3,520 | 22% | 9,280 | 16% | 12,576 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,564 | 59% | 4,320 | 31% | 8,400 | 24% | 10,872 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,081 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:15 PM to 5:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,482 | 57% | 4,320 | 30% | 8,400 | 23% | 10,872 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,093 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,413 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,257 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:45 PM to 6:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,344 | 59% | 4,000 | 27% | 8,800 | 20% | 11,600 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 12:15 PM to 1:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,289 | 57% | 4,000 | 26% | 8,800 | 20% | 11,600 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:30 PM to 7:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,248 | 56% | 4,000 | 26% | 8,800 | 19% | 11,600 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,234 | 56% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Nostrand Av | President St | Sterling St | 6:15 PM to 7:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,242 | 56% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Nostrand Av | Sterling St | President St | 12:30 PM to 1:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,183 | 55% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 12:00 AM to 1:00 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 3 ![D](/src/mta_od_data/bullets/D.svg) 3 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,189 | 33% | 6,690 | 15% | 14,150 | 12% | 18,579 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,723 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,144 | 60% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,133 | 59% | 3,600 | 30% | 7,000 | 24% | 9,060 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,097 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 8:00 AM to 9:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,587 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,086 | 95% | 2,200 | 36% | 5,800 | 26% | 8,100 |
| Crosstown | Nassau Av | Metropolitan Av | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,047 | 93% | 2,200 | 35% | 5,800 | 25% | 8,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,030 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,867 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 1:15 PM to 2:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,972 | 60% | 3,300 | 23% | 8,700 | 16% | 12,150 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,931 | 59% | 3,300 | 22% | 8,700 | 16% | 12,150 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,944 | 71% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,817 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,937 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Pelham local | Cypress Av | Brook Av | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,467 | 37% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,818 | 51% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 1:00 PM to 2:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,468 | 41% | 3,600 | 19% | 7,920 | 14% | 10,440 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,573 | 48% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,528 | 46% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,520 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,506 | 68% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,495 | 42% | 3,520 | 16% | 9,280 | 12% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,256 | 48% | 2,640 | 18% | 6,960 | 13% | 9,432 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,454 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,286 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,152 | 33% | 3,500 | 15% | 7,700 | 11% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 2:15 PM to 3:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,145 | 33% | 3,500 | 15% | 7,700 | 11% | 10,150 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,017 | 29% | 3,520 | 11% | 9,280 | 8% | 12,576 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 896 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 899 | 16% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 891 | 15% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 887 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 7:15 PM to 8:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 870 | 28% | 3,080 | 11% | 8,120 | 8% | 11,004 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 4:30 PM to 5:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 683 | 21% | 3,300 | 8% | 8,700 | 6% | 11,790 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 6:15 PM to 7:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 366 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 650 | 39% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 539 | 33% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 648 | 13% | 5,000 | 6% | 11,000 | 4% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 2:00 PM to 3:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 504 | 10% | 5,000 | 5% | 11,000 | 3% | 14,500 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:15 AM to 8:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 588 | 15% | 4,000 | 7% | 8,800 | 5% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 578 | 14% | 4,000 | 7% | 8,800 | 5% | 11,600 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 6:45 PM to 7:45 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 517 | 16% | 3,300 | 6% | 8,700 | 4% | 11,790 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 356 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Dyre Av | E 180 St | Morris Park | 3:45 PM to 4:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 514 | 17% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Dyre Av | Morris Park | E 180 St | 8:15 AM to 9:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 505 | 14% | 3,500 | 7% | 7,700 | 5% | 10,150 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 497 | 9% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 439 | 8% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 434 | 40% | 1,080 | 21% | 2,100 | 16% | 2,718 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 358 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 4:00 PM to 5:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 339 | 10% | 3,300 | 4% | 8,700 | 3% | 11,790 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 158 | 6% | 2,750 | 2% | 7,250 | 2% | 9,825 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 261 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 246 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 114 | 10% | 1,100 | 4% | 2,900 | 3% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 99 | 9% | 1,100 | 3% | 2,900 | 2% | 4,050 |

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
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,847 | 249% | 2,750 | 94% | 7,250 | 70% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,606 | 240% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,571 | 239% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,544 | 238% | 2,750 | 90% | 7,250 | 67% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,930 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,817 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,914 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,889 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| 53 St | Queens Plaza | Court Sq-23 St | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,038 | 147% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,281 | 143% | 4,400 | 65% | 9,680 | 49% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:00 AM to 11:00 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,313 | 97% | 5,500 | 44% | 12,100 | 33% | 15,950 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,609 | 145% | 2,489 | 55% | 6,563 | 40% | 9,052 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,476 | 124% | 3,600 | 64% | 7,000 | 49% | 9,060 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,371 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,706 | 134% | 5,000 | 61% | 11,000 | 46% | 14,500 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,153 | 123% | 5,000 | 56% | 11,000 | 42% | 14,500 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 7,408 | 123% | 6,000 | 56% | 13,200 | 43% | 17,400 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 8,547 | 122% | 7,000 | 56% | 15,400 | 42% | 20,300 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,377 | 107% | 5,040 | 55% | 9,800 | 42% | 12,684 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,086 | 88% | 5,760 | 45% | 11,200 | 35% | 14,496 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| Broadway local | 34 St-Herald Sq | 28 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,314 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,923 | 118% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| Lexington Av local | Grand Central-42 St | 33 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,523 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,711 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 6:30 PM to 7:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,406 | 95% | 3,600 | 49% | 7,000 | 38% | 9,060 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:00 AM to 10:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,797 | 138% | 2,750 | 52% | 7,250 | 39% | 9,825 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,758 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Flushing local | 61 St-Woodside | 69 St | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,343 | 113% | 3,850 | 51% | 8,470 | 39% | 11,165 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:30 AM to 10:30 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 6,218 | 103% | 6,050 | 47% | 13,310 | 35% | 17,545 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,641 | 132% | 2,750 | 50% | 7,250 | 36% | 10,125 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,084 | 88% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| Canarsie | 14 St-Union Sq | 3 Av | 11:00 PM to 12:00 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 5,231 | 132% | 3,960 | 50% | 10,440 | 37% | 14,148 |
| Canarsie | 1 Av | 3 Av | 11:30 AM to 12:30 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,530 | 97% | 5,720 | 37% | 15,080 | 27% | 20,436 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 7,125 | 110% | 6,500 | 50% | 14,300 | 38% | 18,850 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,558 | 108% | 7,000 | 49% | 15,400 | 37% | 20,300 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,587 | 130% | 2,750 | 49% | 7,250 | 35% | 10,125 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,909 | 106% | 2,750 | 40% | 7,250 | 29% | 10,125 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,444 | 125% | 2,750 | 47% | 7,250 | 34% | 10,125 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,339 | 92% | 5,789 | 35% | 15,263 | 25% | 21,202 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 925 | 53% | 1,760 | 20% | 4,640 | 15% | 6,288 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,311 | 120% | 2,750 | 46% | 7,250 | 33% | 10,125 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,386 | 96% | 2,489 | 36% | 6,563 | 26% | 9,052 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,970 | 86% | 5,760 | 44% | 11,200 | 34% | 14,496 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 9:00 AM to 10:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 3,417 | 79% | 4,320 | 41% | 8,400 | 31% | 10,872 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 11:15 PM to 12:15 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 2,396 | 96% | 2,500 | 44% | 5,500 | 33% | 7,250 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 2:45 PM to 3:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,175 | 80% | 6,500 | 36% | 14,300 | 27% | 18,850 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 3,046 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 2:00 PM to 3:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,756 | 77% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Queens Blvd local | 36 St | Steinway St | 10:45 PM to 11:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 5,613 | 113% | 4,950 | 43% | 13,050 | 32% | 17,685 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,952 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| Jamaica local | Marcy Av | Hewes St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,976 | 112% | 1,760 | 43% | 4,640 | 31% | 6,288 |
| Jamaica local | Hewes St | Marcy Av | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 709 | 40% | 1,760 | 15% | 4,640 | 11% | 6,288 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 11:45 PM to 12:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,405 | 94% | 1,500 | 43% | 3,300 | 32% | 4,350 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,658 | 87% | 6,500 | 40% | 14,300 | 30% | 18,850 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,000 | 109% | 2,750 | 41% | 7,250 | 31% | 9,825 |
| Culver local | Bergen St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,932 | 107% | 2,750 | 40% | 7,250 | 30% | 9,825 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,273 | 91% | 2,500 | 41% | 5,500 | 31% | 7,250 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,396 | 60% | 4,000 | 27% | 8,800 | 21% | 11,600 |
| Crosstown | Fulton St | Clinton-Washington Avs | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,797 | 109% | 1,650 | 41% | 4,350 | 30% | 6,075 |
| Crosstown | Nassau Av | Metropolitan Av | 7:15 PM to 8:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,581 | 96% | 1,650 | 36% | 4,350 | 26% | 6,075 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,474 | 80% | 9,360 | 41% | 18,200 | 32% | 23,556 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:45 AM to 10:45 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,788 | 73% | 7,920 | 38% | 15,400 | 29% | 19,932 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 5:00 AM to 6:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,353 | 90% | 1,500 | 41% | 3,300 | 31% | 4,350 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 3,970 | 61% | 6,500 | 28% | 14,300 | 21% | 18,850 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,995 | 79% | 5,040 | 41% | 9,800 | 31% | 12,684 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,507 | 70% | 5,040 | 36% | 9,800 | 28% | 12,684 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,949 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| 4 Av local | Union St | Atlantic Av | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,308 | 84% | 2,750 | 32% | 7,250 | 23% | 9,825 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,834 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,575 | 72% | 3,600 | 37% | 7,000 | 28% | 9,060 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,194 | 88% | 2,500 | 40% | 5,500 | 30% | 7,250 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 5:00 AM to 6:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,193 | 80% | 1,500 | 36% | 3,300 | 27% | 4,350 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 5:00 AM to 6:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,312 | 87% | 1,500 | 40% | 3,300 | 30% | 4,350 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:00 PM to 5:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 2,751 | 79% | 3,500 | 36% | 7,700 | 27% | 10,150 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,874 | 77% | 5,040 | 40% | 9,800 | 31% | 12,684 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,934 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,161 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,720 | 74% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,177 | 96% | 3,300 | 37% | 8,700 | 26% | 12,150 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,758 | 84% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 2,026 | 70% | 2,880 | 36% | 5,600 | 28% | 7,248 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,257 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| 4 Av express | 59 St | 36 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,484 | 69% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| 4 Av express | 36 St | 59 St | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,337 | 65% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,948 | 78% | 2,500 | 35% | 5,500 | 27% | 7,250 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 1:00 PM to 2:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,023 | 58% | 3,500 | 26% | 7,700 | 20% | 10,150 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,470 | 69% | 5,040 | 35% | 9,800 | 27% | 12,684 |
| Brighton local | Parkside Av | Prospect Park | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,588 | 60% | 4,320 | 31% | 8,400 | 24% | 10,872 |
| Concourse local | 145 St | 155 St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,454 | 68% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| Concourse local | 155 St | 145 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,306 | 64% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,892 | 76% | 2,500 | 34% | 5,500 | 26% | 7,250 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,039 | 69% | 1,500 | 31% | 3,300 | 24% | 4,350 |
| Nostrand Av | President St | Sterling St | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,837 | 73% | 2,500 | 33% | 5,500 | 25% | 7,250 |
| Nostrand Av | Sterling St | President St | 1:00 PM to 2:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,933 | 55% | 3,500 | 25% | 7,700 | 19% | 10,150 |
| Nassau St | Bowery | Delancey St-Essex St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,523 | 87% | 1,760 | 33% | 4,640 | 24% | 6,288 |
| Nassau St | Delancey St-Essex St | Bowery | 7:45 PM to 8:45 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,444 | 66% | 2,200 | 25% | 5,800 | 18% | 7,860 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,807 | 63% | 2,880 | 32% | 5,600 | 25% | 7,248 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,093 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Sea Beach | 59 St | 8 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,198 | 61% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,081 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 6:15 PM to 7:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,351 | 82% | 1,650 | 31% | 4,350 | 22% | 6,075 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,520 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 7:15 PM to 8:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 3,401 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,302 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,144 | 60% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,133 | 59% | 3,600 | 30% | 7,000 | 24% | 9,060 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,991 | 66% | 4,500 | 30% | 9,900 | 23% | 13,050 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 3:00 PM to 4:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,579 | 55% | 6,500 | 25% | 14,300 | 19% | 18,850 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 7:15 PM to 8:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,562 | 65% | 5,500 | 29% | 12,100 | 22% | 15,950 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 5:45 PM to 6:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,494 | 54% | 6,500 | 24% | 14,300 | 19% | 18,850 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,030 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,867 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Eastern Pkwy express | Borough Hall | Nevins St | 11:30 PM to 12:30 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,531 | 61% | 2,500 | 28% | 5,500 | 21% | 7,250 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,234 | 56% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,960 | 71% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,723 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,944 | 71% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,817 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,877 | 58% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,874 | 47% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,818 | 51% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:30 PM to 10:30 PM | 6 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 6.0 | 891 | 50% | 1,800 | 23% | 3,960 | 17% | 5,220 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 1:15 PM to 2:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,972 | 60% | 3,300 | 23% | 8,700 | 16% | 12,150 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,931 | 59% | 3,300 | 22% | 8,700 | 16% | 12,150 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 434 | 40% | 1,080 | 21% | 2,100 | 16% | 2,718 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 358 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 9:30 PM to 10:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 1,968 | 45% | 4,400 | 20% | 9,680 | 15% | 12,760 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 9:30 AM to 10:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 2,155 | 39% | 5,500 | 18% | 12,100 | 14% | 15,950 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,454 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,286 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,097 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:15 AM to 6:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 829 | 41% | 2,000 | 19% | 4,400 | 14% | 5,800 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,573 | 48% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,528 | 46% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,256 | 48% | 2,640 | 18% | 6,960 | 13% | 9,432 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 10:15 PM to 11:15 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 767 | 44% | 1,760 | 17% | 4,640 | 12% | 6,288 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,937 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Pelham local | Brook Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,318 | 38% | 3,500 | 17% | 7,700 | 13% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 8:15 AM to 9:15 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 922 | 37% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 3:45 PM to 4:45 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 920 | 37% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 650 | 39% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 539 | 33% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:30 PM to 6:30 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 847 | 38% | 2,200 | 15% | 5,800 | 11% | 7,860 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:15 AM to 7:15 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 411 | 31% | 1,320 | 12% | 3,480 | 9% | 4,716 |
| Myrtle Av | Myrtle Av | Central Av | 7:45 PM to 8:45 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 809 | 31% | 2,640 | 12% | 6,960 | 9% | 9,432 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 6:30 PM to 7:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 729 | 28% | 2,640 | 10% | 6,960 | 8% | 9,432 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 589 | 21% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 6:15 PM to 7:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 366 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 788 | 16% | 5,040 | 8% | 9,800 | 6% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 891 | 15% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Dyre Av | E 180 St | Morris Park | 3:45 PM to 4:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 514 | 17% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Dyre Av | Morris Park | E 180 St | 7:15 AM to 8:15 AM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 411 | 16% | 2,500 | 7% | 5,500 | 6% | 7,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 6:15 PM to 7:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 377 | 15% | 2,500 | 7% | 5,500 | 5% | 7,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 518 | 15% | 3,500 | 7% | 7,700 | 5% | 10,150 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 6:45 PM to 7:45 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 517 | 16% | 3,300 | 6% | 8,700 | 4% | 11,790 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 10:45 PM to 11:45 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) | 4.0 | 315 | 14% | 2,200 | 5% | 5,800 | 4% | 7,860 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 648 | 13% | 5,000 | 6% | 11,000 | 4% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:45 AM to 8:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 451 | 13% | 3,500 | 6% | 7,700 | 4% | 10,150 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:00 PM to 4:00 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 263 | 12% | 2,200 | 5% | 5,800 | 3% | 7,860 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 158 | 6% | 2,750 | 2% | 7,250 | 2% | 9,825 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 497 | 9% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 419 | 8% | 5,040 | 4% | 9,800 | 3% | 12,684 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 6:45 AM to 7:45 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 91 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 7:45 PM to 8:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 76 | 9% | 825 | 3% | 2,175 | 3% | 3,038 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 261 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 246 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |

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
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 8,547 | 122% | 7,000 | 56% | 15,400 | 42% | 20,300 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 8,527 | 129% | 6,600 | 49% | 17,400 | 36% | 23,580 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 8,367 | 127% | 6,600 | 48% | 17,400 | 35% | 23,580 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 8,336 | 119% | 7,000 | 54% | 15,400 | 41% | 20,300 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 8,085 | 98% | 8,250 | 45% | 18,150 | 34% | 23,925 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,872 | 112% | 7,000 | 51% | 15,400 | 39% | 20,300 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,843 | 112% | 7,000 | 51% | 15,400 | 39% | 20,300 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,659 | 109% | 7,000 | 50% | 15,400 | 38% | 20,300 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 7,632 | 93% | 8,250 | 42% | 18,150 | 32% | 23,925 |
| Broadway local | 23 St | 14 St-Union Sq | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,625 | 108% | 7,070 | 49% | 15,650 | 37% | 20,697 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,611 | 109% | 7,000 | 49% | 15,400 | 37% | 20,300 |
| Broadway local | 23 St | 28 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,583 | 119% | 6,350 | 53% | 14,250 | 40% | 18,885 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,571 | 119% | 6,350 | 53% | 14,250 | 40% | 18,885 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,558 | 108% | 7,000 | 49% | 15,400 | 37% | 20,300 |
| Canarsie | 1 Av | Bedford Av | 6:15 PM to 7:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,537 | 114% | 6,600 | 43% | 17,400 | 32% | 23,580 |
| Broadway local | 34 St-Herald Sq | 28 St | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,507 | 106% | 7,070 | 48% | 15,650 | 36% | 20,697 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,474 | 80% | 9,360 | 41% | 18,200 | 32% | 23,556 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:45 PM to 5:45 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 7,333 | 89% | 8,250 | 40% | 18,150 | 31% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 4:00 PM to 5:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 7,295 | 88% | 8,250 | 40% | 18,150 | 30% | 23,925 |
| 8 Av local | 42 St-PABT | 50 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 7,263 | 139% | 5,239 | 53% | 13,813 | 38% | 18,877 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,151 | 102% | 7,000 | 46% | 15,400 | 35% | 20,300 |
| Broadway local | 28 St | 23 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,036 | 111% | 6,350 | 49% | 14,250 | 37% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 5:15 PM to 6:15 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,952 | 84% | 8,250 | 38% | 18,150 | 29% | 23,925 |
| Broadway local | 14 St-Union Sq | 23 St | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,945 | 109% | 6,350 | 49% | 14,250 | 37% | 18,885 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,918 | 84% | 8,250 | 38% | 18,150 | 29% | 23,925 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,847 | 249% | 2,750 | 94% | 7,250 | 70% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,828 | 83% | 8,250 | 38% | 18,150 | 29% | 23,925 |
| Broadway local | 49 St | Times Sq-42 St | 3:45 PM to 4:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,816 | 96% | 7,070 | 44% | 15,650 | 33% | 20,697 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 4:15 PM to 5:15 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,767 | 82% | 8,250 | 37% | 18,150 | 28% | 23,925 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,739 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 5:15 PM to 6:15 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,726 | 82% | 8,250 | 37% | 18,150 | 28% | 23,925 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 3:45 PM to 4:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,710 | 95% | 7,070 | 43% | 15,650 | 32% | 20,697 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,706 | 134% | 5,000 | 61% | 11,000 | 46% | 14,500 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 6,661 | 115% | 5,789 | 44% | 15,263 | 31% | 21,202 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 4:45 PM to 5:45 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,651 | 81% | 8,250 | 37% | 18,150 | 28% | 23,925 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 6:45 PM to 7:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 6,621 | 201% | 3,300 | 76% | 8,700 | 56% | 11,790 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,606 | 240% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| Canarsie | Bedford Av | Lorimer St | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,586 | 100% | 6,600 | 38% | 17,400 | 28% | 23,580 |
| Broadway-7 Av express | Chambers St | 14 St | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,584 | 94% | 7,000 | 43% | 15,400 | 32% | 20,300 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,571 | 239% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,544 | 238% | 2,750 | 90% | 7,250 | 67% | 9,825 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:00 AM to 10:00 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 6,526 | 99% | 6,600 | 45% | 14,520 | 34% | 19,140 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 4:45 PM to 5:45 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,522 | 79% | 8,250 | 36% | 18,150 | 27% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 4:30 PM to 5:30 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,484 | 79% | 8,250 | 36% | 18,150 | 27% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 5:15 PM to 6:15 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,459 | 78% | 8,250 | 36% | 18,150 | 27% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 5:15 PM to 6:15 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,459 | 78% | 8,250 | 36% | 18,150 | 27% | 23,925 |
| Lexington Av express | 59 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,453 | 92% | 7,000 | 42% | 15,400 | 32% | 20,300 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,452 | 235% | 2,750 | 89% | 7,250 | 66% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,437 | 234% | 2,750 | 89% | 7,250 | 66% | 9,825 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 6,339 | 121% | 5,239 | 46% | 13,813 | 34% | 18,877 |
| Canarsie | 1 Av | 3 Av | 2:30 PM to 3:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,278 | 95% | 6,600 | 36% | 17,400 | 27% | 23,580 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 12.0 | 6,274 | 73% | 8,640 | 37% | 16,800 | 29% | 21,744 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 6,255 | 108% | 5,789 | 41% | 15,263 | 30% | 21,202 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 6,246 | 108% | 5,789 | 41% | 15,263 | 29% | 21,202 |
| Canarsie | 3 Av | 14 St-Union Sq | 2:30 PM to 3:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,245 | 95% | 6,600 | 36% | 17,400 | 26% | 23,580 |
| 6 Av local | 23 St | 34 St-Herald Sq | 7:00 PM to 8:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 6,235 | 189% | 3,300 | 72% | 8,700 | 53% | 11,790 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,219 | 226% | 2,750 | 86% | 7,250 | 63% | 9,825 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,190 | 88% | 7,000 | 40% | 15,400 | 30% | 20,300 |
| Queens Blvd local | 36 St | Steinway St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,170 | 102% | 6,050 | 39% | 15,950 | 29% | 21,615 |
| Broadway-7 Av express | 14 St | Chambers St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,166 | 88% | 7,000 | 40% | 15,400 | 30% | 20,300 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,153 | 123% | 5,000 | 56% | 11,000 | 42% | 14,500 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,114 | 87% | 7,000 | 40% | 15,400 | 30% | 20,300 |
| 8 Av local | 14 St | 23 St | 7:00 PM to 8:00 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 6,110 | 106% | 5,737 | 40% | 15,126 | 30% | 20,688 |
| Canarsie | 6 Av | 14 St-Union Sq | 6:15 PM to 7:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,105 | 92% | 6,600 | 35% | 17,400 | 26% | 23,580 |
| Lexington Av express | Grand Central-42 St | 59 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,091 | 87% | 7,000 | 40% | 15,400 | 30% | 20,300 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,089 | 87% | 7,000 | 40% | 15,400 | 30% | 20,300 |
| Flushing local | 61 St-Woodside | 69 St | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,087 | 74% | 8,250 | 34% | 18,150 | 25% | 23,925 |
| Flushing local | 69 St | 74 St-Broadway | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,087 | 74% | 8,250 | 34% | 18,150 | 25% | 23,925 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,060 | 121% | 5,000 | 55% | 11,000 | 42% | 14,500 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,014 | 219% | 2,750 | 83% | 7,250 | 61% | 9,825 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 6,003 | 104% | 5,760 | 54% | 11,200 | 41% | 14,496 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Broadway express | 14 St-Union Sq | Canal St | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,987 | 104% | 5,760 | 53% | 11,200 | 41% | 14,496 |
| Broadway-7 Av express | 72 St | 96 St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,986 | 86% | 7,000 | 39% | 15,400 | 29% | 20,300 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,984 | 91% | 6,600 | 34% | 17,400 | 25% | 23,580 |
| Queens Blvd local | Steinway St | 46 St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,978 | 99% | 6,050 | 37% | 15,950 | 28% | 21,615 |
| Broadway-7 Av express | 96 St | 72 St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,954 | 85% | 7,000 | 39% | 15,400 | 29% | 20,300 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,923 | 118% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 5:15 PM to 6:15 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 5,903 | 72% | 8,250 | 33% | 18,150 | 25% | 23,925 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 5:00 PM to 6:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,902 | 84% | 7,000 | 38% | 15,400 | 29% | 20,300 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,894 | 102% | 5,789 | 39% | 15,263 | 28% | 21,202 |
| 8 Av local | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,889 | 112% | 5,239 | 43% | 13,813 | 31% | 18,877 |
| Canarsie | Bedford Av | 1 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,856 | 89% | 6,600 | 34% | 17,400 | 25% | 23,580 |
| Queens Blvd local | 46 St | Northern Blvd | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,830 | 106% | 5,500 | 40% | 14,500 | 30% | 19,650 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,795 | 211% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| Broadway local | Times Sq-42 St | 49 St | 6:45 PM to 7:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,794 | 91% | 6,350 | 41% | 14,250 | 31% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 3:30 PM to 4:30 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 5,768 | 70% | 8,250 | 32% | 18,150 | 24% | 23,925 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,767 | 210% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,760 | 115% | 5,000 | 52% | 11,000 | 40% | 14,500 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 6 Av local | 14 St | 23 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,743 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Broadway local | Prince St | 8 St-NYU | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,718 | 81% | 7,070 | 37% | 15,650 | 28% | 20,697 |
| Queens Blvd local | Northern Blvd | 65 St | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,707 | 104% | 5,500 | 39% | 14,500 | 29% | 19,650 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,703 | 83% | 6,900 | 36% | 15,700 | 27% | 21,210 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,700 | 114% | 5,000 | 52% | 11,000 | 39% | 14,500 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 7:30 AM to 8:30 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,687 | 86% | 6,600 | 39% | 14,520 | 30% | 19,140 |
| 8 Av local | 23 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,659 | 108% | 5,239 | 41% | 13,813 | 30% | 18,877 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,658 | 206% | 2,750 | 78% | 7,250 | 58% | 9,825 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,651 | 81% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,647 | 89% | 6,350 | 40% | 14,250 | 30% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 9:30 AM to 10:30 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 5,646 | 93% | 6,050 | 42% | 13,310 | 32% | 17,545 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 7:15 PM to 8:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 5,621 | 170% | 3,300 | 65% | 8,700 | 48% | 11,790 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,619 | 112% | 5,000 | 51% | 11,000 | 39% | 14,500 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,619 | 85% | 6,600 | 32% | 17,400 | 24% | 23,580 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,611 | 102% | 5,500 | 39% | 14,500 | 29% | 19,650 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,579 | 106% | 5,239 | 40% | 13,813 | 30% | 18,877 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 9:00 AM to 10:00 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,539 | 84% | 6,600 | 38% | 14,520 | 29% | 19,140 |
| Lexington Av local | Grand Central-42 St | 33 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,523 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,522 | 96% | 5,760 | 49% | 11,200 | 38% | 14,496 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,521 | 80% | 6,900 | 35% | 15,700 | 26% | 21,210 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 8:45 AM to 9:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,513 | 84% | 6,600 | 38% | 14,520 | 29% | 19,140 |
| Lexington Av express | 86 St | 59 St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,486 | 78% | 7,000 | 36% | 15,400 | 27% | 20,300 |
| Lexington Av local | 33 St | 28 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,445 | 109% | 5,000 | 49% | 11,000 | 38% | 14,500 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,429 | 109% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:45 PM to 6:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,417 | 98% | 5,500 | 37% | 14,500 | 28% | 19,650 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,415 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,401 | 77% | 7,000 | 35% | 15,400 | 27% | 20,300 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,385 | 196% | 2,750 | 74% | 7,250 | 55% | 9,825 |
| Lexington Av local | Bleecker St | Astor Pl | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,359 | 107% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Lexington Av local | 28 St | 23 St-Baruch College | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,356 | 107% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Canarsie | Grand St | Montrose Av | 6:15 PM to 7:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,341 | 81% | 6,600 | 31% | 17,400 | 23% | 23,580 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,339 | 92% | 5,789 | 35% | 15,263 | 25% | 21,202 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,338 | 76% | 7,000 | 35% | 15,400 | 26% | 20,300 |
| Canarsie | 14 St-Union Sq | 6 Av | 6:15 PM to 7:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,318 | 81% | 6,600 | 31% | 17,400 | 23% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 8:45 AM to 9:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,301 | 80% | 6,600 | 37% | 14,520 | 28% | 19,140 |
| 8 Av local | 34 St-Penn Station | 23 St | 10:30 PM to 11:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,282 | 88% | 5,998 | 33% | 15,813 | 24% | 21,760 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,277 | 106% | 5,000 | 48% | 11,000 | 36% | 14,500 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,272 | 192% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,249 | 75% | 7,000 | 34% | 15,400 | 26% | 20,300 |
| Lexington Av local | Grand Central-42 St | 51 St | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,203 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| Lexington Av local | 33 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,201 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| Broadway local | 57 St-7 Av | 49 St | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,185 | 82% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Lexington Av local | 51 St | Grand Central-42 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,146 | 103% | 5,000 | 47% | 11,000 | 35% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,145 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 9:00 AM to 10:00 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,140 | 78% | 6,600 | 35% | 14,520 | 27% | 19,140 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,135 | 103% | 5,000 | 47% | 11,000 | 35% | 14,500 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| 8 Av local | 23 St | 14 St | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,092 | 93% | 5,500 | 35% | 14,500 | 26% | 19,950 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,087 | 102% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,086 | 88% | 5,760 | 45% | 11,200 | 35% | 14,496 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,084 | 88% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,073 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,067 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Flushing local | 103 St-Corona Plaza | 111 St | 5:30 PM to 6:30 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 5,023 | 61% | 8,250 | 28% | 18,150 | 21% | 23,925 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,020 | 100% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 8:45 AM to 9:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 5,002 | 76% | 6,600 | 34% | 14,520 | 26% | 19,140 |
| Broadway-7 Av local | 72 St | 79 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,998 | 100% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,988 | 100% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 8:30 AM to 9:30 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,986 | 76% | 6,600 | 34% | 14,520 | 26% | 19,140 |
| Canarsie | Lorimer St | Bedford Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,984 | 76% | 6,600 | 29% | 17,400 | 21% | 23,580 |
| 4 Av express | Atlantic Av | 36 St | 5:45 PM to 6:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,977 | 63% | 7,920 | 32% | 15,400 | 25% | 19,932 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 7:15 PM to 8:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,975 | 151% | 3,300 | 57% | 8,700 | 42% | 11,790 |
| Canarsie | Montrose Av | Morgan Av | 6:15 PM to 7:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,972 | 75% | 6,600 | 29% | 17,400 | 21% | 23,580 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,970 | 86% | 5,760 | 44% | 11,200 | 34% | 14,496 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,964 | 86% | 5,760 | 44% | 11,200 | 34% | 14,496 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 9:00 AM to 10:00 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,962 | 75% | 6,600 | 34% | 14,520 | 26% | 19,140 |
| Broadway local | 8 St-NYU | Prince St | 3:30 PM to 4:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,949 | 70% | 7,070 | 32% | 15,650 | 24% | 20,697 |
| 4 Av express | 36 St | Atlantic Av | 10:15 AM to 11:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 4,947 | 62% | 7,920 | 32% | 15,400 | 25% | 19,932 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 8:45 AM to 9:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,936 | 75% | 6,600 | 34% | 14,520 | 26% | 19,140 |
| Lexington Av local | 23 St-Baruch College | 28 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,936 | 99% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,930 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,914 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 10:00 PM to 11:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,908 | 81% | 6,050 | 31% | 15,950 | 23% | 21,615 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,908 | 77% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 2:00 PM to 3:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,908 | 74% | 6,600 | 34% | 14,520 | 26% | 19,140 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 1:30 PM to 2:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,891 | 74% | 6,600 | 34% | 14,520 | 26% | 19,140 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,889 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,866 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Broadway-7 Av local | 23 St | 28 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,841 | 97% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 2:30 PM to 3:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,829 | 83% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 2:45 PM to 3:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,822 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,817 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,799 | 96% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,798 | 69% | 7,000 | 31% | 15,400 | 24% | 20,300 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,740 | 82% | 5,789 | 31% | 15,263 | 22% | 21,202 |
| Broadway local | 49 St | 57 St-7 Av | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,702 | 74% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Lexington Av express | 86 St | 125 St | 3:30 PM to 4:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,691 | 67% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Flushing local | 69 St | 61 St-Woodside | 8:45 AM to 9:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,661 | 71% | 6,600 | 32% | 14,520 | 24% | 19,140 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,628 | 66% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Canarsie | Morgan Av | Jefferson St | 5:45 PM to 6:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,614 | 70% | 6,600 | 27% | 17,400 | 20% | 23,580 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 7:00 PM to 8:00 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,573 | 139% | 3,300 | 53% | 8,700 | 39% | 11,790 |
| Lexington Av local | 51 St | 59 St | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,564 | 91% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Flushing local | 74 St-Broadway | 69 St | 8:45 AM to 9:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 4,557 | 69% | 6,600 | 31% | 14,520 | 24% | 19,140 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,551 | 72% | 6,350 | 32% | 14,250 | 24% | 18,885 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,524 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,512 | 78% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| Broadway-7 Av local | 18 St | 23 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,506 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| 53 St | 7 Av | 5 Av/53 St | 7:00 PM to 8:00 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,503 | 136% | 3,300 | 52% | 8,700 | 38% | 11,790 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,499 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,489 | 86% | 5,239 | 32% | 13,813 | 24% | 18,877 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,482 | 78% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,476 | 124% | 3,600 | 64% | 7,000 | 49% | 9,060 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,474 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,468 | 78% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| Canarsie | Graham Av | Lorimer St | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,455 | 68% | 6,600 | 26% | 17,400 | 19% | 23,580 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 8:15 AM to 9:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 4,441 | 73% | 6,050 | 28% | 15,950 | 21% | 21,615 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,430 | 89% | 5,000 | 40% | 11,000 | 31% | 14,500 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,422 | 161% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| Lexington Av local | 59 St | 51 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,396 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Broadway-7 Av local | 79 St | 86 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,381 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,376 | 80% | 5,500 | 30% | 14,500 | 22% | 19,650 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:30 AM to 9:30 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,375 | 133% | 3,300 | 50% | 8,700 | 37% | 11,790 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,370 | 76% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| Broadway-7 Av local | 14 St | 18 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,356 | 87% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,354 | 76% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,333 | 87% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,327 | 79% | 5,500 | 30% | 14,500 | 22% | 19,650 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,314 | 78% | 5,500 | 30% | 14,500 | 22% | 19,650 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,288 | 97% | 4,400 | 44% | 9,680 | 34% | 12,760 |
| Broadway express | Canal St | 14 St-Union Sq | 2:30 PM to 3:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,264 | 74% | 5,760 | 38% | 11,200 | 29% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,262 | 155% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,256 | 74% | 5,760 | 38% | 11,200 | 29% | 14,496 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,249 | 77% | 5,500 | 29% | 14,500 | 22% | 19,650 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,245 | 61% | 7,000 | 28% | 15,400 | 21% | 20,300 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 6:30 PM to 7:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,232 | 60% | 7,000 | 27% | 15,400 | 21% | 20,300 |
| Broadway-7 Av local | 79 St | 72 St | 6:00 PM to 7:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,213 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,204 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,196 | 60% | 7,000 | 27% | 15,400 | 21% | 20,300 |
| Canarsie | Grand St | Graham Av | 11:15 AM to 12:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 4,191 | 68% | 6,160 | 26% | 16,240 | 19% | 22,008 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,161 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:45 AM to 8:45 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,137 | 59% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| Flushing local | 111 St | 103 St-Corona Plaza | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,133 | 94% | 4,400 | 43% | 9,680 | 32% | 12,760 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,126 | 59% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 4,124 | 125% | 3,300 | 47% | 8,700 | 34% | 12,150 |
| Canarsie | Jefferson St | DeKalb Av | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,109 | 62% | 6,600 | 24% | 17,400 | 17% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,092 | 58% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| Lexington Av express | 125 St | 86 St | 7:45 AM to 8:45 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,084 | 58% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| Canarsie | Montrose Av | Grand St | 11:15 AM to 12:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 4,074 | 66% | 6,160 | 25% | 16,240 | 19% | 22,008 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 4,048 | 123% | 3,300 | 47% | 8,700 | 33% | 12,150 |
| Flushing local | 111 St | Mets-Willets Point | 5:30 PM to 6:30 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 4,036 | 49% | 8,250 | 22% | 18,150 | 17% | 23,925 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:15 AM to 10:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,025 | 146% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| Lexington Av local | 77 St | 68 St-Hunter College | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,000 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Broadway-7 Av local | 28 St | 23 St | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,988 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 12:00 PM to 1:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,978 | 145% | 2,750 | 55% | 7,250 | 40% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,953 | 79% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,942 | 80% | 4,950 | 30% | 13,050 | 22% | 17,985 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,939 | 56% | 7,000 | 26% | 15,400 | 19% | 20,300 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,934 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 8:00 AM to 9:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,934 | 72% | 5,500 | 27% | 14,500 | 20% | 19,650 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,919 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| Culver local | Bergen St | Carroll St | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,906 | 79% | 4,950 | 30% | 13,050 | 22% | 17,925 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,891 | 56% | 7,000 | 25% | 15,400 | 19% | 20,300 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,882 | 55% | 7,000 | 25% | 15,400 | 19% | 20,300 |
| Canarsie | Morgan Av | Montrose Av | 1:30 PM to 2:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,882 | 59% | 6,600 | 22% | 17,400 | 16% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,879 | 55% | 7,000 | 25% | 15,400 | 19% | 20,300 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 3:45 PM to 4:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,875 | 117% | 3,300 | 45% | 8,700 | 32% | 12,150 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,865 | 141% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| Broadway-7 Av local | 86 St | 96 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,848 | 77% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:30 AM to 8:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,845 | 55% | 7,000 | 25% | 15,400 | 19% | 20,300 |
| Lexington Av local | Astor Pl | Bleecker St | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,835 | 77% | 5,000 | 35% | 11,000 | 26% | 14,500 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,833 | 73% | 5,239 | 28% | 13,813 | 20% | 18,877 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,828 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Culver local | Carroll St | Bergen St | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,827 | 73% | 5,225 | 28% | 13,775 | 20% | 18,878 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,825 | 70% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| 53 St | 50 St | 7 Av | 7:00 PM to 8:00 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 3,822 | 116% | 3,300 | 44% | 8,700 | 32% | 11,790 |
| Brighton local | Prospect Park | Parkside Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,810 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| 8 Av local | Spring St | Canal St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,799 | 69% | 5,500 | 26% | 14,500 | 19% | 19,950 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:00 AM to 10:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,797 | 138% | 2,750 | 52% | 7,250 | 39% | 9,825 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,791 | 76% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Lexington Av local | 68 St-Hunter College | 77 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,783 | 76% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,768 | 75% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,764 | 54% | 7,000 | 24% | 15,400 | 19% | 20,300 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,759 | 54% | 7,000 | 24% | 15,400 | 19% | 20,300 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,758 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 10:15 AM to 11:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,756 | 65% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,750 | 114% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 2:30 PM to 3:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,728 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,722 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,720 | 74% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,711 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| Broadway-7 Av local | 23 St | 18 St | 6:15 PM to 7:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,701 | 74% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Flushing local | Mets-Willets Point | 111 St | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,697 | 84% | 4,400 | 38% | 9,680 | 29% | 12,760 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,694 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,690 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,687 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| 8 Av express | Canal St | Chambers St | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,670 | 111% | 3,300 | 42% | 8,700 | 30% | 12,150 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 4:45 PM to 5:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,670 | 56% | 6,600 | 21% | 17,400 | 16% | 23,580 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,663 | 52% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,636 | 73% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| Lexington Av local | Spring St | Bleecker St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,635 | 73% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| Brighton local | Parkside Av | Church Av | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,632 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,613 | 52% | 7,000 | 23% | 15,400 | 18% | 20,300 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,609 | 145% | 2,489 | 55% | 6,563 | 40% | 9,052 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,608 | 72% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,590 | 109% | 3,300 | 41% | 8,700 | 30% | 12,150 |
| Broadway-7 Av local | 86 St | 79 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,580 | 72% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,566 | 130% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,553 | 51% | 7,000 | 23% | 15,400 | 18% | 20,300 |
| Canarsie | Jefferson St | Morgan Av | 1:30 PM to 2:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,543 | 54% | 6,600 | 20% | 17,400 | 15% | 23,580 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,543 | 64% | 5,500 | 24% | 14,500 | 18% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,540 | 71% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| Canarsie | 8 Av | 6 Av | 5:45 PM to 6:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,516 | 53% | 6,600 | 20% | 17,400 | 15% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 2:30 PM to 3:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,502 | 50% | 7,000 | 23% | 15,400 | 17% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,496 | 70% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,478 | 50% | 7,000 | 23% | 15,400 | 17% | 20,300 |
| Broadway-7 Av local | 18 St | 14 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,469 | 69% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| Culver local | Carroll St | Smith-9 Sts | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,430 | 69% | 4,950 | 26% | 13,050 | 19% | 17,925 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,414 | 68% | 5,000 | 31% | 11,000 | 24% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,414 | 68% | 5,000 | 31% | 11,000 | 24% | 14,500 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 3,414 | 56% | 6,050 | 21% | 15,950 | 16% | 21,615 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 6:30 PM to 7:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,406 | 95% | 3,600 | 49% | 7,000 | 38% | 9,060 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,405 | 103% | 3,300 | 39% | 8,700 | 28% | 12,150 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,385 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| 53 St | 5 Av/53 St | 7 Av | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,379 | 123% | 2,750 | 47% | 7,250 | 34% | 9,825 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 3:30 PM to 4:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,377 | 64% | 5,239 | 24% | 13,813 | 18% | 18,877 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,375 | 136% | 2,489 | 51% | 6,563 | 37% | 9,052 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,373 | 48% | 7,000 | 22% | 15,400 | 17% | 20,300 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,371 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,368 | 48% | 7,000 | 22% | 15,400 | 17% | 20,300 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 8:00 AM to 9:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,348 | 48% | 7,000 | 22% | 15,400 | 16% | 20,300 |
| 8 Av local | 81 St | 72 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,331 | 134% | 2,489 | 51% | 6,563 | 37% | 9,052 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,328 | 67% | 5,000 | 30% | 11,000 | 23% | 14,500 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 12:45 PM to 1:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,313 | 58% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,311 | 120% | 2,750 | 46% | 7,250 | 33% | 10,125 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,302 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,296 | 120% | 2,750 | 45% | 7,250 | 34% | 9,825 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,285 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,284 | 119% | 2,750 | 45% | 7,250 | 32% | 10,125 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 8:00 AM to 9:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,263 | 59% | 5,500 | 23% | 14,500 | 17% | 19,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 7:15 PM to 8:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 3,263 | 57% | 5,720 | 22% | 15,080 | 16% | 20,436 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,260 | 99% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| Canarsie | DeKalb Av | Jefferson St | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,254 | 49% | 6,600 | 19% | 17,400 | 14% | 23,580 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,247 | 46% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,235 | 75% | 4,320 | 39% | 8,400 | 30% | 10,872 |
| White Plains Rd local | Jackson Av | Prospect Av | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,228 | 43% | 7,500 | 20% | 16,500 | 15% | 21,750 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 3:45 PM to 4:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,190 | 89% | 3,600 | 46% | 7,000 | 35% | 9,060 |
| Eastern Pkwy local | Nevins St | Hoyt St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,185 | 46% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,177 | 96% | 3,300 | 37% | 8,700 | 26% | 12,150 |
| White Plains Rd local | Prospect Av | Jackson Av | 7:45 AM to 8:45 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,174 | 45% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 1:45 PM to 2:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,171 | 45% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,166 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| Canarsie | 6 Av | 8 Av | 4:30 PM to 5:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,150 | 48% | 6,600 | 18% | 17,400 | 13% | 23,580 |
| Culver local | Smith-9 Sts | Carroll St | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,145 | 64% | 4,950 | 24% | 13,050 | 18% | 17,925 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 3,135 | 52% | 6,050 | 20% | 15,950 | 15% | 21,615 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,132 | 63% | 4,950 | 24% | 13,050 | 17% | 17,925 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,129 | 45% | 7,000 | 20% | 15,400 | 15% | 20,300 |
| Brighton local | Church Av | Beverley Rd | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,122 | 54% | 5,760 | 28% | 11,200 | 22% | 14,496 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,105 | 86% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,090 | 94% | 3,300 | 36% | 8,700 | 25% | 12,150 |
| White Plains Rd local | Prospect Av | Intervale Av | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,081 | 41% | 7,500 | 19% | 16,500 | 14% | 21,750 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,073 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,065 | 77% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| Broadway-7 Av local | 96 St | 86 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,057 | 61% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 2:00 PM to 3:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 15.0 | 3,051 | 41% | 7,500 | 18% | 16,500 | 14% | 21,750 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 3,046 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,043 | 85% | 3,600 | 43% | 7,000 | 34% | 9,060 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,021 | 92% | 3,300 | 35% | 8,700 | 25% | 12,150 |
| 4 Av local | 36 St | 45 St | 10:30 PM to 11:30 PM | 6 ![R](/src/mta_od_data/bullets/R.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 3,017 | 44% | 6,900 | 19% | 15,700 | 14% | 20,850 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,016 | 91% | 3,300 | 35% | 8,700 | 25% | 12,150 |
| Queens Blvd local | Queens Plaza | 36 St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 3,011 | 91% | 3,300 | 35% | 8,700 | 26% | 11,790 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,000 | 109% | 2,750 | 41% | 7,250 | 31% | 9,825 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 4:45 PM to 5:45 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 2,971 | 36% | 8,250 | 16% | 18,150 | 12% | 23,925 |
| White Plains Rd local | Intervale Av | Simpson St | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,968 | 40% | 7,500 | 18% | 16,500 | 14% | 21,750 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,958 | 108% | 2,750 | 41% | 7,250 | 29% | 10,125 |
| Broadway-7 Av local | Canal St | Houston St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,956 | 59% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,952 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 2,952 | 49% | 6,050 | 19% | 15,950 | 14% | 21,615 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,949 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 3:45 PM to 4:45 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,946 | 68% | 4,320 | 35% | 8,400 | 27% | 10,872 |
| 8 Av local | Canal St | Spring St | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,945 | 56% | 5,239 | 21% | 13,813 | 16% | 18,877 |
| SAS Phase 1 | 86 St | 72 St | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,945 | 51% | 5,760 | 26% | 11,200 | 20% | 14,496 |
| 8 Av express | Chambers St | Canal St | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,943 | 89% | 3,300 | 34% | 8,700 | 24% | 12,150 |
| White Plains Rd local | Intervale Av | Prospect Av | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,937 | 42% | 7,000 | 19% | 15,400 | 14% | 20,300 |
| Culver local | Bergen St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,932 | 107% | 2,750 | 40% | 7,250 | 30% | 9,825 |
| Brighton local | Parkside Av | Prospect Park | 9:30 AM to 10:30 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,932 | 58% | 5,040 | 30% | 9,800 | 23% | 12,684 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,916 | 59% | 4,950 | 22% | 13,050 | 16% | 17,925 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,904 | 41% | 7,000 | 19% | 15,400 | 14% | 20,300 |
| 8 Av local | 72 St | 81 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,884 | 105% | 2,750 | 40% | 7,250 | 28% | 10,125 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,877 | 58% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 2:15 PM to 3:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,875 | 44% | 6,600 | 17% | 17,400 | 12% | 23,580 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,869 | 38% | 7,500 | 17% | 16,500 | 13% | 21,750 |
| Brighton local | Beverley Rd | Cortelyou Rd | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,859 | 50% | 5,760 | 26% | 11,200 | 20% | 14,496 |
| 4 Av express | 59 St | 36 St | 9:45 AM to 10:45 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,853 | 66% | 4,320 | 34% | 8,400 | 26% | 10,872 |
| Fulton St express | Nostrand Av | Utica Av | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,849 | 86% | 3,300 | 33% | 8,700 | 23% | 12,150 |
| Concourse local | 145 St | 155 St | 5:00 PM to 6:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,848 | 66% | 4,320 | 34% | 8,400 | 26% | 10,872 |
| Fulton St local | Franklin Av | Nostrand Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,837 | 103% | 2,750 | 39% | 7,250 | 28% | 10,125 |
| White Plains Rd local | Simpson St | Intervale Av | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,836 | 41% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,834 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| 8 Av express | 125 St | 145 St | 6:15 PM to 7:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,831 | 86% | 3,300 | 33% | 8,700 | 23% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,830 | 57% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,827 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,815 | 56% | 5,000 | 26% | 11,000 | 19% | 14,500 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 2:45 PM to 3:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,808 | 40% | 7,040 | 15% | 18,560 | 11% | 25,152 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,806 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,806 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Lexington Av local | 77 St | 86 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,802 | 56% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,791 | 70% | 4,000 | 32% | 8,800 | 24% | 11,600 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,758 | 84% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 2:00 PM to 3:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,756 | 77% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,734 | 68% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| 8 Av local | 81 St | 86 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,732 | 99% | 2,750 | 38% | 7,250 | 27% | 10,125 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 2,730 | 33% | 8,250 | 15% | 18,150 | 11% | 23,925 |
| 8 Av express | 145 St | 125 St | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,723 | 83% | 3,300 | 31% | 8,700 | 22% | 12,150 |
| Jamaica local | Marcy Av | Hewes St | 6:45 PM to 7:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 14.0 | 2,722 | 44% | 6,160 | 17% | 16,240 | 12% | 22,008 |
| Lexington Av local | Bleecker St | Spring St | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,718 | 54% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,708 | 98% | 2,750 | 37% | 7,250 | 28% | 9,825 |
| 8 Av local | 96 St | 103 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,686 | 83% | 3,248 | 31% | 8,563 | 23% | 11,935 |
| Culver local | 7 Av | 4 Av-9 St | 4:00 PM to 5:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,677 | 51% | 5,225 | 19% | 13,775 | 14% | 18,878 |
| 53 St | 7 Av | 50 St | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,663 | 97% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| Brighton local | Church Av | Parkside Av | 1:30 PM to 2:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,647 | 46% | 5,760 | 24% | 11,200 | 18% | 14,496 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,640 | 38% | 7,000 | 17% | 15,400 | 13% | 20,300 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 4:15 PM to 5:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,630 | 61% | 4,320 | 31% | 8,400 | 24% | 10,872 |
| 4 Av express | 36 St | 59 St | 6:15 PM to 7:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,627 | 61% | 4,320 | 31% | 8,400 | 24% | 10,872 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,625 | 75% | 3,520 | 28% | 9,280 | 21% | 12,576 |
| 4 Av local | Union St | 4 Av-9 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,619 | 95% | 2,750 | 36% | 7,250 | 27% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,618 | 52% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:30 AM to 8:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,618 | 65% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,613 | 52% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 1:30 PM to 2:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,612 | 73% | 3,600 | 37% | 7,000 | 29% | 9,060 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,598 | 45% | 5,760 | 23% | 11,200 | 18% | 14,496 |
| SAS Phase 1 | 72 St | 86 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,593 | 45% | 5,760 | 23% | 11,200 | 18% | 14,496 |
| Broadway-7 Av local | Franklin St | Canal St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,591 | 52% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| 8 Av local | 86 St | 96 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,587 | 94% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| 4 Av local | 45 St | 53 St | 10:30 PM to 11:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,575 | 41% | 6,350 | 18% | 14,250 | 14% | 18,885 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,564 | 59% | 4,320 | 31% | 8,400 | 24% | 10,872 |
| White Plains Rd local | Simpson St | Freeman St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,559 | 34% | 7,500 | 16% | 16,500 | 12% | 21,750 |
| Lexington Av local | Canal St | Spring St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,557 | 51% | 5,000 | 23% | 11,000 | 18% | 14,500 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,547 | 64% | 4,000 | 29% | 8,800 | 22% | 11,600 |
| Fulton St express | Utica Av | Nostrand Av | 8:15 AM to 9:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,546 | 77% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Fulton St express | Utica Av | Broadway Junction | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,544 | 77% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Astoria | 36 Av | Broadway | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,541 | 71% | 3,600 | 36% | 7,000 | 28% | 9,060 |
| Nassau St | Canal St | Bowery | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,535 | 82% | 3,080 | 31% | 8,120 | 23% | 11,004 |
| Jamaica local | Hewes St | Lorimer St | 7:00 PM to 8:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) | 13.0 | 2,533 | 44% | 5,720 | 17% | 15,080 | 12% | 20,436 |
| 8 Av local | 103 St | 110 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,516 | 77% | 3,248 | 29% | 8,563 | 21% | 11,935 |
| 4 Av local | Prospect Av | 25 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,502 | 91% | 2,750 | 35% | 7,250 | 25% | 9,825 |
| 8 Av express | 145 St | 168 St | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,501 | 76% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,486 | 50% | 5,000 | 23% | 11,000 | 17% | 14,500 |
| Lexington Av local | 86 St | 96 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,485 | 50% | 5,000 | 23% | 11,000 | 17% | 14,500 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:15 PM to 5:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,482 | 57% | 4,320 | 30% | 8,400 | 23% | 10,872 |
| White Plains Rd local | Freeman St | Simpson St | 7:15 AM to 8:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,475 | 35% | 7,000 | 16% | 15,400 | 12% | 20,300 |
| 8 Av express | 125 St | 145 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,463 | 68% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,456 | 49% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| Jamaica local | Lorimer St | Flushing Av | 6:15 PM to 7:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) | 15.0 | 2,450 | 37% | 6,600 | 14% | 17,400 | 10% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,423 | 48% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,413 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,408 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Jamaica local | Hewes St | Marcy Av | 1:15 PM to 2:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,407 | 34% | 7,040 | 13% | 18,560 | 10% | 25,152 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,401 | 87% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,400 | 87% | 2,750 | 33% | 7,250 | 24% | 10,125 |
| 8 Av local | Canal St | Chambers St | 5:30 PM to 6:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,397 | 96% | 2,489 | 37% | 6,563 | 26% | 9,052 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,396 | 60% | 4,000 | 27% | 8,800 | 21% | 11,600 |
| Jamaica local | Flushing Av | Myrtle Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,396 | 34% | 7,040 | 13% | 18,560 | 10% | 25,152 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,392 | 48% | 4,950 | 18% | 13,050 | 13% | 17,925 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,386 | 96% | 2,489 | 36% | 6,563 | 26% | 9,052 |
| White Plains Rd local | 174 St | Freeman St | 7:30 AM to 8:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,381 | 34% | 7,000 | 15% | 15,400 | 12% | 20,300 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:30 AM to 8:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,378 | 59% | 4,000 | 27% | 8,800 | 21% | 11,600 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 8:15 AM to 9:15 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,376 | 59% | 4,000 | 27% | 8,800 | 20% | 11,600 |
| White Plains Rd local | Freeman St | 174 St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,371 | 34% | 7,000 | 15% | 15,400 | 12% | 20,300 |
| 4 Av local | 25 St | 36 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,366 | 86% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Fulton St express | Broadway Junction | Utica Av | 8:00 AM to 9:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,361 | 72% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| Broadway-7 Av local | Chambers St | Franklin St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,360 | 47% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Lexington Av local | 96 St | 86 St | 9:45 AM to 10:45 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,357 | 47% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:45 PM to 6:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,344 | 59% | 4,000 | 27% | 8,800 | 20% | 11,600 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 10:45 PM to 11:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 2,339 | 39% | 6,050 | 15% | 15,950 | 11% | 21,615 |
| Astoria | Broadway | 36 Av | 1:15 PM to 2:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,337 | 65% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 4:45 PM to 5:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,325 | 54% | 4,320 | 28% | 8,400 | 21% | 10,872 |
| Jamaica local | Lorimer St | Hewes St | 1:15 PM to 2:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,318 | 33% | 7,040 | 12% | 18,560 | 9% | 25,152 |
| 8 Av express | 168 St | 145 St | 3:00 PM to 4:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,317 | 70% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| 4 Av local | Union St | Atlantic Av | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,308 | 84% | 2,750 | 32% | 7,250 | 23% | 9,825 |
| Concourse local | 155 St | 145 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,306 | 64% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Lexington Av local | 86 St | 77 St | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,305 | 46% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Concourse local | 167 St | 170 St | 5:30 PM to 6:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,304 | 53% | 4,320 | 27% | 8,400 | 21% | 10,872 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 12:15 PM to 1:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,289 | 57% | 4,000 | 26% | 8,800 | 20% | 11,600 |
| 4 Av local | 53 St | 59 St | 10:45 PM to 11:45 PM | 6 ![R](/src/mta_od_data/bullets/R.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,284 | 33% | 6,900 | 15% | 15,700 | 11% | 20,850 |
| Jamaica local | Flushing Av | Lorimer St | 2:00 PM to 3:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,281 | 32% | 7,040 | 12% | 18,560 | 9% | 25,152 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,276 | 63% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Queens Blvd local | Steinway St | 36 St | 10:45 PM to 11:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,276 | 41% | 5,500 | 16% | 14,500 | 12% | 19,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,275 | 57% | 4,000 | 26% | 8,800 | 20% | 11,600 |
| Brighton local | Beverley Rd | Church Av | 1:30 PM to 2:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,267 | 39% | 5,760 | 20% | 11,200 | 16% | 14,496 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,257 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 11:15 AM to 12:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,256 | 91% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:30 PM to 7:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,248 | 56% | 4,000 | 26% | 8,800 | 19% | 11,600 |
| Nostrand Av | President St | Sterling St | 6:15 PM to 7:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,242 | 56% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| 8 Av local | Chambers St | Canal St | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,239 | 90% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,234 | 56% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Jamaica local | Myrtle Av | Flushing Av | 2:00 PM to 3:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,225 | 32% | 7,040 | 12% | 18,560 | 9% | 25,152 |
| Brighton local | Newkirk Plaza | Avenue H | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,221 | 39% | 5,760 | 20% | 11,200 | 15% | 14,496 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,218 | 55% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Queens Blvd local | 46 St | Steinway St | 10:45 PM to 11:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,217 | 40% | 5,500 | 15% | 14,500 | 11% | 19,650 |
| Brighton local | Avenue H | Avenue J | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,209 | 38% | 5,760 | 20% | 11,200 | 15% | 14,496 |
| 8 Av express | 145 St | 125 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,208 | 61% | 3,600 | 32% | 7,000 | 24% | 9,060 |
| Queens Blvd local | 65 St | Northern Blvd | 10:45 PM to 11:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,202 | 40% | 5,500 | 15% | 14,500 | 11% | 19,650 |
| Queens Blvd local | Northern Blvd | 46 St | 10:45 PM to 11:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,201 | 40% | 5,500 | 15% | 14,500 | 11% | 19,650 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 8:00 AM to 9:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,195 | 31% | 7,000 | 14% | 15,400 | 11% | 20,300 |
| 8 Av local | 86 St | 81 St | 6:00 PM to 7:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,194 | 88% | 2,489 | 33% | 6,563 | 24% | 9,052 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,190 | 80% | 2,750 | 30% | 7,250 | 22% | 10,125 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 12:00 AM to 1:00 AM | 4 ![N](/src/mta_od_data/bullets/N.svg) 3 ![D](/src/mta_od_data/bullets/D.svg) 3 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,189 | 33% | 6,690 | 15% | 14,150 | 12% | 18,579 |
| Nostrand Av | Sterling St | President St | 12:30 PM to 1:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,183 | 55% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,183 | 44% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| Jerome Av local | 167 St | 170 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,176 | 54% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,162 | 31% | 7,000 | 14% | 15,400 | 11% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,152 | 43% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,144 | 60% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Queens Blvd local | 36 St | Queens Plaza | 9:45 AM to 10:45 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,142 | 78% | 2,750 | 30% | 7,250 | 22% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,133 | 59% | 3,600 | 30% | 7,000 | 24% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:00 PM to 6:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,117 | 49% | 4,320 | 25% | 8,400 | 19% | 10,872 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 4:00 PM to 5:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 2,117 | 26% | 8,250 | 12% | 18,150 | 9% | 23,925 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 1:15 PM to 2:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,110 | 53% | 4,000 | 24% | 8,800 | 18% | 11,600 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 2:00 PM to 3:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,098 | 52% | 4,000 | 24% | 8,800 | 18% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,097 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Brighton local | Cortelyou Rd | Beverley Rd | 1:45 PM to 2:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,095 | 36% | 5,760 | 19% | 11,200 | 14% | 14,496 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,094 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,093 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,087 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,086 | 95% | 2,200 | 36% | 5,800 | 26% | 8,100 |
| Brighton local | Avenue J | Avenue M | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,081 | 36% | 5,760 | 19% | 11,200 | 14% | 14,496 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,081 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Jerome Av local | 170 St | 167 St | 7:45 AM to 8:45 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,074 | 52% | 4,000 | 24% | 8,800 | 18% | 11,600 |
| Broadway-7 Av local | Houston St | Canal St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,066 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,060 | 75% | 2,750 | 28% | 7,250 | 20% | 10,125 |
| Lexington Av local | 96 St | 103 St | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,059 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Nassau St | Bowery | Canal St | 2:30 PM to 3:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,050 | 58% | 3,520 | 22% | 9,280 | 16% | 12,576 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,049 | 29% | 7,000 | 13% | 15,400 | 10% | 20,300 |
| Crosstown | Nassau Av | Metropolitan Av | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,047 | 93% | 2,200 | 35% | 5,800 | 25% | 8,100 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 4:45 PM to 5:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,047 | 31% | 6,600 | 12% | 17,400 | 9% | 23,580 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,045 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Nassau St | Delancey St-Essex St | Bowery | 3:00 PM to 4:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,045 | 58% | 3,520 | 22% | 9,280 | 16% | 12,576 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 8:00 AM to 9:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,044 | 29% | 7,000 | 13% | 15,400 | 10% | 20,300 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,044 | 93% | 2,200 | 35% | 5,800 | 25% | 8,100 |
| Crosstown | Fulton St | Clinton-Washington Avs | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,037 | 93% | 2,200 | 35% | 5,800 | 25% | 8,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,030 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| 4 Av local | 4 Av-9 St | Union St | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,029 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 9:45 AM to 10:45 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,010 | 47% | 4,320 | 24% | 8,400 | 18% | 10,872 |
| 4 Av local | Prospect Av | 4 Av-9 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,008 | 73% | 2,750 | 28% | 7,250 | 20% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,004 | 40% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Lexington Av local | 110 St | 103 St | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,989 | 50% | 4,000 | 23% | 8,800 | 17% | 11,600 |
| Jerome Av local | 170 St | Mt Eden Av | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,983 | 50% | 4,000 | 23% | 8,800 | 17% | 11,600 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,976 | 49% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,976 | 79% | 2,489 | 30% | 6,563 | 22% | 9,052 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 1:15 PM to 2:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,972 | 60% | 3,300 | 23% | 8,700 | 16% | 12,150 |
| Eastern Pkwy express | Nevins St | Borough Hall | 1:15 PM to 2:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,967 | 49% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Lexington Av local | Spring St | Canal St | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,958 | 39% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Brighton local | Avenue M | Kings Hwy | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,957 | 34% | 5,760 | 17% | 11,200 | 13% | 14,496 |
| Nostrand Av | Sterling St | Winthrop St | 6:15 PM to 7:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,948 | 49% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,944 | 71% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,942 | 71% | 2,750 | 27% | 7,250 | 19% | 10,125 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 10:45 PM to 11:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 1,942 | 35% | 5,500 | 13% | 14,500 | 10% | 19,650 |
| Nostrand Av | Winthrop St | Sterling St | 1:00 PM to 2:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,940 | 48% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Astoria | Broadway | 30 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,939 | 54% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 1:00 PM to 2:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,938 | 34% | 5,760 | 17% | 11,200 | 13% | 14,496 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,937 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 9:45 AM to 10:45 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 1,931 | 32% | 6,050 | 15% | 13,310 | 11% | 17,545 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,931 | 59% | 3,300 | 22% | 8,700 | 16% | 12,150 |
| Fulton St local | Utica Av | Ralph Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,916 | 59% | 3,248 | 22% | 8,563 | 16% | 11,935 |
| Crosstown | Metropolitan Av | Nassau Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,911 | 87% | 2,200 | 33% | 5,800 | 24% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,902 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Fulton St local | Nostrand Av | Franklin Av | 1:30 PM to 2:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,897 | 76% | 2,489 | 29% | 6,563 | 21% | 9,052 |
| Jerome Av local | Mt Eden Av | 170 St | 8:15 AM to 9:15 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,881 | 47% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,879 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Crosstown | Nassau Av | Greenpoint Av | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,875 | 85% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| Broadway local | Canal St | Prince St | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,875 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Culver local | 7 Av | 15 St-Prospect Park | 7:00 PM to 8:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,872 | 36% | 5,225 | 14% | 13,775 | 10% | 18,878 |
| Crosstown | Broadway | Metropolitan Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,872 | 85% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| Crosstown | Metropolitan Av | Broadway | 6:00 PM to 7:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,872 | 85% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| Sea Beach | New Utrecht Av | 18 Av | 6:00 PM to 7:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 1,872 | 43% | 4,320 | 22% | 8,400 | 17% | 10,872 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,867 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Crosstown | Flushing Av | Broadway | 6:00 PM to 7:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,866 | 85% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| 4 Av local | 25 St | Prospect Av | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,861 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Culver local | 15 St-Prospect Park | 7 Av | 2:45 PM to 3:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,856 | 37% | 4,950 | 14% | 13,050 | 10% | 17,925 |
| 8 Av local | 96 St | 86 St | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,855 | 75% | 2,489 | 28% | 6,563 | 20% | 9,052 |
| Crosstown | Greenpoint Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,851 | 84% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| Lexington Av local | 116 St | 110 St | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,846 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,844 | 67% | 2,750 | 25% | 7,250 | 19% | 9,825 |
| Crosstown | Greenpoint Av | 21 St | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,838 | 84% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| Lexington Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,836 | 37% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| 4 Av local | 45 St | 36 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,833 | 67% | 2,750 | 25% | 7,250 | 19% | 9,825 |
| Pelham local | Brook Av | Cypress Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,832 | 37% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,828 | 37% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,826 | 83% | 2,200 | 31% | 5,800 | 23% | 8,100 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:45 AM to 8:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,825 | 52% | 3,500 | 24% | 7,700 | 18% | 10,150 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,825 | 36% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,820 | 83% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,818 | 51% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| 8 Av local | 125 St | 135 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,817 | 66% | 2,750 | 25% | 7,250 | 18% | 10,125 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,817 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Fulton St express | Euclid Av | Broadway Junction | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,815 | 55% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,815 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Crosstown | 21 St | Greenpoint Av | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,814 | 82% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,807 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,806 | 45% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,805 | 82% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,799 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Broadway local | Prince St | Canal St | 3:30 PM to 4:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,796 | 65% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Fulton St express | Broadway Junction | Euclid Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,789 | 54% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| Crosstown | Broadway | Flushing Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,786 | 81% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Broadway-7 Av local | Canal St | Franklin St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,786 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,784 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,781 | 49% | 3,600 | 25% | 7,000 | 20% | 9,060 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 10:30 PM to 11:30 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,779 | 32% | 5,500 | 12% | 14,500 | 9% | 19,650 |
| Crosstown | 21 St | Court Sq | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,770 | 80% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Concourse local | 170 St | 167 St | 7:30 AM to 8:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,770 | 49% | 3,600 | 25% | 7,000 | 20% | 9,060 |
| Jerome Av local | 176 St | Mt Eden Av | 7:00 AM to 8:00 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,769 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,768 | 80% | 2,200 | 30% | 5,800 | 22% | 8,100 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,768 | 32% | 5,500 | 12% | 14,500 | 9% | 19,650 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,760 | 80% | 2,200 | 30% | 5,800 | 22% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,760 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Astoria | 30 Av | Broadway | 2:00 PM to 3:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,753 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,751 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| 4 Av local | 36 St | 25 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,751 | 64% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| Fulton St local | Ralph Av | Rockaway Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,749 | 54% | 3,248 | 20% | 8,563 | 15% | 11,935 |
| Crosstown | Court Sq | 21 St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,747 | 79% | 2,200 | 30% | 5,800 | 22% | 8,100 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 10:45 PM to 11:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 1,740 | 32% | 5,500 | 12% | 14,500 | 9% | 19,650 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,737 | 63% | 2,750 | 24% | 7,250 | 17% | 10,125 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,735 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Broadway local | Canal St | City Hall | 3:45 PM to 4:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,733 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,729 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Crosstown | Clinton-Washington Avs | Fulton St | 1:45 PM to 2:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,726 | 78% | 2,200 | 30% | 5,800 | 21% | 8,100 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,723 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| Concourse local | 170 St | 174-175 Sts | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,721 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,721 | 34% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Lexington Av local | 125 St | 116 St | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,719 | 43% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Broadway local | City Hall | Canal St | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,717 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Brighton local | Avenue H | Newkirk Plaza | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,709 | 30% | 5,760 | 15% | 11,200 | 12% | 14,496 |
| Crosstown | Classon Av | Clinton-Washington Avs | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,707 | 78% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,705 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,696 | 77% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Canarsie | Halsey St | Wilson Av | 4:15 PM to 5:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,684 | 26% | 6,600 | 10% | 17,400 | 7% | 23,580 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,679 | 76% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,665 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| 8 Av local | 103 St | 96 St | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,656 | 67% | 2,489 | 25% | 6,563 | 18% | 9,052 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,656 | 25% | 6,600 | 10% | 17,400 | 7% | 23,580 |
| Brighton local | Avenue J | Avenue H | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,654 | 29% | 5,760 | 15% | 11,200 | 11% | 14,496 |
| Pelham local | E 149 St | Longwood Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,648 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Broadway local | City Hall | Cortlandt St | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,641 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 6:30 PM to 7:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,636 | 41% | 4,000 | 19% | 8,800 | 14% | 11,600 |
| Concourse local | 174-175 Sts | Tremont Av | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,627 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Jerome Av local | Burnside Av | 176 St | 7:15 AM to 8:15 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,617 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,610 | 50% | 3,248 | 19% | 8,563 | 13% | 11,935 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 4:00 PM to 5:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,605 | 46% | 3,500 | 21% | 7,700 | 16% | 10,150 |
| Pelham local | Longwood Av | Hunts Point Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,601 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Brighton local | Avenue M | Avenue J | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,596 | 28% | 5,760 | 14% | 11,200 | 11% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,595 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,595 | 32% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,591 | 44% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Nostrand Av | Winthrop St | Church Av | 6:15 PM to 7:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,591 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 8:00 AM to 9:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,587 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Nostrand Av | Church Av | Winthrop St | 1:00 PM to 2:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,574 | 39% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,573 | 48% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Broadway local | Cortlandt St | City Hall | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,572 | 57% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Broadway-7 Av local | Franklin St | Chambers St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,568 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Lexington Av local | 110 St | 116 St | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,562 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,561 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 3:30 PM to 4:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,557 | 31% | 4,950 | 12% | 13,050 | 9% | 17,925 |
| Concourse local | 174-175 Sts | 170 St | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,549 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,545 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Nassau St | Chambers St | Canal St | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,543 | 44% | 3,520 | 17% | 9,280 | 12% | 12,576 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 4:00 PM to 5:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,540 | 23% | 6,600 | 9% | 17,400 | 7% | 23,580 |
| Broadway local | Cortlandt St | Rector St | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,535 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,528 | 46% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| 4 Av local | 53 St | 45 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,527 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,526 | 31% | 4,950 | 12% | 13,050 | 9% | 17,925 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 3:15 PM to 4:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,523 | 46% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 1:30 PM to 2:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,522 | 61% | 2,489 | 23% | 6,563 | 17% | 9,052 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,520 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Brighton local | Kings Hwy | Avenue U | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,518 | 26% | 5,760 | 14% | 11,200 | 10% | 14,496 |
| Brighton local | Kings Hwy | Avenue M | 1:45 PM to 2:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,512 | 26% | 5,760 | 13% | 11,200 | 10% | 14,496 |
| Broadway local | Rector St | Whitehall St-South Ferry | 11:15 PM to 12:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 1,509 | 32% | 4,700 | 15% | 9,900 | 12% | 12,990 |
| Jerome Av local | Burnside Av | 183 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,509 | 38% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Nassau St | Canal St | Chambers St | 3:00 PM to 4:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,507 | 43% | 3,520 | 16% | 9,280 | 12% | 12,576 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,506 | 68% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 10:00 AM to 11:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,504 | 35% | 4,320 | 18% | 8,400 | 14% | 10,872 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,495 | 42% | 3,520 | 16% | 9,280 | 12% | 12,576 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,491 | 54% | 2,750 | 21% | 7,250 | 15% | 10,125 |
| Sea Beach | 18 Av | New Utrecht Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,491 | 41% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 4:45 PM to 5:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,477 | 22% | 6,600 | 8% | 17,400 | 6% | 23,580 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,476 | 45% | 3,248 | 17% | 8,563 | 12% | 11,935 |
| Nassau St | Fulton St | Chambers St | 5:30 PM to 6:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,474 | 42% | 3,520 | 16% | 9,280 | 12% | 12,576 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 1:00 PM to 2:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,468 | 41% | 3,600 | 19% | 7,920 | 14% | 10,440 |
| 8 Av local | 110 St | 103 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,468 | 59% | 2,489 | 22% | 6,563 | 16% | 9,052 |
| Pelham local | Cypress Av | Brook Av | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,467 | 37% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Lexington Av local | 116 St | 125 St | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,465 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Pelham local | Brook Av | 3 Av-138 St | 8:15 AM to 9:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,463 | 37% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:45 PM to 6:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,458 | 41% | 3,520 | 16% | 9,280 | 12% | 12,576 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,455 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,454 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,452 | 44% | 3,300 | 17% | 8,700 | 12% | 12,150 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,445 | 36% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Sea Beach | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,444 | 40% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Canarsie | Wilson Av | Halsey St | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,442 | 22% | 6,600 | 8% | 17,400 | 6% | 23,580 |
| Pelham local | Whitlock Av | Elder Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,441 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,438 | 36% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Concourse local | Tremont Av | 174-175 Sts | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,417 | 39% | 3,600 | 20% | 7,000 | 16% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 11:15 PM to 12:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 4 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 1,413 | 24% | 5,800 | 11% | 12,800 | 8% | 16,920 |
| Jamaica local | Myrtle Av | Kosciuszko St | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,411 | 40% | 3,520 | 15% | 9,280 | 11% | 12,576 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,407 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 10:15 PM to 11:15 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 1,398 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:15 PM to 6:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,398 | 35% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Jerome Av local | 183 St | Burnside Av | 7:15 AM to 8:15 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,395 | 35% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Broadway local | Rector St | Cortlandt St | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,393 | 51% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,390 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,384 | 39% | 3,520 | 15% | 9,280 | 11% | 12,576 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,381 | 42% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,376 | 50% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Pelham local | Longwood Av | E 149 St | 8:00 AM to 9:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,376 | 34% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,362 | 41% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 11:15 PM to 12:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 4 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 1,353 | 23% | 5,800 | 11% | 12,800 | 8% | 16,920 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,348 | 41% | 3,248 | 16% | 8,563 | 11% | 11,935 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 7:15 AM to 8:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,341 | 49% | 2,750 | 18% | 7,250 | 14% | 9,825 |
| Pelham local | Elder Av | Morrison Av-Soundview | 5:15 PM to 6:15 PM | 11 ![6](/src/mta_od_data/bullets/6.svg) | 11.0 | 1,339 | 24% | 5,500 | 11% | 12,100 | 8% | 15,950 |
| Jerome Av local | 183 St | Fordham Rd | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,339 | 33% | 4,000 | 15% | 8,800 | 12% | 11,600 |
| Pelham local | Hunts Point Av | Longwood Av | 7:00 AM to 8:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,337 | 33% | 4,000 | 15% | 8,800 | 12% | 11,600 |
| Brighton local | Avenue U | Neck Rd | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,334 | 23% | 5,760 | 12% | 11,200 | 9% | 14,496 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,333 | 38% | 3,520 | 14% | 9,280 | 11% | 12,576 |
| Concourse local | Tremont Av | 182-183 Sts | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,332 | 37% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,321 | 20% | 6,600 | 8% | 17,400 | 6% | 23,580 |
| Nassau St | Chambers St | Fulton St | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,298 | 37% | 3,520 | 14% | 9,280 | 10% | 12,576 |
| Astoria | 30 Av | Astoria Blvd | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,293 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Sea Beach | 20 Av | 18 Av | 8:45 AM to 9:45 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,293 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Pelham local | Whitlock Av | Hunts Point Av | 7:30 AM to 8:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,290 | 32% | 4,000 | 15% | 8,800 | 11% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,286 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,285 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 1,283 | 29% | 4,400 | 11% | 11,600 | 8% | 15,900 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 2:45 PM to 3:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,280 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 10:00 PM to 11:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,280 | 23% | 5,500 | 11% | 12,100 | 8% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,280 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Brighton local | Avenue U | Kings Hwy | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,273 | 22% | 5,760 | 11% | 11,200 | 9% | 14,496 |
| Culver local | Fort Hamilton Pkwy | Church Av | 6:00 PM to 7:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,269 | 26% | 4,950 | 10% | 13,050 | 7% | 17,925 |
| Pelham local | Elder Av | Whitlock Av | 7:30 AM to 8:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,266 | 32% | 4,000 | 14% | 8,800 | 11% | 11,600 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 11:30 AM to 12:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,259 | 31% | 4,000 | 14% | 8,800 | 11% | 11,600 |
| Broadway local | Whitehall St-South Ferry | Rector St | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,256 | 46% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,256 | 48% | 2,640 | 18% | 6,960 | 13% | 9,432 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,251 | 19% | 6,600 | 7% | 17,400 | 5% | 23,580 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,249 | 35% | 3,520 | 13% | 9,280 | 10% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,249 | 47% | 2,640 | 18% | 6,960 | 13% | 9,432 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,244 | 31% | 4,000 | 14% | 8,800 | 11% | 11,600 |
| Fulton St local | Broadway Junction | Liberty Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,240 | 38% | 3,248 | 14% | 8,563 | 10% | 11,935 |
| Sea Beach | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,237 | 34% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:15 AM to 8:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,237 | 31% | 4,000 | 14% | 8,800 | 11% | 11,600 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 7:15 PM to 8:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,234 | 35% | 3,500 | 16% | 7,700 | 12% | 10,150 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 1:30 PM to 2:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,225 | 49% | 2,489 | 19% | 6,563 | 14% | 9,052 |
| Jamaica local | Kosciuszko St | Myrtle Av | 10:45 AM to 11:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,221 | 35% | 3,520 | 13% | 9,280 | 10% | 12,576 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,211 | 37% | 3,300 | 14% | 8,700 | 10% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,211 | 37% | 3,300 | 14% | 8,700 | 10% | 12,150 |
| Jamaica local | Kosciuszko St | Gates Av | 5:45 PM to 6:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,198 | 34% | 3,520 | 13% | 9,280 | 10% | 12,576 |
| Astoria | Astoria Blvd | 30 Av | 2:00 PM to 3:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,193 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Jerome Av local | Fordham Rd | 183 St | 7:15 AM to 8:15 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,191 | 30% | 4,000 | 14% | 8,800 | 10% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,187 | 27% | 4,320 | 14% | 8,400 | 11% | 10,872 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,181 | 45% | 2,640 | 17% | 6,960 | 13% | 9,432 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 7:15 AM to 8:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,178 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Brighton local | Neck Rd | Sheepshead Bay | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,177 | 20% | 5,760 | 11% | 11,200 | 8% | 14,496 |
| 4 Av local | 59 St | 53 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,170 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Nostrand Av | Beverly Rd | Church Av | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,169 | 29% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Nostrand Av | Church Av | Beverly Rd | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,163 | 29% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:30 AM to 8:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,162 | 29% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Concourse local | 182-183 Sts | Tremont Av | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,158 | 32% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,155 | 23% | 5,000 | 10% | 11,000 | 8% | 14,500 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,154 | 29% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,154 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,152 | 33% | 3,500 | 15% | 7,700 | 11% | 10,150 |
| Brighton local | Neck Rd | Avenue U | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,150 | 20% | 5,760 | 10% | 11,200 | 8% | 14,496 |
| Concourse local | 182-183 Sts | Fordham Rd | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,149 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 8:45 AM to 9:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,145 | 37% | 3,080 | 14% | 8,120 | 10% | 11,004 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 2:15 PM to 3:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,145 | 33% | 3,500 | 15% | 7,700 | 11% | 10,150 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,132 | 34% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,128 | 41% | 2,750 | 16% | 7,250 | 11% | 10,125 |
| Pelham local | Morrison Av-Soundview | Elder Av | 7:30 AM to 8:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,118 | 28% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Jamaica local | Gates Av | Kosciuszko St | 9:30 AM to 10:30 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,115 | 32% | 3,520 | 12% | 9,280 | 9% | 12,576 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,115 | 22% | 5,000 | 10% | 11,000 | 8% | 14,500 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,109 | 34% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,102 | 33% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Brighton local | Sheepshead Bay | Neck Rd | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,101 | 19% | 5,760 | 10% | 11,200 | 8% | 14,496 |
| Sea Beach | Bay Pkwy | 20 Av | 8:30 AM to 9:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,100 | 31% | 3,600 | 16% | 7,000 | 12% | 9,060 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,097 | 31% | 3,520 | 12% | 9,280 | 9% | 12,576 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,091 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,082 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,082 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 2:30 PM to 3:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,081 | 31% | 3,500 | 14% | 7,700 | 11% | 10,150 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,080 | 31% | 3,520 | 12% | 9,280 | 9% | 12,576 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,075 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,074 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,071 | 39% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| Culver local | Church Av | Ditmas Av | 6:30 PM to 7:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 1,053 | 32% | 3,300 | 12% | 8,700 | 9% | 11,790 |
| Jamaica local | Gates Av | Halsey St | 6:45 PM to 7:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,049 | 34% | 3,080 | 13% | 8,120 | 10% | 11,004 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 1:00 PM to 2:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,045 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Sea Beach | Bay Pkwy | Kings Hwy | 4:30 PM to 5:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 1,043 | 24% | 4,320 | 12% | 8,400 | 10% | 10,872 |
| Fulton St local | Shepherd Av | Euclid Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,041 | 32% | 3,248 | 12% | 8,563 | 9% | 11,935 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,038 | 39% | 2,640 | 15% | 6,960 | 11% | 9,432 |
| Culver local | 18 Av | Ditmas Av | 4:15 PM to 5:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 1,037 | 31% | 3,300 | 12% | 8,700 | 9% | 11,790 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,035 | 34% | 3,080 | 13% | 8,120 | 9% | 11,004 |
| 8 Av local | 116 St | 110 St | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,029 | 41% | 2,489 | 16% | 6,563 | 11% | 9,052 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 4:45 PM to 5:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,028 | 29% | 3,520 | 11% | 9,280 | 8% | 12,576 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,017 | 29% | 3,520 | 11% | 9,280 | 8% | 12,576 |
| 8 Av local | 125 St | 116 St | 10:15 PM to 11:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,000 | 31% | 3,248 | 12% | 8,563 | 8% | 11,935 |
| SAS Phase 1 | 96 St | 86 St | 12:00 PM to 1:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 993 | 17% | 5,760 | 9% | 11,200 | 7% | 14,496 |
| Pelham local | St Lawrence Av | Parkchester | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 991 | 20% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Culver local | Ditmas Av | Church Av | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 989 | 36% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 983 | 25% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:30 AM to 8:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 983 | 25% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| Concourse local | Fordham Rd | 182-183 Sts | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 982 | 27% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 980 | 25% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 10:45 AM to 11:45 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 977 | 20% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 6:00 PM to 7:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 974 | 28% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| Fulton St local | Ralph Av | Utica Av | 1:30 PM to 2:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 974 | 39% | 2,489 | 15% | 6,563 | 11% | 9,052 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 970 | 28% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 11:00 AM to 12:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 968 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 3:15 PM to 4:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 967 | 27% | 3,520 | 10% | 9,280 | 8% | 12,576 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 3:15 PM to 4:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 967 | 27% | 3,520 | 10% | 9,280 | 8% | 12,576 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 965 | 27% | 3,520 | 10% | 9,280 | 8% | 12,576 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 2:30 PM to 3:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 965 | 28% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 962 | 27% | 3,520 | 10% | 9,280 | 8% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 2:45 PM to 3:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 955 | 27% | 3,520 | 10% | 9,280 | 8% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 953 | 29% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 946 | 27% | 3,520 | 10% | 9,280 | 8% | 12,576 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 7:45 AM to 8:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 946 | 24% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 944 | 24% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| Jamaica local | Halsey St | Gates Av | 9:45 AM to 10:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 936 | 27% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 935 | 23% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| SAS Phase 1 | 86 St | 96 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 928 | 16% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 2:45 PM to 3:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 925 | 26% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:30 AM to 8:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 922 | 23% | 4,000 | 10% | 8,800 | 8% | 11,600 |
| Queens Blvd local | 169 St | Parsons Blvd | 7:15 AM to 8:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 919 | 33% | 2,750 | 13% | 7,250 | 9% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 918 | 26% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 918 | 25% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 8:30 AM to 9:30 AM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 916 | 31% | 3,000 | 14% | 6,600 | 11% | 8,700 |
| 8 Av local | 135 St | 125 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 909 | 37% | 2,489 | 14% | 6,563 | 10% | 9,052 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 899 | 16% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 898 | 26% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 896 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Jamaica local | Halsey St | Chauncey St | 6:45 PM to 7:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 895 | 29% | 3,080 | 11% | 8,120 | 8% | 11,004 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 891 | 15% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 891 | 22% | 4,000 | 10% | 8,800 | 8% | 11,600 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 887 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Jamaica local | Broadway Junction | Chauncey St | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 887 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 886 | 18% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 5:15 PM to 6:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 884 | 20% | 4,320 | 11% | 8,400 | 8% | 10,872 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 882 | 20% | 4,320 | 11% | 8,400 | 8% | 10,872 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 876 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Myrtle Av | Myrtle Av | Central Av | 7:15 PM to 8:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 870 | 28% | 3,080 | 11% | 8,120 | 8% | 11,004 |
| Canarsie | Broadway Junction | Atlantic Av | 4:00 PM to 5:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 867 | 13% | 6,600 | 5% | 17,400 | 4% | 23,580 |
| Myrtle Av | Central Av | Myrtle Av | 2:30 PM to 3:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 864 | 25% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 857 | 24% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Culver local | Avenue I | 18 Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 855 | 31% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Jamaica local | Chauncey St | Halsey St | 2:15 PM to 3:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 853 | 24% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 853 | 24% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 852 | 17% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Myrtle Av | Knickerbocker Av | Central Av | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 850 | 24% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Canarsie | Atlantic Av | Sutter Av | 3:30 PM to 4:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 850 | 13% | 6,600 | 5% | 17,400 | 4% | 23,580 |
| Jamaica local | Chauncey St | Broadway Junction | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 849 | 24% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 2:00 PM to 3:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 842 | 28% | 3,000 | 13% | 6,600 | 10% | 8,700 |
| White Plains Rd local | Allerton Av | Burke Av | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 842 | 21% | 4,000 | 10% | 8,800 | 7% | 11,600 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 6:15 PM to 7:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 842 | 24% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:15 AM to 8:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 835 | 30% | 2,750 | 12% | 7,250 | 8% | 9,825 |
| White Plains Rd local | Burke Av | Allerton Av | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 832 | 21% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Pelham local | Parkchester | St Lawrence Av | 8:15 AM to 9:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 828 | 21% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Culver local | Bay Pkwy | Avenue I | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 828 | 30% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Fulton St local | Rockaway Av | Ralph Av | 1:30 PM to 2:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 814 | 33% | 2,489 | 12% | 6,563 | 9% | 9,052 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 6:00 PM to 7:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 814 | 23% | 3,500 | 11% | 7,700 | 8% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 812 | 30% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Culver local | Avenue N | Bay Pkwy | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 801 | 29% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Canarsie | Sutter Av | Livonia Av | 3:45 PM to 4:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 794 | 12% | 6,600 | 5% | 17,400 | 3% | 23,580 |
| Sea Beach | Kings Hwy | Bay Pkwy | 8:15 AM to 9:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 790 | 22% | 3,600 | 11% | 7,000 | 9% | 9,060 |
| Culver local | Ditmas Av | 18 Av | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 778 | 28% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 775 | 47% | 1,650 | 18% | 4,350 | 13% | 6,075 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 766 | 19% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 759 | 22% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 7:00 AM to 8:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 756 | 19% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| 8 Av local | 145 St | 135 St | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 753 | 30% | 2,489 | 11% | 6,563 | 8% | 9,052 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 748 | 21% | 3,600 | 11% | 7,000 | 8% | 9,060 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 741 | 22% | 3,300 | 9% | 8,700 | 6% | 12,150 |
| Culver local | Avenue P | Avenue N | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 740 | 27% | 2,750 | 10% | 7,250 | 8% | 9,825 |
| Myrtle Av | Central Av | Knickerbocker Av | 6:30 PM to 7:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 740 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 727 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 12:15 PM to 1:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 719 | 20% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| Queens Blvd local | 169 St | Jamaica-179 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 718 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Culver local | Bay Pkwy | Avenue N | 5:00 PM to 6:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 717 | 22% | 3,300 | 8% | 8,700 | 6% | 11,790 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 2:00 PM to 3:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 716 | 24% | 3,000 | 11% | 6,600 | 8% | 8,700 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 700 | 17% | 4,000 | 8% | 8,800 | 6% | 11,600 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 12:00 PM to 1:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 699 | 20% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Canarsie | Atlantic Av | Broadway Junction | 2:30 PM to 3:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 698 | 11% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| 8 Av local | 155 St | 145 St | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 697 | 28% | 2,489 | 11% | 6,563 | 8% | 9,052 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 697 | 19% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| Culver local | Kings Hwy | Avenue P | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 695 | 25% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Canarsie | Sutter Av | Atlantic Av | 2:15 PM to 3:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 692 | 10% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 4:30 PM to 5:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 683 | 21% | 3,300 | 8% | 8,700 | 6% | 11,790 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 682 | 19% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 10:30 PM to 11:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 681 | 25% | 2,750 | 9% | 7,250 | 7% | 10,125 |
| Culver local | 18 Av | Avenue I | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 679 | 25% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 1:00 PM to 2:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 665 | 19% | 3,500 | 9% | 7,700 | 7% | 10,150 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 665 | 40% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| Culver local | Avenue I | Bay Pkwy | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 660 | 24% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 3:15 PM to 4:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 659 | 11% | 5,760 | 6% | 11,200 | 5% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 659 | 22% | 3,000 | 10% | 6,600 | 8% | 8,700 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 657 | 16% | 4,000 | 7% | 8,800 | 6% | 11,600 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 657 | 11% | 5,760 | 6% | 11,200 | 5% | 14,496 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 1:45 PM to 2:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 656 | 16% | 4,000 | 7% | 8,800 | 6% | 11,600 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 655 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Myrtle Av | Seneca Av | Forest Av | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 654 | 19% | 3,520 | 7% | 9,280 | 5% | 12,576 |
| Queens Blvd local | Jamaica-179 St | 169 St | 7:00 AM to 8:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 651 | 24% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 650 | 39% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 648 | 13% | 5,000 | 6% | 11,000 | 4% | 14,500 |
| Canarsie | Livonia Av | Sutter Av | 2:15 PM to 3:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 647 | 10% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 643 | 39% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 643 | 39% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 637 | 16% | 4,000 | 7% | 8,800 | 5% | 11,600 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 10:30 PM to 11:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 629 | 23% | 2,750 | 9% | 7,250 | 6% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 629 | 38% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 613 | 37% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 2:45 PM to 3:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 603 | 10% | 5,760 | 5% | 11,200 | 4% | 14,496 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 598 | 10% | 5,760 | 5% | 11,200 | 4% | 14,496 |
| Canarsie | Livonia Av | New Lots Av | 4:30 PM to 5:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 590 | 9% | 6,600 | 3% | 17,400 | 3% | 23,580 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:15 AM to 8:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 588 | 15% | 4,000 | 7% | 8,800 | 5% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 578 | 14% | 4,000 | 7% | 8,800 | 5% | 11,600 |
| Fulton St local | Euclid Av | Shepherd Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 575 | 35% | 1,650 | 13% | 4,350 | 9% | 6,075 |
| Myrtle Av | Forest Av | Seneca Av | 12:45 PM to 1:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 564 | 16% | 3,520 | 6% | 9,280 | 4% | 12,576 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 12:00 PM to 1:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 558 | 11% | 5,000 | 5% | 11,000 | 4% | 14,500 |
| Culver local | Avenue N | Avenue P | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 551 | 20% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 3:15 PM to 4:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 550 | 17% | 3,300 | 6% | 8,700 | 5% | 11,790 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 539 | 33% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 539 | 33% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Sea Beach | Avenue U | 86 St | 3:45 PM to 4:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 530 | 12% | 4,320 | 6% | 8,400 | 5% | 10,872 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 528 | 15% | 3,600 | 8% | 7,000 | 6% | 9,060 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 520 | 19% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 517 | 31% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 6:45 PM to 7:45 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 517 | 16% | 3,300 | 6% | 8,700 | 4% | 11,790 |
| Dyre Av | E 180 St | Morris Park | 3:45 PM to 4:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 514 | 17% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 511 | 13% | 4,000 | 6% | 8,800 | 4% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 508 | 13% | 4,000 | 6% | 8,800 | 4% | 11,600 |
| Dyre Av | Morris Park | E 180 St | 8:15 AM to 9:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 505 | 14% | 3,500 | 7% | 7,700 | 5% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 2:00 PM to 3:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 504 | 10% | 5,000 | 5% | 11,000 | 3% | 14,500 |
| Sea Beach | Avenue U | Kings Hwy | 8:30 AM to 9:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 503 | 14% | 3,600 | 7% | 7,000 | 6% | 9,060 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:15 AM to 8:15 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 502 | 13% | 4,000 | 6% | 8,800 | 4% | 11,600 |
| Culver local | Avenue P | Kings Hwy | 7:15 PM to 8:15 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 500 | 15% | 3,300 | 6% | 8,700 | 4% | 11,790 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 7:15 AM to 8:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 498 | 12% | 4,000 | 6% | 8,800 | 4% | 11,600 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 497 | 9% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 494 | 10% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 488 | 14% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 487 | 18% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 485 | 10% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Dyre Av | Morris Park | Pelham Pkwy | 4:15 PM to 5:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 479 | 14% | 3,500 | 6% | 7,700 | 5% | 10,150 |
| Canarsie | New Lots Av | Livonia Av | 2:30 PM to 3:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 470 | 7% | 6,600 | 3% | 17,400 | 2% | 23,580 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 12:00 PM to 1:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 465 | 13% | 3,500 | 6% | 7,700 | 5% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 453 | 15% | 3,000 | 7% | 6,600 | 5% | 8,700 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 442 | 12% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| Canarsie | New Lots Av | East 105 St | 4:00 PM to 5:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 442 | 7% | 6,600 | 3% | 17,400 | 2% | 23,580 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 439 | 9% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 439 | 8% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 439 | 13% | 3,300 | 5% | 8,700 | 4% | 12,150 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 434 | 40% | 1,080 | 21% | 2,100 | 16% | 2,718 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 433 | 16% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 425 | 13% | 3,300 | 5% | 8,700 | 3% | 12,150 |
| Dyre Av | Pelham Pkwy | Morris Park | 8:15 AM to 9:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 421 | 12% | 3,500 | 5% | 7,700 | 4% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 414 | 25% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:45 AM to 9:45 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 410 | 11% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 407 | 10% | 4,000 | 5% | 8,800 | 4% | 11,600 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 406 | 38% | 1,080 | 19% | 2,100 | 15% | 2,718 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 405 | 11% | 3,520 | 4% | 9,280 | 3% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 7:45 AM to 8:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 399 | 10% | 4,000 | 5% | 8,800 | 3% | 11,600 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 395 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 4:15 PM to 5:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 389 | 11% | 3,500 | 5% | 7,700 | 4% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 388 | 23% | 1,650 | 9% | 4,350 | 6% | 6,075 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 7:45 AM to 8:45 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 380 | 10% | 4,000 | 4% | 8,800 | 3% | 11,600 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 1:00 PM to 2:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 372 | 11% | 3,520 | 4% | 9,280 | 3% | 12,576 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:00 PM to 5:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 369 | 6% | 6,600 | 2% | 17,400 | 2% | 23,580 |
| Canarsie | East 105 St | New Lots Av | 7:45 AM to 8:45 AM | 11 ![L](/src/mta_od_data/bullets/L.svg) | 11.0 | 366 | 8% | 4,840 | 3% | 12,760 | 2% | 17,292 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 6:15 PM to 7:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 366 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 358 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 356 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 6:00 PM to 7:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 354 | 11% | 3,300 | 4% | 8,700 | 3% | 11,790 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 353 | 21% | 1,650 | 8% | 4,350 | 6% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 2:00 PM to 3:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 346 | 7% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 345 | 21% | 1,650 | 8% | 4,350 | 6% | 6,075 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 8:15 AM to 9:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 345 | 10% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 344 | 10% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 4:00 PM to 5:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 339 | 10% | 3,300 | 4% | 8,700 | 3% | 11,790 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 334 | 7% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 323 | 30% | 1,080 | 15% | 2,100 | 12% | 2,718 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 1:15 PM to 2:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 319 | 9% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 318 | 19% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Sea Beach | 86 St | Avenue U | 3:30 PM to 4:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 314 | 9% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 12:00 PM to 1:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 308 | 9% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 12:00 PM to 1:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 306 | 6% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:15 PM to 6:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 305 | 9% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 305 | 28% | 1,080 | 15% | 2,100 | 11% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 305 | 28% | 1,080 | 15% | 2,100 | 11% | 2,718 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 304 | 5% | 6,600 | 2% | 17,400 | 1% | 23,580 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 298 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 292 | 9% | 3,080 | 4% | 8,120 | 3% | 11,004 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 5:45 PM to 6:45 PM | 6 ![R](/src/mta_od_data/bullets/R.svg) | 6.0 | 286 | 9% | 3,300 | 3% | 8,700 | 2% | 11,790 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 4:45 PM to 5:45 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 285 | 17% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Nassau St | Broad St | Fulton St | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 282 | 8% | 3,520 | 3% | 9,280 | 2% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 282 | 6% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 278 | 7% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 274 | 17% | 1,650 | 6% | 4,350 | 5% | 6,075 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 269 | 10% | 2,750 | 4% | 7,250 | 3% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 264 | 16% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 263 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 2:30 PM to 3:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 263 | 8% | 3,300 | 3% | 8,700 | 2% | 11,790 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 261 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 259 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 258 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 258 | 5% | 5,000 | 2% | 11,000 | 2% | 14,500 |
| Nassau St | Fulton St | Broad St | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 258 | 7% | 3,520 | 3% | 9,280 | 2% | 12,576 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:45 AM to 8:45 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 253 | 6% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 251 | 6% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 246 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 7:45 AM to 8:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 245 | 7% | 3,500 | 3% | 7,700 | 2% | 10,150 |
| Dyre Av | Gun Hill Rd | Baychester Av | 4:15 PM to 5:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 239 | 7% | 3,500 | 3% | 7,700 | 2% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 230 | 14% | 1,650 | 5% | 4,350 | 4% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 2:00 PM to 3:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 226 | 5% | 5,000 | 2% | 11,000 | 2% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 3:00 PM to 4:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 226 | 5% | 4,320 | 3% | 8,400 | 2% | 10,872 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 7:45 AM to 8:45 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 221 | 6% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 218 | 13% | 1,650 | 5% | 4,350 | 4% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 216 | 13% | 1,650 | 5% | 4,350 | 4% | 6,075 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 212 | 13% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:15 AM to 8:15 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 211 | 7% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 211 | 8% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 208 | 13% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 204 | 7% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 8:30 AM to 9:30 AM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 200 | 7% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 189 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 186 | 4% | 4,320 | 2% | 8,400 | 2% | 10,872 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 180 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 179 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 178 | 4% | 5,000 | 2% | 11,000 | 1% | 14,500 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 175 | 4% | 4,000 | 2% | 8,800 | 2% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:00 AM to 8:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 169 | 4% | 4,000 | 2% | 8,800 | 1% | 11,600 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 1:45 PM to 2:45 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 167 | 5% | 3,500 | 2% | 7,700 | 2% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 164 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 158 | 6% | 2,750 | 2% | 7,250 | 2% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 155 | 3% | 5,000 | 1% | 11,000 | 1% | 14,500 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 4:30 PM to 5:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 153 | 4% | 3,520 | 2% | 9,280 | 1% | 12,576 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:30 PM to 6:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 147 | 5% | 3,000 | 2% | 6,600 | 2% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 6:15 PM to 7:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 144 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 1:00 PM to 2:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 144 | 4% | 3,520 | 2% | 9,280 | 1% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 136 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 8:00 AM to 9:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 133 | 4% | 3,500 | 2% | 7,700 | 1% | 10,150 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 3:30 PM to 4:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 124 | 4% | 3,000 | 2% | 6,600 | 1% | 8,700 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 114 | 10% | 1,100 | 4% | 2,900 | 3% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 99 | 9% | 1,100 | 3% | 2,900 | 2% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 3:15 PM to 4:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 59 | 5% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 8:00 PM to 9:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 53 | 5% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 3:15 PM to 4:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 46 | 4% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 39 | 4% | 1,100 | 1% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 3:15 PM to 4:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 37 | 3% | 1,100 | 1% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 28 | 3% | 1,100 | 1% | 2,900 | 1% | 4,050 |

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
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,847 | 249% | 2,750 | 94% | 7,250 | 70% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,606 | 240% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,571 | 239% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,544 | 238% | 2,750 | 90% | 7,250 | 67% | 9,825 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,452 | 235% | 2,750 | 89% | 7,250 | 66% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,437 | 234% | 2,750 | 89% | 7,250 | 66% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,219 | 226% | 2,750 | 86% | 7,250 | 63% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,186 | 225% | 2,750 | 85% | 7,250 | 63% | 9,825 |
| 6 Av local | 23 St | 34 St-Herald Sq | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,125 | 223% | 2,750 | 84% | 7,250 | 62% | 9,825 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,014 | 219% | 2,750 | 83% | 7,250 | 61% | 9,825 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,795 | 211% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,767 | 210% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 6 Av local | 14 St | 23 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,743 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,658 | 206% | 2,750 | 78% | 7,250 | 58% | 9,825 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,527 | 201% | 2,750 | 76% | 7,250 | 56% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,415 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,385 | 196% | 2,750 | 74% | 7,250 | 55% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,272 | 192% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,930 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,914 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,889 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,866 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,817 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,281 | 143% | 4,400 | 65% | 9,680 | 49% | 12,760 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,476 | 124% | 3,600 | 64% | 7,000 | 49% | 9,060 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,474 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,422 | 161% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,706 | 134% | 5,000 | 61% | 11,000 | 46% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,106 | 133% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,086 | 132% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,811 | 132% | 4,400 | 60% | 9,680 | 46% | 12,760 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,285 | 156% | 2,750 | 59% | 7,250 | 44% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,262 | 155% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| 53 St | 7 Av | 5 Av/53 St | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,203 | 153% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,574 | 127% | 4,400 | 58% | 9,680 | 44% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 10:30 PM to 11:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,853 | 126% | 3,850 | 57% | 8,470 | 43% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,465 | 124% | 4,400 | 56% | 9,680 | 43% | 12,760 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 7,408 | 123% | 6,000 | 56% | 13,200 | 43% | 17,400 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 10:00 PM to 11:00 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,752 | 123% | 3,850 | 56% | 8,470 | 43% | 11,165 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,153 | 123% | 5,000 | 56% | 11,000 | 42% | 14,500 |
| 53 St | Queens Plaza | Court Sq-23 St | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,038 | 147% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:15 AM to 10:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,025 | 146% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 8,547 | 122% | 7,000 | 56% | 15,400 | 42% | 20,300 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,060 | 121% | 5,000 | 55% | 11,000 | 42% | 14,500 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,609 | 145% | 2,489 | 55% | 6,563 | 40% | 9,052 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,377 | 107% | 5,040 | 55% | 9,800 | 42% | 12,684 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 12:00 PM to 1:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,978 | 145% | 2,750 | 55% | 7,250 | 40% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,299 | 120% | 4,400 | 55% | 9,680 | 42% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,285 | 120% | 4,400 | 55% | 9,680 | 41% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,285 | 120% | 4,400 | 55% | 9,680 | 41% | 12,760 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,923 | 118% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 7,079 | 118% | 6,000 | 54% | 13,200 | 41% | 17,400 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 10:00 PM to 11:00 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 5,884 | 118% | 5,000 | 53% | 11,000 | 41% | 14,500 |
| Broadway express | 14 St-Union Sq | Canal St | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,987 | 104% | 5,760 | 53% | 11,200 | 41% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,865 | 141% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| Broadway local | 23 St | 28 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,583 | 119% | 6,350 | 53% | 14,250 | 40% | 18,885 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,722 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,571 | 119% | 6,350 | 53% | 14,250 | 40% | 18,885 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,711 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,694 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| 8 Av local | 42 St-PABT | 50 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 7,263 | 139% | 5,239 | 53% | 13,813 | 38% | 18,877 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:00 AM to 10:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,797 | 138% | 2,750 | 52% | 7,250 | 39% | 9,825 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,760 | 115% | 5,000 | 52% | 11,000 | 40% | 14,500 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 6,330 | 115% | 5,500 | 52% | 12,100 | 40% | 15,950 |
| 53 St | 50 St | 7 Av | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,790 | 138% | 2,750 | 52% | 7,250 | 39% | 9,825 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 6:00 PM to 7:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 7,475 | 115% | 6,500 | 52% | 14,300 | 40% | 18,850 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,758 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,700 | 114% | 5,000 | 52% | 11,000 | 39% | 14,500 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,375 | 136% | 2,489 | 51% | 6,563 | 37% | 9,052 |
| Broadway local | 34 St-Herald Sq | 28 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,314 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| Flushing local | 61 St-Woodside | 69 St | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,343 | 113% | 3,850 | 51% | 8,470 | 39% | 11,165 |
| Flushing local | 69 St | 74 St-Broadway | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,343 | 113% | 3,850 | 51% | 8,470 | 39% | 11,165 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,619 | 112% | 5,000 | 51% | 11,000 | 39% | 14,500 |
| 8 Av local | 81 St | 72 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,331 | 134% | 2,489 | 51% | 6,563 | 37% | 9,052 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,641 | 132% | 2,750 | 50% | 7,250 | 36% | 10,125 |
| Lexington Av local | Grand Central-42 St | 33 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,523 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| Canarsie | 14 St-Union Sq | 3 Av | 11:00 PM to 12:00 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 5,231 | 132% | 3,960 | 50% | 10,440 | 37% | 14,148 |
| Broadway-7 Av express | 72 St | 96 St | 10:15 PM to 11:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 5,500 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 7,125 | 110% | 6,500 | 50% | 14,300 | 38% | 18,850 |
| Canarsie | 3 Av | 1 Av | 11:00 PM to 12:00 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 5,170 | 131% | 3,960 | 50% | 10,440 | 37% | 14,148 |
| Lexington Av local | 33 St | 28 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,445 | 109% | 5,000 | 49% | 11,000 | 38% | 14,500 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,587 | 130% | 2,750 | 49% | 7,250 | 35% | 10,125 |
| Broadway local | 28 St | 23 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,036 | 111% | 6,350 | 49% | 14,250 | 37% | 18,885 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,429 | 109% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,522 | 96% | 5,760 | 49% | 11,200 | 38% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,566 | 130% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,558 | 108% | 7,000 | 49% | 15,400 | 37% | 20,300 |
| Broadway local | 14 St-Union Sq | 23 St | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,945 | 109% | 6,350 | 49% | 14,250 | 37% | 18,885 |
| Broadway local | 23 St | 14 St-Union Sq | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,625 | 108% | 7,070 | 49% | 15,650 | 37% | 20,697 |
| Lexington Av local | Bleecker St | Astor Pl | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,359 | 107% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Lexington Av local | 28 St | 23 St-Baruch College | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,356 | 107% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 6:30 PM to 7:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,406 | 95% | 3,600 | 49% | 7,000 | 38% | 9,060 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,385 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,500 | 127% | 2,750 | 48% | 7,250 | 35% | 10,125 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,166 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,371 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,488 | 127% | 2,750 | 48% | 7,250 | 34% | 10,125 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,277 | 106% | 5,000 | 48% | 11,000 | 36% | 14,500 |
| Canarsie | 1 Av | Bedford Av | 11:15 PM to 12:15 AM | 8 ![L](/src/mta_od_data/bullets/L.svg) | 8.0 | 4,439 | 126% | 3,520 | 48% | 9,280 | 35% | 12,576 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,444 | 125% | 2,750 | 47% | 7,250 | 34% | 10,125 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 4,124 | 125% | 3,300 | 47% | 8,700 | 34% | 12,150 |
| 8 Av express | Canal St | Chambers St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,432 | 125% | 2,750 | 47% | 7,250 | 34% | 10,125 |
| Lexington Av local | Grand Central-42 St | 51 St | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,203 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,739 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Lexington Av local | 33 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,201 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,408 | 124% | 2,750 | 47% | 7,250 | 34% | 10,125 |
| Lexington Av local | 51 St | Grand Central-42 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,146 | 103% | 5,000 | 47% | 11,000 | 35% | 14,500 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:30 AM to 10:30 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 6,218 | 103% | 6,050 | 47% | 13,310 | 35% | 17,545 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,135 | 103% | 5,000 | 47% | 11,000 | 35% | 14,500 |
| 53 St | 5 Av/53 St | 7 Av | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,379 | 123% | 2,750 | 47% | 7,250 | 34% | 9,825 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,087 | 102% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,073 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,445 | 101% | 4,400 | 46% | 9,680 | 35% | 12,760 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 6,339 | 121% | 5,239 | 46% | 13,813 | 34% | 18,877 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 10:00 PM to 11:00 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,885 | 101% | 3,850 | 46% | 8,470 | 35% | 11,165 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,311 | 120% | 2,750 | 46% | 7,250 | 33% | 10,125 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,020 | 100% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 3:45 PM to 4:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,190 | 89% | 3,600 | 46% | 7,000 | 35% | 9,060 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,296 | 120% | 2,750 | 45% | 7,250 | 34% | 9,825 |
| Broadway-7 Av local | 72 St | 79 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,998 | 100% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,086 | 88% | 5,760 | 45% | 11,200 | 35% | 14,496 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,988 | 100% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,284 | 119% | 2,750 | 45% | 7,250 | 32% | 10,125 |
| Broadway local | 49 St | Times Sq-42 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,426 | 101% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| Lexington Av local | 23 St-Baruch College | 28 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,936 | 99% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 10:00 PM to 11:00 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,795 | 99% | 3,850 | 45% | 8,470 | 34% | 11,165 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 3:45 PM to 4:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,875 | 117% | 3,300 | 45% | 8,700 | 32% | 12,150 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,970 | 86% | 5,760 | 44% | 11,200 | 34% | 14,496 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,105 | 86% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,964 | 86% | 5,760 | 44% | 11,200 | 34% | 14,496 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,288 | 97% | 4,400 | 44% | 9,680 | 34% | 12,760 |
| Broadway-7 Av local | 23 St | 28 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,841 | 97% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:00 AM to 11:00 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,313 | 97% | 5,500 | 44% | 12,100 | 33% | 15,950 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,073 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,799 | 96% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 11:15 PM to 12:15 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 2,396 | 96% | 2,500 | 44% | 5,500 | 33% | 7,250 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 3,046 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,198 | 98% | 6,350 | 43% | 14,250 | 33% | 18,885 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,043 | 85% | 3,600 | 43% | 7,000 | 34% | 9,060 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 11:00 PM to 12:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 2,390 | 96% | 2,500 | 43% | 5,500 | 33% | 7,250 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,750 | 114% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| Queens Blvd local | 36 St | Steinway St | 10:45 PM to 11:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 5,613 | 113% | 4,950 | 43% | 13,050 | 32% | 17,685 |
| Broadway-7 Av express | 14 St | Chambers St | 11:45 PM to 12:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,417 | 94% | 1,500 | 43% | 3,300 | 33% | 4,350 |
| Broadway-7 Av express | Chambers St | 14 St | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,584 | 94% | 7,000 | 43% | 15,400 | 32% | 20,300 |
| Flushing local | 111 St | 103 St-Corona Plaza | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,133 | 94% | 4,400 | 43% | 9,680 | 32% | 12,760 |
| 8 Av local | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,889 | 112% | 5,239 | 43% | 13,813 | 31% | 18,877 |
| Jamaica local | Marcy Av | Hewes St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,976 | 112% | 1,760 | 43% | 4,640 | 31% | 6,288 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 11:45 PM to 12:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,405 | 94% | 1,500 | 43% | 3,300 | 32% | 4,350 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,083 | 93% | 4,400 | 42% | 9,680 | 32% | 12,760 |
| Lexington Av express | 125 St | 86 St | 5:00 AM to 6:00 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 463 | 93% | 500 | 42% | 1,100 | 32% | 1,450 |
| Canarsie | Bedford Av | Lorimer St | 11:15 PM to 12:15 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 4,391 | 111% | 3,960 | 42% | 10,440 | 31% | 14,148 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Lexington Av express | 59 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,453 | 92% | 7,000 | 42% | 15,400 | 32% | 20,300 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 3:00 PM to 4:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,099 | 81% | 5,040 | 42% | 9,800 | 32% | 12,684 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,091 | 81% | 5,040 | 42% | 9,800 | 32% | 12,684 |
| Lexington Av local | 51 St | 59 St | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,564 | 91% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,000 | 109% | 2,750 | 41% | 7,250 | 31% | 9,825 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,273 | 91% | 2,500 | 41% | 5,500 | 31% | 7,250 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 5:15 AM to 6:15 AM | 4 ![7](/src/mta_od_data/bullets/7.svg) | 4.0 | 2,000 | 91% | 2,200 | 41% | 4,840 | 31% | 6,380 |
| Crosstown | Fulton St | Clinton-Washington Avs | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,797 | 109% | 1,650 | 41% | 4,350 | 30% | 6,075 |
| Jamaica local | Hewes St | Lorimer St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,915 | 109% | 1,760 | 41% | 4,640 | 30% | 6,288 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 6:45 PM to 7:45 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,795 | 109% | 1,650 | 41% | 4,350 | 30% | 6,075 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,524 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Queens Blvd local | Steinway St | 46 St | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 5,362 | 108% | 4,950 | 41% | 13,050 | 30% | 17,685 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,474 | 80% | 9,360 | 41% | 18,200 | 32% | 23,556 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 1:15 PM to 2:15 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 5,459 | 90% | 6,050 | 41% | 13,310 | 31% | 17,545 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 5:00 AM to 6:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,353 | 90% | 1,500 | 41% | 3,300 | 31% | 4,350 |
| 8 Av local | 23 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,659 | 108% | 5,239 | 41% | 13,813 | 30% | 18,877 |
| Broadway-7 Av local | 18 St | 23 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,506 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,499 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,958 | 108% | 2,750 | 41% | 7,250 | 29% | 10,125 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,995 | 79% | 5,040 | 41% | 9,800 | 31% | 12,684 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 5:00 AM to 6:00 AM | 4 ![7](/src/mta_od_data/bullets/7.svg) | 4.0 | 1,973 | 90% | 2,200 | 41% | 4,840 | 31% | 6,380 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,952 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 9:00 AM to 10:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 3,417 | 79% | 4,320 | 41% | 8,400 | 31% | 10,872 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,949 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| Broadway local | Times Sq-42 St | 49 St | 6:45 PM to 7:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,794 | 91% | 6,350 | 41% | 14,250 | 31% | 18,885 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,834 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 5:00 AM to 6:00 AM | 4 ![7](/src/mta_od_data/bullets/7.svg) | 4.0 | 1,958 | 89% | 2,200 | 40% | 4,840 | 31% | 6,380 |
| Culver local | Bergen St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,932 | 107% | 2,750 | 40% | 7,250 | 30% | 9,825 |
| 8 Av local | 14 St | 23 St | 7:00 PM to 8:00 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 6,110 | 106% | 5,737 | 40% | 15,126 | 30% | 20,688 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,579 | 106% | 5,239 | 40% | 13,813 | 30% | 18,877 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,827 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,512 | 78% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,430 | 89% | 5,000 | 40% | 11,000 | 31% | 14,500 |
| Queens Blvd local | 46 St | Northern Blvd | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,830 | 106% | 5,500 | 40% | 14,500 | 30% | 19,650 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,909 | 106% | 2,750 | 40% | 7,250 | 29% | 10,125 |
| Jamaica local | Lorimer St | Flushing Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,856 | 105% | 1,760 | 40% | 4,640 | 30% | 6,288 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,800 | 78% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 11:45 PM to 12:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,319 | 88% | 1,500 | 40% | 3,300 | 30% | 4,350 |
| Lexington Av local | 59 St | 51 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,396 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,194 | 88% | 2,500 | 40% | 5,500 | 30% | 7,250 |
| Broadway-7 Av local | 79 St | 86 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,381 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| 8 Av local | 72 St | 81 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,884 | 105% | 2,750 | 40% | 7,250 | 28% | 10,125 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 5:00 AM to 6:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,312 | 87% | 1,500 | 40% | 3,300 | 30% | 4,350 |
| Crosstown | Clinton-Washington Avs | Classon Av | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,725 | 105% | 1,650 | 40% | 4,350 | 28% | 6,075 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,647 | 89% | 6,350 | 40% | 14,250 | 30% | 18,885 |
| Broadway-7 Av local | 14 St | 18 St | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,356 | 87% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,658 | 87% | 6,500 | 40% | 14,300 | 30% | 18,850 |
| Lexington Av express | Grand Central-42 St | 59 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,091 | 87% | 7,000 | 40% | 15,400 | 30% | 20,300 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,874 | 77% | 5,040 | 40% | 9,800 | 31% | 12,684 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 5:00 AM to 6:00 AM | 4 ![7](/src/mta_od_data/bullets/7.svg) | 4.0 | 1,911 | 87% | 2,200 | 39% | 4,840 | 30% | 6,380 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 9:45 AM to 10:45 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,775 | 87% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,333 | 87% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 2:00 PM to 3:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,756 | 77% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Queens Blvd local | Northern Blvd | 65 St | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,707 | 104% | 5,500 | 39% | 14,500 | 29% | 19,650 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 9:45 AM to 10:45 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,742 | 86% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| Fulton St local | Franklin Av | Nostrand Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,837 | 103% | 2,750 | 39% | 7,250 | 28% | 10,125 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,405 | 103% | 3,300 | 39% | 8,700 | 28% | 12,150 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 9:45 AM to 10:45 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,734 | 86% | 5,500 | 39% | 12,100 | 30% | 15,950 |
| Broadway-7 Av express | 96 St | 72 St | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,565 | 86% | 6,500 | 39% | 14,300 | 30% | 18,850 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,354 | 76% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,816 | 102% | 2,750 | 39% | 7,250 | 29% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 5:00 AM to 6:00 AM | 4 ![7](/src/mta_od_data/bullets/7.svg) | 4.0 | 1,875 | 85% | 2,200 | 39% | 4,840 | 29% | 6,380 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,611 | 102% | 5,500 | 39% | 14,500 | 29% | 19,650 |
| Broadway express | Canal St | 14 St-Union Sq | 2:15 PM to 3:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,788 | 75% | 5,040 | 39% | 9,800 | 30% | 12,684 |
| Broadway-7 Av local | 79 St | 72 St | 6:00 PM to 7:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,213 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,204 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Flushing local | Mets-Willets Point | 111 St | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,697 | 84% | 4,400 | 38% | 9,680 | 29% | 12,760 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,767 | 101% | 2,750 | 38% | 7,250 | 28% | 9,825 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,918 | 84% | 8,250 | 38% | 18,150 | 29% | 23,925 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 3,188 | 74% | 4,320 | 38% | 8,400 | 29% | 10,872 |
| Broadway local | Prince St | 8 St-NYU | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,406 | 85% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,161 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Jamaica local | Flushing Av | Myrtle Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,753 | 100% | 1,760 | 38% | 4,640 | 28% | 6,288 |
| 8 Av local | 81 St | 86 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,732 | 99% | 2,750 | 38% | 7,250 | 27% | 10,125 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:45 AM to 10:45 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,788 | 73% | 7,920 | 38% | 15,400 | 29% | 19,932 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,630 | 99% | 1,650 | 37% | 4,350 | 27% | 6,075 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:45 PM to 6:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,417 | 98% | 5,500 | 37% | 14,500 | 28% | 19,650 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,708 | 98% | 2,750 | 37% | 7,250 | 28% | 9,825 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 1:30 PM to 2:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,612 | 73% | 3,600 | 37% | 7,000 | 29% | 9,060 |
| Crosstown | Metropolitan Av | Nassau Av | 11:00 PM to 12:00 AM | 4 ![G](/src/mta_od_data/bullets/G.svg) | 4.0 | 1,070 | 97% | 1,100 | 37% | 2,900 | 26% | 4,050 |
| Crosstown | Broadway | Metropolitan Av | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,605 | 97% | 1,650 | 37% | 4,350 | 26% | 6,075 |
| Lexington Av express | 86 St | 59 St | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,275 | 81% | 6,500 | 37% | 14,300 | 28% | 18,850 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,575 | 72% | 3,600 | 37% | 7,000 | 28% | 9,060 |
| 53 St | 7 Av | 50 St | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,663 | 97% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,651 | 81% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Canarsie | 1 Av | 3 Av | 11:30 AM to 12:30 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,530 | 97% | 5,720 | 37% | 15,080 | 27% | 20,436 |
| 8 Av local | 34 St-Penn Station | 23 St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,777 | 97% | 4,950 | 37% | 13,050 | 27% | 17,985 |
| Canarsie | Lorimer St | Graham Av | 11:00 PM to 12:00 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 3,821 | 96% | 3,960 | 37% | 10,440 | 27% | 14,148 |
| Canarsie | 6 Av | 14 St-Union Sq | 11:00 PM to 12:00 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 3,819 | 96% | 3,960 | 37% | 10,440 | 27% | 14,148 |
| Flushing local | 69 St | 61 St-Woodside | 5:00 AM to 6:00 AM | 4 ![7](/src/mta_od_data/bullets/7.svg) | 4.0 | 1,768 | 80% | 2,200 | 37% | 4,840 | 28% | 6,380 |
| 8 Av local | Canal St | Chambers St | 5:30 PM to 6:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,397 | 96% | 2,489 | 37% | 6,563 | 26% | 9,052 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,177 | 96% | 3,300 | 37% | 8,700 | 26% | 12,150 |
| Canarsie | 3 Av | 14 St-Union Sq | 11:15 PM to 12:15 AM | 7 ![L](/src/mta_od_data/bullets/L.svg) | 7.0 | 2,958 | 96% | 3,080 | 36% | 8,120 | 27% | 11,004 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 3,058 | 71% | 4,320 | 36% | 8,400 | 28% | 10,872 |
| Broadway local | 57 St-7 Av | 49 St | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,185 | 82% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Flushing local | 74 St-Broadway | 69 St | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,520 | 80% | 4,400 | 36% | 9,680 | 28% | 12,760 |
| Lexington Av local | 77 St | 68 St-Hunter College | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,000 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Crosstown | Nassau Av | Metropolitan Av | 7:15 PM to 8:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,581 | 96% | 1,650 | 36% | 4,350 | 26% | 6,075 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,386 | 96% | 2,489 | 36% | 6,563 | 26% | 9,052 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,703 | 83% | 6,900 | 36% | 15,700 | 27% | 21,210 |
| Astoria | 36 Av | Broadway | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,541 | 71% | 3,600 | 36% | 7,000 | 28% | 9,060 |
| Broadway-7 Av local | 28 St | 23 St | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,988 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 11:15 PM to 12:15 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,992 | 80% | 2,500 | 36% | 5,500 | 27% | 7,250 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 2:45 PM to 3:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,175 | 80% | 6,500 | 36% | 14,300 | 27% | 18,850 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 2,026 | 70% | 2,880 | 36% | 5,600 | 28% | 7,248 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 5:00 AM to 6:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,193 | 80% | 1,500 | 36% | 3,300 | 27% | 4,350 |
| 4 Av local | Union St | 4 Av-9 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,619 | 95% | 2,750 | 36% | 7,250 | 27% | 9,825 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Crosstown | Nassau Av | Greenpoint Av | 11:00 PM to 12:00 AM | 4 ![G](/src/mta_od_data/bullets/G.svg) | 4.0 | 1,044 | 95% | 1,100 | 36% | 2,900 | 26% | 4,050 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,953 | 79% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,507 | 70% | 5,040 | 36% | 9,800 | 28% | 12,684 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:00 PM to 5:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 2,751 | 79% | 3,500 | 36% | 7,700 | 27% | 10,150 |
| 8 Av local | 86 St | 96 St | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,587 | 94% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,552 | 94% | 1,650 | 36% | 4,350 | 26% | 6,075 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,067 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Crosstown | Metropolitan Av | Broadway | 10:30 PM to 11:30 PM | 5 ![G](/src/mta_od_data/bullets/G.svg) | 5.0 | 1,289 | 94% | 1,375 | 36% | 3,625 | 25% | 5,062 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,090 | 94% | 3,300 | 36% | 8,700 | 25% | 12,150 |
| 4 Av express | 59 St | 36 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,484 | 69% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,948 | 78% | 2,500 | 35% | 5,500 | 27% | 7,250 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,470 | 69% | 5,040 | 35% | 9,800 | 27% | 12,684 |
| 4 Av express | 36 St | Atlantic Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,945 | 69% | 7,200 | 35% | 14,000 | 27% | 18,120 |
| 8 Av express | 125 St | 145 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,463 | 68% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,521 | 80% | 6,900 | 35% | 15,700 | 26% | 21,210 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,934 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| 8 Av local | 23 St | 14 St | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,092 | 93% | 5,500 | 35% | 14,500 | 26% | 19,950 |
| Crosstown | Flushing Av | Broadway | 6:45 PM to 7:45 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,527 | 93% | 1,650 | 35% | 4,350 | 25% | 6,075 |
| Concourse local | 145 St | 155 St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,454 | 68% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| Broadway-7 Av local | 86 St | 96 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,848 | 77% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,339 | 92% | 5,789 | 35% | 15,263 | 25% | 21,202 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 10:30 PM to 11:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 1,521 | 92% | 1,650 | 35% | 4,350 | 25% | 6,075 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,991 | 77% | 6,500 | 35% | 14,300 | 26% | 18,850 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 6:45 PM to 7:45 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,517 | 92% | 1,650 | 35% | 4,350 | 25% | 6,075 |
| Lexington Av local | Astor Pl | Bleecker St | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,835 | 77% | 5,000 | 35% | 11,000 | 26% | 14,500 |
| Canarsie | Graham Av | Grand St | 11:15 PM to 12:15 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 3,628 | 92% | 3,960 | 35% | 10,440 | 26% | 14,148 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,016 | 91% | 3,300 | 35% | 8,700 | 25% | 12,150 |
| 4 Av local | Prospect Av | 25 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,502 | 91% | 2,750 | 35% | 7,250 | 25% | 9,825 |
| Lexington Av local | 68 St-Hunter College | 77 St | 10:45 PM to 11:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,655 | 76% | 3,500 | 34% | 7,700 | 26% | 10,150 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,791 | 76% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,908 | 77% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Canarsie | Bedford Av | 1 Av | 11:15 AM to 12:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 5,593 | 91% | 6,160 | 34% | 16,240 | 25% | 22,008 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,408 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,892 | 76% | 2,500 | 34% | 5,500 | 26% | 7,250 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 11:15 AM to 12:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,256 | 91% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 2:30 PM to 3:30 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,567 | 75% | 6,050 | 34% | 13,310 | 26% | 17,545 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,768 | 75% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| 8 Av local | Chambers St | Canal St | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,239 | 90% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,249 | 75% | 7,000 | 34% | 15,400 | 26% | 20,300 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 2:45 PM to 3:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,822 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| 8 Av express | Chambers St | Canal St | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,943 | 89% | 3,300 | 34% | 8,700 | 24% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,720 | 74% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| 8 Av local | 96 St | 103 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,450 | 89% | 2,750 | 34% | 7,250 | 24% | 10,125 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 6:45 PM to 7:45 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 4,076 | 74% | 5,500 | 34% | 12,100 | 26% | 15,950 |
| Broadway-7 Av local | 23 St | 18 St | 6:15 PM to 7:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,701 | 74% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Crosstown | Broadway | Flushing Av | 11:30 PM to 12:30 AM | 5 ![G](/src/mta_od_data/bullets/G.svg) | 5.0 | 1,215 | 88% | 1,375 | 34% | 3,625 | 24% | 5,062 |
| Crosstown | Greenpoint Av | Nassau Av | 6:45 PM to 7:45 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,455 | 88% | 1,650 | 33% | 4,350 | 24% | 6,075 |
| 8 Av local | 86 St | 81 St | 6:00 PM to 7:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,194 | 88% | 2,489 | 33% | 6,563 | 24% | 9,052 |
| Canarsie | Grand St | Montrose Av | 12:15 AM to 1:15 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 2,325 | 88% | 2,640 | 33% | 6,960 | 25% | 9,432 |
| Nostrand Av | President St | Sterling St | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,837 | 73% | 2,500 | 33% | 5,500 | 25% | 7,250 |
| 4 Av express | 36 St | 59 St | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,337 | 65% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| Astoria | Broadway | 36 Av | 1:15 PM to 2:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,337 | 65% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,084 | 88% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,401 | 87% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,400 | 87% | 2,750 | 33% | 7,250 | 24% | 10,125 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,636 | 73% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| Lexington Av local | Spring St | Bleecker St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,635 | 73% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| Broadway local | 49 St | 57 St-7 Av | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,702 | 74% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,307 | 64% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Concourse local | 155 St | 145 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,306 | 64% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Nassau St | Bowery | Delancey St-Essex St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,523 | 87% | 1,760 | 33% | 4,640 | 24% | 6,288 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,608 | 72% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| Fulton St express | Nostrand Av | Utica Av | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,849 | 86% | 3,300 | 33% | 8,700 | 23% | 12,150 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 11:30 PM to 12:30 AM | 5 ![G](/src/mta_od_data/bullets/G.svg) | 5.0 | 1,186 | 86% | 1,375 | 33% | 3,625 | 23% | 5,062 |
| Nassau St | Canal St | Bowery | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,519 | 86% | 1,760 | 33% | 4,640 | 24% | 6,288 |
| Broadway local | 8 St-NYU | Prince St | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,663 | 73% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Brighton local | Parkside Av | Church Av | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,204 | 64% | 5,040 | 33% | 9,800 | 25% | 12,684 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,569 | 63% | 7,200 | 33% | 14,000 | 25% | 18,120 |
| 4 Av local | 25 St | 36 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,366 | 86% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| 8 Av express | 125 St | 145 St | 6:15 PM to 7:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,831 | 86% | 3,300 | 33% | 8,700 | 23% | 12,150 |
| Broadway-7 Av local | 86 St | 79 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,580 | 72% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 5:15 PM to 6:15 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 5,903 | 72% | 8,250 | 33% | 18,150 | 25% | 23,925 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,276 | 63% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,489 | 86% | 5,239 | 32% | 13,813 | 24% | 18,877 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:00 PM to 5:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 2,492 | 71% | 3,500 | 32% | 7,700 | 25% | 10,150 |
| White Plains Rd local | Jackson Av | Prospect Av | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,779 | 71% | 2,500 | 32% | 5,500 | 25% | 7,250 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,807 | 63% | 2,880 | 32% | 5,600 | 25% | 7,248 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,257 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Lexington Av express | 86 St | 125 St | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,602 | 71% | 6,500 | 32% | 14,300 | 24% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,540 | 71% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| Crosstown | Greenpoint Av | 21 St | 11:00 PM to 12:00 AM | 4 ![G](/src/mta_od_data/bullets/G.svg) | 4.0 | 933 | 85% | 1,100 | 32% | 2,900 | 23% | 4,050 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,551 | 72% | 6,350 | 32% | 14,250 | 24% | 18,885 |
| 8 Av local | 103 St | 110 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,315 | 84% | 2,750 | 32% | 7,250 | 23% | 10,125 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,313 | 84% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| 4 Av local | Union St | Atlantic Av | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,308 | 84% | 2,750 | 32% | 7,250 | 23% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,496 | 70% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| Crosstown | 21 St | Greenpoint Av | 4:45 PM to 5:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,609 | 84% | 1,925 | 32% | 5,075 | 23% | 7,088 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,758 | 84% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 2:30 PM to 3:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,829 | 83% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 11:15 PM to 12:15 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,735 | 69% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| 8 Av express | 145 St | 125 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,208 | 61% | 3,600 | 32% | 7,000 | 24% | 9,060 |
| Broadway-7 Av local | 18 St | 14 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,469 | 69% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,039 | 69% | 1,500 | 31% | 3,300 | 24% | 4,350 |
| Canarsie | Montrose Av | Morgan Av | 12:15 AM to 1:15 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 2,188 | 83% | 2,640 | 31% | 6,960 | 23% | 9,432 |
| Sea Beach | 59 St | 8 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,198 | 61% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| 8 Av express | 145 St | 125 St | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,723 | 83% | 3,300 | 31% | 8,700 | 22% | 12,150 |
| Crosstown | 21 St | Court Sq | 11:15 PM to 12:15 AM | 4 ![G](/src/mta_od_data/bullets/G.svg) | 4.0 | 905 | 82% | 1,100 | 31% | 2,900 | 22% | 4,050 |
| Lexington Av local | 77 St | 86 St | 10:45 PM to 11:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,400 | 69% | 3,500 | 31% | 7,700 | 24% | 10,150 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 6:15 PM to 7:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,351 | 82% | 1,650 | 31% | 4,350 | 22% | 6,075 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,740 | 82% | 5,789 | 31% | 15,263 | 22% | 21,202 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,414 | 68% | 5,000 | 31% | 11,000 | 24% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,414 | 68% | 5,000 | 31% | 11,000 | 24% | 14,500 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 7:15 PM to 8:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 3,401 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Canarsie | Lorimer St | Bedford Av | 11:15 AM to 12:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 4,659 | 81% | 5,720 | 31% | 15,080 | 23% | 20,436 |
| Brighton local | Parkside Av | Prospect Park | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,588 | 60% | 4,320 | 31% | 8,400 | 24% | 10,872 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,144 | 60% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Canarsie | 14 St-Union Sq | 6 Av | 6:15 PM to 7:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,318 | 81% | 6,600 | 31% | 17,400 | 23% | 23,580 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 8:00 AM to 9:00 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 2,350 | 67% | 3,500 | 31% | 7,700 | 23% | 10,150 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,768 | 80% | 2,200 | 30% | 5,800 | 22% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,133 | 59% | 3,600 | 30% | 7,000 | 24% | 9,060 |
| Crosstown | Court Sq | 21 St | 10:30 PM to 11:30 PM | 5 ![G](/src/mta_od_data/bullets/G.svg) | 5.0 | 1,104 | 80% | 1,375 | 30% | 3,625 | 22% | 5,062 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,328 | 67% | 5,000 | 30% | 11,000 | 23% | 14,500 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,991 | 66% | 4,500 | 30% | 9,900 | 23% | 13,050 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,942 | 80% | 4,950 | 30% | 13,050 | 22% | 17,985 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,190 | 80% | 2,750 | 30% | 7,250 | 22% | 10,125 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,376 | 80% | 5,500 | 30% | 14,500 | 22% | 19,650 |
| White Plains Rd local | Prospect Av | Jackson Av | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 994 | 66% | 1,500 | 30% | 3,300 | 23% | 4,350 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,976 | 79% | 2,489 | 30% | 6,563 | 22% | 9,052 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 11:30 PM to 12:30 AM | 5 ![G](/src/mta_od_data/bullets/G.svg) | 5.0 | 1,091 | 79% | 1,375 | 30% | 3,625 | 22% | 5,062 |
| Crosstown | Clinton-Washington Avs | Fulton St | 4:30 PM to 5:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,527 | 79% | 1,925 | 30% | 5,075 | 22% | 7,088 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,628 | 66% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,622 | 66% | 5,500 | 30% | 12,100 | 23% | 15,950 |
| Culver local | Bergen St | Carroll St | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,906 | 79% | 4,950 | 30% | 13,050 | 22% | 17,925 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,093 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| White Plains Rd local | Prospect Av | Intervale Av | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,640 | 66% | 2,500 | 30% | 5,500 | 23% | 7,250 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,950 | 66% | 4,500 | 30% | 9,900 | 23% | 13,050 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,314 | 78% | 5,500 | 30% | 14,500 | 22% | 19,650 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,081 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Queens Blvd local | 36 St | Queens Plaza | 9:45 AM to 10:45 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,142 | 78% | 2,750 | 30% | 7,250 | 22% | 9,825 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 7:15 PM to 8:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,562 | 65% | 5,500 | 29% | 12,100 | 22% | 15,950 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 4 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,238 | 65% | 5,000 | 29% | 11,000 | 22% | 14,500 |
| Crosstown | Classon Av | Clinton-Washington Avs | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,707 | 78% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| 4 Av local | 36 St | 45 St | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,132 | 78% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,249 | 77% | 5,500 | 29% | 14,500 | 22% | 19,650 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,050 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Fulton St express | Utica Av | Nostrand Av | 8:15 AM to 9:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,546 | 77% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Canarsie | Morgan Av | Jefferson St | 12:15 AM to 1:15 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 2,035 | 77% | 2,640 | 29% | 6,960 | 22% | 9,432 |
| Fulton St express | Utica Av | Broadway Junction | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,544 | 77% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,045 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Queens Blvd local | Steinway St | 36 St | 9:45 AM to 10:45 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,112 | 77% | 2,750 | 29% | 7,250 | 21% | 9,825 |
| Nostrand Av | Sterling St | Winthrop St | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,597 | 64% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,472 | 76% | 1,925 | 29% | 5,075 | 21% | 7,088 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,547 | 64% | 4,000 | 29% | 8,800 | 22% | 11,600 |
| Fulton St local | Nostrand Av | Franklin Av | 1:30 PM to 2:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,897 | 76% | 2,489 | 29% | 6,563 | 21% | 9,052 |
| Lexington Av express | 125 St | 86 St | 5:15 AM to 6:15 AM | 2 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 3.0 | 953 | 64% | 1,500 | 29% | 3,300 | 22% | 4,350 |
| Culver local | Carroll St | Bergen St | 6:15 PM to 7:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,348 | 76% | 4,400 | 29% | 11,600 | 21% | 15,900 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 7:15 PM to 8:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,486 | 63% | 5,500 | 29% | 12,100 | 22% | 15,950 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 7:15 PM to 8:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,483 | 63% | 5,500 | 29% | 12,100 | 22% | 15,950 |
| Brighton local | Church Av | Parkside Av | 9:00 AM to 10:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,417 | 56% | 4,320 | 29% | 8,400 | 22% | 10,872 |
| 8 Av express | 145 St | 168 St | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,501 | 76% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| White Plains Rd local | Intervale Av | Simpson St | 11:45 PM to 12:45 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,580 | 63% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 11:30 PM to 12:30 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,570 | 63% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,060 | 75% | 2,750 | 28% | 7,250 | 20% | 10,125 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,438 | 63% | 5,500 | 28% | 12,100 | 22% | 15,950 |
| 8 Av local | Spring St | Canal St | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,691 | 75% | 4,950 | 28% | 13,050 | 21% | 17,985 |
| Eastern Pkwy local | Hoyt St | Nevins St | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,421 | 62% | 5,500 | 28% | 12,100 | 21% | 15,950 |
| 8 Av local | 96 St | 86 St | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,855 | 75% | 2,489 | 28% | 6,563 | 20% | 9,052 |
| Lexington Av local | 86 St | 96 St | 11:00 PM to 12:00 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,175 | 62% | 3,500 | 28% | 7,700 | 21% | 10,150 |
| White Plains Rd local | Intervale Av | Prospect Av | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 928 | 62% | 1,500 | 28% | 3,300 | 21% | 4,350 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,030 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| Concourse local | 167 St | 170 St | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,959 | 54% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| 4 Av local | 4 Av-9 St | Union St | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,029 | 74% | 2,750 | 28% | 7,250 | 21% | 9,825 |
| Brighton local | Church Av | Beverley Rd | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,122 | 54% | 5,760 | 28% | 11,200 | 22% | 14,496 |
| Eastern Pkwy express | Borough Hall | Nevins St | 11:30 PM to 12:30 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,531 | 61% | 2,500 | 28% | 5,500 | 21% | 7,250 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 8:15 AM to 9:15 AM | 6 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 4,441 | 73% | 6,050 | 28% | 15,950 | 21% | 21,615 |
| Broadway-7 Av local | 96 St | 86 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,057 | 61% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 3,970 | 61% | 6,500 | 28% | 14,300 | 21% | 18,850 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,833 | 73% | 5,239 | 28% | 13,813 | 20% | 18,877 |
| Astoria | Broadway | 30 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,939 | 54% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| 4 Av local | Prospect Av | 4 Av-9 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,008 | 73% | 2,750 | 28% | 7,250 | 20% | 9,825 |
| Flushing local | 103 St-Corona Plaza | 111 St | 5:30 PM to 6:30 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 5,023 | 61% | 8,250 | 28% | 18,150 | 21% | 23,925 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,333 | 61% | 5,500 | 28% | 12,100 | 21% | 15,950 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,722 | 60% | 4,500 | 27% | 9,900 | 21% | 13,050 |
| Canarsie | Graham Av | Lorimer St | 11:15 AM to 12:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 4,108 | 72% | 5,720 | 27% | 15,080 | 20% | 20,436 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,396 | 60% | 4,000 | 27% | 8,800 | 21% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,902 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Fulton St express | Broadway Junction | Utica Av | 8:00 AM to 9:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,361 | 72% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 8:00 AM to 9:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,934 | 72% | 5,500 | 27% | 14,500 | 20% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,960 | 71% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:30 AM to 8:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,378 | 59% | 4,000 | 27% | 8,800 | 21% | 11,600 |
| White Plains Rd local | Simpson St | Intervale Av | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 890 | 59% | 1,500 | 27% | 3,300 | 20% | 4,350 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,888 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Queens Blvd local | 46 St | Steinway St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,952 | 71% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| Broadway-7 Av local | Canal St | Houston St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,956 | 59% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| Lexington Av local | 103 St | 96 St | 5:15 AM to 6:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,773 | 59% | 3,000 | 27% | 6,600 | 20% | 8,700 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,879 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Lexington Av local | 96 St | 86 St | 5:15 AM to 6:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,769 | 59% | 3,000 | 27% | 6,600 | 20% | 8,700 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,944 | 71% | 2,750 | 27% | 7,250 | 20% | 9,825 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,942 | 71% | 2,750 | 27% | 7,250 | 19% | 10,125 |
| 8 Av express | 168 St | 145 St | 3:00 PM to 4:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,317 | 70% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| Canarsie | Jefferson St | DeKalb Av | 1:00 AM to 2:00 AM | 5 ![L](/src/mta_od_data/bullets/L.svg) | 5.0 | 1,533 | 70% | 2,200 | 26% | 5,800 | 20% | 7,860 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,825 | 70% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| SAS Phase 1 | 86 St | 72 St | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,945 | 51% | 5,760 | 26% | 11,200 | 20% | 14,496 |
| Culver local | Carroll St | Smith-9 Sts | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,430 | 69% | 4,950 | 26% | 13,050 | 19% | 17,925 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 1:00 PM to 2:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,023 | 58% | 3,500 | 26% | 7,700 | 20% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:45 PM to 6:45 PM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,471 | 51% | 2,880 | 26% | 5,600 | 20% | 7,248 |
| Lexington Av local | 110 St | 103 St | 5:15 AM to 6:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,734 | 58% | 3,000 | 26% | 6,600 | 20% | 8,700 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,520 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,877 | 58% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| Jerome Av local | 167 St | 170 St | 4:30 PM to 5:30 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 2,006 | 57% | 3,500 | 26% | 7,700 | 20% | 10,150 |
| Brighton local | Beverley Rd | Cortelyou Rd | 6:15 PM to 7:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,546 | 51% | 5,040 | 26% | 9,800 | 20% | 12,684 |
| Lexington Av local | 86 St | 77 St | 8:45 AM to 9:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,000 | 57% | 3,500 | 26% | 7,700 | 20% | 10,150 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,815 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Broadway local | Canal St | Prince St | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,875 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Lexington Av local | 116 St | 110 St | 5:15 AM to 6:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,706 | 57% | 3,000 | 26% | 6,600 | 20% | 8,700 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,807 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Canarsie | Grand St | Graham Av | 11:15 AM to 12:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 4,191 | 68% | 6,160 | 26% | 16,240 | 19% | 22,008 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,867 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 11:30 PM to 12:30 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,549 | 57% | 4,500 | 26% | 9,900 | 20% | 13,050 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,830 | 57% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| 4 Av local | 25 St | Prospect Av | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,861 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,815 | 56% | 5,000 | 26% | 11,000 | 19% | 14,500 |
| 4 Av local | 45 St | 53 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,845 | 67% | 2,750 | 25% | 7,250 | 19% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,781 | 49% | 3,600 | 25% | 7,000 | 20% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,844 | 67% | 2,750 | 25% | 7,250 | 19% | 9,825 |
| Culver local | Smith-9 Sts | Carroll St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 3,135 | 67% | 4,675 | 25% | 12,325 | 19% | 16,912 |
| Lexington Av local | 125 St | 116 St | 5:15 AM to 6:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,677 | 56% | 3,000 | 25% | 6,600 | 19% | 8,700 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,234 | 56% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Concourse local | 170 St | 167 St | 7:30 AM to 8:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,770 | 49% | 3,600 | 25% | 7,000 | 20% | 9,060 |
| 4 Av local | 45 St | 36 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,833 | 67% | 2,750 | 25% | 7,250 | 19% | 9,825 |
| 8 Av local | 103 St | 96 St | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,656 | 67% | 2,489 | 25% | 6,563 | 18% | 9,052 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,760 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Nostrand Av | Sterling St | President St | 1:00 PM to 2:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,933 | 55% | 3,500 | 25% | 7,700 | 19% | 10,150 |
| Canarsie | Montrose Av | Grand St | 8:15 AM to 9:15 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 2,913 | 66% | 4,400 | 25% | 11,600 | 19% | 15,720 |
| 8 Av local | 125 St | 135 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,817 | 66% | 2,750 | 25% | 7,250 | 18% | 10,125 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,817 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Astoria | 30 Av | Broadway | 2:00 PM to 3:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,753 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 3:00 PM to 4:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,579 | 55% | 6,500 | 25% | 14,300 | 19% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,751 | 49% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Fulton St local | Utica Av | Ralph Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,809 | 66% | 2,750 | 25% | 7,250 | 18% | 10,125 |
| Nassau St | Delancey St-Essex St | Bowery | 7:45 PM to 8:45 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,444 | 66% | 2,200 | 25% | 5,800 | 18% | 7,860 |
| Brighton local | Beverley Rd | Church Av | 9:00 AM to 10:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,091 | 48% | 4,320 | 25% | 8,400 | 19% | 10,872 |
| Nassau St | Bowery | Canal St | 7:45 PM to 8:45 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,443 | 66% | 2,200 | 25% | 5,800 | 18% | 7,860 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,735 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Broadway local | Prince St | Canal St | 3:30 PM to 4:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,796 | 65% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Lexington Av local | Bleecker St | Spring St | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,718 | 54% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,729 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 11:30 PM to 12:30 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,358 | 54% | 2,500 | 25% | 5,500 | 19% | 7,250 |
| White Plains Rd local | Simpson St | Freeman St | 11:45 PM to 12:45 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,357 | 54% | 2,500 | 25% | 5,500 | 19% | 7,250 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 1:45 PM to 2:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,896 | 54% | 3,500 | 25% | 7,700 | 19% | 10,150 |
| Concourse local | 170 St | 174-175 Sts | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,721 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Lexington Av local | 96 St | 103 St | 11:00 PM to 12:00 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,888 | 54% | 3,500 | 25% | 7,700 | 19% | 10,150 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 3:30 PM to 4:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,377 | 64% | 5,239 | 24% | 13,813 | 18% | 18,877 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 5:45 PM to 6:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,494 | 54% | 6,500 | 24% | 14,300 | 19% | 18,850 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,543 | 64% | 5,500 | 24% | 14,500 | 18% | 19,650 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 8:45 AM to 9:45 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,881 | 54% | 3,500 | 24% | 7,700 | 19% | 10,150 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 4:15 PM to 5:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 3,007 | 64% | 4,675 | 24% | 12,325 | 18% | 16,912 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 8:15 AM to 9:15 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,610 | 54% | 3,000 | 24% | 6,600 | 19% | 8,700 |
| 4 Av local | 36 St | 25 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,751 | 64% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| Canarsie | Morgan Av | Montrose Av | 7:45 AM to 8:45 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 2,791 | 63% | 4,400 | 24% | 11,600 | 18% | 15,720 |
| Queens Blvd local | Northern Blvd | 46 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,739 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,737 | 63% | 2,750 | 24% | 7,250 | 17% | 10,125 |
| Broadway local | Canal St | City Hall | 3:45 PM to 4:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,733 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 2:45 PM to 3:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,154 | 53% | 6,000 | 24% | 13,200 | 18% | 17,400 |
| White Plains Rd local | Freeman St | Simpson St | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 787 | 52% | 1,500 | 24% | 3,300 | 18% | 4,350 |
| Jerome Av local | 170 St | 167 St | 7:30 AM to 8:30 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,836 | 52% | 3,500 | 24% | 7,700 | 18% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,618 | 52% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,665 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,723 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,613 | 52% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| Broadway local | City Hall | Canal St | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,717 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Jerome Av local | 170 St | Mt Eden Av | 4:30 PM to 5:30 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,823 | 52% | 3,500 | 24% | 7,700 | 18% | 10,150 |
| Sea Beach | New Utrecht Av | 18 Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,653 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| Brighton local | Cortelyou Rd | Beverley Rd | 8:45 AM to 9:45 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,981 | 46% | 4,320 | 24% | 8,400 | 18% | 10,872 |
| Broadway-7 Av local | Franklin St | Canal St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,591 | 52% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,705 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,410 | 62% | 5,500 | 24% | 14,500 | 17% | 19,650 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 6:15 PM to 7:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,304 | 46% | 5,040 | 24% | 9,800 | 18% | 12,684 |
| Nostrand Av | Winthrop St | Church Av | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,285 | 51% | 2,500 | 23% | 5,500 | 18% | 7,250 |
| Canarsie | Jefferson St | Morgan Av | 7:45 AM to 8:45 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 2,433 | 61% | 3,960 | 23% | 10,440 | 17% | 14,148 |
| Lexington Av local | Canal St | Spring St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,557 | 51% | 5,000 | 23% | 11,000 | 18% | 14,500 |
| Concourse local | 174-175 Sts | Tremont Av | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,627 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Flushing local | 111 St | Mets-Willets Point | 1:15 PM to 2:15 PM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 2,812 | 51% | 5,500 | 23% | 12,100 | 18% | 15,950 |
| SAS Phase 1 | 72 St | 86 St | 3:45 PM to 4:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,274 | 45% | 5,040 | 23% | 9,800 | 18% | 12,684 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 1:30 PM to 2:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,522 | 61% | 2,489 | 23% | 6,563 | 17% | 9,052 |
| Jamaica local | Myrtle Av | Kosciuszko St | 11:15 PM to 12:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,343 | 61% | 2,200 | 23% | 5,800 | 17% | 7,860 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 3:00 PM to 4:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,299 | 51% | 6,500 | 23% | 14,300 | 18% | 18,850 |
| White Plains Rd local | Freeman St | 174 St | 11:45 PM to 12:45 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,265 | 51% | 2,500 | 23% | 5,500 | 17% | 7,250 |
| Fulton St local | Ralph Av | Rockaway Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,665 | 61% | 2,750 | 23% | 7,250 | 16% | 10,125 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,818 | 51% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| Queens Blvd local | 65 St | Northern Blvd | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,663 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,820 | 60% | 4,675 | 23% | 12,325 | 17% | 16,912 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 3:00 PM to 4:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,256 | 50% | 6,500 | 23% | 14,300 | 17% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,591 | 44% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,644 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 1:15 PM to 2:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,972 | 60% | 3,300 | 23% | 8,700 | 16% | 12,150 |
| Broadway local | City Hall | Cortlandt St | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,641 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,486 | 50% | 5,000 | 23% | 11,000 | 17% | 14,500 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 1:00 AM to 2:00 AM | 5 ![L](/src/mta_od_data/bullets/L.svg) | 5.0 | 1,306 | 59% | 2,200 | 23% | 5,800 | 17% | 7,860 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:30 PM to 10:30 PM | 6 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 6.0 | 891 | 50% | 1,800 | 23% | 3,960 | 17% | 5,220 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 8:00 AM to 9:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,263 | 59% | 5,500 | 23% | 14,500 | 17% | 19,650 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,976 | 49% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Canarsie | DeKalb Av | Jefferson St | 7:45 AM to 8:45 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 2,602 | 59% | 4,400 | 22% | 11,600 | 17% | 15,720 |
| 8 Av local | 110 St | 103 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,468 | 59% | 2,489 | 22% | 6,563 | 16% | 9,052 |
| Eastern Pkwy express | Nevins St | Borough Hall | 1:15 PM to 2:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,967 | 49% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,456 | 49% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,561 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,931 | 59% | 3,300 | 22% | 8,700 | 16% | 12,150 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 9:30 AM to 10:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,608 | 58% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Lexington Av local | 103 St | 110 St | 11:00 PM to 12:00 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,704 | 49% | 3,500 | 22% | 7,700 | 17% | 10,150 |
| Concourse local | 174-175 Sts | 170 St | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,549 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| White Plains Rd local | 174 St | Freeman St | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 728 | 49% | 1,500 | 22% | 3,300 | 17% | 4,350 |
| Nostrand Av | Winthrop St | Sterling St | 1:00 PM to 2:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,940 | 48% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,423 | 48% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| Jerome Av local | Mt Eden Av | 170 St | 7:30 AM to 8:30 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,683 | 48% | 3,500 | 22% | 7,700 | 17% | 10,150 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,827 | 42% | 4,320 | 22% | 8,400 | 17% | 10,872 |
| Broadway local | Cortlandt St | City Hall | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,572 | 57% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 5:00 PM to 6:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,193 | 48% | 2,500 | 22% | 5,500 | 16% | 7,250 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,077 | 47% | 6,500 | 22% | 14,300 | 16% | 18,850 |
| Broadway-7 Av local | Chambers St | Franklin St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,360 | 47% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,302 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,549 | 56% | 2,750 | 21% | 7,250 | 15% | 10,125 |
| 8 Av local | Canal St | Spring St | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,945 | 56% | 5,239 | 21% | 13,813 | 16% | 18,877 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,545 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,874 | 47% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Sea Beach | 18 Av | New Utrecht Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,491 | 41% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Broadway local | Cortlandt St | Rector St | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,535 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 2,763 | 56% | 4,950 | 21% | 13,050 | 16% | 17,685 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 5:45 PM to 6:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,024 | 47% | 6,500 | 21% | 14,300 | 16% | 18,850 |
| 4 Av local | 53 St | 59 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,529 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| 4 Av local | 53 St | 45 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,527 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Fulton St express | Euclid Av | Broadway Junction | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,815 | 55% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 905 | 55% | 1,650 | 21% | 4,350 | 15% | 6,075 |
| Eastern Pkwy local | Nevins St | Hoyt St | 3:00 PM to 4:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 2,961 | 46% | 6,500 | 21% | 14,300 | 16% | 18,850 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 434 | 40% | 1,080 | 21% | 2,100 | 16% | 2,718 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,445 | 40% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,136 | 45% | 2,500 | 21% | 5,500 | 16% | 7,250 |
| Sea Beach | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,444 | 40% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Fulton St express | Broadway Junction | Euclid Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,789 | 54% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,491 | 54% | 2,750 | 21% | 7,250 | 15% | 10,125 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,806 | 45% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 7:00 PM to 8:00 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 1,125 | 45% | 2,500 | 20% | 5,500 | 16% | 7,250 |
| Jerome Av local | 176 St | Mt Eden Av | 7:30 AM to 8:30 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,575 | 45% | 3,500 | 20% | 7,700 | 16% | 10,150 |
| Brighton local | Newkirk Plaza | Avenue H | 6:15 PM to 7:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,003 | 40% | 5,040 | 20% | 9,800 | 16% | 12,684 |
| Nassau St | Canal St | Chambers St | 8:00 PM to 9:00 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,184 | 54% | 2,200 | 20% | 5,800 | 15% | 7,860 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 672 | 45% | 1,500 | 20% | 3,300 | 15% | 4,350 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 9:30 PM to 10:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 1,968 | 45% | 4,400 | 20% | 9,680 | 15% | 12,760 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,129 | 45% | 7,000 | 20% | 15,400 | 15% | 20,300 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 223 | 45% | 500 | 20% | 1,100 | 15% | 1,450 |
| Fulton St local | Broadway Junction | Rockaway Av | 5:00 AM to 6:00 AM | 2 ![A](/src/mta_od_data/bullets/A.svg) | 2.0 | 588 | 53% | 1,100 | 20% | 2,900 | 15% | 4,050 |
| Concourse local | Tremont Av | 174-175 Sts | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,417 | 39% | 3,600 | 20% | 7,000 | 16% | 9,060 |
| Canarsie | 8 Av | 6 Av | 5:45 PM to 6:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,516 | 53% | 6,600 | 20% | 17,400 | 15% | 23,580 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 662 | 44% | 1,500 | 20% | 3,300 | 15% | 4,350 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,454 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,903 | 53% | 5,500 | 20% | 14,500 | 15% | 19,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 925 | 53% | 1,760 | 20% | 4,640 | 15% | 6,288 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,183 | 44% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| Jamaica local | Kosciuszko St | Gates Av | 11:15 PM to 12:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,150 | 52% | 2,200 | 20% | 5,800 | 15% | 7,860 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 7:45 AM to 8:45 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 2,289 | 52% | 4,400 | 20% | 11,600 | 15% | 15,720 |
| Brighton local | Avenue H | Avenue J | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,209 | 38% | 5,760 | 20% | 11,200 | 15% | 14,496 |
| Broadway local | Rector St | Whitehall St-South Ferry | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,422 | 52% | 2,750 | 20% | 7,250 | 14% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,152 | 43% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| Culver local | 7 Av | 4 Av-9 St | 6:00 PM to 7:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 6 ![G](/src/mta_od_data/bullets/G.svg) | 12.0 | 2,536 | 51% | 4,950 | 19% | 13,050 | 14% | 17,865 |
| Fulton St local | Ralph Av | Utica Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 845 | 51% | 1,650 | 19% | 4,350 | 14% | 6,075 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 3:00 PM to 4:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 2,561 | 43% | 6,000 | 19% | 13,200 | 15% | 17,400 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 2,773 | 43% | 6,500 | 19% | 14,300 | 15% | 18,850 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 406 | 38% | 1,080 | 19% | 2,100 | 15% | 2,718 |
| Lexington Av local | 110 St | 116 St | 11:00 PM to 12:00 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,486 | 42% | 3,500 | 19% | 7,700 | 15% | 10,150 |
| Brighton local | Avenue H | Newkirk Plaza | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,616 | 37% | 4,320 | 19% | 8,400 | 15% | 10,872 |
| Broadway local | Rector St | Cortlandt St | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,393 | 51% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,097 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Concourse local | Tremont Av | 182-183 Sts | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,332 | 37% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,376 | 50% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,087 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:15 AM to 6:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 829 | 41% | 2,000 | 19% | 4,400 | 14% | 5,800 |
| Broadway-7 Av local | Houston St | Canal St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,066 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Fulton St local | Rockaway Av | Ralph Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 813 | 49% | 1,650 | 19% | 4,350 | 13% | 6,075 |
| Brighton local | Avenue J | Avenue M | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,832 | 36% | 5,040 | 19% | 9,800 | 14% | 12,684 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 11:45 PM to 12:45 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,027 | 41% | 2,500 | 19% | 5,500 | 14% | 7,250 |
| Nassau St | Chambers St | Canal St | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 865 | 49% | 1,760 | 19% | 4,640 | 14% | 6,288 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 5:15 AM to 6:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 615 | 41% | 1,500 | 19% | 3,300 | 14% | 4,350 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 7:00 PM to 8:00 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 1,024 | 41% | 2,500 | 19% | 5,500 | 14% | 7,250 |
| Brighton local | Avenue J | Avenue H | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,562 | 36% | 4,320 | 19% | 8,400 | 14% | 10,872 |
| Culver local | 4 Av-9 St | 7 Av | 4:45 PM to 5:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,279 | 49% | 4,675 | 18% | 12,325 | 13% | 16,912 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 7:15 AM to 8:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,341 | 49% | 2,750 | 18% | 7,250 | 14% | 9,825 |
| Astoria | 30 Av | Astoria Blvd | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,293 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Sea Beach | 20 Av | 18 Av | 8:45 AM to 9:45 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,293 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 607 | 40% | 1,500 | 18% | 3,300 | 14% | 4,350 |
| Jerome Av local | Burnside Av | 176 St | 7:15 AM to 8:15 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,617 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,280 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,806 | 40% | 7,000 | 18% | 15,400 | 14% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,004 | 40% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Canarsie | 6 Av | 8 Av | 4:30 PM to 5:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,150 | 48% | 6,600 | 18% | 17,400 | 13% | 23,580 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,573 | 48% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,256 | 48% | 2,640 | 18% | 6,960 | 13% | 9,432 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 5:15 AM to 6:15 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 792 | 40% | 2,000 | 18% | 4,400 | 14% | 5,800 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,249 | 47% | 2,640 | 18% | 6,960 | 13% | 9,432 |
| Nostrand Av | Church Av | Winthrop St | 1:00 PM to 2:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,574 | 39% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 775 | 47% | 1,650 | 18% | 4,350 | 13% | 6,075 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 9:30 AM to 10:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 2,155 | 39% | 5,500 | 18% | 12,100 | 14% | 15,950 |
| Lexington Av local | Spring St | Canal St | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,958 | 39% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,289 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,286 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,285 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Brighton local | Avenue M | Kings Hwy | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,734 | 34% | 5,040 | 18% | 9,800 | 14% | 12,684 |
| Sea Beach | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,237 | 34% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,278 | 46% | 2,750 | 18% | 7,250 | 13% | 10,125 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,937 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Jerome Av local | Burnside Av | 183 St | 4:30 PM to 5:30 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,355 | 39% | 3,500 | 18% | 7,700 | 13% | 10,150 |
| Brighton local | Avenue M | Avenue J | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,477 | 34% | 4,320 | 18% | 8,400 | 14% | 10,872 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,528 | 46% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 3:15 PM to 4:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,523 | 46% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 5:00 AM to 6:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 576 | 38% | 1,500 | 17% | 3,300 | 13% | 4,350 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,257 | 46% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Broadway local | Whitehall St-South Ferry | Rector St | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,256 | 46% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,640 | 38% | 7,000 | 17% | 15,400 | 13% | 20,300 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 3:45 PM to 4:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,130 | 38% | 3,000 | 17% | 6,600 | 13% | 8,700 |
| Pelham local | Brook Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,318 | 38% | 3,500 | 17% | 7,700 | 13% | 10,150 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 358 | 33% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| Astoria | Astoria Blvd | 30 Av | 2:00 PM to 3:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,193 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,181 | 45% | 2,640 | 17% | 6,960 | 13% | 9,432 |
| Nostrand Av | Church Av | Beverly Rd | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 927 | 37% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| Jamaica local | Gates Av | Halsey St | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 781 | 44% | 1,760 | 17% | 4,640 | 12% | 6,288 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 8:15 AM to 9:15 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 922 | 37% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 3:45 PM to 4:45 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 920 | 37% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,452 | 44% | 3,300 | 17% | 8,700 | 12% | 12,150 |
| Pelham local | Cypress Av | Brook Av | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,467 | 37% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Pelham local | Brook Av | Cypress Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,832 | 37% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,828 | 37% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 6:00 AM to 7:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 548 | 37% | 1,500 | 17% | 3,300 | 13% | 4,350 |
| Brighton local | Kings Hwy | Avenue M | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,395 | 32% | 4,320 | 17% | 8,400 | 13% | 10,872 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,825 | 36% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 8:15 PM to 9:15 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 910 | 36% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| Concourse local | 182-183 Sts | Tremont Av | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,158 | 32% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 10:15 PM to 11:15 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 767 | 44% | 1,760 | 17% | 4,640 | 12% | 6,288 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,154 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| Broadway-7 Av local | Franklin St | Chambers St | 12:45 AM to 1:45 AM | 3 ![1](/src/mta_od_data/bullets/1.svg) 3 ![2](/src/mta_od_data/bullets/2.svg) | 6.0 | 1,085 | 36% | 3,000 | 16% | 6,600 | 12% | 8,700 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,445 | 36% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Concourse local | 182-183 Sts | Fordham Rd | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,149 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| Nassau St | Fulton St | Chambers St | 10:00 PM to 11:00 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 762 | 43% | 1,760 | 16% | 4,640 | 12% | 6,288 |
| Fulton St local | Broadway Junction | Liberty Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,189 | 43% | 2,750 | 16% | 7,250 | 12% | 10,125 |
| Pelham local | Longwood Av | E 149 St | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 721 | 36% | 2,000 | 16% | 4,400 | 12% | 5,800 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,799 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 7:15 AM to 8:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,438 | 36% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 10:15 PM to 11:15 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 757 | 43% | 1,760 | 16% | 4,640 | 12% | 6,288 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 7:15 AM to 8:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,178 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Broadway-7 Av local | Canal St | Franklin St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,786 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,784 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Pelham local | Hunts Point Av | Longwood Av | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 712 | 36% | 2,000 | 16% | 4,400 | 12% | 5,800 |
| 4 Av local | 59 St | 53 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,170 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Nassau St | Chambers St | Fulton St | 7:30 PM to 8:30 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 936 | 43% | 2,200 | 16% | 5,800 | 12% | 7,860 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,166 | 42% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,166 | 42% | 2,750 | 16% | 7,250 | 12% | 10,125 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,115 | 42% | 2,640 | 16% | 6,960 | 12% | 9,432 |
| Lexington Av local | 116 St | 125 St | 11:00 PM to 12:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 1,054 | 35% | 3,000 | 16% | 6,600 | 12% | 8,700 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,381 | 42% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| Jerome Av local | 183 St | Burnside Av | 7:15 AM to 8:15 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,395 | 35% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Sea Beach | Bay Pkwy | 20 Av | 8:30 AM to 9:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,100 | 31% | 3,600 | 16% | 7,000 | 12% | 9,060 |
| 8 Av local | 116 St | 110 St | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,029 | 41% | 2,489 | 16% | 6,563 | 11% | 9,052 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,362 | 41% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,721 | 34% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,128 | 41% | 2,750 | 16% | 7,250 | 11% | 10,125 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 1,876 | 34% | 5,500 | 16% | 12,100 | 12% | 15,950 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 678 | 34% | 2,000 | 15% | 4,400 | 12% | 5,800 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 323 | 30% | 1,080 | 15% | 2,100 | 12% | 2,718 |
| Jerome Av local | 183 St | Fordham Rd | 4:30 PM to 5:30 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,183 | 34% | 3,500 | 15% | 7,700 | 12% | 10,150 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 665 | 40% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| Jamaica local | Hewes St | Marcy Av | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 709 | 40% | 1,760 | 15% | 4,640 | 11% | 6,288 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 10:15 PM to 11:15 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 708 | 40% | 1,760 | 15% | 4,640 | 11% | 6,288 |
| Pelham local | Elder Av | Whitlock Av | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 670 | 33% | 2,000 | 15% | 4,400 | 12% | 5,800 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,091 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Pelham local | E 149 St | Longwood Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,648 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 650 | 39% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,082 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,082 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,038 | 39% | 2,640 | 15% | 6,960 | 11% | 9,432 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 643 | 39% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 643 | 39% | 1,650 | 15% | 4,350 | 11% | 6,075 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,071 | 39% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| Culver local | 15 St-Prospect Park | 7 Av | 3:15 PM to 4:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,809 | 39% | 4,675 | 15% | 12,325 | 11% | 16,912 |
| Jamaica local | Kosciuszko St | Myrtle Av | 9:00 AM to 10:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,189 | 39% | 3,080 | 15% | 8,120 | 11% | 11,004 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:30 PM to 6:30 PM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 847 | 38% | 2,200 | 15% | 5,800 | 11% | 7,860 |
| Jamaica local | Lorimer St | Hewes St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 675 | 38% | 1,760 | 15% | 4,640 | 11% | 6,288 |
| Pelham local | Longwood Av | Hunts Point Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,601 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 305 | 28% | 1,080 | 15% | 2,100 | 11% | 2,718 |
| White Plains Rd local | E 180 St | Bronx Park East | 5:15 PM to 6:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,119 | 32% | 3,500 | 15% | 7,700 | 11% | 10,150 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 305 | 28% | 1,080 | 15% | 2,100 | 11% | 2,718 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,595 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,595 | 32% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 629 | 38% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,779 | 38% | 4,675 | 14% | 12,325 | 11% | 16,912 |
| Jamaica local | Flushing Av | Lorimer St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 670 | 38% | 1,760 | 14% | 4,640 | 11% | 6,288 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 8:15 AM to 9:15 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 794 | 32% | 2,500 | 14% | 5,500 | 11% | 7,250 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:30 AM to 8:30 AM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,109 | 32% | 3,500 | 14% | 7,700 | 11% | 10,150 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,333 | 38% | 3,520 | 14% | 9,280 | 11% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,001 | 28% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| Jamaica local | Halsey St | Chauncey St | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 654 | 37% | 1,760 | 14% | 4,640 | 10% | 6,288 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 613 | 37% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Jamaica local | Myrtle Av | Flushing Av | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 653 | 37% | 1,760 | 14% | 4,640 | 10% | 6,288 |
| Concourse local | Fordham Rd | 182-183 Sts | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 982 | 27% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,211 | 37% | 3,300 | 14% | 8,700 | 10% | 12,150 |
| 8 Av local | 125 St | 116 St | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 913 | 37% | 2,489 | 14% | 6,563 | 10% | 9,052 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,211 | 37% | 3,300 | 14% | 8,700 | 10% | 12,150 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 966 | 37% | 2,640 | 14% | 6,960 | 10% | 9,432 |
| 8 Av local | 135 St | 125 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 909 | 37% | 2,489 | 14% | 6,563 | 10% | 9,052 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 957 | 36% | 2,640 | 14% | 6,960 | 10% | 9,432 |
| Brighton local | Kings Hwy | Avenue U | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,346 | 27% | 5,040 | 14% | 9,800 | 11% | 12,684 |
| Fulton St local | Shepherd Av | Euclid Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 993 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Jamaica local | Broadway Junction | Chauncey St | 10:00 PM to 11:00 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 634 | 36% | 1,760 | 14% | 4,640 | 10% | 6,288 |
| Culver local | Ditmas Av | Church Av | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 989 | 36% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 1:00 AM to 2:00 AM | 5 ![L](/src/mta_od_data/bullets/L.svg) | 5.0 | 790 | 36% | 2,200 | 14% | 5,800 | 10% | 7,860 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 899 | 30% | 3,000 | 14% | 6,600 | 10% | 8,700 |
| Jerome Av local | Fordham Rd | 183 St | 2:15 PM to 3:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,048 | 30% | 3,500 | 14% | 7,700 | 10% | 10,150 |
| Brighton local | Avenue U | Kings Hwy | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,136 | 26% | 4,320 | 14% | 8,400 | 10% | 10,872 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 4:45 PM to 5:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,041 | 30% | 3,500 | 14% | 7,700 | 10% | 10,150 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,249 | 35% | 3,520 | 13% | 9,280 | 10% | 12,576 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 934 | 35% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 934 | 35% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| Jamaica local | Chauncey St | Halsey St | 10:00 PM to 11:00 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 622 | 35% | 1,760 | 13% | 4,640 | 10% | 6,288 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 8:00 PM to 9:00 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 737 | 29% | 2,500 | 13% | 5,500 | 10% | 7,250 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 11:00 AM to 12:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 968 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Nostrand Av | Beverly Rd | Church Av | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,169 | 29% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,455 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Fulton St local | Euclid Av | Shepherd Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 575 | 35% | 1,650 | 13% | 4,350 | 9% | 6,075 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:30 AM to 8:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,162 | 29% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Sea Beach | Bay Pkwy | Kings Hwy | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 924 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 579 | 29% | 2,000 | 13% | 4,400 | 10% | 5,800 |
| Jamaica local | Gates Av | Kosciuszko St | 9:00 AM to 10:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 915 | 35% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 918 | 25% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Jamaica local | Chauncey St | Broadway Junction | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 608 | 35% | 1,760 | 13% | 4,640 | 10% | 6,288 |
| Pelham local | Whitlock Av | Elder Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,441 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 908 | 34% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,132 | 34% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Culver local | 18 Av | Ditmas Av | 3:15 PM to 4:15 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 748 | 34% | 2,200 | 13% | 5,800 | 10% | 7,860 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 897 | 34% | 2,640 | 13% | 6,960 | 10% | 9,432 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,407 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 10:30 PM to 11:30 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 1,668 | 34% | 4,950 | 13% | 13,050 | 9% | 17,685 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,109 | 34% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:30 AM to 9:30 AM | 6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 1,476 | 34% | 4,400 | 13% | 11,600 | 9% | 15,900 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,119 | 28% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Queens Blvd local | 169 St | Parsons Blvd | 7:15 AM to 8:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 919 | 33% | 2,750 | 13% | 7,250 | 9% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,102 | 33% | 3,300 | 13% | 8,700 | 9% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,390 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 970 | 28% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| Jamaica local | Halsey St | Gates Av | 9:45 PM to 10:45 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 584 | 33% | 1,760 | 13% | 4,640 | 9% | 6,288 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 870 | 33% | 2,640 | 12% | 6,960 | 9% | 9,432 |
| Culver local | Church Av | Ditmas Av | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 902 | 33% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 2:30 PM to 3:30 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 1,802 | 27% | 6,600 | 12% | 14,520 | 9% | 19,140 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 539 | 33% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 539 | 33% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,521 | 33% | 4,675 | 12% | 12,325 | 9% | 16,912 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,768 | 32% | 5,500 | 12% | 14,500 | 9% | 19,650 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 4:30 PM to 5:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 986 | 32% | 3,080 | 12% | 8,120 | 9% | 11,004 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 8:00 AM to 9:00 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 658 | 26% | 2,500 | 12% | 5,500 | 9% | 7,250 |
| Brighton local | Avenue U | Neck Rd | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,171 | 23% | 5,040 | 12% | 9,800 | 9% | 12,684 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 517 | 31% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 4:30 PM to 5:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 965 | 31% | 3,080 | 12% | 8,120 | 9% | 11,004 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:15 AM to 7:15 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 411 | 31% | 1,320 | 12% | 3,480 | 9% | 4,716 |
| Culver local | Avenue I | 18 Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 855 | 31% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 7:15 AM to 8:15 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 1,219 | 31% | 3,960 | 12% | 10,440 | 9% | 14,148 |
| Pelham local | Elder Av | Morrison Av-Soundview | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,280 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Myrtle Av | Myrtle Av | Central Av | 7:45 PM to 8:45 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 809 | 31% | 2,640 | 12% | 6,960 | 9% | 9,432 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 8:15 PM to 9:15 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 637 | 25% | 2,500 | 12% | 5,500 | 9% | 7,250 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:00 PM to 5:00 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 636 | 25% | 2,500 | 12% | 5,500 | 9% | 7,250 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:15 AM to 8:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 835 | 30% | 2,750 | 12% | 7,250 | 8% | 9,825 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 885 | 25% | 3,500 | 11% | 7,700 | 9% | 10,150 |
| 8 Av local | 145 St | 135 St | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 753 | 30% | 2,489 | 11% | 6,563 | 8% | 9,052 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 8:00 AM to 9:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 531 | 30% | 1,760 | 11% | 4,640 | 8% | 6,288 |
| Culver local | Bay Pkwy | Avenue I | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 828 | 30% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Brighton local | Neck Rd | Avenue U | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 957 | 22% | 4,320 | 11% | 8,400 | 9% | 10,872 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 8:00 AM to 9:00 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 657 | 30% | 2,200 | 11% | 5,800 | 8% | 7,860 |
| Canarsie | Halsey St | Wilson Av | 1:00 AM to 2:00 AM | 5 ![L](/src/mta_od_data/bullets/L.svg) | 5.0 | 655 | 30% | 2,200 | 11% | 5,800 | 8% | 7,860 |
| Sea Beach | Kings Hwy | Bay Pkwy | 8:15 AM to 9:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 790 | 22% | 3,600 | 11% | 7,000 | 9% | 9,060 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 496 | 25% | 2,000 | 11% | 4,400 | 9% | 5,800 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 4:30 PM to 5:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 910 | 30% | 3,080 | 11% | 8,120 | 8% | 11,004 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 812 | 30% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 983 | 25% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:30 AM to 8:30 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 983 | 25% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 778 | 22% | 3,600 | 11% | 7,000 | 9% | 9,060 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 1,283 | 29% | 4,400 | 11% | 11,600 | 8% | 15,900 |
| Culver local | Avenue N | Bay Pkwy | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 801 | 29% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Myrtle Av | Central Av | Knickerbocker Av | 10:30 PM to 11:30 PM | 4 ![M](/src/mta_od_data/bullets/M.svg) | 4.0 | 509 | 29% | 1,760 | 11% | 4,640 | 8% | 6,288 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 953 | 29% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 10:30 PM to 11:30 PM | 5 ![M](/src/mta_od_data/bullets/M.svg) | 5.0 | 632 | 29% | 2,200 | 11% | 5,800 | 8% | 7,860 |
| Culver local | Ditmas Av | 18 Av | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 778 | 28% | 2,750 | 11% | 7,250 | 8% | 9,825 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 944 | 24% | 4,000 | 11% | 8,800 | 8% | 11,600 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 8:00 AM to 9:00 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 622 | 28% | 2,200 | 11% | 5,800 | 8% | 7,860 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 748 | 21% | 3,600 | 11% | 7,000 | 8% | 9,060 |
| 8 Av local | 155 St | 145 St | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 697 | 28% | 2,489 | 11% | 6,563 | 8% | 9,052 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:15 AM to 8:15 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 817 | 23% | 3,500 | 11% | 7,700 | 8% | 10,150 |
| Brighton local | Neck Rd | Sheepshead Bay | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,037 | 21% | 5,040 | 11% | 9,800 | 8% | 12,684 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 6:00 AM to 7:00 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 368 | 28% | 1,320 | 11% | 3,480 | 8% | 4,716 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 736 | 20% | 3,600 | 11% | 7,000 | 8% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,155 | 23% | 5,000 | 10% | 11,000 | 8% | 14,500 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 8:45 PM to 9:45 PM | 5 ![M](/src/mta_od_data/bullets/M.svg) | 5.0 | 609 | 28% | 2,200 | 10% | 5,800 | 8% | 7,860 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 6:30 PM to 7:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 729 | 28% | 2,640 | 10% | 6,960 | 8% | 9,432 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 962 | 27% | 3,520 | 10% | 9,280 | 8% | 12,576 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 12:15 PM to 1:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 719 | 20% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| Culver local | Avenue P | Avenue N | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 740 | 27% | 2,750 | 10% | 7,250 | 8% | 9,825 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,115 | 22% | 5,000 | 10% | 11,000 | 8% | 14,500 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 1:00 AM to 2:00 AM | 4 ![L](/src/mta_od_data/bullets/L.svg) | 4.0 | 469 | 27% | 1,760 | 10% | 4,640 | 7% | 6,288 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 876 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 883 | 22% | 4,000 | 10% | 8,800 | 8% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 727 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 659 | 22% | 3,000 | 10% | 6,600 | 8% | 8,700 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 697 | 19% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| Culver local | Fort Hamilton Pkwy | Church Av | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,227 | 26% | 4,675 | 10% | 12,325 | 7% | 16,912 |
| Canarsie | Wilson Av | Halsey St | 7:15 AM to 8:15 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 1,038 | 26% | 3,960 | 10% | 10,440 | 7% | 14,148 |
| Queens Blvd local | 169 St | Jamaica-179 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 718 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Myrtle Av | Knickerbocker Av | Central Av | 6:30 PM to 7:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 689 | 26% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Brighton local | Sheepshead Bay | Neck Rd | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,101 | 19% | 5,760 | 10% | 11,200 | 8% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,075 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,074 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 682 | 19% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| White Plains Rd local | Burke Av | Allerton Av | 7:45 AM to 8:45 AM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 750 | 21% | 3,500 | 10% | 7,700 | 7% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 2:00 PM to 3:00 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 533 | 21% | 2,500 | 10% | 5,500 | 7% | 7,250 |
| Culver local | Kings Hwy | Avenue P | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 695 | 25% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| White Plains Rd local | Allerton Av | Burke Av | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 842 | 21% | 4,000 | 10% | 8,800 | 7% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 414 | 25% | 1,650 | 10% | 4,350 | 7% | 6,075 |
| Pelham local | Parkchester | St Lawrence Av | 7:45 AM to 8:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 733 | 21% | 3,500 | 10% | 7,700 | 7% | 10,150 |
| Myrtle Av | Central Av | Myrtle Av | 2:00 PM to 3:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 772 | 25% | 3,080 | 10% | 8,120 | 7% | 11,004 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:00 AM to 8:00 AM | 8 ![L](/src/mta_od_data/bullets/L.svg) | 8.0 | 882 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 1:00 PM to 2:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,045 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 10:30 PM to 11:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 681 | 25% | 2,750 | 9% | 7,250 | 7% | 10,125 |
| Culver local | 18 Av | Avenue I | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 679 | 25% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 655 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 8:00 PM to 9:00 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 509 | 20% | 2,500 | 9% | 5,500 | 7% | 7,250 |
| SAS Phase 1 | 96 St | 86 St | 10:15 AM to 11:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 776 | 18% | 4,320 | 9% | 8,400 | 7% | 10,872 |
| Culver local | Avenue I | Bay Pkwy | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 660 | 24% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| Pelham local | St Lawrence Av | Parkchester | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 991 | 20% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:00 AM to 8:00 AM | 8 ![L](/src/mta_od_data/bullets/L.svg) | 8.0 | 834 | 24% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Queens Blvd local | Jamaica-179 St | 169 St | 7:00 AM to 8:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 651 | 24% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 3:15 PM to 4:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 589 | 24% | 2,489 | 9% | 6,563 | 7% | 9,052 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 12:45 AM to 1:45 AM | 5 ![L](/src/mta_od_data/bullets/L.svg) | 5.0 | 520 | 24% | 2,200 | 9% | 5,800 | 7% | 7,860 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 388 | 23% | 1,650 | 9% | 4,350 | 6% | 6,075 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 6:15 PM to 7:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 489 | 20% | 2,500 | 9% | 5,500 | 7% | 7,250 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 766 | 19% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Culver local | Bay Pkwy | Avenue N | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 628 | 23% | 2,750 | 9% | 7,250 | 6% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 741 | 22% | 3,300 | 9% | 8,700 | 6% | 12,150 |
| SAS Phase 1 | 86 St | 96 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 928 | 16% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 589 | 21% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 8:00 AM to 9:00 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 565 | 21% | 2,640 | 8% | 6,960 | 6% | 9,432 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 353 | 21% | 1,650 | 8% | 4,350 | 6% | 6,075 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 623 | 18% | 3,500 | 8% | 7,700 | 6% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 886 | 18% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 788 | 16% | 5,040 | 8% | 9,800 | 6% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 891 | 15% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 345 | 21% | 1,650 | 8% | 4,350 | 6% | 6,075 |
| Myrtle Av | Seneca Av | Forest Av | 10:30 PM to 11:30 PM | 4 ![M](/src/mta_od_data/bullets/M.svg) | 4.0 | 365 | 21% | 1,760 | 8% | 4,640 | 6% | 6,288 |
| Dyre Av | E 180 St | Morris Park | 3:45 PM to 4:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 514 | 17% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 852 | 17% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 1:00 PM to 2:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 588 | 17% | 3,500 | 8% | 7,700 | 6% | 10,150 |
| Culver local | Avenue N | Avenue P | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 551 | 20% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 528 | 15% | 3,600 | 8% | 7,000 | 6% | 9,060 |
| Dyre Av | Morris Park | E 180 St | 7:15 AM to 8:15 AM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 411 | 16% | 2,500 | 7% | 5,500 | 6% | 7,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 318 | 19% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:15 AM to 8:15 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 561 | 16% | 3,500 | 7% | 7,700 | 6% | 10,150 |
| Sea Beach | Avenue U | Kings Hwy | 8:30 AM to 9:30 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 503 | 14% | 3,600 | 7% | 7,000 | 6% | 9,060 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 520 | 19% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 8:00 AM to 9:00 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 392 | 16% | 2,500 | 7% | 5,500 | 5% | 7,250 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 488 | 14% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 453 | 15% | 3,000 | 7% | 6,600 | 5% | 8,700 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 6:15 PM to 7:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 377 | 15% | 2,500 | 7% | 5,500 | 5% | 7,250 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 298 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 518 | 15% | 3,500 | 7% | 7,700 | 5% | 10,150 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 487 | 18% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Sea Beach | Avenue U | 86 St | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 464 | 13% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Dyre Av | Morris Park | Pelham Pkwy | 3:30 PM to 4:30 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 364 | 15% | 2,500 | 7% | 5,500 | 5% | 7,250 |
| Myrtle Av | Forest Av | Seneca Av | 8:00 AM to 9:00 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 460 | 17% | 2,640 | 7% | 6,960 | 5% | 9,432 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 4:45 PM to 5:45 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 285 | 17% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Culver local | Avenue P | Kings Hwy | 6:15 PM to 7:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 474 | 17% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 4:15 PM to 5:15 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 370 | 17% | 2,200 | 6% | 5,800 | 5% | 7,860 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 442 | 12% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 274 | 17% | 1,650 | 6% | 4,350 | 5% | 6,075 |
| Canarsie | Atlantic Av | Broadway Junction | 6:30 AM to 7:30 AM | 8 ![L](/src/mta_od_data/bullets/L.svg) | 8.0 | 575 | 16% | 3,520 | 6% | 9,280 | 5% | 12,576 |
| Dyre Av | Pelham Pkwy | Morris Park | 7:15 AM to 8:15 AM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 336 | 13% | 2,500 | 6% | 5,500 | 5% | 7,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 264 | 16% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 463 | 13% | 3,500 | 6% | 7,700 | 5% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 587 | 12% | 5,040 | 6% | 9,800 | 5% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 11:30 AM to 12:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 587 | 12% | 5,040 | 6% | 9,800 | 5% | 12,684 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 6:15 PM to 7:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 329 | 13% | 2,500 | 6% | 5,500 | 5% | 7,250 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 433 | 16% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 6:45 PM to 7:45 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 517 | 16% | 3,300 | 6% | 8,700 | 4% | 11,790 |
| Canarsie | Sutter Av | Atlantic Av | 6:30 AM to 7:30 AM | 8 ![L](/src/mta_od_data/bullets/L.svg) | 8.0 | 549 | 16% | 3,520 | 6% | 9,280 | 4% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 648 | 13% | 5,000 | 6% | 11,000 | 4% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:45 AM to 8:45 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 451 | 13% | 3,500 | 6% | 7,700 | 4% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:45 AM to 9:45 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 410 | 11% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 451 | 13% | 3,500 | 6% | 7,700 | 4% | 10,150 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:15 AM to 8:15 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 502 | 13% | 4,000 | 6% | 8,800 | 4% | 11,600 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 395 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 545 | 11% | 5,040 | 6% | 9,800 | 4% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 536 | 11% | 5,040 | 5% | 9,800 | 4% | 12,684 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 10:45 PM to 11:45 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) | 4.0 | 315 | 14% | 2,200 | 5% | 5,800 | 4% | 7,860 |
| Canarsie | Livonia Av | Sutter Av | 7:00 AM to 8:00 AM | 9 ![L](/src/mta_od_data/bullets/L.svg) | 9.0 | 562 | 14% | 3,960 | 5% | 10,440 | 4% | 14,148 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 3:30 PM to 4:30 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 295 | 12% | 2,500 | 5% | 5,500 | 4% | 7,250 |
| Canarsie | Broadway Junction | Atlantic Av | 7:15 AM to 8:15 AM | 7 ![L](/src/mta_od_data/bullets/L.svg) | 7.0 | 430 | 14% | 3,080 | 5% | 8,120 | 4% | 11,004 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 230 | 14% | 1,650 | 5% | 4,350 | 4% | 6,075 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 7:15 AM to 8:15 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 340 | 11% | 3,000 | 5% | 6,600 | 4% | 8,700 |
| Canarsie | Atlantic Av | Sutter Av | 7:15 AM to 8:15 AM | 7 ![L](/src/mta_od_data/bullets/L.svg) | 7.0 | 413 | 13% | 3,080 | 5% | 8,120 | 4% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 12:00 PM to 1:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 558 | 11% | 5,000 | 5% | 11,000 | 4% | 14,500 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:15 AM to 8:15 AM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 278 | 11% | 2,500 | 5% | 5,500 | 4% | 7,250 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 6:15 PM to 7:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 366 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 439 | 13% | 3,300 | 5% | 8,700 | 4% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 218 | 13% | 1,650 | 5% | 4,350 | 4% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 216 | 13% | 1,650 | 5% | 4,350 | 4% | 6,075 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 4:45 PM to 5:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 425 | 13% | 3,300 | 5% | 8,700 | 3% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 212 | 13% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 5:15 PM to 6:15 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 268 | 11% | 2,500 | 5% | 5,500 | 4% | 7,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 6:15 PM to 7:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 267 | 11% | 2,500 | 5% | 5,500 | 4% | 7,250 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 10:30 PM to 11:30 PM | 4 ![M](/src/mta_od_data/bullets/M.svg) | 4.0 | 223 | 13% | 1,760 | 5% | 4,640 | 4% | 6,288 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 208 | 13% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Canarsie | Sutter Av | Livonia Av | 7:15 AM to 8:15 AM | 7 ![L](/src/mta_od_data/bullets/L.svg) | 7.0 | 387 | 13% | 3,080 | 5% | 8,120 | 4% | 11,004 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 8:00 AM to 9:00 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 260 | 10% | 2,500 | 5% | 5,500 | 4% | 7,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 407 | 10% | 4,000 | 5% | 8,800 | 4% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 8:15 AM to 9:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 351 | 10% | 3,500 | 5% | 7,700 | 3% | 10,150 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:00 PM to 4:00 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 263 | 12% | 2,200 | 5% | 5,800 | 3% | 7,860 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 494 | 10% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Sea Beach | 86 St | Avenue U | 3:30 PM to 4:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 314 | 9% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 497 | 9% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 8 ![L](/src/mta_od_data/bullets/L.svg) | 8.0 | 409 | 12% | 3,520 | 4% | 9,280 | 3% | 12,576 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 8:00 AM to 9:00 AM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 305 | 12% | 2,640 | 4% | 6,960 | 3% | 9,432 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 189 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 4:15 PM to 5:15 PM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 235 | 9% | 2,500 | 4% | 5,500 | 3% | 7,250 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 419 | 8% | 5,040 | 4% | 9,800 | 3% | 12,684 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 1:00 PM to 2:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 280 | 9% | 3,000 | 4% | 6,600 | 3% | 8,700 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 303 | 11% | 2,750 | 4% | 7,250 | 3% | 9,825 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 6:45 AM to 7:45 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 91 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 180 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 179 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 439 | 9% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 272 | 10% | 2,640 | 4% | 6,960 | 3% | 9,432 |
| Canarsie | Livonia Av | New Lots Av | 7:15 AM to 8:15 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 269 | 10% | 2,640 | 4% | 6,960 | 3% | 9,432 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 8:15 AM to 9:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 297 | 8% | 3,500 | 4% | 7,700 | 3% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 164 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 263 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Nassau St | Broad St | Fulton St | 10:00 PM to 11:00 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 174 | 10% | 1,760 | 4% | 4,640 | 3% | 6,288 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 261 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 269 | 10% | 2,750 | 4% | 7,250 | 3% | 9,825 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 259 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 258 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 246 | 7% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Canarsie | East 105 St | New Lots Av | 6:15 AM to 7:15 AM | 8 ![L](/src/mta_od_data/bullets/L.svg) | 8.0 | 325 | 9% | 3,520 | 3% | 9,280 | 3% | 12,576 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 7:45 PM to 8:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 76 | 9% | 825 | 3% | 2,175 | 3% | 3,038 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 6:45 PM to 7:45 PM | 4 ![R](/src/mta_od_data/bullets/R.svg) | 4.0 | 197 | 9% | 2,200 | 3% | 5,800 | 3% | 7,860 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 6:15 PM to 7:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 144 | 9% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 7:30 AM to 8:30 AM | 6 ![1](/src/mta_od_data/bullets/1.svg) | 6.0 | 218 | 7% | 3,000 | 3% | 6,600 | 3% | 8,700 |
| Dyre Av | Gun Hill Rd | Baychester Av | 3:45 PM to 4:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 211 | 7% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:15 AM to 8:15 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 211 | 7% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 8:15 AM to 9:15 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 176 | 7% | 2,500 | 3% | 5,500 | 2% | 7,250 |
| Canarsie | New Lots Av | East 105 St | 7:15 AM to 8:15 AM | 7 ![L](/src/mta_od_data/bullets/L.svg) | 7.0 | 257 | 8% | 3,080 | 3% | 8,120 | 2% | 11,004 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 278 | 7% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 3:30 PM to 4:30 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 183 | 8% | 2,200 | 3% | 5,800 | 2% | 7,860 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 136 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 6:15 PM to 7:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 171 | 7% | 2,500 | 3% | 5,500 | 2% | 7,250 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 204 | 7% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 6:45 PM to 7:45 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 168 | 7% | 2,500 | 3% | 5,500 | 2% | 7,250 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 334 | 7% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 5:45 AM to 6:45 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 208 | 8% | 2,640 | 3% | 6,960 | 2% | 9,432 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 7:45 AM to 8:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 258 | 6% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 211 | 8% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Nassau St | Fulton St | Broad St | 6:30 PM to 7:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 202 | 8% | 2,640 | 3% | 6,960 | 2% | 9,432 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 251 | 6% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 199 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 12:00 PM to 1:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 306 | 6% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:00 PM to 5:00 PM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 257 | 6% | 4,500 | 3% | 9,900 | 2% | 13,050 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 7:30 AM to 8:30 AM | 7 ![L](/src/mta_od_data/bullets/L.svg) | 7.0 | 209 | 7% | 3,080 | 3% | 8,120 | 2% | 11,004 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 8:30 AM to 9:30 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 132 | 5% | 2,500 | 2% | 5,500 | 2% | 7,250 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 8:15 AM to 9:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 209 | 5% | 4,000 | 2% | 8,800 | 2% | 11,600 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:30 PM to 6:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 147 | 5% | 3,000 | 2% | 6,600 | 2% | 8,700 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 186 | 4% | 4,320 | 2% | 8,400 | 2% | 10,872 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 158 | 6% | 2,750 | 2% | 7,250 | 2% | 9,825 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 6:15 PM to 7:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 116 | 5% | 2,500 | 2% | 5,500 | 2% | 7,250 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 3:15 PM to 4:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 59 | 5% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 3:45 PM to 4:45 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 111 | 4% | 2,500 | 2% | 5,500 | 2% | 7,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 175 | 4% | 4,000 | 2% | 8,800 | 2% | 11,600 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 128 | 4% | 3,000 | 2% | 6,600 | 1% | 8,700 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 8:00 PM to 9:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 53 | 5% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 4:30 PM to 5:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 153 | 4% | 3,520 | 2% | 9,280 | 1% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 178 | 4% | 5,000 | 2% | 11,000 | 1% | 14,500 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 4:00 PM to 5:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 130 | 4% | 3,080 | 2% | 8,120 | 1% | 11,004 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 3:15 PM to 4:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 46 | 4% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 7:15 PM to 8:15 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 113 | 3% | 3,500 | 1% | 7,700 | 1% | 10,150 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 39 | 4% | 1,100 | 1% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 3:15 PM to 4:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 37 | 3% | 1,100 | 1% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 8:00 PM to 9:00 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 21 | 3% | 825 | 1% | 2,175 | 1% | 3,038 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) | 60% | 41% | 159% | 107% | 44% | 30% | 58% | 37% |
| ![E](/src/mta_od_data/bullets/E.svg) | 4:30 PM to 5:30 PM | ![E](/src/mta_od_data/bullets/E.svg) | 45% | 36% | 117% | 95% | 33% | 27% | 40% | 31% |
| ![C](/src/mta_od_data/bullets/C.svg) | 4:45 PM to 5:45 PM | ![C](/src/mta_od_data/bullets/C.svg) | 43% | 29% | 114% | 78% | 31% | 21% | 39% | 27% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 6:00 PM to 7:00 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 40% | 30% | 77% | 59% | 31% | 23% | 35% | 26% |
| ![7](/src/mta_od_data/bullets/7.svg) | 4:45 PM to 5:45 PM | ![7](/src/mta_od_data/bullets/7.svg) | 37% | 32% | 82% | 70% | 28% | 24% | 31% | 25% |
| ![1](/src/mta_od_data/bullets/1.svg) | 4:30 PM to 5:30 PM | ![1](/src/mta_od_data/bullets/1.svg) | 37% | 29% | 81% | 63% | 28% | 22% | 35% | 26% |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:15 PM to 6:15 PM | ![L](/src/mta_od_data/bullets/L.svg) | 36% | 22% | 96% | 57% | 27% | 16% | 31% | 18% |
| ![N](/src/mta_od_data/bullets/N.svg) | 4:15 PM to 5:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 36% | 30% | 70% | 58% | 28% | 23% | 35% | 28% |
| ![4](/src/mta_od_data/bullets/4.svg) | 3:00 PM to 4:00 PM | ![4](/src/mta_od_data/bullets/4.svg) | 36% | 28% | 78% | 62% | 27% | 21% | 35% | 27% |
| ![2](/src/mta_od_data/bullets/2.svg) | 4:45 PM to 5:45 PM | ![2](/src/mta_od_data/bullets/2.svg) | 35% | 25% | 77% | 55% | 26% | 19% | 34% | 24% |
| ![A](/src/mta_od_data/bullets/A.svg) | 4:15 PM to 5:15 PM | ![A](/src/mta_od_data/bullets/A.svg) | 34% | 26% | 90% | 69% | 24% | 19% | 31% | 24% |
| ![3](/src/mta_od_data/bullets/3.svg) | 4:00 PM to 5:00 PM | ![3](/src/mta_od_data/bullets/3.svg) | 33% | 23% | 73% | 51% | 25% | 18% | 31% | 21% |
| ![D](/src/mta_od_data/bullets/D.svg) | 4:15 PM to 5:15 PM | ![D](/src/mta_od_data/bullets/D.svg) | 33% | 25% | 64% | 49% | 25% | 19% | 32% | 24% |
| ![6](/src/mta_od_data/bullets/6.svg) | 4:00 PM to 5:00 PM | ![6](/src/mta_od_data/bullets/6.svg) | 33% | 22% | 72% | 47% | 25% | 16% | 33% | 20% |
| ![R](/src/mta_od_data/bullets/R.svg) | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) | 32% | 26% | 85% | 69% | 24% | 19% | 30% | 25% |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:45 PM to 6:45 PM | ![G](/src/mta_od_data/bullets/G.svg) | 31% | 25% | 81% | 67% | 22% | 18% | 30% | 24% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12:00 PM to 1:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 26% | 23% | 57% | 51% | 20% | 17% | 25% | 20% |
| ![5](/src/mta_od_data/bullets/5.svg) | 3:00 PM to 4:00 PM | ![5](/src/mta_od_data/bullets/5.svg) | 25% | 19% | 55% | 41% | 19% | 14% | 24% | 18% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 4:30 PM to 5:30 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 21% | 17% | 40% | 34% | 16% | 14% | 19% | 16% |
| ![J](/src/mta_od_data/bullets/J.svg) | 5:45 PM to 6:45 PM | ![J](/src/mta_od_data/bullets/J.svg) | 19% | 16% | 51% | 41% | 14% | 11% | 18% | 15% |
| ![M](/src/mta_od_data/bullets/M.svg) | 7:00 PM to 8:00 PM | ![M](/src/mta_od_data/bullets/M.svg) | 12% | 9% | 32% | 24% | 9% | 7% | 10% | 8% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3:30 PM to 4:30 PM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4% | 2% | 11% | 7% | 3% | 2% | 4% | 2% |
| **All, each in its peak hour** | | | 38% | 26% | 88% | 61% | 28% | 20% | 35% | 24% |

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
| 6 Av local | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) | 86% | 85% | 226% | 224% | 63% | 63% | 84% | 83% |
| 63 St | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 65% | 58% | 168% | 145% | 48% | 43% | 57% | 52% |
| 6 Av, other tracks | 4:15 PM to 5:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) | 62% | 58% | 156% | 142% | 46% | 43% | 63% | 58% |
| 53 St | 5:15 PM to 6:15 PM | ![E](/src/mta_od_data/bullets/E.svg) | 60% | 60% | 159% | 158% | 45% | 44% | 52% | 50% |
| Queens Blvd, other tracks | 9:00 AM to 10:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) | 58% | 44% | 154% | 117% | 43% | 33% | 49% | 28% |
| 6 Av express | 4:30 PM to 5:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 55% | 54% | 106% | 104% | 42% | 41% | 50% | 49% |
| Broadway express | 5:45 PM to 6:45 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 53% | 50% | 102% | 97% | 41% | 38% | 47% | 44% |
| Broadway-7 Av express | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 47% | 44% | 103% | 96% | 36% | 33% | 47% | 43% |
| Broadway-7 Av local | 4:30 PM to 5:30 PM | ![1](/src/mta_od_data/bullets/1.svg) | 44% | 41% | 97% | 89% | 33% | 31% | 42% | 38% |
| Queens Blvd express | 5:30 PM to 6:30 PM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 42% | 41% | 112% | 109% | 31% | 30% | 37% | 34% |
| Lexington Av express | 3:45 PM to 4:45 PM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 42% | 37% | 93% | 82% | 32% | 28% | 42% | 37% |
| Broadway local | 5:30 PM to 6:30 PM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) | 41% | 37% | 94% | 85% | 31% | 28% | 39% | 35% |
| 8 Av local | 4:15 PM to 5:15 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 40% | 30% | 104% | 79% | 29% | 22% | 42% | 30% |
| Lexington Av local | 3:30 PM to 4:30 PM | ![6](/src/mta_od_data/bullets/6.svg) | 39% | 32% | 85% | 70% | 29% | 24% | 39% | 31% |
| Manhattan Bridge | 5:00 PM to 6:00 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) | 39% | 37% | 75% | 72% | 30% | 29% | 34% | 31% |
| Flushing, other tracks | 4:45 PM to 5:45 PM | ![7](/src/mta_od_data/bullets/7.svg) | 38% | 32% | 83% | 69% | 29% | 24% | 32% | 25% |
| 8 Av, other tracks | 4:15 PM to 5:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 37% | 28% | 99% | 74% | 27% | 20% | 33% | 24% |
| Flushing local | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) | 37% | 32% | 81% | 71% | 28% | 25% | 31% | 26% |
| Brighton, other tracks | 6:15 PM to 7:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 37% | 24% | 72% | 46% | 28% | 18% | 32% | 20% |
| Broadway, other tracks | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) | 37% | 31% | 82% | 72% | 28% | 23% | 32% | 28% |
| Canarsie | 5:15 PM to 6:15 PM | ![L](/src/mta_od_data/bullets/L.svg) | 36% | 22% | 96% | 57% | 27% | 16% | 31% | 18% |
| 8 Av express | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 35% | 35% | 86% | 85% | 26% | 25% | 35% | 33% |
| Astoria | 5:15 PM to 6:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 35% | 30% | 67% | 58% | 27% | 23% | 32% | 28% |
| 4 Av express | 9:45 AM to 10:45 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 34% | 34% | 67% | 66% | 27% | 26% | 29% | 22% |
| 4 Av local | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) | 34% | 32% | 89% | 85% | 25% | 24% | 29% | 27% |
| Crosstown | 5:45 PM to 6:45 PM | ![G](/src/mta_od_data/bullets/G.svg) | 33% | 32% | 88% | 85% | 24% | 23% | 32% | 31% |
| Fulton St local | 11:15 PM to 12:15 AM | ![A](/src/mta_od_data/bullets/A.svg) | 32% | 27% | 85% | 72% | 23% | 20% | 27% | 20% |
| Fulton St express | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) | 31% | 30% | 83% | 78% | 23% | 21% | 27% | 25% |
| SAS Phase 1 | 5:30 PM to 6:30 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 31% | 25% | 61% | 48% | 24% | 19% | 29% | 24% |
| Queens Blvd local | 10:15 PM to 11:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) | 31% | 26% | 82% | 68% | 23% | 19% | 27% | 19% |
| Lenox Av | 4:45 PM to 5:45 PM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 30% | 22% | 65% | 49% | 23% | 17% | 27% | 20% |
| Lexington Av, other tracks | 3:15 PM to 4:15 PM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 29% | 25% | 64% | 56% | 22% | 19% | 29% | 25% |
| Broadway-7 Av, other tracks | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 28% | 22% | 63% | 48% | 22% | 17% | 26% | 20% |
| Fulton St, other tracks | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 28% | 20% | 73% | 52% | 20% | 14% | 25% | 17% |
| Concourse local | 5:00 PM to 6:00 PM | ![D](/src/mta_od_data/bullets/D.svg) | 27% | 23% | 53% | 45% | 21% | 18% | 23% | 19% |
| Jerome Av local | 4:30 PM to 5:30 PM | ![4](/src/mta_od_data/bullets/4.svg) | 27% | 20% | 58% | 44% | 20% | 15% | 23% | 17% |
| 42 St Shuttle | 12:00 PM to 1:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 26% | 23% | 57% | 51% | 20% | 17% | 25% | 20% |
| Eastern Pkwy local | 4:30 PM to 5:30 PM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 25% | 23% | 54% | 51% | 19% | 18% | 22% | 20% |
| Nassau St | 5:45 PM to 6:45 PM | ![J](/src/mta_od_data/bullets/J.svg) | 25% | 20% | 65% | 52% | 18% | 14% | 22% | 18% |
| Eastern Pkwy, other tracks | 5:30 PM to 6:30 PM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 25% | 20% | 54% | 43% | 19% | 15% | 23% | 18% |
| Sea Beach | 5:30 PM to 6:30 PM | ![N](/src/mta_od_data/bullets/N.svg) | 24% | 18% | 47% | 35% | 19% | 14% | 20% | 13% |
| West End | 5:30 PM to 6:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 24% | 18% | 47% | 34% | 19% | 14% | 20% | 14% |
| Brighton local | 6:15 PM to 7:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 23% | 20% | 46% | 39% | 18% | 16% | 20% | 17% |
| Eastern Pkwy express | 1:00 PM to 2:00 PM | ![4](/src/mta_od_data/bullets/4.svg) | 23% | 21% | 50% | 46% | 17% | 16% | 19% | 15% |
| Culver local | 4:30 PM to 5:30 PM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 23% | 16% | 60% | 43% | 17% | 12% | 24% | 16% |
| 4 Av, other tracks | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) | 22% | 16% | 57% | 43% | 16% | 12% | 20% | 15% |
| White Plains Rd, other tracks | 7:30 AM to 8:30 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 21% | 13% | 47% | 28% | 16% | 10% | 18% | 11% |
| Franklin Av Shuttle | 4:30 PM to 5:30 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 21% | 17% | 40% | 34% | 16% | 14% | 19% | 16% |
| Jamaica, other tracks | 5:45 PM to 6:45 PM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) | 18% | 14% | 47% | 36% | 13% | 10% | 17% | 14% |
| Nostrand Av | 6:00 PM to 7:00 PM | ![2](/src/mta_od_data/bullets/2.svg) | 17% | 15% | 38% | 33% | 13% | 11% | 16% | 13% |
| White Plains Rd local | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 16% | 15% | 36% | 34% | 13% | 12% | 14% | 12% |
| Culver, other tracks | 5:00 PM to 6:00 PM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 16% | 12% | 43% | 31% | 12% | 8% | 17% | 10% |
| Jamaica local | 6:15 PM to 7:15 PM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) | 16% | 14% | 41% | 36% | 12% | 10% | 14% | 12% |
| Pelham local | 4:30 PM to 5:30 PM | ![6](/src/mta_od_data/bullets/6.svg) | 15% | 14% | 33% | 30% | 11% | 10% | 12% | 11% |
| Pelham, other tracks | 4:45 PM to 5:45 PM | ![6](/src/mta_od_data/bullets/6.svg) | 15% | 7% | 32% | 16% | 11% | 5% | 11% | 6% |
| Rockaway | 3:15 PM to 4:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 10% | 6% | 26% | 17% | 7% | 5% | 9% | 6% |
| Myrtle Av | 6:15 PM to 7:15 PM | ![M](/src/mta_od_data/bullets/M.svg) | 8% | 7% | 20% | 17% | 6% | 5% | 8% | 6% |
| Dyre Av | 4:15 PM to 5:15 PM | ![5](/src/mta_od_data/bullets/5.svg) | 6% | 5% | 13% | 10% | 4% | 4% | 5% | 4% |
| Concourse, other tracks | 4:45 PM to 5:45 PM | ![D](/src/mta_od_data/bullets/D.svg) | 4% | 4% | 7% | 7% | 3% | 3% | 3% | 3% |
| **All, each in its peak hour** | | | 37% | 26% | 88% | 62% | 28% | 20% | 35% | 24% |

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
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 12.0 | 6,274 | 73% | 8,640 | 37% | 16,800 | 29% | 21,744 |
| Canarsie | Bedford Av | 1 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,856 | 89% | 6,600 | 34% | 17,400 | 25% | 23,580 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 9:30 AM to 10:30 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 5,646 | 93% | 6,050 | 42% | 13,310 | 32% | 17,545 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,084 | 88% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,474 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:45 AM to 8:45 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,137 | 59% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:15 AM to 10:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,025 | 146% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,687 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 2:45 PM to 3:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,808 | 40% | 7,040 | 15% | 18,560 | 11% | 25,152 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,396 | 60% | 4,000 | 27% | 8,800 | 21% | 11,600 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,276 | 63% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 2:00 PM to 3:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,098 | 52% | 4,000 | 24% | 8,800 | 18% | 11,600 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,093 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 8:00 AM to 9:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,587 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,091 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,074 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| **All, in its busiest hour** | | | 2:30 PM to 3:30 PM | | 170.0 | 61,030 | 67% | 91,279 | 29% | 210,133 | 22% | 279,801 |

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
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,474 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:15 AM to 10:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,025 | 146% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:00 AM to 11:00 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,313 | 97% | 5,500 | 44% | 12,100 | 33% | 15,950 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 5:00 AM to 6:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,353 | 90% | 1,500 | 41% | 3,300 | 31% | 4,350 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:45 AM to 10:45 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,788 | 73% | 7,920 | 38% | 15,400 | 29% | 19,932 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Canarsie | Bedford Av | 1 Av | 11:15 AM to 12:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 5,593 | 91% | 6,160 | 34% | 16,240 | 25% | 22,008 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,084 | 88% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,276 | 63% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,093 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,396 | 60% | 4,000 | 27% | 8,800 | 21% | 11,600 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 1:45 PM to 2:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,896 | 54% | 3,500 | 25% | 7,700 | 19% | 10,150 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 5:45 PM to 6:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,494 | 54% | 6,500 | 24% | 14,300 | 19% | 18,850 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 925 | 53% | 1,760 | 20% | 4,640 | 15% | 6,288 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:15 AM to 6:15 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 829 | 41% | 2,000 | 19% | 4,400 | 14% | 5,800 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,091 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,074 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| **All, in its busiest hour** | | | 1:15 PM to 2:15 PM | | 165.0 | 60,001 | 67% | 88,949 | 29% | 204,823 | 22% | 272,768 |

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
| Canarsie | 1 Av | Bedford Av | 6:15 PM to 7:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,537 | 114% | 6,600 | 43% | 17,400 | 32% | 23,580 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,474 | 80% | 9,360 | 41% | 18,200 | 32% | 23,556 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:45 PM to 5:45 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 7,333 | 89% | 8,250 | 40% | 18,150 | 31% | 23,925 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 6,661 | 115% | 5,789 | 44% | 15,263 | 31% | 21,202 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 7:15 PM to 8:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,975 | 151% | 3,300 | 57% | 8,700 | 42% | 11,790 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,245 | 61% | 7,000 | 28% | 15,400 | 21% | 20,300 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,092 | 58% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,865 | 141% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 7:15 PM to 8:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 3,263 | 57% | 5,720 | 22% | 15,080 | 16% | 20,436 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,734 | 68% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:15 PM to 5:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,482 | 57% | 4,320 | 30% | 8,400 | 23% | 10,872 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,408 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,275 | 57% | 4,000 | 26% | 8,800 | 20% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,097 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 11:15 PM to 12:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 4 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 1,413 | 24% | 5,800 | 11% | 12,800 | 8% | 16,920 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,075 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 172.0 | 72,752 | 79% | 92,369 | 34% | 212,723 | 26% | 283,258 |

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
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,106 | 133% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,865 | 141% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,500 | 127% | 2,750 | 48% | 7,250 | 35% | 10,125 |
| Canarsie | 1 Av | Bedford Av | 11:15 PM to 12:15 AM | 8 ![L](/src/mta_od_data/bullets/L.svg) | 8.0 | 4,439 | 126% | 3,520 | 48% | 9,280 | 35% | 12,576 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,273 | 91% | 2,500 | 41% | 5,500 | 31% | 7,250 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,474 | 80% | 9,360 | 41% | 18,200 | 32% | 23,556 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,408 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,807 | 63% | 2,880 | 32% | 5,600 | 25% | 7,248 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 7:15 PM to 8:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,562 | 65% | 5,500 | 29% | 12,100 | 22% | 15,950 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 11:30 PM to 12:30 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,570 | 63% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 3,970 | 61% | 6,500 | 28% | 14,300 | 21% | 18,850 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,097 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,257 | 46% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,075 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| **All, in its busiest hour** | | | 4:45 PM to 5:45 PM | | 170.0 | 72,655 | 79% | 91,649 | 34% | 210,763 | 26% | 280,598 |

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
| Broadway-7 Av express | 72 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,659 | 109% | 7,000 | 50% | 15,400 | 38% | 20,300 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![N](/src/mta_od_data/bullets/N.svg) 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 12.0 | 6,274 | 73% | 8,640 | 37% | 16,800 | 29% | 21,744 |
| Canarsie | Bedford Av | 1 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,856 | 89% | 6,600 | 34% | 17,400 | 25% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 9:30 AM to 10:30 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 5,646 | 93% | 6,050 | 42% | 13,310 | 32% | 17,545 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,521 | 80% | 6,900 | 35% | 15,700 | 26% | 21,210 |
| Lexington Av express | 86 St | 59 St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,486 | 78% | 7,000 | 36% | 15,400 | 27% | 20,300 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,277 | 106% | 5,000 | 48% | 11,000 | 36% | 14,500 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,135 | 103% | 5,000 | 47% | 11,000 | 35% | 14,500 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,084 | 88% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,474 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,256 | 74% | 5,760 | 38% | 11,200 | 29% | 14,496 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:15 AM to 10:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,025 | 146% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,687 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 2:45 PM to 3:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 2,808 | 40% | 7,040 | 15% | 18,560 | 11% | 25,152 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 2:00 PM to 3:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,098 | 52% | 4,000 | 24% | 8,800 | 18% | 11,600 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,093 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,091 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| **All, in its busiest hour** | | | 2:30 PM to 3:30 PM | | 193.0 | 83,989 | 80% | 104,829 | 35% | 240,996 | 26% | 321,299 |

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
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,474 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:15 AM to 10:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,025 | 146% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 6,330 | 115% | 5,500 | 52% | 12,100 | 40% | 15,950 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,277 | 106% | 5,000 | 48% | 11,000 | 36% | 14,500 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,135 | 103% | 5,000 | 47% | 11,000 | 35% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:00 AM to 11:00 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,313 | 97% | 5,500 | 44% | 12,100 | 33% | 15,950 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,874 | 77% | 5,040 | 40% | 9,800 | 31% | 12,684 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:45 AM to 10:45 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,788 | 73% | 7,920 | 38% | 15,400 | 29% | 19,932 |
| Lexington Av express | 86 St | 59 St | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,275 | 81% | 6,500 | 37% | 14,300 | 28% | 18,850 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,521 | 80% | 6,900 | 35% | 15,700 | 26% | 21,210 |
| Canarsie | Bedford Av | 1 Av | 11:15 AM to 12:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 5,593 | 91% | 6,160 | 34% | 16,240 | 25% | 22,008 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,084 | 88% | 5,789 | 33% | 15,263 | 24% | 21,202 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,093 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 1:45 PM to 2:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,896 | 54% | 3,500 | 25% | 7,700 | 19% | 10,150 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 5:45 PM to 6:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 3,494 | 54% | 6,500 | 24% | 14,300 | 19% | 18,850 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 925 | 53% | 1,760 | 20% | 4,640 | 15% | 6,288 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,091 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| **All, in its busiest hour** | | | 1:45 PM to 2:45 PM | | 190.0 | 82,948 | 80% | 103,169 | 35% | 237,336 | 26% | 316,465 |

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
| Canarsie | 1 Av | Bedford Av | 6:15 PM to 7:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,537 | 114% | 6,600 | 43% | 17,400 | 32% | 23,580 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,474 | 80% | 9,360 | 41% | 18,200 | 32% | 23,556 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:45 PM to 5:45 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 7,333 | 89% | 8,250 | 40% | 18,150 | 31% | 23,925 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,151 | 102% | 7,000 | 46% | 15,400 | 35% | 20,300 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 6,661 | 115% | 5,789 | 44% | 15,263 | 31% | 21,202 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,703 | 83% | 6,900 | 36% | 15,700 | 27% | 21,210 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,700 | 114% | 5,000 | 52% | 11,000 | 39% | 14,500 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,651 | 81% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 7:15 PM to 8:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,975 | 151% | 3,300 | 57% | 8,700 | 42% | 11,790 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,524 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:30 PM to 6:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 4,092 | 58% | 7,000 | 27% | 15,400 | 20% | 20,300 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,934 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,865 | 141% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 7:15 PM to 8:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 13.0 | 3,263 | 57% | 5,720 | 22% | 15,080 | 16% | 20,436 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,166 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:15 PM to 5:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,482 | 57% | 4,320 | 30% | 8,400 | 23% | 10,872 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,275 | 57% | 4,000 | 26% | 8,800 | 20% | 11,600 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 11:15 PM to 12:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 4 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 1,413 | 24% | 5,800 | 11% | 12,800 | 8% | 16,920 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 195.0 | 93,317 | 88% | 105,979 | 38% | 243,526 | 29% | 324,634 |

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
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,106 | 133% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 10:00 PM to 11:00 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 5,884 | 118% | 5,000 | 53% | 11,000 | 41% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,865 | 141% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,700 | 114% | 5,000 | 52% | 11,000 | 39% | 14,500 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,500 | 127% | 2,750 | 48% | 7,250 | 35% | 10,125 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,166 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| Canarsie | 1 Av | Bedford Av | 11:15 PM to 12:15 AM | 8 ![L](/src/mta_od_data/bullets/L.svg) | 8.0 | 4,439 | 126% | 3,520 | 48% | 9,280 | 35% | 12,576 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,524 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,474 | 80% | 9,360 | 41% | 18,200 | 32% | 23,556 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,651 | 81% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,703 | 83% | 6,900 | 36% | 15,700 | 27% | 21,210 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,934 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 4 ![D](/src/mta_od_data/bullets/D.svg) | 4.0 | 1,807 | 63% | 2,880 | 32% | 5,600 | 25% | 7,248 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 7:15 PM to 8:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,562 | 65% | 5,500 | 29% | 12,100 | 22% | 15,950 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 11:30 PM to 12:30 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 1,570 | 63% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,257 | 46% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| **All, in its busiest hour** | | | 4:45 PM to 5:45 PM | | 193.0 | 93,170 | 89% | 104,979 | 39% | 241,326 | 29% | 321,734 |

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
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:45 PM to 5:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,872 | 112% | 7,000 | 51% | 15,400 | 39% | 20,300 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,659 | 109% | 7,000 | 50% | 15,400 | 38% | 20,300 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,611 | 109% | 7,000 | 49% | 15,400 | 37% | 20,300 |
| 6 Av local | 23 St | 34 St-Herald Sq | 7:00 PM to 8:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 6,235 | 189% | 3,300 | 72% | 8,700 | 53% | 11,790 |
| 8 Av local | 23 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,659 | 108% | 5,239 | 41% | 13,813 | 30% | 18,877 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 9:30 AM to 10:30 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 5,646 | 93% | 6,050 | 42% | 13,310 | 32% | 17,545 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,521 | 80% | 6,900 | 35% | 15,700 | 26% | 21,210 |
| Lexington Av express | 86 St | 59 St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,486 | 78% | 7,000 | 36% | 15,400 | 27% | 20,300 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,277 | 106% | 5,000 | 48% | 11,000 | 36% | 14,500 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,135 | 103% | 5,000 | 47% | 11,000 | 35% | 14,500 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,073 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,020 | 100% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,964 | 86% | 5,760 | 44% | 11,200 | 34% | 14,496 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,256 | 74% | 5,760 | 38% | 11,200 | 29% | 14,496 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:15 AM to 10:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,025 | 146% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,405 | 103% | 3,300 | 39% | 8,700 | 28% | 12,150 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,073 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| **All, in its busiest hour** | | | 3:30 PM to 4:30 PM | | 197.0 | 106,250 | 97% | 109,029 | 43% | 245,676 | 33% | 326,449 |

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
| 6 Av local | 23 St | 34 St-Herald Sq | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,125 | 223% | 2,750 | 84% | 7,250 | 62% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:15 AM to 10:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,025 | 146% | 2,750 | 56% | 7,250 | 41% | 9,825 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 6,330 | 115% | 5,500 | 52% | 12,100 | 40% | 15,950 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 6:00 PM to 7:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 7,475 | 115% | 6,500 | 52% | 14,300 | 40% | 18,850 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 7,125 | 110% | 6,500 | 50% | 14,300 | 38% | 18,850 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,277 | 106% | 5,000 | 48% | 11,000 | 36% | 14,500 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,135 | 103% | 5,000 | 47% | 11,000 | 35% | 14,500 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,073 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,020 | 100% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,964 | 86% | 5,760 | 44% | 11,200 | 34% | 14,496 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:00 AM to 11:00 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,313 | 97% | 5,500 | 44% | 12,100 | 33% | 15,950 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 6:15 PM to 7:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,073 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| 8 Av local | 23 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,659 | 108% | 5,239 | 41% | 13,813 | 30% | 18,877 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,874 | 77% | 5,040 | 40% | 9,800 | 31% | 12,684 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,405 | 103% | 3,300 | 39% | 8,700 | 28% | 12,150 |
| Lexington Av express | 86 St | 59 St | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,275 | 81% | 6,500 | 37% | 14,300 | 28% | 18,850 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,132 | 81% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,521 | 80% | 6,900 | 35% | 15,700 | 26% | 21,210 |
| **All, in its busiest hour** | | | 3:15 PM to 4:15 PM | | 196.0 | 105,928 | 98% | 108,259 | 43% | 244,166 | 33% | 324,492 |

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
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 6:00 PM to 7:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,843 | 112% | 7,000 | 51% | 15,400 | 39% | 20,300 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,558 | 108% | 7,000 | 49% | 15,400 | 37% | 20,300 |
| Broadway local | 34 St-Herald Sq | 28 St | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,507 | 106% | 7,070 | 48% | 15,650 | 36% | 20,697 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:45 PM to 5:45 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 7,333 | 89% | 8,250 | 40% | 18,150 | 31% | 23,925 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,151 | 102% | 7,000 | 46% | 15,400 | 35% | 20,300 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,437 | 234% | 2,750 | 89% | 7,250 | 66% | 9,825 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 6,003 | 104% | 5,760 | 54% | 11,200 | 41% | 14,496 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,703 | 83% | 6,900 | 36% | 15,700 | 27% | 21,210 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,700 | 114% | 5,000 | 52% | 11,000 | 39% | 14,500 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,651 | 81% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| Lexington Av local | 33 St | 28 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,445 | 109% | 5,000 | 49% | 11,000 | 38% | 14,500 |
| 8 Av local | 34 St-Penn Station | 23 St | 10:30 PM to 11:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,282 | 88% | 5,998 | 33% | 15,813 | 24% | 21,760 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 7:15 PM to 8:15 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) | 6.0 | 4,975 | 151% | 3,300 | 57% | 8,700 | 42% | 11,790 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,524 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,204 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 4,124 | 125% | 3,300 | 47% | 8,700 | 34% | 12,150 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,934 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,722 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,166 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| **All, in its busiest hour** | | | 4:15 PM to 5:15 PM | | 197.0 | 112,006 | 103% | 108,809 | 46% | 245,376 | 34% | 326,087 |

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
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,437 | 234% | 2,750 | 89% | 7,250 | 66% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,106 | 133% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,377 | 107% | 5,040 | 55% | 9,800 | 42% | 12,684 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 6:30 PM to 7:30 PM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.0 | 7,079 | 118% | 6,000 | 54% | 13,200 | 41% | 17,400 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 10:00 PM to 11:00 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 5,884 | 118% | 5,000 | 53% | 11,000 | 41% | 14,500 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,722 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,700 | 114% | 5,000 | 52% | 11,000 | 39% | 14,500 |
| Broadway local | 34 St-Herald Sq | 28 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,314 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| Lexington Av local | 33 St | 28 St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,445 | 109% | 5,000 | 49% | 11,000 | 38% | 14,500 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,558 | 108% | 7,000 | 49% | 15,400 | 37% | 20,300 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,166 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 4,124 | 125% | 3,300 | 47% | 8,700 | 34% | 12,150 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,992 | 94% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,524 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,204 | 84% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,651 | 81% | 7,000 | 37% | 15,400 | 28% | 20,300 |
| 8 Av local | 34 St-Penn Station | 23 St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,777 | 97% | 4,950 | 37% | 13,050 | 27% | 17,985 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 5,703 | 83% | 6,900 | 36% | 15,700 | 27% | 21,210 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,934 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| **All, in its busiest hour** | | | 4:30 PM to 5:30 PM | | 196.0 | 111,821 | 103% | 108,529 | 46% | 244,576 | 34% | 324,999 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
