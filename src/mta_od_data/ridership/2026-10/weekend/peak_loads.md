# Peak Loads on Weekend Days

[Highest](../peak_loads.md) | [Weekday](../weekday/peak_loads.md) | [Monday](../monday/peak_loads.md) | [Tuesday](../tuesday/peak_loads.md) | [Wednesday](../wednesday/peak_loads.md) | [Thursday](../thursday/peak_loads.md) | [Friday](../friday/peak_loads.md) | **Weekend** | [Saturday](../saturday/peak_loads.md) | [Sunday](../sunday/peak_loads.md)

Riders, including fare evaders, are for an average weekend day, based on 9 weekend days from 2026-10-17 to 2026-10-18, as `raptor assign-range` routes them.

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

(0.0%) 0 of the 155,030 daily train runs between two stops are on no track in `lines.json5`, for example because of reroutes. The track, interstation, and line numbers leave them out.

Produced by `mta-od-data peak-loads --month 2026-10 --each-day --markdown-out src/mta_od_data/ridership/2026-10/peak_loads.md`.

<details>
<summary><h2>By Route</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Route | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,575 | 115% | 6,600 | 44% | 17,400 | 32% | 23,580 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,507 | 83% | 6,600 | 32% | 17,400 | 23% | 23,580 |
| ![7](/src/mta_od_data/bullets/7.svg) | 74 St-Broadway | 82 St-Jackson Hts | 5:00 PM to 6:00 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,520 | 87% | 7,517 | 39% | 16,537 | 30% | 21,798 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | 9:00 AM to 10:00 AM | 11.1 ![7](/src/mta_od_data/bullets/7.svg) | 11.1 | 5,639 | 92% | 6,111 | 42% | 13,444 | 32% | 17,722 |
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,889 | 214% | 2,750 | 81% | 7,250 | 60% | 9,825 |
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,751 | 209% | 2,750 | 79% | 7,250 | 59% | 9,825 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,854 | 117% | 5,000 | 53% | 11,000 | 40% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,559 | 111% | 5,000 | 51% | 11,000 | 38% | 14,500 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,819 | 101% | 5,760 | 52% | 11,200 | 40% | 14,496 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,450 | 77% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 33 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,882 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| ![6](/src/mta_od_data/bullets/6.svg) | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,741 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| ![E](/src/mta_od_data/bullets/E.svg) | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 4,502 | 119% | 3,778 | 54% | 8,311 | 41% | 10,956 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 1:45 PM to 2:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 4,057 | 107% | 3,778 | 49% | 8,311 | 37% | 10,956 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,248 | 106% | 4,000 | 48% | 8,800 | 37% | 11,600 |
| ![4](/src/mta_od_data/bullets/4.svg) | Brooklyn Bridge-City Hall | Fulton St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,045 | 101% | 4,000 | 46% | 8,800 | 35% | 11,600 |
| ![N](/src/mta_od_data/bullets/N.svg) | 23 St | 14 St-Union Sq | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 4,069 | 94% | 4,320 | 48% | 8,400 | 37% | 10,872 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 5.4 ![N](/src/mta_od_data/bullets/N.svg) | 5.4 | 3,459 | 88% | 3,920 | 45% | 7,622 | 35% | 9,865 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,004 | 161% | 2,489 | 61% | 6,563 | 44% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | 42 St-PABT | 50 St | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,302 | 133% | 2,489 | 50% | 6,563 | 36% | 9,052 |
| ![A](/src/mta_od_data/bullets/A.svg) | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,729 | 113% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| ![A](/src/mta_od_data/bullets/A.svg) | 34 St-Penn Station | 42 St-PABT | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,920 | 88% | 3,300 | 34% | 8,700 | 24% | 12,150 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,662 | 102% | 3,600 | 52% | 7,000 | 40% | 9,060 |
| ![D](/src/mta_od_data/bullets/D.svg) | 47-50 Sts-Rockefeller Ctr | 7 Av | 3:45 PM to 4:45 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 3,387 | 86% | 3,920 | 44% | 7,622 | 34% | 9,865 |
| ![R](/src/mta_od_data/bullets/R.svg) | 34 St-Herald Sq | Times Sq-42 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 3,624 | 132% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| ![R](/src/mta_od_data/bullets/R.svg) | Times Sq-42 St | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,868 | 104% | 2,750 | 40% | 7,250 | 29% | 9,825 |
| ![3](/src/mta_od_data/bullets/3.svg) | Times Sq-42 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 3,269 | 109% | 3,000 | 50% | 6,600 | 38% | 8,700 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 3,225 | 98% | 3,278 | 45% | 7,211 | 34% | 9,506 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 6:15 PM to 7:15 PM | 7.1 ![5](/src/mta_od_data/bullets/5.svg) | 7.1 | 2,555 | 72% | 3,556 | 33% | 7,822 | 25% | 10,311 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 6:00 PM to 7:00 PM | 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 6.6 | 2,305 | 70% | 3,278 | 32% | 7,211 | 24% | 9,506 |
| ![J](/src/mta_od_data/bullets/J.svg) | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 2,198 | 66% | 3,324 | 25% | 8,764 | 19% | 11,877 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | 1:30 PM to 2:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 1,918 | 61% | 3,129 | 23% | 8,249 | 17% | 11,179 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,812 | 50% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 1:30 PM to 2:30 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,330 | 37% | 3,600 | 17% | 7,920 | 13% | 10,440 |
| ![G](/src/mta_od_data/bullets/G.svg) | Hoyt-Schermerhorn Sts | Fulton St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,801 | 82% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Nassau Av | Metropolitan Av | 4:45 PM to 5:45 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,711 | 82% | 2,078 | 31% | 5,478 | 22% | 7,650 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Marcy Av | 9:15 PM to 10:15 PM | 5 ![M](/src/mta_od_data/bullets/M.svg) | 5.0 | 852 | 39% | 2,200 | 15% | 5,800 | 11% | 7,860 |
| ![M](/src/mta_od_data/bullets/M.svg) | Central Av | Myrtle Av | 2:30 PM to 3:30 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 744 | 24% | 3,129 | 9% | 8,249 | 7% | 11,179 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 386 | 36% | 1,080 | 18% | 2,100 | 14% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 338 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 3:00 PM to 4:00 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 100 | 10% | 978 | 4% | 2,578 | 3% | 3,600 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 85 | 9% | 978 | 3% | 2,578 | 2% | 3,600 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,889 | 214% | 2,750 | 81% | 7,250 | 60% | 9,825 |
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,751 | 209% | 2,750 | 79% | 7,250 | 59% | 9,825 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| ![E](/src/mta_od_data/bullets/E.svg) | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,004 | 161% | 2,489 | 61% | 6,563 | 44% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | 42 St-PABT | 50 St | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,302 | 133% | 2,489 | 50% | 6,563 | 36% | 9,052 |
| ![7](/src/mta_od_data/bullets/7.svg) | 33 St-Rawson St | 40 St-Lowery St | 10:30 PM to 11:30 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,965 | 127% | 3,911 | 58% | 8,604 | 44% | 11,342 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | 9:30 AM to 10:30 AM | 10.6 ![7](/src/mta_od_data/bullets/7.svg) | 10.6 | 5,474 | 94% | 5,806 | 43% | 12,772 | 33% | 16,836 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | 96 St | 12:15 AM to 1:15 AM | 1 ![2](/src/mta_od_data/bullets/2.svg) | 1.0 | 603 | 121% | 500 | 55% | 1,100 | 42% | 1,450 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 4,502 | 119% | 3,778 | 54% | 8,311 | 41% | 10,956 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 5:30 PM to 6:30 PM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 3,613 | 108% | 3,333 | 49% | 7,333 | 37% | 9,667 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | 28 St | 4:00 PM to 5:00 PM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 3,007 | 104% | 2,880 | 54% | 5,600 | 41% | 7,248 |
| ![N](/src/mta_od_data/bullets/N.svg) | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 3,296 | 92% | 3,600 | 47% | 7,000 | 36% | 9,060 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,854 | 117% | 5,000 | 53% | 11,000 | 40% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | 6:00 PM to 7:00 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 5,153 | 113% | 4,556 | 51% | 10,022 | 39% | 13,211 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,188 | 103% | 5,040 | 53% | 9,800 | 41% | 12,684 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,450 | 77% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,662 | 102% | 3,600 | 52% | 7,000 | 40% | 9,060 |
| ![D](/src/mta_od_data/bullets/D.svg) | 47-50 Sts-Rockefeller Ctr | 7 Av | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,322 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| ![R](/src/mta_od_data/bullets/R.svg) | 34 St-Herald Sq | Times Sq-42 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 3,624 | 132% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| ![R](/src/mta_od_data/bullets/R.svg) | Times Sq-42 St | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,868 | 104% | 2,750 | 40% | 7,250 | 29% | 9,825 |
| ![3](/src/mta_od_data/bullets/3.svg) | Times Sq-42 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 3,269 | 109% | 3,000 | 50% | 6,600 | 38% | 8,700 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 3,225 | 98% | 3,278 | 45% | 7,211 | 34% | 9,506 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 3,753 | 107% | 3,500 | 49% | 7,700 | 37% | 10,150 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 4:00 PM to 5:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 3,558 | 102% | 3,500 | 46% | 7,700 | 35% | 10,150 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 33 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,882 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| ![6](/src/mta_od_data/bullets/6.svg) | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,741 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,575 | 115% | 6,600 | 44% | 17,400 | 32% | 23,580 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 10:45 AM to 11:45 AM | 12.6 ![L](/src/mta_od_data/bullets/L.svg) | 12.6 | 4,684 | 85% | 5,524 | 32% | 14,564 | 24% | 19,737 |
| ![A](/src/mta_od_data/bullets/A.svg) | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,729 | 113% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| ![A](/src/mta_od_data/bullets/A.svg) | 59 St-Columbus Circle | 72 St | 11:15 PM to 12:15 AM | 4.1 ![A](/src/mta_od_data/bullets/A.svg) | 4.1 | 2,127 | 94% | 2,261 | 36% | 5,961 | 26% | 8,325 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,685 | 96% | 1,760 | 36% | 4,640 | 27% | 6,288 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | 2:00 PM to 3:00 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 1,778 | 62% | 2,884 | 23% | 7,604 | 17% | 10,305 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,333 | 78% | 3,000 | 35% | 6,600 | 27% | 8,700 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 4:00 PM to 5:00 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,287 | 76% | 3,000 | 35% | 6,600 | 26% | 8,700 |
| ![G](/src/mta_od_data/bullets/G.svg) | Hoyt-Schermerhorn Sts | Fulton St | 7:00 PM to 8:00 PM | 5.6 ![G](/src/mta_od_data/bullets/G.svg) | 5.6 | 1,382 | 90% | 1,528 | 34% | 4,028 | 25% | 5,625 |
| ![G](/src/mta_od_data/bullets/G.svg) | Nassau Av | Metropolitan Av | 4:45 PM to 5:45 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,711 | 82% | 2,078 | 31% | 5,478 | 22% | 7,650 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,812 | 50% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 9:30 PM to 10:30 PM | 6 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 6.0 | 731 | 41% | 1,800 | 18% | 3,960 | 14% | 5,220 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 386 | 36% | 1,080 | 18% | 2,100 | 14% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 338 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Marcy Av | 9:15 PM to 10:15 PM | 5 ![M](/src/mta_od_data/bullets/M.svg) | 5.0 | 852 | 39% | 2,200 | 15% | 5,800 | 11% | 7,860 |
| ![M](/src/mta_od_data/bullets/M.svg) | Myrtle-Wyckoff Avs | Knickerbocker Av | 6:30 PM to 7:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 637 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 6:45 AM to 7:45 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 89 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 85 | 9% | 978 | 3% | 2,578 | 2% | 3,600 |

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
| Canarsie | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,575 | 115% | 6,600 | 44% | 17,400 | 32% | 23,580 |
| Canarsie | 1 Av | 3 Av | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,507 | 83% | 6,600 | 32% | 17,400 | 23% | 23,580 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,379 | 105% | 7,000 | 48% | 15,400 | 36% | 20,300 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,888 | 102% | 6,778 | 46% | 14,911 | 35% | 19,656 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,021 | 75% | 9,360 | 39% | 18,200 | 30% | 23,556 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5.6 ![N](/src/mta_od_data/bullets/N.svg) | 11.6 | 5,603 | 67% | 8,320 | 35% | 16,178 | 27% | 20,939 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 5.4 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.4 | 6,871 | 103% | 6,670 | 46% | 14,872 | 35% | 19,690 |
| Broadway local | 23 St | 14 St-Union Sq | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,317 | 89% | 7,070 | 40% | 15,650 | 31% | 20,697 |
| 8 Av local | 42 St-PABT | 50 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 6,532 | 125% | 5,239 | 47% | 13,813 | 35% | 18,877 |
| 8 Av local | 50 St | 42 St-PABT | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,493 | 105% | 5,239 | 40% | 13,813 | 29% | 18,877 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 5:00 PM to 6:00 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,520 | 87% | 7,517 | 39% | 16,537 | 30% | 21,798 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:00 AM to 10:00 AM | 11.1 ![7](/src/mta_od_data/bullets/7.svg) | 11.1 | 5,639 | 92% | 6,111 | 42% | 13,444 | 32% | 17,722 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 4:30 PM to 5:30 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,474 | 86% | 7,517 | 39% | 16,537 | 30% | 21,798 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,015 | 91% | 5,500 | 41% | 12,100 | 31% | 15,950 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,375 | 91% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,297 | 90% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,889 | 214% | 2,750 | 81% | 7,250 | 60% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,696 | 207% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,854 | 117% | 5,000 | 53% | 11,000 | 40% | 14,500 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,559 | 111% | 5,000 | 51% | 11,000 | 38% | 14,500 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,819 | 101% | 5,760 | 52% | 11,200 | 40% | 14,496 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,450 | 77% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,804 | 100% | 5,789 | 38% | 15,263 | 27% | 21,202 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,840 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,788 | 210% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,751 | 209% | 2,750 | 79% | 7,250 | 59% | 9,825 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,679 | 98% | 5,789 | 37% | 15,263 | 27% | 21,202 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 12:00 PM to 1:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,861 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Queens Blvd local | 36 St | Steinway St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,383 | 89% | 6,050 | 34% | 15,950 | 25% | 21,615 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 8:15 AM to 9:15 AM | 5.6 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 10.1 | 3,683 | 66% | 5,561 | 25% | 14,661 | 19% | 19,868 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 11.4 | 5,379 | 74% | 7,220 | 33% | 16,322 | 24% | 22,015 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:30 PM to 2:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,997 | 72% | 6,900 | 32% | 15,700 | 24% | 21,210 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,330 | 76% | 7,000 | 35% | 15,400 | 26% | 20,300 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6.4 ![5](/src/mta_od_data/bullets/5.svg) | 14.4 | 4,710 | 65% | 7,222 | 30% | 15,889 | 22% | 20,944 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,173 | 74% | 7,000 | 34% | 15,400 | 25% | 20,300 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 4,921 | 73% | 6,778 | 33% | 14,911 | 25% | 19,656 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,092 | 185% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,855 | 177% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| Lexington Av local | Grand Central-42 St | 33 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,882 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,741 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,696 | 82% | 5,760 | 42% | 11,200 | 32% | 14,496 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,524 | 61% | 5,760 | 31% | 11,200 | 24% | 14,496 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:45 PM to 6:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,659 | 85% | 5,500 | 32% | 14,500 | 24% | 19,650 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:30 AM to 9:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,811 | 69% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| 4 Av express | Atlantic Av | 36 St | 5:45 PM to 6:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,534 | 57% | 7,920 | 29% | 15,400 | 23% | 19,932 |
| 4 Av express | 36 St | Atlantic Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,531 | 63% | 7,200 | 32% | 14,000 | 25% | 18,120 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,225 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,089 | 149% | 2,750 | 56% | 7,250 | 42% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,223 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,181 | 152% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,137 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 1:45 PM to 2:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,185 | 64% | 5,000 | 29% | 11,000 | 22% | 14,500 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,523 | 61% | 5,760 | 31% | 11,200 | 24% | 14,496 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,717 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 14.6 | 3,457 | 47% | 7,278 | 22% | 16,011 | 16% | 21,106 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,698 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 12:45 PM to 1:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,285 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,662 | 102% | 3,600 | 52% | 7,000 | 40% | 9,060 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,280 | 91% | 3,600 | 47% | 7,000 | 36% | 9,060 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,637 | 52% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 1:30 PM to 2:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,131 | 45% | 7,000 | 20% | 15,400 | 15% | 20,300 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,628 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,611 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Brighton local | Prospect Park | Parkside Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,577 | 62% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Brighton local | Parkside Av | Prospect Park | 9:30 AM to 10:30 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,687 | 53% | 5,040 | 27% | 9,800 | 21% | 12,684 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 2:30 PM to 3:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,468 | 50% | 7,000 | 23% | 15,400 | 17% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,451 | 51% | 6,778 | 23% | 14,911 | 18% | 19,656 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 3:45 PM to 4:45 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 3,387 | 86% | 3,920 | 44% | 7,622 | 34% | 9,865 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,003 | 83% | 3,600 | 43% | 7,000 | 33% | 9,060 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 2:15 PM to 3:15 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,320 | 47% | 7,000 | 22% | 15,400 | 16% | 20,300 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:45 PM to 5:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,247 | 46% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Culver local | Bergen St | Carroll St | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.6 | 3,291 | 68% | 4,828 | 26% | 12,728 | 19% | 17,475 |
| Culver local | Carroll St | Bergen St | 12:30 PM to 1:30 PM | 7.4 ![G](/src/mta_od_data/bullets/G.svg) 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,235 | 63% | 5,103 | 24% | 13,453 | 18% | 18,454 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:45 AM to 8:45 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 5.1 ![5](/src/mta_od_data/bullets/5.svg) | 11.8 | 2,853 | 48% | 5,889 | 22% | 12,956 | 17% | 17,078 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.6 | 2,845 | 42% | 6,778 | 19% | 14,911 | 14% | 19,656 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,833 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,487 | 69% | 3,600 | 36% | 7,000 | 27% | 9,060 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,808 | 85% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,395 | 73% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:45 PM to 6:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 14.1 | 2,800 | 45% | 6,209 | 17% | 16,369 | 13% | 22,183 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 12:45 PM to 1:45 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 2,419 | 39% | 6,258 | 15% | 16,498 | 11% | 22,357 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,699 | 67% | 4,000 | 31% | 8,800 | 23% | 11,600 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 6.7 ![4](/src/mta_od_data/bullets/4.svg) | 6.7 | 2,155 | 65% | 3,333 | 29% | 7,333 | 22% | 9,667 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,698 | 98% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| 4 Av local | Union St | Atlantic Av | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,119 | 77% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,615 | 95% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,165 | 87% | 2,489 | 33% | 6,563 | 24% | 9,052 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,575 | 72% | 3,600 | 37% | 7,000 | 28% | 9,060 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 3:45 PM to 4:45 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 2,478 | 62% | 4,000 | 32% | 7,778 | 25% | 10,067 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 4:45 PM to 5:45 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 2,573 | 34% | 7,517 | 16% | 16,537 | 12% | 21,798 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 4:15 PM to 5:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 2,194 | 29% | 7,517 | 13% | 16,537 | 10% | 21,798 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,511 | 50% | 5,000 | 23% | 11,000 | 17% | 14,500 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,790 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Jamaica local | Marcy Av | Hewes St | 6:15 PM to 7:15 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) | 14.1 | 2,409 | 39% | 6,209 | 15% | 16,369 | 11% | 22,183 |
| Jamaica local | Hewes St | Marcy Av | 11:15 AM to 12:15 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 2,134 | 34% | 6,258 | 13% | 16,498 | 10% | 22,357 |
| Concourse local | 145 St | 155 St | 5:00 PM to 6:00 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 2,397 | 60% | 4,000 | 31% | 7,778 | 24% | 10,067 |
| Concourse local | 155 St | 145 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,077 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,265 | 52% | 4,320 | 27% | 8,400 | 21% | 10,872 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,903 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:30 PM to 5:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 2,228 | 59% | 3,778 | 27% | 8,311 | 20% | 10,956 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,199 | 55% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:30 PM to 5:30 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 2,220 | 57% | 3,920 | 29% | 7,622 | 23% | 9,865 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,965 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 2,198 | 66% | 3,324 | 25% | 8,764 | 19% | 11,877 |
| Nassau St | Bowery | Canal St | 2:30 PM to 3:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 1,786 | 57% | 3,129 | 22% | 8,249 | 16% | 11,179 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,108 | 59% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,050 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Nostrand Av | President St | Sterling St | 6:15 PM to 7:15 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) | 7.1 | 2,102 | 59% | 3,556 | 27% | 7,822 | 20% | 10,311 |
| Nostrand Av | Sterling St | President St | 12:30 PM to 1:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 1,909 | 51% | 3,778 | 23% | 8,311 | 17% | 10,956 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:45 PM to 6:45 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) | 7.1 | 2,055 | 58% | 3,556 | 26% | 7,822 | 20% | 10,311 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 12:15 PM to 1:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 2,002 | 53% | 3,778 | 24% | 8,311 | 18% | 10,956 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,000 | 56% | 3,600 | 29% | 7,000 | 22% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,923 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,932 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 8:45 AM to 9:45 AM | 7.6 ![6](/src/mta_od_data/bullets/6.svg) | 7.6 | 1,284 | 34% | 3,778 | 15% | 8,311 | 12% | 10,956 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:15 PM to 7:15 PM | 7.6 ![4](/src/mta_od_data/bullets/4.svg) | 7.6 | 1,930 | 51% | 3,778 | 23% | 8,311 | 18% | 10,956 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,834 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,872 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,640 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:30 PM to 7:30 PM | 6.4 ![A](/src/mta_od_data/bullets/A.svg) | 6.4 | 1,854 | 52% | 3,544 | 20% | 9,344 | 14% | 13,050 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,818 | 55% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,812 | 50% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 1:30 PM to 2:30 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,330 | 37% | 3,600 | 17% | 7,920 | 13% | 10,440 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,810 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,545 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,801 | 82% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Crosstown | Nassau Av | Metropolitan Av | 4:45 PM to 5:45 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,711 | 82% | 2,078 | 31% | 5,478 | 22% | 7,650 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,765 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Pelham local | Cypress Av | Brook Av | 7:15 AM to 8:15 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 1,232 | 35% | 3,556 | 16% | 7,822 | 12% | 10,311 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,704 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,604 | 58% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,359 | 41% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,340 | 41% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,303 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,180 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,275 | 61% | 2,078 | 23% | 5,478 | 17% | 7,650 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,180 | 57% | 2,078 | 22% | 5,478 | 15% | 7,650 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,269 | 36% | 3,520 | 14% | 9,280 | 10% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:30 AM to 8:30 AM | 5.6 ![J](/src/mta_od_data/bullets/J.svg) | 5.6 | 1,148 | 47% | 2,444 | 18% | 6,444 | 13% | 8,733 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:15 PM to 5:15 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 970 | 30% | 3,278 | 13% | 7,211 | 10% | 9,506 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 1:45 PM to 2:45 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 935 | 29% | 3,278 | 13% | 7,211 | 10% | 9,506 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:15 PM to 5:15 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 865 | 26% | 3,324 | 10% | 8,764 | 7% | 11,877 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 749 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 812 | 14% | 5,760 | 7% | 11,200 | 6% | 14,496 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 805 | 14% | 5,760 | 7% | 11,200 | 6% | 14,496 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7.6 ![M](/src/mta_od_data/bullets/M.svg) | 7.6 | 766 | 23% | 3,324 | 9% | 8,764 | 6% | 11,877 |
| Myrtle Av | Central Av | Myrtle Av | 2:30 PM to 3:30 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 744 | 24% | 3,129 | 9% | 8,249 | 7% | 11,179 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 623 | 38% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 484 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 2:30 PM to 3:30 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 557 | 18% | 3,056 | 7% | 8,056 | 5% | 10,917 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 5.4 | 325 | 11% | 2,994 | 4% | 7,894 | 3% | 10,698 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 553 | 11% | 5,000 | 5% | 11,000 | 4% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 1:45 PM to 2:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 430 | 9% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:15 AM to 8:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 498 | 15% | 3,333 | 7% | 7,333 | 5% | 9,667 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 469 | 12% | 3,778 | 6% | 8,311 | 4% | 10,956 |
| Dyre Av | E 180 St | Morris Park | 3:45 PM to 4:45 PM | 6.4 ![5](/src/mta_od_data/bullets/5.svg) | 6.4 | 459 | 14% | 3,222 | 6% | 7,089 | 5% | 9,344 |
| Dyre Av | Morris Park | E 180 St | 8:15 AM to 9:15 AM | 6.1 ![5](/src/mta_od_data/bullets/5.svg) | 6.1 | 395 | 13% | 3,056 | 6% | 6,722 | 4% | 8,861 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 6:45 PM to 7:45 PM | 5.6 ![E](/src/mta_od_data/bullets/E.svg) | 5.6 | 451 | 15% | 3,056 | 6% | 8,056 | 4% | 10,917 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 3:30 PM to 4:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 253 | 9% | 2,750 | 3% | 7,250 | 3% | 9,825 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 437 | 8% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 372 | 6% | 5,760 | 3% | 11,200 | 3% | 14,496 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 386 | 36% | 1,080 | 18% | 2,100 | 14% | 2,718 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 338 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 4:00 PM to 5:00 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 274 | 9% | 3,056 | 3% | 8,056 | 3% | 10,917 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 139 | 5% | 2,750 | 2% | 7,250 | 1% | 9,825 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:45 PM to 5:45 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 242 | 6% | 3,920 | 3% | 7,622 | 2% | 9,865 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 213 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 3:00 PM to 4:00 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 100 | 10% | 978 | 4% | 2,578 | 3% | 3,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 85 | 9% | 978 | 3% | 2,578 | 2% | 3,600 |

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
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,889 | 214% | 2,750 | 81% | 7,250 | 60% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,696 | 207% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,788 | 210% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,751 | 209% | 2,750 | 79% | 7,250 | 59% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,092 | 185% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,855 | 177% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,906 | 157% | 2,489 | 60% | 6,563 | 43% | 9,052 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,159 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,225 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,089 | 149% | 2,750 | 56% | 7,250 | 42% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,223 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,181 | 152% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 10:30 PM to 11:30 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,965 | 127% | 3,911 | 58% | 8,604 | 44% | 11,342 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9.6 ![7](/src/mta_od_data/bullets/7.svg) | 9.6 | 4,937 | 94% | 5,256 | 43% | 11,562 | 32% | 15,241 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,854 | 117% | 5,000 | 53% | 11,000 | 40% | 14,500 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 6:00 PM to 7:00 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 5,153 | 113% | 4,556 | 51% | 10,022 | 39% | 13,211 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,188 | 103% | 5,040 | 53% | 9,800 | 41% | 12,684 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,450 | 77% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,662 | 102% | 3,600 | 52% | 7,000 | 40% | 9,060 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,280 | 91% | 3,600 | 47% | 7,000 | 36% | 9,060 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,736 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,675 | 134% | 2,750 | 51% | 7,250 | 37% | 9,825 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 7,349 | 108% | 6,778 | 49% | 14,911 | 37% | 19,656 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 6:00 PM to 7:00 PM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.7 | 6,594 | 104% | 6,333 | 47% | 13,933 | 36% | 18,367 |
| Flushing local | 61 St-Woodside | 69 St | 10:30 PM to 11:30 PM | 6.6 ![7](/src/mta_od_data/bullets/7.svg) | 6.6 | 3,805 | 106% | 3,606 | 48% | 7,932 | 36% | 10,456 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:30 AM to 10:30 AM | 10.6 ![7](/src/mta_od_data/bullets/7.svg) | 10.6 | 5,474 | 94% | 5,806 | 43% | 12,772 | 33% | 16,836 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,322 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,003 | 83% | 3,600 | 43% | 7,000 | 33% | 9,060 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,751 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) 4.6 ![N](/src/mta_od_data/bullets/N.svg) | 9.6 | 5,844 | 97% | 6,030 | 43% | 13,628 | 32% | 18,080 |
| Lexington Av local | Grand Central-42 St | 33 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,882 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,741 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,575 | 115% | 6,600 | 44% | 17,400 | 32% | 23,580 |
| Canarsie | 1 Av | 3 Av | 10:45 AM to 11:45 AM | 12.6 ![L](/src/mta_od_data/bullets/L.svg) | 12.6 | 4,684 | 85% | 5,524 | 32% | 14,564 | 24% | 19,737 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,729 | 113% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,920 | 88% | 3,300 | 34% | 8,700 | 24% | 12,150 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,696 | 82% | 5,760 | 42% | 11,200 | 32% | 14,496 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 3,212 | 74% | 4,320 | 38% | 8,400 | 30% | 10,872 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,375 | 91% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,297 | 90% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,833 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,487 | 69% | 3,600 | 36% | 7,000 | 27% | 9,060 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 11:00 PM to 12:00 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,587 | 103% | 2,506 | 39% | 6,606 | 28% | 9,225 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 12:00 PM to 1:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,861 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,021 | 75% | 9,360 | 39% | 18,200 | 30% | 23,556 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5.6 ![N](/src/mta_od_data/bullets/N.svg) | 11.6 | 5,603 | 67% | 8,320 | 35% | 16,178 | 27% | 20,939 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 6:15 PM to 7:15 PM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 4,012 | 84% | 4,778 | 38% | 10,511 | 29% | 13,856 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 8:45 AM to 9:45 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 2,486 | 70% | 3,556 | 32% | 7,822 | 24% | 10,311 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,804 | 100% | 5,789 | 38% | 15,263 | 27% | 21,202 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,840 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:00 PM to 12:00 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,492 | 99% | 2,506 | 38% | 6,606 | 27% | 9,225 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,165 | 87% | 2,489 | 33% | 6,563 | 24% | 9,052 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,698 | 98% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| 4 Av local | Union St | Atlantic Av | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,119 | 77% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,575 | 72% | 3,600 | 37% | 7,000 | 28% | 9,060 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,313 | 64% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| Queens Blvd local | 36 St | Steinway St | 10:45 PM to 11:45 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) 4.4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,787 | 97% | 4,950 | 37% | 13,050 | 27% | 17,685 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,651 | 96% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| Culver local | Bergen St | Jay St-MetroTech | 12:30 PM to 1:30 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 2,389 | 95% | 2,506 | 36% | 6,606 | 27% | 8,952 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,543 | 92% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 11:15 PM to 12:15 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) | 4.6 | 1,799 | 79% | 2,278 | 36% | 5,011 | 27% | 6,606 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 5.7 ![2](/src/mta_od_data/bullets/2.svg) | 5.7 | 1,915 | 68% | 2,833 | 31% | 6,233 | 23% | 8,217 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 6:45 PM to 7:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5.6 ![2](/src/mta_od_data/bullets/2.svg) | 11.6 | 4,515 | 78% | 5,778 | 36% | 12,711 | 27% | 16,756 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 4,740 | 73% | 6,500 | 33% | 14,300 | 25% | 18,850 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,637 | 93% | 1,760 | 35% | 4,640 | 26% | 6,288 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 1:30 PM to 2:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 2,403 | 40% | 6,013 | 15% | 15,853 | 11% | 21,484 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 11:30 PM to 12:30 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) | 4.6 | 1,760 | 77% | 2,278 | 35% | 5,011 | 27% | 6,606 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 5:00 AM to 6:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,028 | 69% | 1,500 | 31% | 3,300 | 24% | 4,350 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 11:15 PM to 12:15 AM | 4.6 ![4](/src/mta_od_data/bullets/4.svg) | 4.6 | 1,746 | 77% | 2,278 | 35% | 5,011 | 26% | 6,606 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 2:45 PM to 3:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,508 | 69% | 6,500 | 32% | 14,300 | 24% | 18,850 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 7:00 PM to 8:00 PM | 5.6 ![G](/src/mta_od_data/bullets/G.svg) | 5.6 | 1,382 | 90% | 1,528 | 34% | 4,028 | 25% | 5,625 |
| Crosstown | Nassau Av | Metropolitan Av | 4:45 PM to 5:45 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,711 | 82% | 2,078 | 31% | 5,478 | 22% | 7,650 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 5:15 AM to 6:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,128 | 75% | 1,500 | 34% | 3,300 | 26% | 4,350 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:00 PM to 5:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 2,406 | 69% | 3,500 | 31% | 7,700 | 24% | 10,150 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 5:00 AM to 6:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,121 | 75% | 1,500 | 34% | 3,300 | 26% | 4,350 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6.4 ![5](/src/mta_od_data/bullets/5.svg) | 13.4 | 3,615 | 54% | 6,722 | 24% | 14,789 | 19% | 19,494 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,159 | 63% | 5,040 | 32% | 9,800 | 25% | 12,684 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,248 | 64% | 5,040 | 33% | 9,800 | 26% | 12,684 |
| Brighton local | Parkside Av | Prospect Park | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,349 | 54% | 4,320 | 28% | 8,400 | 22% | 10,872 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,248 | 64% | 5,040 | 33% | 9,800 | 26% | 12,684 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,628 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| 4 Av express | 36 St | Atlantic Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,531 | 63% | 7,200 | 32% | 14,000 | 25% | 18,120 |
| 4 Av express | 36 St | 59 St | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,087 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,808 | 85% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,395 | 73% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Jamaica local | Marcy Av | Hewes St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,495 | 85% | 1,760 | 32% | 4,640 | 24% | 6,288 |
| Jamaica local | Kosciuszko St | Myrtle Av | 8:30 AM to 9:30 AM | 5.6 ![J](/src/mta_od_data/bullets/J.svg) | 5.6 | 944 | 39% | 2,444 | 15% | 6,444 | 11% | 8,733 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 7:30 PM to 8:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,752 | 70% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 10:30 AM to 11:30 AM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) | 6.1 | 1,717 | 56% | 3,056 | 26% | 6,722 | 19% | 8,861 |
| Concourse local | 145 St | 155 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,196 | 61% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Concourse local | 155 St | 145 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,077 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3.6 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.6 | 1,540 | 60% | 2,560 | 31% | 4,978 | 24% | 6,443 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,050 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 12:00 AM to 1:00 AM | 3.6 ![2](/src/mta_od_data/bullets/2.svg) | 3.6 | 1,193 | 67% | 1,778 | 30% | 3,911 | 23% | 5,156 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 5:00 AM to 6:00 AM | 3.6 ![2](/src/mta_od_data/bullets/2.svg) | 3.6 | 1,018 | 57% | 1,778 | 26% | 3,911 | 20% | 5,156 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 4.4 ![D](/src/mta_od_data/bullets/D.svg) | 4.4 | 1,859 | 58% | 3,200 | 30% | 6,222 | 23% | 8,053 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,965 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Nostrand Av | President St | Sterling St | 7:30 PM to 8:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,639 | 66% | 2,500 | 30% | 5,500 | 23% | 7,250 |
| Nostrand Av | Sterling St | President St | 10:30 AM to 11:30 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 1,771 | 53% | 3,333 | 24% | 7,333 | 18% | 9,667 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,000 | 56% | 3,600 | 29% | 7,000 | 22% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,923 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Sea Beach | 59 St | 8 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,948 | 54% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,903 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 7:45 PM to 8:45 PM | 5.6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 10.6 | 3,151 | 60% | 5,278 | 27% | 11,611 | 21% | 15,306 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 1:45 PM to 2:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,114 | 46% | 6,778 | 21% | 14,911 | 16% | 19,656 |
| Nassau St | Canal St | Bowery | 6:15 PM to 7:15 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 2,018 | 70% | 2,884 | 27% | 7,604 | 20% | 10,305 |
| Nassau St | Delancey St-Essex St | Bowery | 2:15 PM to 3:15 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 1,657 | 57% | 2,884 | 22% | 7,604 | 16% | 10,305 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 6:45 PM to 7:45 PM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) 5.4 ![3](/src/mta_od_data/bullets/3.svg) | 11.6 | 3,319 | 57% | 5,778 | 26% | 12,711 | 20% | 16,756 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 2:30 PM to 3:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,239 | 48% | 6,778 | 22% | 14,911 | 16% | 19,656 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,872 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,640 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,810 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,545 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:30 PM to 7:30 PM | 7.1 ![4](/src/mta_od_data/bullets/4.svg) | 7.1 | 1,929 | 54% | 3,556 | 25% | 7,822 | 19% | 10,311 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 6:00 AM to 7:00 AM | 1.7 ![4](/src/mta_od_data/bullets/4.svg) | 1.7 | 402 | 48% | 833 | 22% | 1,833 | 17% | 2,417 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 1:30 PM to 2:30 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,619 | 46% | 3,500 | 21% | 7,700 | 16% | 10,150 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,432 | 54% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 9:00 AM to 10:00 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.7 | 2,975 | 51% | 5,833 | 23% | 12,833 | 18% | 16,917 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,704 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,604 | 58% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,275 | 61% | 2,078 | 23% | 5,478 | 17% | 7,650 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 6:15 PM to 7:15 PM | 6.9 ![G](/src/mta_od_data/bullets/G.svg) | 6.9 | 1,117 | 59% | 1,894 | 22% | 4,994 | 16% | 6,975 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,812 | 50% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:30 PM to 10:30 PM | 6 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 6.0 | 731 | 41% | 1,800 | 18% | 3,960 | 14% | 5,220 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,511 | 50% | 5,000 | 23% | 11,000 | 17% | 14,500 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 9:30 AM to 10:30 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 1,533 | 43% | 3,556 | 20% | 7,822 | 15% | 10,311 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,818 | 55% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,812 | 55% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 386 | 36% | 1,080 | 18% | 2,100 | 14% | 2,718 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 338 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 1,070 | 48% | 2,249 | 18% | 5,929 | 13% | 8,035 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,154 | 37% | 3,080 | 14% | 8,120 | 10% | 11,004 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 1:15 PM to 2:15 PM | 9.1 ![7](/src/mta_od_data/bullets/7.svg) | 9.1 | 1,989 | 40% | 5,011 | 18% | 11,024 | 14% | 14,532 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 12:30 PM to 1:30 PM | 9.1 ![7](/src/mta_od_data/bullets/7.svg) | 9.1 | 1,865 | 37% | 5,011 | 17% | 11,024 | 13% | 14,532 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,303 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,180 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:15 AM to 6:15 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) | 3.6 | 688 | 39% | 1,778 | 18% | 3,911 | 13% | 5,156 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,932 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Pelham local | Brook Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 6.1 ![6](/src/mta_od_data/bullets/6.svg) | 6.1 | 1,106 | 36% | 3,056 | 16% | 6,722 | 12% | 8,861 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,765 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,359 | 41% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,340 | 41% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 623 | 38% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 484 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 3:45 PM to 4:45 PM | 5.4 ![3](/src/mta_od_data/bullets/3.svg) | 5.4 | 851 | 31% | 2,722 | 14% | 5,989 | 11% | 7,894 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 3.8 ![3](/src/mta_od_data/bullets/3.svg) 1.8 ![4](/src/mta_od_data/bullets/4.svg) | 5.6 | 832 | 30% | 2,778 | 14% | 6,111 | 10% | 8,056 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:30 PM to 6:30 PM | 5.4 ![J](/src/mta_od_data/bullets/J.svg) | 5.4 | 757 | 32% | 2,396 | 12% | 6,316 | 9% | 8,559 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 8:00 AM to 9:00 AM | 4.6 ![J](/src/mta_od_data/bullets/J.svg) | 4.6 | 592 | 30% | 2,004 | 11% | 5,284 | 8% | 7,161 |
| Myrtle Av | Myrtle Av | Central Av | 7:30 PM to 8:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 693 | 26% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 6:30 PM to 7:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 637 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 3:30 PM to 4:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 712 | 14% | 5,040 | 7% | 9,800 | 6% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 805 | 14% | 5,760 | 7% | 11,200 | 6% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 509 | 19% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 6:15 PM to 7:15 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 295 | 12% | 2,506 | 4% | 6,606 | 3% | 8,952 |
| Dyre Av | E 180 St | Morris Park | 4:45 PM to 5:45 PM | 5.6 ![5](/src/mta_od_data/bullets/5.svg) | 5.6 | 428 | 15% | 2,778 | 7% | 6,111 | 5% | 8,056 |
| Dyre Av | Morris Park | E 180 St | 6:30 AM to 7:30 AM | 4.7 ![5](/src/mta_od_data/bullets/5.svg) | 4.7 | 317 | 14% | 2,333 | 6% | 5,133 | 5% | 6,767 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:15 AM to 8:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 498 | 15% | 3,333 | 7% | 7,333 | 5% | 9,667 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 469 | 12% | 3,778 | 6% | 8,311 | 4% | 10,956 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 413 | 15% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 3:30 PM to 4:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 253 | 9% | 2,750 | 3% | 7,250 | 3% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 6.6 ![6](/src/mta_od_data/bullets/6.svg) | 6.6 | 390 | 12% | 3,278 | 5% | 7,211 | 4% | 9,506 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 553 | 11% | 5,000 | 5% | 11,000 | 4% | 14,500 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 6:45 AM to 7:45 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 89 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 85 | 9% | 978 | 3% | 2,578 | 2% | 3,600 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 437 | 8% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 352 | 7% | 5,040 | 4% | 9,800 | 3% | 12,684 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:00 PM to 4:00 PM | 4.4 ![F](/src/mta_od_data/bullets/F.svg) | 4.4 | 250 | 10% | 2,444 | 4% | 6,444 | 3% | 8,733 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 139 | 5% | 2,750 | 2% | 7,250 | 1% | 9,825 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 230 | 6% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 213 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |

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
| Canarsie | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,575 | 115% | 6,600 | 44% | 17,400 | 32% | 23,580 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,436 | 113% | 6,600 | 43% | 17,400 | 32% | 23,580 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 7,379 | 105% | 7,000 | 48% | 15,400 | 36% | 20,300 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,021 | 75% | 9,360 | 39% | 18,200 | 30% | 23,556 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,888 | 102% | 6,778 | 46% | 14,911 | 35% | 19,656 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 5.4 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.4 | 6,871 | 103% | 6,670 | 46% | 14,872 | 35% | 19,690 |
| Canarsie | 1 Av | Bedford Av | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,722 | 102% | 6,600 | 39% | 17,400 | 29% | 23,580 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,699 | 99% | 6,778 | 45% | 14,911 | 34% | 19,656 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,692 | 105% | 6,350 | 47% | 14,250 | 35% | 18,885 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:00 PM to 6:00 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,592 | 94% | 7,000 | 43% | 15,400 | 32% | 20,300 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,539 | 96% | 6,778 | 44% | 14,911 | 33% | 19,656 |
| 8 Av local | 42 St-PABT | 50 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 6,532 | 125% | 5,239 | 47% | 13,813 | 35% | 18,877 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 5:00 PM to 6:00 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,520 | 87% | 7,517 | 39% | 16,537 | 30% | 21,798 |
| Broadway local | 23 St | 28 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,495 | 102% | 6,350 | 46% | 14,250 | 34% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 4:30 PM to 5:30 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,474 | 86% | 7,517 | 39% | 16,537 | 30% | 21,798 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 1:30 PM to 2:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,430 | 95% | 6,778 | 43% | 14,911 | 33% | 19,656 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,375 | 91% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Broadway local | 23 St | 14 St-Union Sq | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,317 | 89% | 7,070 | 40% | 15,650 | 31% | 20,697 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,297 | 90% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Broadway local | 34 St-Herald Sq | 28 St | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,263 | 89% | 7,070 | 40% | 15,650 | 30% | 20,697 |
| Broadway local | 49 St | Times Sq-42 St | 3:45 PM to 4:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,176 | 87% | 7,070 | 39% | 15,650 | 30% | 20,697 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:45 PM to 5:45 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,165 | 82% | 7,517 | 37% | 16,537 | 28% | 21,798 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 5:00 PM to 6:00 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,144 | 82% | 7,517 | 37% | 16,537 | 28% | 21,798 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 6:15 PM to 7:15 PM | 5.4 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.4 | 6,078 | 111% | 5,461 | 42% | 14,397 | 31% | 19,682 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,043 | 95% | 6,350 | 42% | 14,250 | 32% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 4:15 PM to 5:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,972 | 79% | 7,517 | 36% | 16,537 | 27% | 21,798 |
| Canarsie | Bedford Av | Lorimer St | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,929 | 90% | 6,600 | 34% | 17,400 | 25% | 23,580 |
| Broadway local | 14 St-Union Sq | 23 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,899 | 93% | 6,350 | 41% | 14,250 | 31% | 18,885 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,889 | 214% | 2,750 | 81% | 7,250 | 60% | 9,825 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,854 | 117% | 5,000 | 53% | 11,000 | 40% | 14,500 |
| Broadway local | 28 St | 23 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,836 | 92% | 6,350 | 41% | 14,250 | 31% | 18,885 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,819 | 101% | 5,760 | 52% | 11,200 | 40% | 14,496 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,804 | 100% | 5,789 | 38% | 15,263 | 27% | 21,202 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,788 | 210% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,751 | 209% | 2,750 | 79% | 7,250 | 59% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,696 | 207% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 5:15 PM to 6:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,681 | 76% | 7,517 | 34% | 16,537 | 26% | 21,798 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,679 | 98% | 5,789 | 37% | 15,263 | 27% | 21,202 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,652 | 206% | 2,750 | 78% | 7,250 | 58% | 9,825 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 5.4 | 5,647 | 189% | 2,994 | 72% | 7,894 | 53% | 10,698 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:00 AM to 10:00 AM | 11.1 ![7](/src/mta_od_data/bullets/7.svg) | 11.1 | 5,639 | 92% | 6,111 | 42% | 13,444 | 32% | 17,722 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:15 PM to 6:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,621 | 75% | 7,517 | 34% | 16,537 | 26% | 21,798 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 3:45 PM to 4:45 PM | 5.6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.6 | 5,609 | 83% | 6,750 | 37% | 15,028 | 28% | 19,892 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5.6 ![N](/src/mta_od_data/bullets/N.svg) | 11.6 | 5,603 | 67% | 8,320 | 35% | 16,178 | 27% | 20,939 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,559 | 111% | 5,000 | 51% | 11,000 | 38% | 14,500 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 5:00 PM to 6:00 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,538 | 74% | 7,517 | 33% | 16,537 | 25% | 21,798 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 5:15 PM to 6:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,511 | 73% | 7,517 | 33% | 16,537 | 25% | 21,798 |
| Canarsie | 1 Av | 3 Av | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,507 | 83% | 6,600 | 32% | 17,400 | 23% | 23,580 |
| 8 Av local | 50 St | 42 St-PABT | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,493 | 105% | 5,239 | 40% | 13,813 | 29% | 18,877 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 4:45 PM to 5:45 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,487 | 73% | 7,517 | 33% | 16,537 | 25% | 21,798 |
| Lexington Av express | 59 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,485 | 78% | 7,000 | 36% | 15,400 | 27% | 20,300 |
| Canarsie | 3 Av | 14 St-Union Sq | 2:30 PM to 3:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,470 | 83% | 6,600 | 31% | 17,400 | 23% | 23,580 |
| Broadway-7 Av express | 14 St | Chambers St | 4:15 PM to 5:15 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.1 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 5,468 | 81% | 6,778 | 37% | 14,911 | 28% | 19,656 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,463 | 94% | 5,789 | 36% | 15,263 | 26% | 21,202 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 5:15 PM to 6:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,451 | 73% | 7,517 | 33% | 16,537 | 25% | 21,798 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,438 | 198% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 5:15 PM to 6:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,434 | 72% | 7,517 | 33% | 16,537 | 25% | 21,798 |
| Broadway-7 Av express | Chambers St | 14 St | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 5,433 | 80% | 6,778 | 36% | 14,911 | 28% | 19,656 |
| Lexington Av express | Grand Central-42 St | 59 St | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,399 | 77% | 7,000 | 35% | 15,400 | 27% | 20,300 |
| Broadway-7 Av express | 96 St | 72 St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,398 | 77% | 7,000 | 35% | 15,400 | 27% | 20,300 |
| Queens Blvd local | 36 St | Steinway St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,383 | 89% | 6,050 | 34% | 15,950 | 25% | 21,615 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 11.4 | 5,379 | 74% | 7,220 | 33% | 16,322 | 24% | 22,015 |
| Broadway express | 14 St-Union Sq | Canal St | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,378 | 93% | 5,760 | 48% | 11,200 | 37% | 14,496 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,331 | 81% | 6,600 | 31% | 17,400 | 23% | 23,580 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,330 | 76% | 7,000 | 35% | 15,400 | 26% | 20,300 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,329 | 194% | 2,750 | 74% | 7,250 | 54% | 9,825 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,313 | 76% | 7,000 | 34% | 15,400 | 26% | 20,300 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,310 | 80% | 6,600 | 31% | 17,400 | 23% | 23,580 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,302 | 106% | 5,000 | 48% | 11,000 | 37% | 14,500 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,279 | 106% | 5,000 | 48% | 11,000 | 36% | 14,500 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,274 | 192% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,267 | 91% | 5,789 | 35% | 15,263 | 25% | 21,202 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,262 | 91% | 5,760 | 47% | 11,200 | 36% | 14,496 |
| Canarsie | Bedford Av | 1 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,255 | 80% | 6,600 | 30% | 17,400 | 22% | 23,580 |
| Broadway local | Times Sq-42 St | 49 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,239 | 83% | 6,350 | 37% | 14,250 | 28% | 18,885 |
| Queens Blvd local | Steinway St | 46 St | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,238 | 87% | 6,050 | 33% | 15,950 | 24% | 21,615 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,217 | 190% | 2,750 | 72% | 7,250 | 53% | 9,825 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,188 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| 8 Av local | 23 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,187 | 99% | 5,239 | 38% | 13,813 | 27% | 18,877 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 5,173 | 74% | 7,000 | 34% | 15,400 | 25% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 5:15 PM to 6:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,171 | 69% | 7,517 | 31% | 16,537 | 24% | 21,798 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 5:15 PM to 6:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 5,171 | 69% | 7,517 | 31% | 16,537 | 24% | 21,798 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,169 | 188% | 2,750 | 71% | 7,250 | 53% | 9,825 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,115 | 98% | 5,239 | 37% | 13,813 | 27% | 18,877 |
| Broadway-7 Av express | 72 St | 96 St | 5:30 PM to 6:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 5,114 | 75% | 6,778 | 34% | 14,911 | 26% | 19,656 |
| 6 Av local | 23 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,104 | 186% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,102 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,092 | 185% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| 8 Av local | 14 St | 23 St | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,083 | 97% | 5,239 | 37% | 13,813 | 27% | 18,877 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 9:00 AM to 10:00 AM | 10.6 ![7](/src/mta_od_data/bullets/7.svg) | 10.6 | 5,022 | 87% | 5,806 | 39% | 12,772 | 30% | 16,836 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,015 | 91% | 5,500 | 41% | 12,100 | 31% | 15,950 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:30 PM to 2:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,997 | 72% | 6,900 | 32% | 15,700 | 24% | 21,210 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Queens Blvd local | 46 St | Northern Blvd | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,968 | 90% | 5,500 | 34% | 14,500 | 25% | 19,650 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,967 | 75% | 6,600 | 29% | 17,400 | 21% | 23,580 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:15 PM to 11:15 PM | 5.4 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.4 | 4,955 | 86% | 5,744 | 33% | 15,144 | 24% | 20,523 |
| Queens Blvd local | Northern Blvd | 65 St | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,946 | 90% | 5,500 | 34% | 14,500 | 25% | 19,650 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 4,921 | 73% | 6,778 | 33% | 14,911 | 25% | 19,656 |
| Broadway local | Prince St | 8 St-NYU | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,893 | 69% | 7,070 | 31% | 15,650 | 24% | 20,697 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,891 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| Lexington Av local | Grand Central-42 St | 33 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,882 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| Lexington Av local | 33 St | 28 St | 12:15 PM to 1:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,880 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,865 | 77% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 12:00 PM to 1:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,861 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,855 | 177% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| Broadway local | 57 St-7 Av | 49 St | 3:45 PM to 4:45 PM | 5.4 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.4 | 4,843 | 73% | 6,670 | 33% | 14,872 | 25% | 19,690 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,840 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,820 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 1:30 PM to 2:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,816 | 96% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Flushing local | 61 St-Woodside | 69 St | 5:00 PM to 6:00 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 4,816 | 64% | 7,517 | 29% | 16,537 | 22% | 21,798 |
| Flushing local | 69 St | 74 St-Broadway | 5:00 PM to 6:00 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 4,816 | 64% | 7,517 | 29% | 16,537 | 22% | 21,798 |
| Canarsie | Grand St | Montrose Av | 6:15 PM to 7:15 PM | 14.6 ![L](/src/mta_od_data/bullets/L.svg) | 14.6 | 4,808 | 75% | 6,404 | 28% | 16,884 | 21% | 22,881 |
| 6 Av local | 14 St | 23 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,803 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Lexington Av local | 51 St | Grand Central-42 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,798 | 96% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 8:45 AM to 9:45 AM | 11.1 ![7](/src/mta_od_data/bullets/7.svg) | 11.1 | 4,792 | 78% | 6,111 | 36% | 13,444 | 27% | 17,722 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,773 | 174% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Lexington Av local | 28 St | 23 St-Baruch College | 1:30 PM to 2:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,764 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 9:00 AM to 10:00 AM | 11.1 ![7](/src/mta_od_data/bullets/7.svg) | 11.1 | 4,758 | 78% | 6,111 | 35% | 13,444 | 27% | 17,722 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,741 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 8:45 AM to 9:45 AM | 11.6 ![7](/src/mta_od_data/bullets/7.svg) | 11.6 | 4,737 | 75% | 6,356 | 34% | 13,982 | 26% | 18,431 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,736 | 75% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,731 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 2:00 PM to 3:00 PM | 10.2 ![7](/src/mta_od_data/bullets/7.svg) | 10.2 | 4,725 | 84% | 5,622 | 38% | 12,369 | 29% | 16,304 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6.4 ![5](/src/mta_od_data/bullets/5.svg) | 14.4 | 4,710 | 65% | 7,222 | 30% | 15,889 | 22% | 20,944 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,696 | 82% | 5,760 | 42% | 11,200 | 32% | 14,496 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,693 | 67% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 5:15 PM to 6:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 4,683 | 62% | 7,517 | 28% | 16,537 | 21% | 21,798 |
| Lexington Av express | 86 St | 59 St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,679 | 67% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:45 PM to 6:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,659 | 85% | 5,500 | 32% | 14,500 | 24% | 19,650 |
| Lexington Av local | Grand Central-42 St | 51 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,637 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,612 | 92% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| Broadway-7 Av local | 72 St | 79 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,607 | 92% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,582 | 167% | 2,750 | 63% | 7,250 | 47% | 9,825 |
| Canarsie | 14 St-Union Sq | 6 Av | 3:15 PM to 4:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,574 | 69% | 6,600 | 26% | 17,400 | 19% | 23,580 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,574 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| 8 Av local | 34 St-Penn Station | 23 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,562 | 87% | 5,239 | 33% | 13,813 | 24% | 18,877 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,561 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Lexington Av local | 33 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,538 | 91% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| 4 Av express | Atlantic Av | 36 St | 5:45 PM to 6:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,534 | 57% | 7,920 | 29% | 15,400 | 23% | 19,932 |
| 4 Av express | 36 St | Atlantic Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,531 | 63% | 7,200 | 32% | 14,000 | 25% | 18,120 |
| Canarsie | Lorimer St | Bedford Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,523 | 69% | 6,600 | 26% | 17,400 | 19% | 23,580 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,503 | 164% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,499 | 71% | 6,350 | 32% | 14,250 | 24% | 18,885 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,492 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Canarsie | Montrose Av | Morgan Av | 6:15 PM to 7:15 PM | 14.6 ![L](/src/mta_od_data/bullets/L.svg) | 14.6 | 4,485 | 70% | 6,404 | 27% | 16,884 | 20% | 22,881 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,476 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:30 PM to 6:30 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.1 | 4,471 | 68% | 6,556 | 31% | 14,422 | 24% | 19,011 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,450 | 77% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,440 | 70% | 6,350 | 31% | 14,250 | 24% | 18,885 |
| 8 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,437 | 85% | 5,239 | 32% | 13,813 | 24% | 18,877 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 9:00 AM to 10:00 AM | 10.6 ![7](/src/mta_od_data/bullets/7.svg) | 10.6 | 4,425 | 76% | 5,806 | 35% | 12,772 | 26% | 16,836 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,418 | 161% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,417 | 77% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 9:30 AM to 10:30 AM | 10.6 ![7](/src/mta_od_data/bullets/7.svg) | 10.6 | 4,412 | 76% | 5,806 | 35% | 12,772 | 26% | 16,836 |
| Lexington Av local | 23 St-Baruch College | 28 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,378 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,373 | 80% | 5,500 | 36% | 12,100 | 27% | 15,950 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,371 | 87% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 8:30 AM to 9:30 AM | 11.6 ![7](/src/mta_od_data/bullets/7.svg) | 11.6 | 4,365 | 69% | 6,356 | 31% | 13,982 | 24% | 18,431 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,360 | 159% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 8:45 AM to 9:45 AM | 11.1 ![7](/src/mta_od_data/bullets/7.svg) | 11.1 | 4,341 | 71% | 6,111 | 32% | 13,444 | 24% | 17,722 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 8:30 AM to 9:30 AM | 11.1 ![7](/src/mta_od_data/bullets/7.svg) | 11.1 | 4,339 | 71% | 6,111 | 32% | 13,444 | 24% | 17,722 |
| Broadway local | 49 St | 57 St-7 Av | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,315 | 68% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,309 | 86% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 5:15 PM to 6:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 4,300 | 63% | 6,778 | 29% | 14,911 | 22% | 19,656 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,297 | 156% | 2,750 | 59% | 7,250 | 44% | 9,825 |
| Lexington Av local | Bleecker St | Astor Pl | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,294 | 86% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,269 | 67% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| 53 St | 7 Av | 5 Av/53 St | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,267 | 155% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,246 | 85% | 5,000 | 39% | 11,000 | 29% | 14,500 |
| Broadway local | 8 St-NYU | Prince St | 3:30 PM to 4:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,243 | 60% | 7,070 | 27% | 15,650 | 21% | 20,697 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:00 PM to 6:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 4,226 | 62% | 6,778 | 28% | 14,911 | 22% | 19,656 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,225 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,223 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,218 | 73% | 5,760 | 38% | 11,200 | 29% | 14,496 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,181 | 152% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 1:15 PM to 2:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,159 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,155 | 79% | 5,239 | 30% | 13,813 | 22% | 18,877 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,137 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 10:15 PM to 11:15 PM | 5.4 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,131 | 75% | 5,500 | 28% | 14,500 | 21% | 19,650 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,125 | 150% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Canarsie | Morgan Av | Jefferson St | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,118 | 62% | 6,600 | 24% | 17,400 | 17% | 23,580 |
| Lexington Av express | 86 St | 125 St | 3:30 PM to 4:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6.4 ![5](/src/mta_od_data/bullets/5.svg) | 14.4 | 4,117 | 57% | 7,222 | 26% | 15,889 | 20% | 20,944 |
| Broadway-7 Av local | 79 St | 86 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,111 | 82% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,104 | 149% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,090 | 149% | 2,750 | 56% | 7,250 | 42% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,089 | 149% | 2,750 | 56% | 7,250 | 42% | 9,825 |
| Broadway-7 Av local | 23 St | 28 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,059 | 81% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,055 | 70% | 5,760 | 36% | 11,200 | 28% | 14,496 |
| Canarsie | Graham Av | Lorimer St | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,044 | 61% | 6,600 | 23% | 17,400 | 17% | 23,580 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,006 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Lexington Av local | 51 St | 59 St | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,004 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,997 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 2:00 PM to 3:00 PM | 10.2 ![7](/src/mta_od_data/bullets/7.svg) | 10.2 | 3,975 | 71% | 5,622 | 32% | 12,369 | 24% | 16,304 |
| Flushing local | 103 St-Corona Plaza | 111 St | 5:30 PM to 6:30 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 3,944 | 52% | 7,517 | 24% | 16,537 | 18% | 21,798 |
| Flushing local | 69 St | 61 St-Woodside | 8:45 AM to 9:45 AM | 11.1 ![7](/src/mta_od_data/bullets/7.svg) | 11.1 | 3,938 | 64% | 6,111 | 29% | 13,444 | 22% | 17,722 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,931 | 143% | 2,750 | 54% | 7,250 | 40% | 9,825 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,910 | 68% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,906 | 157% | 2,489 | 60% | 6,563 | 43% | 9,052 |
| Broadway-7 Av local | 79 St | 72 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,893 | 78% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Broadway express | Canal St | 14 St-Union Sq | 2:30 PM to 3:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,868 | 67% | 5,760 | 35% | 11,200 | 27% | 14,496 |
| Flushing local | 74 St-Broadway | 69 St | 7:45 AM to 8:45 AM | 11.1 ![7](/src/mta_od_data/bullets/7.svg) | 11.1 | 3,862 | 63% | 6,111 | 29% | 13,444 | 22% | 17,722 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,855 | 70% | 5,500 | 27% | 14,500 | 20% | 19,650 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,844 | 67% | 5,760 | 34% | 11,200 | 27% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,844 | 77% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,838 | 140% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| Lexington Av local | 59 St | 51 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,835 | 77% | 5,000 | 35% | 11,000 | 26% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 5:15 PM to 6:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,833 | 57% | 6,778 | 26% | 14,911 | 19% | 19,656 |
| Canarsie | Grand St | Graham Av | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,825 | 58% | 6,600 | 22% | 17,400 | 16% | 23,580 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:30 AM to 9:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,811 | 69% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,781 | 69% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| Broadway-7 Av local | 18 St | 23 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,749 | 75% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Canarsie | Montrose Av | Grand St | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,740 | 57% | 6,600 | 21% | 17,400 | 16% | 23,580 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,736 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,729 | 113% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 9:15 AM to 10:15 AM | 10.6 ![7](/src/mta_od_data/bullets/7.svg) | 10.6 | 3,727 | 64% | 5,806 | 29% | 12,772 | 22% | 16,836 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,717 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| 53 St | Queens Plaza | Court Sq-23 St | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,700 | 135% | 2,750 | 51% | 7,250 | 38% | 9,825 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,698 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 8:15 AM to 9:15 AM | 5.6 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 10.1 | 3,683 | 66% | 5,561 | 25% | 14,661 | 19% | 19,868 |
| Canarsie | Jefferson St | DeKalb Av | 5:45 PM to 6:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,676 | 56% | 6,600 | 21% | 17,400 | 16% | 23,580 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,675 | 134% | 2,750 | 51% | 7,250 | 37% | 9,825 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 10:15 PM to 11:15 PM | 5.4 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,675 | 67% | 5,500 | 25% | 14,500 | 19% | 19,650 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,662 | 102% | 3,600 | 52% | 7,000 | 40% | 9,060 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,654 | 111% | 3,300 | 42% | 8,700 | 30% | 12,150 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,637 | 52% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,635 | 69% | 5,239 | 26% | 13,813 | 19% | 18,877 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,629 | 54% | 6,778 | 24% | 14,911 | 18% | 19,656 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,628 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Broadway-7 Av local | 86 St | 96 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,621 | 72% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,611 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,599 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,598 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Brighton local | Prospect Park | Parkside Av | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,577 | 62% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,574 | 71% | 5,000 | 32% | 11,000 | 25% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,573 | 71% | 5,000 | 32% | 11,000 | 25% | 14,500 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,567 | 71% | 5,000 | 32% | 11,000 | 25% | 14,500 |
| Broadway-7 Av local | 14 St | 18 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,562 | 71% | 5,000 | 32% | 11,000 | 25% | 14,500 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 6:30 PM to 7:30 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.1 | 3,554 | 54% | 6,556 | 25% | 14,422 | 19% | 19,011 |
| Canarsie | Morgan Av | Montrose Av | 1:30 PM to 2:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,543 | 54% | 6,600 | 20% | 17,400 | 15% | 23,580 |
| Lexington Av local | 77 St | 68 St-Hunter College | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,534 | 71% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,524 | 61% | 5,760 | 31% | 11,200 | 24% | 14,496 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,523 | 61% | 5,760 | 31% | 11,200 | 24% | 14,496 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 10:15 AM to 11:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,519 | 61% | 5,760 | 31% | 11,200 | 24% | 14,496 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,513 | 52% | 6,778 | 24% | 14,911 | 18% | 19,656 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:15 PM to 6:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,508 | 52% | 6,778 | 24% | 14,911 | 18% | 19,656 |
| Lexington Av express | 125 St | 86 St | 1:45 PM to 2:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,473 | 50% | 7,000 | 23% | 15,400 | 17% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 2:30 PM to 3:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,468 | 50% | 7,000 | 23% | 15,400 | 17% | 20,300 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 14.6 | 3,457 | 47% | 7,278 | 22% | 16,011 | 16% | 21,106 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,451 | 51% | 6,778 | 23% | 14,911 | 18% | 19,656 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 2:15 PM to 3:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,419 | 62% | 5,500 | 24% | 14,500 | 17% | 19,650 |
| Brighton local | Parkside Av | Church Av | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,403 | 59% | 5,760 | 30% | 11,200 | 23% | 14,496 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 3:45 PM to 4:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,402 | 103% | 3,300 | 39% | 8,700 | 28% | 12,150 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,398 | 124% | 2,750 | 47% | 7,250 | 35% | 9,825 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 3:45 PM to 4:45 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 3,387 | 86% | 3,920 | 44% | 7,622 | 34% | 9,865 |
| Lexington Av local | Astor Pl | Bleecker St | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,380 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Eastern Pkwy local | Hoyt St | Nevins St | 4:30 PM to 5:30 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,378 | 48% | 7,000 | 22% | 15,400 | 17% | 20,300 |
| Lexington Av local | 68 St-Hunter College | 77 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,364 | 67% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Broadway-7 Av local | 86 St | 79 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,321 | 66% | 5,000 | 30% | 11,000 | 23% | 14,500 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 2:15 PM to 3:15 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,320 | 47% | 7,000 | 22% | 15,400 | 16% | 20,300 |
| Culver local | Bergen St | Carroll St | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.6 | 3,291 | 68% | 4,828 | 26% | 12,728 | 19% | 17,475 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 5:00 PM to 6:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,285 | 48% | 6,778 | 22% | 14,911 | 17% | 19,656 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 12:45 PM to 1:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,285 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 5:45 PM to 6:45 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.1 | 3,285 | 50% | 6,556 | 23% | 14,422 | 17% | 19,011 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,280 | 91% | 3,600 | 47% | 7,000 | 36% | 9,060 |
| Broadway-7 Av local | 28 St | 23 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,279 | 66% | 5,000 | 30% | 11,000 | 23% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,268 | 65% | 5,000 | 30% | 11,000 | 23% | 14,500 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,252 | 118% | 2,750 | 45% | 7,250 | 33% | 9,825 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:45 PM to 5:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,247 | 46% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Canarsie | Jefferson St | Morgan Av | 1:30 PM to 2:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,240 | 49% | 6,600 | 19% | 17,400 | 14% | 23,580 |
| Culver local | Carroll St | Bergen St | 12:30 PM to 1:30 PM | 7.4 ![G](/src/mta_od_data/bullets/G.svg) 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,235 | 63% | 5,103 | 24% | 13,453 | 18% | 18,454 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,215 | 129% | 2,489 | 49% | 6,563 | 36% | 9,052 |
| Flushing local | 111 St | Mets-Willets Point | 5:30 PM to 6:30 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 3,213 | 43% | 7,517 | 19% | 16,537 | 15% | 21,798 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,205 | 97% | 3,300 | 37% | 8,700 | 26% | 12,150 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 5:00 PM to 6:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,203 | 46% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,196 | 89% | 3,600 | 46% | 7,000 | 35% | 9,060 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,187 | 48% | 6,600 | 18% | 17,400 | 14% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 1:45 PM to 2:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,185 | 64% | 5,000 | 29% | 11,000 | 22% | 14,500 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,178 | 96% | 3,300 | 37% | 8,700 | 26% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,159 | 63% | 5,000 | 29% | 11,000 | 22% | 14,500 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,159 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 12:45 PM to 1:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,155 | 45% | 7,000 | 20% | 15,400 | 16% | 20,300 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 10:30 PM to 11:30 PM | 5.4 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,139 | 57% | 5,500 | 22% | 14,500 | 16% | 19,650 |
| 8 Av express | Canal St | Chambers St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,135 | 95% | 3,300 | 36% | 8,700 | 26% | 12,150 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 1:30 PM to 2:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,131 | 45% | 7,000 | 20% | 15,400 | 15% | 20,300 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 3:45 PM to 4:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,122 | 60% | 5,239 | 23% | 13,813 | 17% | 18,877 |
| 8 Av local | 81 St | 72 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,110 | 125% | 2,489 | 47% | 6,563 | 34% | 9,052 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 1:30 PM to 2:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,096 | 62% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| Flushing local | 111 St | 103 St-Corona Plaza | 4:00 PM to 5:00 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 3,095 | 41% | 7,517 | 19% | 16,537 | 14% | 21,798 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,085 | 56% | 5,500 | 21% | 14,500 | 16% | 19,650 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 2:30 PM to 3:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,085 | 46% | 6,778 | 21% | 14,911 | 16% | 19,656 |
| Lexington Av local | Spring St | Bleecker St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,072 | 61% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 12:45 PM to 1:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,070 | 53% | 5,760 | 27% | 11,200 | 21% | 14,496 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,065 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,064 | 44% | 7,000 | 20% | 15,400 | 15% | 20,300 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 4:00 PM to 5:00 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 3,061 | 78% | 3,920 | 40% | 7,622 | 31% | 9,865 |
| Canarsie | 8 Av | 6 Av | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,057 | 46% | 6,600 | 18% | 17,400 | 13% | 23,580 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 5:00 PM to 6:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,035 | 45% | 6,778 | 20% | 14,911 | 15% | 19,656 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 3:15 PM to 4:15 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 3,033 | 77% | 3,920 | 40% | 7,622 | 31% | 9,865 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,020 | 60% | 5,000 | 27% | 11,000 | 21% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,010 | 43% | 7,000 | 20% | 15,400 | 15% | 20,300 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,003 | 83% | 3,600 | 43% | 7,000 | 33% | 9,060 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,001 | 83% | 3,600 | 43% | 7,000 | 33% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 1:45 PM to 2:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,001 | 60% | 5,000 | 27% | 11,000 | 21% | 14,500 |
| Broadway-7 Av local | 23 St | 18 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,995 | 60% | 5,000 | 27% | 11,000 | 21% | 14,500 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,990 | 120% | 2,489 | 46% | 6,563 | 33% | 9,052 |
| Canarsie | DeKalb Av | Jefferson St | 12:45 PM to 1:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,980 | 45% | 6,600 | 17% | 17,400 | 13% | 23,580 |
| Eastern Pkwy local | Nevins St | Hoyt St | 2:00 PM to 3:00 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,960 | 42% | 7,000 | 19% | 15,400 | 15% | 20,300 |
| 53 St | 5 Av/53 St | 7 Av | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,944 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 1:45 PM to 2:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.4 | 2,930 | 44% | 6,722 | 20% | 14,789 | 15% | 19,494 |
| Culver local | Carroll St | Smith-9 Sts | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,923 | 59% | 4,950 | 22% | 13,050 | 16% | 17,925 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,920 | 81% | 3,600 | 42% | 7,000 | 32% | 9,060 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,920 | 88% | 3,300 | 34% | 8,700 | 24% | 12,150 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 2,919 | 73% | 4,000 | 38% | 7,778 | 29% | 10,067 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 2:15 PM to 3:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,912 | 53% | 5,500 | 20% | 14,500 | 15% | 19,650 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 2:30 PM to 3:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 2,905 | 43% | 6,778 | 19% | 14,911 | 15% | 19,656 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 10:15 AM to 11:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,900 | 105% | 2,750 | 40% | 7,250 | 30% | 9,825 |
| Brighton local | Church Av | Beverley Rd | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,898 | 50% | 5,760 | 26% | 11,200 | 20% | 14,496 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 2,888 | 58% | 4,950 | 22% | 13,050 | 16% | 17,985 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 2:00 PM to 3:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 2,883 | 43% | 6,778 | 19% | 14,911 | 15% | 19,656 |
| Flushing local | Mets-Willets Point | 111 St | 4:00 PM to 5:00 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 2,882 | 38% | 7,517 | 17% | 16,537 | 13% | 21,798 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,864 | 57% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 7:45 AM to 8:45 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 5.1 ![5](/src/mta_od_data/bullets/5.svg) | 11.8 | 2,853 | 48% | 5,889 | 22% | 12,956 | 17% | 17,078 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.6 | 2,845 | 42% | 6,778 | 19% | 14,911 | 14% | 19,656 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,833 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Broadway-7 Av local | 18 St | 14 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,829 | 57% | 5,000 | 26% | 11,000 | 20% | 14,500 |
| Broadway-7 Av local | 96 St | 86 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,820 | 56% | 5,000 | 26% | 11,000 | 19% | 14,500 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,818 | 85% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,808 | 85% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:45 PM to 6:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 14.1 | 2,800 | 45% | 6,209 | 17% | 16,369 | 13% | 22,183 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 2:00 PM to 3:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.1 | 2,793 | 40% | 7,056 | 18% | 15,522 | 14% | 20,461 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,786 | 56% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:30 PM to 11:30 PM | 5.4 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,786 | 51% | 5,500 | 19% | 14,500 | 14% | 19,650 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,785 | 84% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,785 | 56% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| 8 Av local | Canal St | Spring St | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,781 | 53% | 5,239 | 20% | 13,813 | 15% | 18,877 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 5.4 ![E](/src/mta_od_data/bullets/E.svg) | 5.4 | 2,766 | 92% | 2,994 | 35% | 7,894 | 26% | 10,698 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 1:45 PM to 2:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.1 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 2,755 | 41% | 6,778 | 18% | 14,911 | 14% | 19,656 |
| 8 Av local | Spring St | Canal St | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 2,740 | 55% | 4,950 | 21% | 13,050 | 15% | 17,985 |
| White Plains Rd local | Jackson Av | Prospect Av | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.6 | 2,737 | 38% | 7,278 | 17% | 16,011 | 13% | 21,106 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 5:00 PM to 6:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 2,736 | 40% | 6,778 | 18% | 14,911 | 14% | 19,656 |
| White Plains Rd local | Prospect Av | Jackson Av | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,726 | 39% | 7,000 | 18% | 15,400 | 13% | 20,300 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 1:30 PM to 2:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,708 | 75% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:15 PM to 6:15 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,705 | 53% | 5,072 | 20% | 13,372 | 15% | 18,348 |
| Culver local | Bergen St | Jay St-MetroTech | 11:30 AM to 12:30 PM | 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 5.4 | 2,702 | 90% | 2,994 | 34% | 7,894 | 25% | 10,698 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,699 | 67% | 4,000 | 31% | 8,800 | 23% | 11,600 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,698 | 98% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| Brighton local | Parkside Av | Prospect Park | 9:30 AM to 10:30 AM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,687 | 53% | 5,040 | 27% | 9,800 | 21% | 12,684 |
| 8 Av express | 125 St | 145 St | 6:15 PM to 7:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,676 | 81% | 3,300 | 31% | 8,700 | 22% | 12,150 |
| Brighton local | Beverley Rd | Cortelyou Rd | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,676 | 46% | 5,760 | 24% | 11,200 | 18% | 14,496 |
| Canarsie | 6 Av | 8 Av | 2:45 PM to 3:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,657 | 40% | 6,600 | 15% | 17,400 | 11% | 23,580 |
| Culver local | Smith-9 Sts | Carroll St | 3:45 PM to 4:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,656 | 54% | 4,950 | 20% | 13,050 | 15% | 17,925 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,651 | 96% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,640 | 73% | 3,600 | 38% | 7,000 | 29% | 9,060 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 1:00 PM to 2:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,632 | 40% | 6,600 | 15% | 17,400 | 11% | 23,580 |
| Culver local | Jay St-MetroTech | Bergen St | 4:45 PM to 5:45 PM | 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 5.4 | 2,629 | 88% | 2,994 | 33% | 7,894 | 25% | 10,698 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 1:30 PM to 2:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 2,625 | 37% | 7,000 | 17% | 15,400 | 13% | 20,300 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,615 | 95% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 2,588 | 43% | 6,050 | 16% | 15,950 | 12% | 21,615 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,575 | 72% | 3,600 | 37% | 7,000 | 28% | 9,060 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 4:45 PM to 5:45 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 2,573 | 34% | 7,517 | 16% | 16,537 | 12% | 21,798 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,564 | 51% | 5,000 | 23% | 11,000 | 18% | 14,500 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 2:30 PM to 3:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,560 | 78% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 1:15 PM to 2:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 2,550 | 38% | 6,778 | 17% | 14,911 | 13% | 19,656 |
| White Plains Rd local | Intervale Av | Prospect Av | 8:30 AM to 9:30 AM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![5](/src/mta_od_data/bullets/5.svg) | 12.7 | 2,549 | 40% | 6,333 | 18% | 13,933 | 14% | 18,367 |
| 8 Av express | Chambers St | Canal St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,548 | 77% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| White Plains Rd local | Prospect Av | Intervale Av | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.6 | 2,544 | 35% | 7,278 | 16% | 16,011 | 12% | 21,106 |
| Lexington Av local | 77 St | 86 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,540 | 51% | 5,000 | 23% | 11,000 | 18% | 14,500 |
| Fulton St express | Nostrand Av | Utica Av | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,532 | 77% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| 4 Av local | 36 St | 45 St | 10:30 PM to 11:30 PM | 5.6 ![R](/src/mta_od_data/bullets/R.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.6 | 2,511 | 38% | 6,656 | 17% | 15,056 | 13% | 19,977 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,511 | 50% | 5,000 | 23% | 11,000 | 17% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,511 | 36% | 7,000 | 16% | 15,400 | 12% | 20,300 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 12:00 PM to 1:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,510 | 51% | 4,950 | 19% | 13,050 | 14% | 17,925 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:00 PM to 12:00 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,492 | 99% | 2,506 | 38% | 6,606 | 27% | 9,225 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 3:30 PM to 4:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,487 | 36% | 7,000 | 16% | 15,400 | 12% | 20,300 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,487 | 69% | 3,600 | 36% | 7,000 | 27% | 9,060 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 3:45 PM to 4:45 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 2,478 | 62% | 4,000 | 32% | 7,778 | 25% | 10,067 |
| 8 Av express | 145 St | 125 St | 1:30 PM to 2:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,466 | 75% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| White Plains Rd local | Simpson St | Intervale Av | 8:30 AM to 9:30 AM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![5](/src/mta_od_data/bullets/5.svg) | 12.7 | 2,460 | 39% | 6,333 | 18% | 13,933 | 13% | 18,367 |
| SAS Phase 1 | 86 St | 72 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,459 | 43% | 5,760 | 22% | 11,200 | 17% | 14,496 |
| Broadway-7 Av local | Canal St | Houston St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,449 | 49% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 2,440 | 40% | 6,050 | 15% | 15,950 | 11% | 21,615 |
| White Plains Rd local | Intervale Av | Simpson St | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 14.1 | 2,439 | 35% | 7,056 | 16% | 15,522 | 12% | 20,461 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,436 | 74% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,434 | 42% | 5,760 | 22% | 11,200 | 17% | 14,496 |
| Brighton local | Church Av | Parkside Av | 1:30 PM to 2:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,424 | 42% | 5,760 | 22% | 11,200 | 17% | 14,496 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,421 | 61% | 4,000 | 28% | 8,800 | 21% | 11,600 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 12:45 PM to 1:45 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 2,419 | 39% | 6,258 | 15% | 16,498 | 11% | 22,357 |
| Lexington Av local | 86 St | 96 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,417 | 48% | 5,000 | 22% | 11,000 | 17% | 14,500 |
| Jamaica local | Marcy Av | Hewes St | 6:15 PM to 7:15 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) | 14.1 | 2,409 | 39% | 6,209 | 15% | 16,369 | 11% | 22,183 |
| 4 Av local | Union St | 4 Av-9 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,402 | 87% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Concourse local | 145 St | 155 St | 5:00 PM to 6:00 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 2,397 | 60% | 4,000 | 31% | 7,778 | 24% | 10,067 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,395 | 73% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,392 | 87% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Astoria | 36 Av | Broadway | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,376 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| 8 Av express | 145 St | 168 St | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,371 | 72% | 3,300 | 27% | 8,700 | 20% | 12,150 |
| SAS Phase 1 | 72 St | 86 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,366 | 41% | 5,760 | 21% | 11,200 | 16% | 14,496 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,359 | 86% | 2,750 | 33% | 7,250 | 23% | 10,125 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 1:15 PM to 2:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,358 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| 53 St | 7 Av | 50 St | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,349 | 85% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| 4 Av express | 36 St | 59 St | 6:15 PM to 7:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,343 | 54% | 4,320 | 28% | 8,400 | 22% | 10,872 |
| Jamaica local | Hewes St | Lorimer St | 6:15 PM to 7:15 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) | 14.1 | 2,335 | 38% | 6,209 | 14% | 16,369 | 11% | 22,183 |
| Lexington Av local | Bleecker St | Spring St | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,331 | 47% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Fulton St local | Franklin Av | Nostrand Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,327 | 85% | 2,750 | 32% | 7,250 | 23% | 10,125 |
| Culver local | 7 Av | 4 Av-9 St | 12:00 PM to 1:00 PM | 7.4 ![G](/src/mta_od_data/bullets/G.svg) 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,315 | 45% | 5,103 | 17% | 13,453 | 13% | 18,454 |
| 8 Av local | 72 St | 81 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,308 | 93% | 2,489 | 35% | 6,563 | 25% | 9,052 |
| 4 Av express | 59 St | 36 St | 9:00 AM to 10:00 AM | 5.4 ![N](/src/mta_od_data/bullets/N.svg) | 5.4 | 2,299 | 59% | 3,920 | 30% | 7,622 | 23% | 9,865 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 2,288 | 58% | 3,920 | 30% | 7,622 | 23% | 9,865 |
| Fulton St express | Utica Av | Broadway Junction | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,273 | 69% | 3,300 | 26% | 8,700 | 19% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,271 | 45% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,267 | 57% | 4,000 | 26% | 8,800 | 20% | 11,600 |
| Sea Beach | 59 St | 8 Av | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,265 | 52% | 4,320 | 27% | 8,400 | 21% | 10,872 |
| Jamaica local | Lorimer St | Flushing Av | 6:15 PM to 7:15 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) | 14.1 | 2,252 | 36% | 6,209 | 14% | 16,369 | 10% | 22,183 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 5:30 PM to 6:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,251 | 45% | 5,000 | 20% | 11,000 | 16% | 14,500 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:30 PM to 5:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 2,228 | 59% | 3,778 | 27% | 8,311 | 20% | 10,956 |
| 8 Av express | 125 St | 145 St | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,224 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| 4 Av local | 45 St | 53 St | 10:30 PM to 11:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,223 | 35% | 6,350 | 16% | 14,250 | 12% | 18,885 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:30 PM to 5:30 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 2,220 | 57% | 3,920 | 29% | 7,622 | 23% | 9,865 |
| 8 Av local | Chambers St | Canal St | 12:30 PM to 1:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,218 | 89% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| Broadway-7 Av local | Franklin St | Canal St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,211 | 44% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,199 | 55% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Nassau St | Bowery | Delancey St-Essex St | 5:45 PM to 6:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 2,198 | 66% | 3,324 | 25% | 8,764 | 19% | 11,877 |
| 4 Av local | Prospect Av | 25 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,196 | 80% | 2,750 | 30% | 7,250 | 22% | 9,825 |
| 8 Av local | Canal St | Chambers St | 5:30 PM to 6:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,196 | 88% | 2,489 | 33% | 6,563 | 24% | 9,052 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 4:15 PM to 5:15 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 2,194 | 29% | 7,517 | 13% | 16,537 | 10% | 21,798 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,165 | 87% | 2,489 | 33% | 6,563 | 24% | 9,052 |
| White Plains Rd local | Simpson St | Freeman St | 5:30 PM to 6:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.6 | 2,164 | 30% | 7,278 | 14% | 16,011 | 10% | 21,106 |
| Jamaica local | Flushing Av | Myrtle Av | 6:00 PM to 7:00 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.7 | 2,159 | 33% | 6,453 | 13% | 17,013 | 9% | 23,056 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 4:30 PM to 5:30 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 2,157 | 29% | 7,517 | 13% | 16,537 | 10% | 21,798 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 6.7 ![4](/src/mta_od_data/bullets/4.svg) | 6.7 | 2,155 | 65% | 3,333 | 29% | 7,333 | 22% | 9,667 |
| Fulton St express | Utica Av | Nostrand Av | 8:15 AM to 9:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,151 | 65% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 4:15 PM to 5:15 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 2,147 | 54% | 4,000 | 28% | 7,778 | 21% | 10,067 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,145 | 43% | 4,950 | 16% | 13,050 | 12% | 17,925 |
| Jamaica local | Hewes St | Marcy Av | 11:15 AM to 12:15 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 2,134 | 34% | 6,258 | 13% | 16,498 | 10% | 22,357 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,132 | 78% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| 4 Av local | Union St | Atlantic Av | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,119 | 77% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| Lexington Av local | 86 St | 77 St | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,113 | 42% | 5,000 | 19% | 11,000 | 15% | 14,500 |
| Astoria | Broadway | 36 Av | 1:15 PM to 2:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,110 | 59% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,108 | 59% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Lexington Av local | 96 St | 86 St | 9:45 AM to 10:45 AM | 9.1 ![6](/src/mta_od_data/bullets/6.svg) | 9.1 | 2,107 | 46% | 4,556 | 21% | 10,022 | 16% | 13,211 |
| Nostrand Av | President St | Sterling St | 6:15 PM to 7:15 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) | 7.1 | 2,102 | 59% | 3,556 | 27% | 7,822 | 20% | 10,311 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,098 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Nassau St | Canal St | Bowery | 5:30 PM to 6:30 PM | 7.4 ![J](/src/mta_od_data/bullets/J.svg) | 7.4 | 2,096 | 64% | 3,276 | 24% | 8,636 | 18% | 11,703 |
| 8 Av express | 168 St | 145 St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,090 | 63% | 3,300 | 24% | 8,700 | 17% | 12,150 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 5:15 PM to 6:15 PM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 2,086 | 44% | 4,778 | 20% | 10,511 | 15% | 13,856 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,084 | 52% | 4,000 | 24% | 8,800 | 18% | 11,600 |
| Lexington Av local | Canal St | Spring St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,081 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,078 | 83% | 2,489 | 32% | 6,563 | 23% | 9,052 |
| Brighton local | Beverley Rd | Church Av | 1:30 PM to 2:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,078 | 36% | 5,760 | 19% | 11,200 | 14% | 14,496 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 7.6 ![4](/src/mta_od_data/bullets/4.svg) | 7.6 | 2,078 | 55% | 3,778 | 25% | 8,311 | 19% | 10,956 |
| Concourse local | 155 St | 145 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,077 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Brighton local | Newkirk Plaza | Avenue H | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,074 | 36% | 5,760 | 19% | 11,200 | 14% | 14,496 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 4:45 PM to 5:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 2,071 | 48% | 4,320 | 25% | 8,400 | 19% | 10,872 |
| 4 Av local | 25 St | 36 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,070 | 75% | 2,750 | 29% | 7,250 | 21% | 9,825 |
| Brighton local | Avenue H | Avenue J | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,063 | 36% | 5,760 | 18% | 11,200 | 14% | 14,496 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:45 PM to 6:45 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) | 7.1 | 2,055 | 58% | 3,556 | 26% | 7,822 | 20% | 10,311 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,050 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,048 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| White Plains Rd local | Freeman St | Simpson St | 2:30 PM to 3:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,038 | 29% | 7,000 | 13% | 15,400 | 10% | 20,300 |
| Jamaica local | Lorimer St | Hewes St | 11:15 AM to 12:15 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 2,036 | 33% | 6,258 | 12% | 16,498 | 9% | 22,357 |
| 8 Av local | 81 St | 86 St | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,028 | 81% | 2,506 | 31% | 6,606 | 22% | 9,225 |
| Lexington Av local | 96 St | 103 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,020 | 40% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| 8 Av local | 86 St | 81 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,012 | 81% | 2,489 | 31% | 6,563 | 22% | 9,052 |
| Queens Blvd local | 36 St | Queens Plaza | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,009 | 73% | 2,750 | 28% | 7,250 | 20% | 9,825 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 12:15 PM to 1:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 2,002 | 53% | 3,778 | 24% | 8,311 | 18% | 10,956 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,000 | 56% | 3,600 | 29% | 7,000 | 22% | 9,060 |
| White Plains Rd local | 174 St | Freeman St | 7:30 AM to 8:30 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 4.7 ![5](/src/mta_od_data/bullets/5.svg) | 11.3 | 1,998 | 35% | 5,667 | 16% | 12,467 | 12% | 16,433 |
| Broadway-7 Av local | Chambers St | Franklin St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,997 | 40% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Queens Blvd local | Steinway St | 36 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,997 | 73% | 2,750 | 28% | 7,250 | 20% | 9,825 |
| White Plains Rd local | Freeman St | 174 St | 5:00 PM to 6:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6.4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,987 | 28% | 7,000 | 13% | 15,400 | 10% | 20,300 |
| 8 Av express | 145 St | 125 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,985 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Fulton St express | Broadway Junction | Utica Av | 8:00 AM to 9:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,984 | 60% | 3,300 | 23% | 8,700 | 16% | 12,150 |
| 8 Av local | 96 St | 103 St | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) 0.6 ![C](/src/mta_od_data/bullets/C.svg) | 5.1 | 1,969 | 71% | 2,782 | 27% | 7,335 | 19% | 10,231 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,965 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,962 | 71% | 2,750 | 27% | 7,250 | 19% | 10,125 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,961 | 39% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:30 AM to 8:30 AM | 6.7 ![4](/src/mta_od_data/bullets/4.svg) | 6.7 | 1,954 | 59% | 3,333 | 27% | 7,333 | 20% | 9,667 |
| 4 Av local | 53 St | 59 St | 10:30 PM to 11:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,951 | 31% | 6,350 | 14% | 14,250 | 10% | 18,885 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,948 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Jerome Av local | 167 St | 170 St | 5:15 PM to 6:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,944 | 49% | 4,000 | 22% | 8,800 | 17% | 11,600 |
| Brighton local | Avenue J | Avenue M | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,941 | 34% | 5,760 | 17% | 11,200 | 13% | 14,496 |
| Jamaica local | Flushing Av | Lorimer St | 12:00 PM to 1:00 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 1,941 | 31% | 6,258 | 12% | 16,498 | 9% | 22,357 |
| Brighton local | Cortelyou Rd | Beverley Rd | 10:15 AM to 11:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,935 | 34% | 5,760 | 17% | 11,200 | 13% | 14,496 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,932 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:15 PM to 7:15 PM | 7.6 ![4](/src/mta_od_data/bullets/4.svg) | 7.6 | 1,930 | 51% | 3,778 | 23% | 8,311 | 18% | 10,956 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,929 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| 8 Av local | 86 St | 96 St | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,928 | 77% | 2,506 | 29% | 6,606 | 21% | 9,225 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,923 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Nostrand Av | Sterling St | President St | 12:30 PM to 1:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 1,909 | 51% | 3,778 | 23% | 8,311 | 17% | 10,956 |
| Queens Blvd local | 46 St | Steinway St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,907 | 69% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,903 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:00 PM to 6:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,898 | 44% | 4,320 | 23% | 8,400 | 17% | 10,872 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,872 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| 4 Av local | 4 Av-9 St | Union St | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,866 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,863 | 37% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Jamaica local | Myrtle Av | Flushing Av | 12:00 PM to 1:00 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 1,862 | 30% | 6,258 | 11% | 16,498 | 8% | 22,357 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 9:45 AM to 10:45 AM | 10.6 ![7](/src/mta_od_data/bullets/7.svg) | 10.6 | 1,861 | 32% | 5,806 | 15% | 12,772 | 11% | 16,836 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 6:30 PM to 7:30 PM | 6.4 ![A](/src/mta_od_data/bullets/A.svg) | 6.4 | 1,854 | 52% | 3,544 | 20% | 9,344 | 14% | 13,050 |
| 8 Av local | 103 St | 110 St | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) 0.6 ![C](/src/mta_od_data/bullets/C.svg) | 5.1 | 1,852 | 67% | 2,782 | 25% | 7,335 | 18% | 10,231 |
| 4 Av local | Prospect Av | 4 Av-9 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,852 | 67% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,843 | 51% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,834 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 1:15 PM to 2:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,833 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 1,832 | 52% | 3,556 | 23% | 7,822 | 18% | 10,311 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 7:45 AM to 8:45 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![5](/src/mta_od_data/bullets/5.svg) | 12.2 | 1,832 | 30% | 6,111 | 14% | 13,444 | 10% | 17,722 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.6 | 1,820 | 27% | 6,778 | 12% | 14,911 | 9% | 19,656 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,818 | 55% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| Nostrand Av | Sterling St | Winthrop St | 6:15 PM to 7:15 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) | 7.1 | 1,813 | 51% | 3,556 | 23% | 7,822 | 18% | 10,311 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,812 | 50% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,810 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Astoria | Broadway | 30 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,805 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,801 | 82% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Brighton local | Avenue M | Kings Hwy | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,800 | 31% | 5,760 | 16% | 11,200 | 12% | 14,496 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 4:45 PM to 5:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,797 | 27% | 6,600 | 10% | 17,400 | 8% | 23,580 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,797 | 65% | 2,750 | 25% | 7,250 | 18% | 10,125 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 10:45 AM to 11:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,795 | 72% | 2,489 | 27% | 6,563 | 20% | 9,052 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,790 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Nassau St | Bowery | Canal St | 2:30 PM to 3:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 1,786 | 57% | 3,129 | 22% | 8,249 | 16% | 11,179 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 9:45 AM to 10:45 AM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 1,783 | 45% | 4,000 | 23% | 7,778 | 18% | 10,067 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 1:00 PM to 2:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,781 | 31% | 5,760 | 16% | 11,200 | 12% | 14,496 |
| Lexington Av local | 103 St | 110 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,780 | 36% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Concourse local | 167 St | 170 St | 5:30 PM to 6:30 PM | 5.1 ![D](/src/mta_od_data/bullets/D.svg) | 5.1 | 1,777 | 48% | 3,680 | 25% | 7,156 | 19% | 9,261 |
| Jerome Av local | 170 St | Mt Eden Av | 5:15 PM to 6:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,772 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Jerome Av local | 170 St | 167 St | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,770 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,765 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 8:00 AM to 9:00 AM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![5](/src/mta_od_data/bullets/5.svg) | 12.7 | 1,758 | 28% | 6,333 | 13% | 13,933 | 10% | 18,367 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,755 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Nassau St | Delancey St-Essex St | Bowery | 3:45 PM to 4:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,755 | 50% | 3,520 | 19% | 9,280 | 14% | 12,576 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 1:15 PM to 2:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,753 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Queens Blvd local | Northern Blvd | 46 St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,737 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| 8 Av local | 96 St | 86 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,733 | 70% | 2,489 | 26% | 6,563 | 19% | 9,052 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,724 | 78% | 2,200 | 30% | 5,800 | 21% | 8,100 |
| Culver local | 15 St-Prospect Park | 7 Av | 11:45 AM to 12:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 12.4 | 1,724 | 35% | 4,919 | 13% | 12,969 | 10% | 17,786 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,721 | 34% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| 4 Av local | 25 St | Prospect Av | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,719 | 63% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 10:45 PM to 11:45 PM | 4.6 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.1 | 1,715 | 31% | 5,561 | 12% | 14,661 | 9% | 19,868 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,714 | 48% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.6 | 1,712 | 25% | 6,778 | 11% | 14,911 | 9% | 19,656 |
| Crosstown | Nassau Av | Metropolitan Av | 4:45 PM to 5:45 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,711 | 82% | 2,078 | 31% | 5,478 | 22% | 7,650 |
| Eastern Pkwy express | Nevins St | Borough Hall | 1:15 PM to 2:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,704 | 43% | 4,000 | 19% | 8,800 | 15% | 11,600 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,704 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,699 | 47% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Nostrand Av | Winthrop St | Sterling St | 1:00 PM to 2:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 1,692 | 45% | 3,778 | 20% | 8,311 | 15% | 10,956 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,691 | 77% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| 4 Av local | 45 St | 36 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,690 | 61% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Fulton St local | Nostrand Av | Franklin Av | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,685 | 68% | 2,489 | 26% | 6,563 | 19% | 9,052 |
| Broadway-7 Av local | Houston St | Canal St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,684 | 34% | 5,000 | 15% | 11,000 | 12% | 14,500 |
| Crosstown | Metropolitan Av | Broadway | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,683 | 76% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,666 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 9:30 AM to 10:30 AM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 1,664 | 42% | 3,920 | 22% | 7,622 | 17% | 9,865 |
| Lexington Av local | Spring St | Canal St | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,663 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Sea Beach | New Utrecht Av | 18 Av | 6:00 PM to 7:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 1,662 | 38% | 4,320 | 20% | 8,400 | 15% | 10,872 |
| Pelham local | Brook Av | Cypress Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,653 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,650 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,640 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Lexington Av local | 110 St | 103 St | 7:15 AM to 8:15 AM | 6.7 ![6](/src/mta_od_data/bullets/6.svg) | 6.7 | 1,631 | 49% | 3,333 | 22% | 7,333 | 17% | 9,667 |
| Crosstown | Metropolitan Av | Nassau Av | 3:15 PM to 4:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,630 | 74% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:30 PM to 6:30 PM | 7.4 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.4 | 1,628 | 34% | 4,797 | 13% | 12,647 | 9% | 17,362 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,626 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 2:45 PM to 3:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,621 | 59% | 2,750 | 22% | 7,250 | 17% | 9,825 |
| Jerome Av local | Mt Eden Av | 170 St | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,620 | 41% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| 4 Av local | 36 St | 25 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,620 | 59% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Broadway local | Canal St | Prince St | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,619 | 59% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,616 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,612 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Crosstown | Nassau Av | Greenpoint Av | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,610 | 73% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,608 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Fulton St local | Utica Av | Ralph Av | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,605 | 49% | 3,248 | 19% | 8,563 | 13% | 11,935 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,604 | 58% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Queens Blvd local | 65 St | Northern Blvd | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,600 | 58% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Crosstown | Broadway | Metropolitan Av | 3:30 PM to 4:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,598 | 73% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,598 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 5:45 PM to 6:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,596 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Concourse local | 170 St | 167 St | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,593 | 44% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,590 | 63% | 2,506 | 24% | 6,606 | 17% | 9,225 |
| Astoria | 30 Av | Broadway | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,587 | 44% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,575 | 72% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,575 | 44% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,573 | 44% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Fulton St express | Euclid Av | Broadway Junction | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,566 | 47% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,564 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Concourse local | 170 St | 174-175 Sts | 5:45 PM to 6:45 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 1,560 | 40% | 3,920 | 20% | 7,622 | 16% | 9,865 |
| Brighton local | Avenue H | Newkirk Plaza | 1:00 PM to 2:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,559 | 27% | 5,760 | 14% | 11,200 | 11% | 14,496 |
| Fulton St express | Broadway Junction | Euclid Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,558 | 47% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,556 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Broadway local | Prince St | Canal St | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,552 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Crosstown | 21 St | Greenpoint Av | 4:15 PM to 5:15 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,550 | 75% | 2,078 | 28% | 5,478 | 20% | 7,650 |
| Crosstown | Greenpoint Av | Nassau Av | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,545 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,545 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,544 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,542 | 70% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| 8 Av local | 103 St | 96 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,535 | 62% | 2,489 | 23% | 6,563 | 17% | 9,052 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,534 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Crosstown | Flushing Av | Broadway | 4:00 PM to 5:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,534 | 70% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Lexington Av local | 116 St | 110 St | 5:15 AM to 6:15 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) 2.4 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,533 | 51% | 3,000 | 23% | 6,600 | 18% | 8,700 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 2:30 PM to 3:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,530 | 70% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Crosstown | Greenpoint Av | 21 St | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,528 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 1:15 PM to 2:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,528 | 23% | 6,600 | 9% | 17,400 | 6% | 23,580 |
| Crosstown | Broadway | Flushing Av | 5:15 PM to 6:15 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,518 | 73% | 2,078 | 28% | 5,478 | 20% | 7,650 |
| Crosstown | Court Sq | 21 St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,515 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Jerome Av local | 176 St | Mt Eden Av | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,515 | 38% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| Lexington Av local | 125 St | 116 St | 5:15 AM to 6:15 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) 2.4 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,512 | 50% | 3,000 | 23% | 6,600 | 17% | 8,700 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,512 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Lexington Av local | 110 St | 116 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,508 | 30% | 5,000 | 14% | 11,000 | 10% | 14,500 |
| Crosstown | 21 St | Court Sq | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,506 | 68% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Brighton local | Avenue J | Avenue H | 1:00 PM to 2:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,503 | 26% | 5,760 | 13% | 11,200 | 10% | 14,496 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,500 | 60% | 2,506 | 23% | 6,606 | 16% | 9,225 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,500 | 55% | 2,750 | 21% | 7,250 | 15% | 9,825 |
| Pelham local | E 149 St | Longwood Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,489 | 30% | 5,000 | 14% | 11,000 | 10% | 14,500 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 4:15 PM to 5:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,487 | 68% | 2,200 | 26% | 5,800 | 18% | 8,100 |
| Crosstown | Classon Av | Clinton-Washington Avs | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,478 | 67% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Broadway local | Canal St | City Hall | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,477 | 54% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Canarsie | Halsey St | Wilson Av | 6:00 PM to 7:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,473 | 22% | 6,600 | 8% | 17,400 | 6% | 23,580 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,468 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Broadway-7 Av local | Canal St | Franklin St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,459 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Broadway local | City Hall | Canal St | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,457 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,452 | 70% | 2,078 | 27% | 5,478 | 19% | 7,650 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,440 | 40% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Pelham local | Longwood Av | Hunts Point Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,439 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Brighton local | Avenue M | Avenue J | 1:45 PM to 2:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,437 | 25% | 5,760 | 13% | 11,200 | 10% | 14,496 |
| Nostrand Av | Winthrop St | Church Av | 6:30 PM to 7:30 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) | 7.1 | 1,435 | 40% | 3,556 | 18% | 7,822 | 14% | 10,311 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 12:00 PM to 1:00 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.6 | 1,426 | 30% | 4,828 | 11% | 12,728 | 8% | 17,475 |
| Crosstown | Clinton-Washington Avs | Fulton St | 3:45 PM to 4:45 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,424 | 69% | 2,078 | 26% | 5,478 | 19% | 7,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,423 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,421 | 68% | 2,078 | 26% | 5,478 | 19% | 7,650 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,412 | 39% | 3,600 | 20% | 7,000 | 16% | 9,060 |
| 4 Av local | 53 St | 45 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,410 | 51% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 4:00 PM to 5:00 PM | 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 6.6 | 1,409 | 43% | 3,278 | 20% | 7,211 | 15% | 9,506 |
| Broadway local | City Hall | Cortlandt St | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,408 | 51% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,406 | 43% | 3,300 | 16% | 8,700 | 12% | 12,150 |
| Brighton local | Kings Hwy | Avenue U | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,403 | 24% | 5,760 | 13% | 11,200 | 10% | 14,496 |
| Lexington Av local | 116 St | 125 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,403 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Concourse local | 174-175 Sts | Tremont Av | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,401 | 39% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Concourse local | 174-175 Sts | 170 St | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,398 | 39% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| 8 Av local | 125 St | 135 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,396 | 56% | 2,506 | 21% | 6,606 | 15% | 9,225 |
| Fulton St local | Ralph Av | Rockaway Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,393 | 51% | 2,750 | 19% | 7,250 | 14% | 10,125 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:30 PM to 6:30 PM | 7.4 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.4 | 1,393 | 29% | 4,797 | 11% | 12,647 | 8% | 17,362 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:45 AM to 8:45 AM | 5.7 ![5](/src/mta_od_data/bullets/5.svg) | 5.7 | 1,391 | 49% | 2,833 | 22% | 6,233 | 17% | 8,217 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,386 | 42% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| Sea Beach | 18 Av | New Utrecht Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,381 | 38% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,380 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Nostrand Av | Church Av | Winthrop St | 1:00 PM to 2:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 1,372 | 36% | 3,778 | 17% | 8,311 | 13% | 10,956 |
| Brighton local | Kings Hwy | Avenue M | 1:45 PM to 2:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,365 | 24% | 5,760 | 12% | 11,200 | 9% | 14,496 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 1:30 PM to 2:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,361 | 55% | 2,489 | 21% | 6,563 | 15% | 9,052 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,359 | 41% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| 8 Av local | 110 St | 103 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,357 | 55% | 2,489 | 21% | 6,563 | 15% | 9,052 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,357 | 38% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Broadway local | Cortlandt St | City Hall | 2:15 PM to 3:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,344 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Broadway local | Cortlandt St | Rector St | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,341 | 49% | 2,750 | 18% | 7,250 | 14% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,340 | 41% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 10:30 PM to 11:30 PM | 4.6 ![E](/src/mta_od_data/bullets/E.svg) 3.6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 9.1 | 1,336 | 27% | 5,011 | 10% | 13,211 | 7% | 17,903 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,334 | 49% | 2,750 | 18% | 7,250 | 14% | 9,825 |
| Jerome Av local | Burnside Av | 183 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,334 | 33% | 4,000 | 15% | 8,800 | 12% | 11,600 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,331 | 53% | 2,506 | 20% | 6,606 | 14% | 9,225 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 10:45 PM to 11:45 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) 4.1 ![E](/src/mta_od_data/bullets/E.svg) | 8.7 | 1,331 | 28% | 4,767 | 11% | 12,567 | 8% | 17,030 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 5:15 PM to 6:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,331 | 20% | 6,600 | 8% | 17,400 | 6% | 23,580 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 1:30 PM to 2:30 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,330 | 37% | 3,600 | 17% | 7,920 | 13% | 10,440 |
| Canarsie | Wilson Av | Halsey St | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,329 | 20% | 6,600 | 8% | 17,400 | 6% | 23,580 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:15 PM to 6:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,326 | 33% | 4,000 | 15% | 8,800 | 11% | 11,600 |
| Jerome Av local | Burnside Av | 176 St | 1:30 PM to 2:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,324 | 33% | 4,000 | 15% | 8,800 | 11% | 11,600 |
| Nassau St | Chambers St | Canal St | 4:45 PM to 5:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,319 | 37% | 3,520 | 14% | 9,280 | 10% | 12,576 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,303 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 10:45 PM to 11:45 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) 4.1 ![E](/src/mta_od_data/bullets/E.svg) | 8.7 | 1,298 | 27% | 4,767 | 10% | 12,567 | 8% | 17,030 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,296 | 47% | 2,750 | 18% | 7,250 | 13% | 10,125 |
| Pelham local | Hunts Point Av | Whitlock Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,286 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 8:45 AM to 9:45 AM | 7.6 ![6](/src/mta_od_data/bullets/6.svg) | 7.6 | 1,284 | 34% | 3,778 | 15% | 8,311 | 12% | 10,956 |
| Sea Beach | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,281 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Broadway-7 Av local | Franklin St | Chambers St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,279 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Concourse local | Tremont Av | 174-175 Sts | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,279 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,275 | 61% | 2,078 | 23% | 5,478 | 17% | 7,650 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,269 | 36% | 3,520 | 14% | 9,280 | 10% | 12,576 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 4:45 PM to 5:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,269 | 19% | 6,600 | 7% | 17,400 | 5% | 23,580 |
| Pelham local | Whitlock Av | Elder Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,269 | 25% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:45 PM to 6:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,252 | 36% | 3,520 | 13% | 9,280 | 10% | 12,576 |
| Broadway local | Rector St | Whitehall St-South Ferry | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,245 | 45% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Jamaica local | Myrtle Av | Kosciuszko St | 6:00 PM to 7:00 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 1,242 | 37% | 3,324 | 14% | 8,764 | 10% | 11,877 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,236 | 25% | 5,000 | 11% | 11,000 | 9% | 14,500 |
| Nassau St | Canal St | Chambers St | 2:30 PM to 3:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 1,234 | 39% | 3,129 | 15% | 8,249 | 11% | 11,179 |
| Pelham local | Cypress Av | Brook Av | 7:15 AM to 8:15 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 1,232 | 35% | 3,556 | 16% | 7,822 | 12% | 10,311 |
| Brighton local | Avenue U | Neck Rd | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,222 | 21% | 5,760 | 11% | 11,200 | 8% | 14,496 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 7:15 AM to 8:15 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 1,215 | 34% | 3,556 | 16% | 7,822 | 12% | 10,311 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,213 | 18% | 6,600 | 7% | 17,400 | 5% | 23,580 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:30 AM to 9:30 AM | 5.6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.6 | 1,206 | 28% | 4,278 | 11% | 11,278 | 8% | 15,450 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,200 | 24% | 5,000 | 11% | 11,000 | 8% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 4:45 PM to 5:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,200 | 34% | 3,520 | 13% | 9,280 | 10% | 12,576 |
| Pelham local | Brook Av | 3 Av-138 St | 7:00 AM to 8:00 AM | 6.7 ![6](/src/mta_od_data/bullets/6.svg) | 6.7 | 1,199 | 36% | 3,333 | 16% | 7,333 | 12% | 9,667 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 5:00 PM to 6:00 PM | 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 6.4 | 1,198 | 37% | 3,222 | 17% | 7,089 | 13% | 9,344 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,198 | 36% | 3,300 | 14% | 8,700 | 10% | 12,150 |
| Broadway local | Rector St | Cortlandt St | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,195 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,193 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Astoria | 30 Av | Astoria Blvd | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,192 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,192 | 36% | 3,300 | 14% | 8,700 | 10% | 12,150 |
| Sea Beach | 20 Av | 18 Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,187 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Jerome Av local | 183 St | Fordham Rd | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,184 | 30% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Jerome Av local | 183 St | Burnside Av | 1:45 PM to 2:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,182 | 30% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,180 | 57% | 2,078 | 22% | 5,478 | 15% | 7,650 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,180 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Nassau St | Fulton St | Chambers St | 5:30 PM to 6:30 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 1,176 | 35% | 3,324 | 13% | 8,764 | 10% | 11,877 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,176 | 24% | 5,000 | 11% | 11,000 | 8% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,166 | 42% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Brighton local | Avenue U | Kings Hwy | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,154 | 20% | 5,760 | 10% | 11,200 | 8% | 14,496 |
| Pelham local | Elder Av | Morrison Av-Soundview | 5:15 PM to 6:15 PM | 10.6 ![6](/src/mta_od_data/bullets/6.svg) | 10.6 | 1,149 | 22% | 5,278 | 10% | 11,611 | 8% | 15,306 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:30 AM to 8:30 AM | 5.6 ![J](/src/mta_od_data/bullets/J.svg) | 5.6 | 1,148 | 47% | 2,444 | 18% | 6,444 | 13% | 8,733 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 7:45 AM to 8:45 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 1,147 | 32% | 3,556 | 15% | 7,822 | 11% | 10,311 |
| Concourse local | Tremont Av | 182-183 Sts | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,145 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 1,141 | 17% | 6,600 | 7% | 17,400 | 5% | 23,580 |
| Culver local | Fort Hamilton Pkwy | Church Av | 6:00 PM to 7:00 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.6 | 1,140 | 24% | 4,828 | 9% | 12,728 | 7% | 17,475 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,138 | 32% | 3,520 | 12% | 9,280 | 9% | 12,576 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,137 | 41% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,136 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 12:00 PM to 1:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,124 | 41% | 2,750 | 16% | 7,250 | 11% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 8:00 AM to 9:00 AM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 1,123 | 29% | 3,920 | 15% | 7,622 | 11% | 9,865 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,120 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Pelham local | Longwood Av | E 149 St | 7:45 AM to 8:45 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 1,115 | 31% | 3,556 | 14% | 7,822 | 11% | 10,311 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,112 | 45% | 2,489 | 17% | 6,563 | 12% | 9,052 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 9:45 PM to 10:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,106 | 20% | 5,500 | 9% | 12,100 | 7% | 15,950 |
| Sea Beach | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,098 | 30% | 3,600 | 16% | 7,000 | 12% | 9,060 |
| 4 Av local | 59 St | 53 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,096 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Pelham local | Hunts Point Av | Longwood Av | 7:00 AM to 8:00 AM | 6.7 ![6](/src/mta_od_data/bullets/6.svg) | 6.7 | 1,093 | 33% | 3,333 | 15% | 7,333 | 11% | 9,667 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:15 AM to 8:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 1,089 | 33% | 3,333 | 15% | 7,333 | 11% | 9,667 |
| Brighton local | Neck Rd | Sheepshead Bay | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,087 | 19% | 5,760 | 10% | 11,200 | 7% | 14,496 |
| Nassau St | Chambers St | Fulton St | 3:45 PM to 4:45 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,085 | 31% | 3,520 | 12% | 9,280 | 9% | 12,576 |
| Astoria | Astoria Blvd | 30 Av | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,080 | 30% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,079 | 22% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 4.1 ![A](/src/mta_od_data/bullets/A.svg) | 4.1 | 1,073 | 47% | 2,261 | 18% | 5,961 | 13% | 8,325 |
| Pelham local | Elder Av | Whitlock Av | 7:15 AM to 8:15 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 1,071 | 30% | 3,556 | 14% | 7,822 | 10% | 10,311 |
| Jamaica local | Kosciuszko St | Myrtle Av | 10:45 AM to 11:45 AM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 1,071 | 34% | 3,129 | 13% | 8,249 | 10% | 11,179 |
| Broadway local | Whitehall St-South Ferry | Rector St | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,070 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 1,070 | 48% | 2,249 | 18% | 5,929 | 13% | 8,035 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 1:30 PM to 2:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,069 | 27% | 4,000 | 12% | 8,800 | 9% | 11,600 |
| Pelham local | Whitlock Av | Hunts Point Av | 7:30 AM to 8:30 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 1,069 | 30% | 3,556 | 14% | 7,822 | 10% | 10,311 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 8:45 AM to 9:45 AM | 5.6 ![3](/src/mta_od_data/bullets/3.svg) 0.9 ![4](/src/mta_od_data/bullets/4.svg) | 6.4 | 1,068 | 33% | 3,222 | 15% | 7,089 | 11% | 9,344 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,064 | 32% | 3,300 | 12% | 8,700 | 9% | 12,150 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 1,062 | 30% | 3,520 | 11% | 9,280 | 8% | 12,576 |
| Concourse local | 182-183 Sts | Tremont Av | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,053 | 29% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:30 PM to 12:30 AM | 4.1 ![A](/src/mta_od_data/bullets/A.svg) 0.6 ![C](/src/mta_od_data/bullets/C.svg) | 4.7 | 1,051 | 41% | 2,538 | 16% | 6,690 | 11% | 9,331 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,044 | 32% | 3,300 | 12% | 8,700 | 9% | 12,150 |
| Concourse local | 182-183 Sts | Fordham Rd | 4:15 PM to 5:15 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 1,041 | 27% | 3,920 | 14% | 7,622 | 11% | 9,865 |
| Nostrand Av | Church Av | Beverly Rd | 6:45 PM to 7:45 PM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) | 7.1 | 1,039 | 29% | 3,556 | 13% | 7,822 | 10% | 10,311 |
| Jerome Av local | Fordham Rd | 183 St | 2:00 PM to 3:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,036 | 26% | 4,000 | 12% | 8,800 | 9% | 11,600 |
| Brighton local | Neck Rd | Avenue U | 1:15 PM to 2:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,036 | 18% | 5,760 | 9% | 11,200 | 7% | 14,496 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) 0.6 ![C](/src/mta_od_data/bullets/C.svg) | 5.1 | 1,031 | 37% | 2,782 | 14% | 7,335 | 10% | 10,231 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,025 | 20% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Nostrand Av | Beverly Rd | Church Av | 1:15 PM to 2:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 1,021 | 27% | 3,778 | 12% | 8,311 | 9% | 10,956 |
| Jamaica local | Kosciuszko St | Gates Av | 5:45 PM to 6:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 1,021 | 31% | 3,324 | 12% | 8,764 | 9% | 11,877 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:30 PM to 5:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 1,020 | 27% | 3,778 | 12% | 8,311 | 9% | 10,956 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 7:15 PM to 8:15 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 1,019 | 31% | 3,278 | 14% | 7,211 | 11% | 9,506 |
| Sea Beach | Bay Pkwy | 20 Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,014 | 28% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:15 AM to 8:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 1,013 | 30% | 3,333 | 14% | 7,333 | 10% | 9,667 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 1,009 | 45% | 2,249 | 17% | 5,929 | 13% | 8,035 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,006 | 37% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 8:00 AM to 9:00 AM | 4.1 ![3](/src/mta_od_data/bullets/3.svg) 1.8 ![4](/src/mta_od_data/bullets/4.svg) | 5.9 | 1,001 | 34% | 2,944 | 15% | 6,478 | 12% | 8,539 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 8:00 AM to 9:00 AM | 4.1 ![3](/src/mta_od_data/bullets/3.svg) 2.2 ![4](/src/mta_od_data/bullets/4.svg) | 6.3 | 988 | 31% | 3,167 | 14% | 6,967 | 11% | 9,183 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 983 | 25% | 4,000 | 13% | 7,778 | 10% | 10,067 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 981 | 20% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 980 | 30% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Fulton St local | Broadway Junction | Liberty Av | 11:00 PM to 12:00 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.6 | 977 | 33% | 3,003 | 12% | 7,918 | 9% | 11,035 |
| Brighton local | Sheepshead Bay | Neck Rd | 3:15 PM to 4:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 976 | 17% | 5,760 | 9% | 11,200 | 7% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:15 PM to 5:15 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 970 | 30% | 3,278 | 13% | 7,211 | 10% | 9,506 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 3:00 PM to 4:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 968 | 29% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 964 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 8:45 AM to 9:45 AM | 6.1 ![J](/src/mta_od_data/bullets/J.svg) | 6.1 | 962 | 36% | 2,689 | 14% | 7,089 | 10% | 9,607 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 957 | 35% | 2,750 | 13% | 7,250 | 9% | 10,125 |
| 8 Av local | 116 St | 110 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 955 | 38% | 2,489 | 15% | 6,563 | 11% | 9,052 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 955 | 29% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 5:15 PM to 6:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 947 | 25% | 3,778 | 11% | 8,311 | 9% | 10,956 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 947 | 27% | 3,520 | 10% | 9,280 | 8% | 12,576 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 943 | 19% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 939 | 34% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 1:45 PM to 2:45 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 935 | 29% | 3,278 | 13% | 7,211 | 10% | 9,506 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 5:30 PM to 6:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 929 | 26% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 0.4 ![C](/src/mta_od_data/bullets/C.svg) | 5.4 | 928 | 31% | 2,971 | 12% | 7,833 | 8% | 10,930 |
| Jamaica local | Gates Av | Kosciuszko St | 1:30 PM to 2:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 927 | 30% | 3,129 | 11% | 8,249 | 8% | 11,179 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 927 | 34% | 2,750 | 13% | 7,250 | 9% | 9,825 |
| Sea Beach | Bay Pkwy | Kings Hwy | 4:30 PM to 5:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 925 | 21% | 4,320 | 11% | 8,400 | 9% | 10,872 |
| Pelham local | Morrison Av-Soundview | Elder Av | 7:30 AM to 8:30 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 924 | 26% | 3,556 | 12% | 7,822 | 9% | 10,311 |
| Culver local | Ditmas Av | Church Av | 3:15 PM to 4:15 PM | 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 5.4 | 912 | 30% | 2,994 | 12% | 7,894 | 9% | 10,698 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 8:00 AM to 9:00 AM | 5.6 ![J](/src/mta_od_data/bullets/J.svg) | 5.6 | 898 | 37% | 2,444 | 14% | 6,444 | 10% | 8,733 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 894 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| SAS Phase 1 | 96 St | 86 St | 12:00 PM to 1:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 894 | 16% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Fulton St local | Shepherd Av | Euclid Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 893 | 27% | 3,248 | 10% | 8,563 | 7% | 11,935 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 892 | 25% | 3,520 | 10% | 9,280 | 7% | 12,576 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 889 | 18% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Concourse local | Fordham Rd | 182-183 Sts | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 888 | 25% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 883 | 32% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Fulton St local | Ralph Av | Utica Av | 1:30 PM to 2:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 880 | 35% | 2,489 | 13% | 6,563 | 10% | 9,052 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 1:00 PM to 2:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 877 | 18% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Culver local | Church Av | Ditmas Av | 6:30 PM to 7:30 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 875 | 29% | 3,056 | 11% | 8,056 | 8% | 10,917 |
| Pelham local | St Lawrence Av | Parkchester | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 875 | 18% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 5:15 PM to 6:15 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 874 | 30% | 2,884 | 11% | 7,604 | 8% | 10,305 |
| Jamaica local | Gates Av | Halsey St | 6:45 PM to 7:45 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 873 | 30% | 2,884 | 11% | 7,604 | 8% | 10,305 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 873 | 22% | 4,000 | 10% | 8,800 | 8% | 11,600 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:15 PM to 5:15 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 865 | 26% | 3,324 | 10% | 8,764 | 7% | 11,877 |
| SAS Phase 1 | 86 St | 96 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 862 | 15% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| 8 Av local | 125 St | 116 St | 9:45 AM to 10:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 858 | 34% | 2,489 | 13% | 6,563 | 9% | 9,052 |
| Culver local | 18 Av | Ditmas Av | 2:15 PM to 3:15 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 858 | 28% | 3,056 | 11% | 8,056 | 8% | 10,917 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 847 | 24% | 3,600 | 12% | 7,000 | 9% | 9,060 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 10:45 AM to 11:45 AM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 846 | 18% | 4,778 | 8% | 10,511 | 6% | 13,856 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 845 | 21% | 4,000 | 10% | 8,800 | 7% | 11,600 |
| Fulton St local | Rockaway Av | Ralph Av | 6:15 AM to 7:15 AM | 2.2 ![C](/src/mta_od_data/bullets/C.svg) 1.8 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 837 | 40% | 2,084 | 15% | 5,495 | 11% | 7,623 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:30 AM to 8:30 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 831 | 25% | 3,333 | 11% | 7,333 | 9% | 9,667 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 2:00 PM to 3:00 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 830 | 27% | 3,129 | 10% | 8,249 | 7% | 11,179 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 1:30 PM to 2:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 829 | 27% | 3,129 | 10% | 8,249 | 7% | 11,179 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 822 | 23% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 821 | 21% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 821 | 23% | 3,520 | 9% | 9,280 | 7% | 12,576 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 1:15 PM to 2:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 820 | 22% | 3,778 | 10% | 8,311 | 7% | 10,956 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 2:45 PM to 3:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 813 | 24% | 3,324 | 9% | 8,764 | 7% | 11,877 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 812 | 14% | 5,760 | 7% | 11,200 | 6% | 14,496 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 3:30 PM to 4:30 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 811 | 24% | 3,324 | 9% | 8,764 | 7% | 11,877 |
| 8 Av local | 135 St | 125 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 807 | 32% | 2,489 | 12% | 6,563 | 9% | 9,052 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 805 | 14% | 5,760 | 7% | 11,200 | 6% | 14,496 |
| Jamaica local | Halsey St | Gates Av | 9:45 AM to 10:45 AM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 803 | 26% | 3,129 | 10% | 8,249 | 7% | 11,179 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 6:00 PM to 7:00 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 798 | 24% | 3,278 | 11% | 7,211 | 8% | 9,506 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 4:30 PM to 5:30 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 796 | 24% | 3,324 | 9% | 8,764 | 7% | 11,877 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 792 | 21% | 3,778 | 10% | 8,311 | 7% | 10,956 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 4:15 PM to 5:15 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 785 | 24% | 3,324 | 9% | 8,764 | 7% | 11,877 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 8:30 AM to 9:30 AM | 7.6 ![6](/src/mta_od_data/bullets/6.svg) | 7.6 | 785 | 21% | 3,778 | 9% | 8,311 | 7% | 10,956 |
| Canarsie | Broadway Junction | Atlantic Av | 4:00 PM to 5:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 785 | 12% | 6,600 | 5% | 17,400 | 3% | 23,580 |
| Queens Blvd local | 169 St | Parsons Blvd | 7:00 AM to 8:00 AM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 784 | 31% | 2,506 | 12% | 6,606 | 9% | 8,952 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 779 | 18% | 4,320 | 9% | 8,400 | 7% | 10,872 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 2:00 PM to 3:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 778 | 19% | 4,000 | 9% | 8,800 | 7% | 11,600 |
| Canarsie | Atlantic Av | Sutter Av | 3:30 PM to 4:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 772 | 12% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 4:15 PM to 5:15 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 768 | 23% | 3,324 | 9% | 8,764 | 6% | 11,877 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7.6 ![M](/src/mta_od_data/bullets/M.svg) | 7.6 | 766 | 23% | 3,324 | 9% | 8,764 | 6% | 11,877 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:00 PM to 6:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 762 | 22% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 756 | 23% | 3,300 | 9% | 8,700 | 6% | 12,150 |
| Jamaica local | Broadway Junction | Chauncey St | 4:45 PM to 5:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 755 | 23% | 3,324 | 9% | 8,764 | 6% | 11,877 |
| White Plains Rd local | Burke Av | Allerton Av | 8:15 AM to 9:15 AM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) | 7.1 | 754 | 21% | 3,556 | 10% | 7,822 | 7% | 10,311 |
| Fulton St local | Broadway Junction | Rockaway Av | 6:15 AM to 7:15 AM | 2.2 ![C](/src/mta_od_data/bullets/C.svg) 1.8 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 752 | 36% | 2,084 | 14% | 5,495 | 10% | 7,623 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 752 | 15% | 5,000 | 7% | 11,000 | 5% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 1:15 PM to 2:15 PM | 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 6.4 | 750 | 23% | 3,222 | 11% | 7,089 | 8% | 9,344 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 749 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 6:45 PM to 7:45 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 748 | 24% | 3,129 | 9% | 8,249 | 7% | 11,179 |
| Jamaica local | Chauncey St | Broadway Junction | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 747 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Jamaica local | Chauncey St | Halsey St | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 747 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 5:15 PM to 6:15 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 746 | 19% | 4,000 | 10% | 7,778 | 7% | 10,067 |
| Myrtle Av | Central Av | Myrtle Av | 2:30 PM to 3:30 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 744 | 24% | 3,129 | 9% | 8,249 | 7% | 11,179 |
| Jamaica local | Halsey St | Chauncey St | 4:30 PM to 5:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 742 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Myrtle Av | Knickerbocker Av | Central Av | 3:15 PM to 4:15 PM | 7.6 ![M](/src/mta_od_data/bullets/M.svg) | 7.6 | 736 | 22% | 3,324 | 8% | 8,764 | 6% | 11,877 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 731 | 15% | 5,000 | 7% | 11,000 | 5% | 14,500 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 4:00 PM to 5:00 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 728 | 23% | 3,129 | 9% | 8,249 | 7% | 11,179 |
| Culver local | Avenue I | 18 Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 728 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 4:00 PM to 5:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 725 | 21% | 3,520 | 8% | 9,280 | 6% | 12,576 |
| Sea Beach | Kings Hwy | Bay Pkwy | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 723 | 20% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| Culver local | Ditmas Av | 18 Av | 5:15 PM to 6:15 PM | 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 5.4 | 722 | 24% | 2,994 | 9% | 7,894 | 7% | 10,698 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 719 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Canarsie | Sutter Av | Livonia Av | 3:45 PM to 4:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 718 | 11% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Culver local | Bay Pkwy | Avenue I | 8:15 AM to 9:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 705 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 695 | 19% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| 8 Av local | 145 St | 135 St | 9:45 AM to 10:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 693 | 28% | 2,489 | 11% | 6,563 | 8% | 9,052 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 8:00 AM to 9:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 690 | 25% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Pelham local | Parkchester | St Lawrence Av | 8:30 AM to 9:30 AM | 7.6 ![6](/src/mta_od_data/bullets/6.svg) | 7.6 | 687 | 18% | 3,778 | 8% | 8,311 | 6% | 10,956 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 6:15 PM to 7:15 PM | 6.4 ![A](/src/mta_od_data/bullets/A.svg) | 6.4 | 686 | 19% | 3,544 | 7% | 9,344 | 5% | 13,050 |
| Culver local | Avenue N | Bay Pkwy | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 683 | 25% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| White Plains Rd local | Allerton Av | Burke Av | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 678 | 18% | 3,778 | 8% | 8,311 | 6% | 10,956 |
| Canarsie | Atlantic Av | Broadway Junction | 2:30 PM to 3:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 677 | 10% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Myrtle Av | Central Av | Knickerbocker Av | 6:30 PM to 7:30 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 675 | 22% | 3,129 | 8% | 8,249 | 6% | 11,179 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 5:30 PM to 6:30 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 673 | 21% | 3,278 | 9% | 7,211 | 7% | 9,506 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 668 | 24% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 6:15 PM to 7:15 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 668 | 21% | 3,129 | 8% | 8,249 | 6% | 11,179 |
| Canarsie | Sutter Av | Atlantic Av | 2:15 PM to 3:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 663 | 10% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 1:00 AM to 2:00 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 6.6 | 650 | 20% | 3,278 | 9% | 7,211 | 7% | 9,506 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 647 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 644 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 643 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 8:15 AM to 9:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 632 | 19% | 3,333 | 9% | 7,333 | 7% | 9,667 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 5:00 PM to 6:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 631 | 16% | 4,000 | 7% | 8,800 | 5% | 11,600 |
| Culver local | Avenue P | Avenue N | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 629 | 23% | 2,750 | 9% | 7,250 | 6% | 9,825 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 12:00 PM to 1:00 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 625 | 20% | 3,129 | 8% | 8,249 | 6% | 11,179 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 623 | 38% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 8:00 AM to 9:00 AM | 4.6 ![3](/src/mta_od_data/bullets/3.svg) 2.2 ![4](/src/mta_od_data/bullets/4.svg) | 6.8 | 618 | 18% | 3,389 | 8% | 7,456 | 6% | 9,828 |
| Canarsie | Livonia Av | Sutter Av | 2:15 PM to 3:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 618 | 9% | 6,600 | 4% | 17,400 | 3% | 23,580 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 617 | 37% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 616 | 16% | 3,778 | 7% | 8,311 | 6% | 10,956 |
| 8 Av local | 155 St | 145 St | 11:30 AM to 12:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 614 | 25% | 2,489 | 9% | 6,563 | 7% | 9,052 |
| Queens Blvd local | 169 St | Jamaica-179 St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 611 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Culver local | 18 Av | Avenue I | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 610 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 607 | 37% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Fulton St local | Liberty Av | Broadway Junction | 6:15 AM to 7:15 AM | 2.2 ![C](/src/mta_od_data/bullets/C.svg) 1.8 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 602 | 29% | 2,084 | 11% | 5,495 | 8% | 7,623 |
| Culver local | Kings Hwy | Avenue P | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 596 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Culver local | Avenue I | Bay Pkwy | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 591 | 21% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 3:00 PM to 4:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 590 | 10% | 5,760 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 588 | 16% | 3,600 | 8% | 7,000 | 6% | 9,060 |
| Myrtle Av | Seneca Av | Forest Av | 6:00 PM to 7:00 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 586 | 19% | 3,080 | 7% | 8,120 | 5% | 11,004 |
| Culver local | Bay Pkwy | Avenue N | 5:00 PM to 6:00 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 586 | 19% | 3,056 | 7% | 8,056 | 5% | 10,917 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 12:30 PM to 1:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 579 | 15% | 3,778 | 7% | 8,311 | 5% | 10,956 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 2:45 PM to 3:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 576 | 10% | 5,760 | 5% | 11,200 | 4% | 14,496 |
| Fulton St local | Shepherd Av | Van Siclen Av | 5:30 AM to 6:30 AM | 2.3 ![A](/src/mta_od_data/bullets/A.svg) 1.1 ![C](/src/mta_od_data/bullets/C.svg) | 3.4 | 564 | 31% | 1,837 | 12% | 4,842 | 8% | 6,737 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 563 | 34% | 1,650 | 13% | 4,350 | 9% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 558 | 19% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 2:30 PM to 3:30 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 557 | 18% | 3,056 | 7% | 8,056 | 5% | 10,917 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 5:30 PM to 6:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 557 | 15% | 3,778 | 7% | 8,311 | 5% | 10,956 |
| Queens Blvd local | Jamaica-179 St | 169 St | 7:00 AM to 8:00 AM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 555 | 22% | 2,506 | 8% | 6,606 | 6% | 8,952 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 2:15 PM to 3:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 555 | 14% | 4,000 | 6% | 8,800 | 5% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 553 | 11% | 5,000 | 5% | 11,000 | 4% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 1:00 PM to 2:00 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 549 | 17% | 3,278 | 8% | 7,211 | 6% | 9,506 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 536 | 9% | 5,760 | 5% | 11,200 | 4% | 14,496 |
| Canarsie | Livonia Av | New Lots Av | 4:30 PM to 5:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 531 | 8% | 6,600 | 3% | 17,400 | 2% | 23,580 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 10:30 PM to 11:30 PM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 526 | 21% | 2,506 | 8% | 6,606 | 6% | 9,225 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 2:45 PM to 3:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 523 | 9% | 5,760 | 5% | 11,200 | 4% | 14,496 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 10:30 PM to 11:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 522 | 19% | 2,750 | 7% | 7,250 | 5% | 10,125 |
| Fulton St local | Euclid Av | Shepherd Av | 5:30 AM to 6:30 AM | 2.3 ![A](/src/mta_od_data/bullets/A.svg) 1.1 ![C](/src/mta_od_data/bullets/C.svg) | 3.4 | 515 | 28% | 1,837 | 11% | 4,842 | 8% | 6,737 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:15 AM to 8:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 498 | 15% | 3,333 | 7% | 7,333 | 5% | 9,667 |
| Myrtle Av | Forest Av | Seneca Av | 12:00 PM to 1:00 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 493 | 16% | 3,129 | 6% | 8,249 | 4% | 11,179 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 489 | 12% | 3,920 | 6% | 7,622 | 5% | 9,865 |
| Culver local | Avenue N | Avenue P | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 488 | 18% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 484 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 484 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 4:15 PM to 5:15 PM | 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 5.4 | 471 | 16% | 2,994 | 6% | 7,894 | 4% | 10,698 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 469 | 12% | 3,778 | 6% | 8,311 | 4% | 10,956 |
| Sea Beach | Avenue U | 86 St | 3:45 PM to 4:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 467 | 11% | 4,320 | 6% | 8,400 | 4% | 10,872 |
| Sea Beach | Avenue U | Kings Hwy | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 463 | 13% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 462 | 28% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 3:15 PM to 4:15 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 460 | 15% | 3,056 | 6% | 8,056 | 4% | 10,917 |
| Dyre Av | E 180 St | Morris Park | 3:45 PM to 4:45 PM | 6.4 ![5](/src/mta_od_data/bullets/5.svg) | 6.4 | 459 | 14% | 3,222 | 6% | 7,089 | 5% | 9,344 |
| Canarsie | New Lots Av | Livonia Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 452 | 7% | 6,600 | 3% | 17,400 | 2% | 23,580 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 6:45 PM to 7:45 PM | 5.6 ![E](/src/mta_od_data/bullets/E.svg) | 5.6 | 451 | 15% | 3,056 | 6% | 8,056 | 4% | 10,917 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 4:45 PM to 5:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 450 | 11% | 4,000 | 5% | 8,800 | 4% | 11,600 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 446 | 12% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 11:15 AM to 12:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 439 | 9% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 437 | 8% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 1:45 PM to 2:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 430 | 9% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 7:15 AM to 8:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 423 | 13% | 3,333 | 6% | 7,333 | 4% | 9,667 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 421 | 8% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 417 | 8% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 3:45 PM to 4:45 PM | 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 6.4 | 412 | 13% | 3,222 | 6% | 7,089 | 4% | 9,344 |
| Culver local | Avenue P | Kings Hwy | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 411 | 15% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 3:00 PM to 4:00 PM | 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 5.4 | 410 | 14% | 2,994 | 5% | 7,894 | 4% | 10,698 |
| Canarsie | New Lots Av | East 105 St | 4:00 PM to 5:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 409 | 6% | 6,600 | 2% | 17,400 | 2% | 23,580 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 408 | 12% | 3,300 | 5% | 8,700 | 3% | 12,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 5:00 PM to 6:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 407 | 11% | 3,778 | 5% | 8,311 | 4% | 10,956 |
| Dyre Av | Morris Park | Pelham Pkwy | 4:15 PM to 5:15 PM | 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 6.6 | 405 | 12% | 3,278 | 6% | 7,211 | 4% | 9,506 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:15 AM to 8:15 AM | 6.7 ![4](/src/mta_od_data/bullets/4.svg) | 6.7 | 401 | 12% | 3,333 | 5% | 7,333 | 4% | 9,667 |
| Dyre Av | Morris Park | E 180 St | 8:15 AM to 9:15 AM | 6.1 ![5](/src/mta_od_data/bullets/5.svg) | 6.1 | 395 | 13% | 3,056 | 6% | 6,722 | 4% | 8,861 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 388 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 387 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 386 | 36% | 1,080 | 18% | 2,100 | 14% | 2,718 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 12:30 PM to 1:30 PM | 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 6.4 | 384 | 12% | 3,222 | 5% | 7,089 | 4% | 9,344 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 382 | 12% | 3,300 | 4% | 8,700 | 3% | 12,150 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 372 | 7% | 5,000 | 3% | 11,000 | 3% | 14,500 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 372 | 6% | 5,760 | 3% | 11,200 | 3% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 370 | 22% | 1,650 | 9% | 4,350 | 6% | 6,075 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 363 | 34% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:00 PM to 6:00 PM | 7.6 ![M](/src/mta_od_data/bullets/M.svg) | 7.6 | 363 | 11% | 3,324 | 4% | 8,764 | 3% | 11,877 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 4:00 PM to 5:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 356 | 13% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Canarsie | East 105 St | New Lots Av | 1:45 PM to 2:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 350 | 5% | 6,600 | 2% | 17,400 | 1% | 23,580 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 348 | 10% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 338 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 336 | 20% | 1,650 | 8% | 4,350 | 6% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 1:15 PM to 2:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 336 | 7% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:15 PM to 5:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 333 | 5% | 6,600 | 2% | 17,400 | 1% | 23,580 |
| Dyre Av | Pelham Pkwy | Morris Park | 8:15 AM to 9:15 AM | 6.1 ![5](/src/mta_od_data/bullets/5.svg) | 6.1 | 332 | 11% | 3,056 | 5% | 6,722 | 4% | 8,861 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 4:15 PM to 5:15 PM | 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 6.6 | 328 | 10% | 3,278 | 5% | 7,211 | 3% | 9,506 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 326 | 9% | 3,778 | 4% | 8,311 | 3% | 10,956 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:15 PM to 6:15 PM | 5.4 ![F](/src/mta_od_data/bullets/F.svg) | 5.4 | 325 | 11% | 2,994 | 4% | 7,894 | 3% | 10,698 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 7:45 AM to 8:45 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 323 | 10% | 3,333 | 4% | 7,333 | 3% | 9,667 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 1:00 PM to 2:00 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 312 | 10% | 3,129 | 4% | 8,249 | 3% | 11,179 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 305 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 2:30 PM to 3:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 303 | 28% | 1,080 | 14% | 2,100 | 11% | 2,718 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 300 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 2:00 PM to 3:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 298 | 6% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 292 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 6:00 PM to 7:00 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 292 | 10% | 3,056 | 4% | 8,056 | 3% | 10,917 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 287 | 4% | 6,600 | 2% | 17,400 | 1% | 23,580 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 284 | 6% | 5,000 | 3% | 11,000 | 2% | 14,500 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 279 | 26% | 1,080 | 13% | 2,100 | 10% | 2,718 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 4:15 PM to 5:15 PM | 6.1 ![3](/src/mta_od_data/bullets/3.svg) | 6.1 | 277 | 9% | 3,056 | 4% | 6,722 | 3% | 8,861 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 8:45 AM to 9:45 AM | 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 6.6 | 275 | 8% | 3,278 | 4% | 7,211 | 3% | 9,506 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 4:00 PM to 5:00 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 274 | 9% | 3,056 | 3% | 8,056 | 3% | 10,917 |
| Sea Beach | 86 St | Avenue U | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 273 | 8% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:15 PM to 6:15 PM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 272 | 8% | 3,278 | 4% | 7,211 | 3% | 9,506 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 270 | 25% | 1,080 | 13% | 2,100 | 10% | 2,718 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 1:15 PM to 2:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 261 | 9% | 3,000 | 4% | 6,600 | 3% | 8,700 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 1:15 PM to 2:15 PM | 6.1 ![3](/src/mta_od_data/bullets/3.svg) | 6.1 | 260 | 9% | 3,056 | 4% | 6,722 | 3% | 8,861 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 255 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 3:30 PM to 4:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 253 | 9% | 2,750 | 3% | 7,250 | 3% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 246 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 5:45 PM to 6:45 PM | 5.6 ![R](/src/mta_od_data/bullets/R.svg) | 5.6 | 246 | 8% | 3,056 | 3% | 8,056 | 2% | 10,917 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 244 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 1:15 PM to 2:15 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 243 | 8% | 3,129 | 3% | 8,249 | 2% | 11,179 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 1:15 PM to 2:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 243 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:45 PM to 5:45 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 242 | 6% | 3,920 | 3% | 7,622 | 2% | 9,865 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 8:45 AM to 9:45 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 239 | 7% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 237 | 5% | 5,000 | 2% | 11,000 | 2% | 14,500 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 237 | 9% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 234 | 7% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:45 AM to 8:45 AM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) | 7.1 | 231 | 6% | 3,556 | 3% | 7,822 | 2% | 10,311 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 11:15 AM to 12:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 229 | 5% | 5,000 | 2% | 11,000 | 2% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 2:00 PM to 3:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 224 | 4% | 5,000 | 2% | 11,000 | 2% | 14,500 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 223 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 222 | 6% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 219 | 6% | 3,778 | 3% | 8,311 | 2% | 10,956 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 2:30 PM to 3:30 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 218 | 7% | 3,056 | 3% | 8,056 | 2% | 10,917 |
| Nassau St | Fulton St | Broad St | 3:30 PM to 4:30 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 213 | 6% | 3,520 | 2% | 9,280 | 2% | 12,576 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 213 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Nassau St | Broad St | Fulton St | 4:15 PM to 5:15 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 211 | 6% | 3,324 | 2% | 8,764 | 2% | 11,877 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 6:00 PM to 7:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 206 | 4% | 5,000 | 2% | 11,000 | 1% | 14,500 |
| Dyre Av | Gun Hill Rd | Baychester Av | 4:15 PM to 5:15 PM | 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 6.6 | 205 | 6% | 3,278 | 3% | 7,211 | 2% | 9,506 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 201 | 12% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 2:00 PM to 3:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 197 | 4% | 5,000 | 2% | 11,000 | 1% | 14,500 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 192 | 12% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 1:30 PM to 2:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 191 | 12% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 190 | 12% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:15 PM to 6:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 183 | 6% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 5:15 PM to 6:15 PM | 7.6 ![4](/src/mta_od_data/bullets/4.svg) | 7.6 | 182 | 5% | 3,778 | 2% | 8,311 | 2% | 10,956 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 182 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 2:45 PM to 3:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 181 | 7% | 2,750 | 2% | 7,250 | 2% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 3:00 PM to 4:00 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 180 | 5% | 4,000 | 2% | 7,778 | 2% | 10,067 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 1:15 PM to 2:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 174 | 6% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 1:15 PM to 2:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 172 | 4% | 4,320 | 2% | 8,400 | 2% | 10,872 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 167 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 166 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:15 AM to 8:15 AM | 5.6 ![5](/src/mta_od_data/bullets/5.svg) | 5.6 | 163 | 6% | 2,778 | 3% | 6,111 | 2% | 8,056 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 3:30 PM to 4:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 158 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 152 | 3% | 5,000 | 1% | 11,000 | 1% | 14,500 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:00 AM to 8:00 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 145 | 4% | 3,333 | 2% | 7,333 | 2% | 9,667 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 9:45 AM to 10:45 AM | 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 6.6 | 143 | 4% | 3,278 | 2% | 7,211 | 2% | 9,506 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:30 PM to 6:30 PM | 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 6.4 | 141 | 4% | 3,222 | 2% | 7,089 | 2% | 9,344 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 139 | 5% | 2,750 | 2% | 7,250 | 1% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 139 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 137 | 4% | 3,520 | 1% | 9,280 | 1% | 12,576 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 5:00 PM to 6:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 133 | 4% | 3,778 | 2% | 8,311 | 1% | 10,956 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 4:45 PM to 5:45 PM | 9.6 ![6](/src/mta_od_data/bullets/6.svg) | 9.6 | 132 | 3% | 4,778 | 1% | 10,511 | 1% | 13,856 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 131 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 119 | 7% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 1:30 PM to 2:30 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 117 | 4% | 3,129 | 1% | 8,249 | 1% | 11,179 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:00 PM to 6:00 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 105 | 3% | 3,000 | 2% | 6,600 | 1% | 8,700 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 8:00 AM to 9:00 AM | 6.1 ![5](/src/mta_od_data/bullets/5.svg) | 6.1 | 104 | 3% | 3,056 | 2% | 6,722 | 1% | 8,861 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 3:00 PM to 4:00 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 100 | 10% | 978 | 4% | 2,578 | 3% | 3,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 85 | 9% | 978 | 3% | 2,578 | 2% | 3,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 3:15 PM to 4:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 53 | 5% | 978 | 2% | 2,578 | 1% | 3,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:15 PM to 5:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 47 | 5% | 978 | 2% | 2,578 | 1% | 3,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 3:15 PM to 4:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 41 | 4% | 978 | 2% | 2,578 | 1% | 3,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:15 PM to 5:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 35 | 4% | 978 | 1% | 2,578 | 1% | 3,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 3:15 PM to 4:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 34 | 3% | 978 | 1% | 2,578 | 1% | 3,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 4:15 PM to 5:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 27 | 3% | 978 | 1% | 2,578 | 1% | 3,600 |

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
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,889 | 214% | 2,750 | 81% | 7,250 | 60% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,788 | 210% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,751 | 209% | 2,750 | 79% | 7,250 | 59% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,696 | 207% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,652 | 206% | 2,750 | 78% | 7,250 | 58% | 9,825 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,438 | 198% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,329 | 194% | 2,750 | 74% | 7,250 | 54% | 9,825 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,300 | 193% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,274 | 192% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,217 | 190% | 2,750 | 72% | 7,250 | 53% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,169 | 188% | 2,750 | 71% | 7,250 | 53% | 9,825 |
| 6 Av local | 23 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,104 | 186% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,092 | 185% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,855 | 177% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,820 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av local | 14 St | 23 St | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,803 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,773 | 174% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,582 | 167% | 2,750 | 63% | 7,250 | 47% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,503 | 164% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,418 | 161% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,360 | 159% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,906 | 157% | 2,489 | 60% | 6,563 | 43% | 9,052 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,297 | 156% | 2,750 | 59% | 7,250 | 44% | 9,825 |
| 53 St | 7 Av | 5 Av/53 St | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,267 | 155% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,225 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,223 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 10:30 PM to 11:30 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,965 | 127% | 3,911 | 58% | 8,604 | 44% | 11,342 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,181 | 152% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 10:30 PM to 11:30 PM | 6.6 ![7](/src/mta_od_data/bullets/7.svg) | 6.6 | 4,563 | 127% | 3,606 | 58% | 7,932 | 44% | 10,456 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,125 | 150% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,104 | 149% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 3:45 PM to 4:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,090 | 149% | 2,750 | 56% | 7,250 | 42% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,089 | 149% | 2,750 | 56% | 7,250 | 42% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 10:00 PM to 11:00 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,848 | 124% | 3,911 | 56% | 8,604 | 43% | 11,342 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 10:30 PM to 11:30 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,770 | 122% | 3,911 | 55% | 8,604 | 42% | 11,342 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:00 PM to 11:00 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,718 | 121% | 3,911 | 55% | 8,604 | 42% | 11,342 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,931 | 143% | 2,750 | 54% | 7,250 | 40% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 10:30 PM to 11:30 PM | 6.6 ![7](/src/mta_od_data/bullets/7.svg) | 6.6 | 4,288 | 119% | 3,606 | 54% | 7,932 | 41% | 10,456 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,854 | 117% | 5,000 | 53% | 11,000 | 40% | 14,500 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,188 | 103% | 5,040 | 53% | 9,800 | 41% | 12,684 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,838 | 140% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,662 | 102% | 3,600 | 52% | 7,000 | 40% | 9,060 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 10:30 PM to 11:30 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,489 | 115% | 3,911 | 52% | 8,604 | 40% | 11,342 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 10:30 PM to 11:30 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,489 | 115% | 3,911 | 52% | 8,604 | 40% | 11,342 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,736 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 10:30 PM to 11:30 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,427 | 113% | 3,911 | 51% | 8,604 | 39% | 11,342 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 6:00 PM to 7:00 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 5,153 | 113% | 4,556 | 51% | 10,022 | 39% | 13,211 |
| 53 St | Queens Plaza | Court Sq-23 St | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,700 | 135% | 2,750 | 51% | 7,250 | 38% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 10:30 PM to 11:30 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,382 | 112% | 3,911 | 51% | 8,604 | 39% | 11,342 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 9:30 AM to 10:30 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,675 | 134% | 2,750 | 51% | 7,250 | 37% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,599 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,598 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 6:00 PM to 7:00 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 4,967 | 109% | 4,556 | 50% | 10,022 | 38% | 13,211 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 7,349 | 108% | 6,778 | 49% | 14,911 | 37% | 19,656 |
| Broadway express | 14 St-Union Sq | Canal St | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,803 | 95% | 5,040 | 49% | 9,800 | 38% | 12,684 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,215 | 129% | 2,489 | 49% | 6,563 | 36% | 9,052 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 10:15 PM to 11:15 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,193 | 107% | 3,911 | 49% | 8,604 | 37% | 11,342 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 2:15 PM to 3:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,159 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,279 | 106% | 5,000 | 48% | 11,000 | 36% | 14,500 |
| Flushing local | 61 St-Woodside | 69 St | 10:30 PM to 11:30 PM | 6.6 ![7](/src/mta_od_data/bullets/7.svg) | 6.6 | 3,805 | 106% | 3,606 | 48% | 7,932 | 36% | 10,456 |
| Flushing local | 69 St | 74 St-Broadway | 10:30 PM to 11:30 PM | 6.6 ![7](/src/mta_od_data/bullets/7.svg) | 6.6 | 3,805 | 106% | 3,606 | 48% | 7,932 | 36% | 10,456 |
| 8 Av local | 42 St-PABT | 50 St | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 4.6 ![E](/src/mta_od_data/bullets/E.svg) | 9.6 | 6,253 | 125% | 4,995 | 47% | 13,169 | 35% | 18,004 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,322 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| 8 Av local | 81 St | 72 St | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,110 | 125% | 2,489 | 47% | 6,563 | 34% | 9,052 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,751 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 6:00 PM to 7:00 PM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.7 | 6,594 | 104% | 6,333 | 47% | 13,933 | 36% | 18,367 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,188 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,615 | 92% | 5,040 | 47% | 9,800 | 36% | 12,684 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,692 | 105% | 6,350 | 47% | 14,250 | 35% | 18,885 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,398 | 124% | 2,750 | 47% | 7,250 | 35% | 9,825 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,280 | 91% | 3,600 | 47% | 7,000 | 36% | 9,060 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 6:30 PM to 7:30 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 4,677 | 103% | 4,556 | 47% | 10,022 | 35% | 13,211 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 10:45 PM to 11:45 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 3,932 | 101% | 3,911 | 46% | 8,604 | 35% | 11,342 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,196 | 89% | 3,600 | 46% | 7,000 | 35% | 9,060 |
| Broadway local | 23 St | 28 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,495 | 102% | 6,350 | 46% | 14,250 | 34% | 18,885 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,990 | 120% | 2,489 | 46% | 6,563 | 33% | 9,052 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 6:15 PM to 7:15 PM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.1 | 6,066 | 100% | 6,056 | 46% | 13,322 | 35% | 17,561 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:00 PM to 5:00 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 6,429 | 99% | 6,500 | 45% | 14,300 | 34% | 18,850 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,252 | 118% | 2,750 | 45% | 7,250 | 33% | 9,825 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.7 | 6,192 | 98% | 6,333 | 44% | 13,933 | 34% | 18,367 |
| Lexington Av local | Grand Central-42 St | 33 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,882 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| Lexington Av local | 33 St | 28 St | 12:15 PM to 1:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,880 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 6:00 PM to 7:00 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 4,430 | 97% | 4,556 | 44% | 10,022 | 34% | 13,211 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 1:30 PM to 2:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,816 | 96% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,065 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| Lexington Av local | 51 St | Grand Central-42 St | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,798 | 96% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,575 | 115% | 6,600 | 44% | 17,400 | 32% | 23,580 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,465 | 95% | 6,778 | 43% | 14,911 | 33% | 19,656 |
| Lexington Av local | 28 St | 23 St-Baruch College | 1:30 PM to 2:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,764 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,741 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Canarsie | 3 Av | 1 Av | 6:15 PM to 7:15 PM | 14.6 ![L](/src/mta_od_data/bullets/L.svg) | 14.6 | 7,274 | 114% | 6,404 | 43% | 16,884 | 32% | 22,881 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,003 | 83% | 3,600 | 43% | 7,000 | 33% | 9,060 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) 4.6 ![N](/src/mta_od_data/bullets/N.svg) | 9.6 | 5,844 | 97% | 6,030 | 43% | 13,628 | 32% | 18,080 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,001 | 83% | 3,600 | 43% | 7,000 | 33% | 9,060 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,729 | 113% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 9:30 AM to 10:30 AM | 10.6 ![7](/src/mta_od_data/bullets/7.svg) | 10.6 | 5,474 | 94% | 5,806 | 43% | 12,772 | 33% | 16,836 |
| Broadway local | 34 St-Herald Sq | 28 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,099 | 96% | 6,350 | 43% | 14,250 | 32% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9.6 ![7](/src/mta_od_data/bullets/7.svg) | 9.6 | 4,937 | 94% | 5,256 | 43% | 11,562 | 32% | 15,241 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 4:00 PM to 5:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,876 | 112% | 5,239 | 43% | 13,813 | 31% | 18,877 |
| Lexington Av local | Grand Central-42 St | 51 St | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,637 | 93% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 10:45 PM to 11:45 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 3,622 | 93% | 3,911 | 42% | 8,604 | 32% | 11,342 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,654 | 111% | 3,300 | 42% | 8,700 | 30% | 12,150 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,696 | 82% | 5,760 | 42% | 11,200 | 32% | 14,496 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,612 | 92% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| Broadway-7 Av local | 72 St | 79 St | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,607 | 92% | 5,000 | 42% | 11,000 | 32% | 14,500 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,920 | 81% | 3,600 | 42% | 7,000 | 32% | 9,060 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 4.6 ![D](/src/mta_od_data/bullets/D.svg) | 4.6 | 2,658 | 81% | 3,280 | 42% | 6,378 | 32% | 8,255 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,375 | 91% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Broadway local | 14 St-Union Sq | 23 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,899 | 93% | 6,350 | 41% | 14,250 | 31% | 18,885 |
| Lexington Av local | 33 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,538 | 91% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway local | 28 St | 23 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,836 | 92% | 6,350 | 41% | 14,250 | 31% | 18,885 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,297 | 90% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,492 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,476 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| 53 St | 5 Av/53 St | 7 Av | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,944 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| Broadway local | 49 St | Times Sq-42 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,776 | 91% | 6,350 | 41% | 14,250 | 31% | 18,885 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,833 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 9:15 AM to 10:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,897 | 89% | 5,500 | 40% | 12,100 | 31% | 15,950 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,832 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Broadway local | 23 St | 14 St-Union Sq | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,317 | 89% | 7,070 | 40% | 15,650 | 31% | 20,697 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 4,239 | 89% | 4,778 | 40% | 10,511 | 31% | 13,856 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 4,022 | 88% | 4,556 | 40% | 10,022 | 30% | 13,211 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 10:15 AM to 11:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,900 | 105% | 2,750 | 40% | 7,250 | 30% | 9,825 |
| Canarsie | 1 Av | Bedford Av | 11:00 PM to 12:00 AM | 7.7 ![L](/src/mta_od_data/bullets/L.svg) | 7.7 | 3,551 | 105% | 3,373 | 40% | 8,893 | 29% | 12,052 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 1:15 PM to 2:15 PM | 9.7 ![7](/src/mta_od_data/bullets/7.svg) | 9.7 | 4,659 | 88% | 5,317 | 40% | 11,697 | 30% | 15,418 |
| Lexington Av local | 23 St-Baruch College | 28 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,378 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| 8 Av local | 50 St | 42 St-PABT | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,493 | 105% | 5,239 | 40% | 13,813 | 29% | 18,877 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,371 | 87% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,450 | 77% | 5,760 | 40% | 11,200 | 31% | 14,496 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,417 | 77% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,757 | 77% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 11:00 PM to 12:00 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,587 | 103% | 2,506 | 39% | 6,606 | 28% | 9,225 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,835 | 76% | 5,040 | 39% | 9,800 | 30% | 12,684 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 3:45 PM to 4:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,402 | 103% | 3,300 | 39% | 8,700 | 28% | 12,150 |
| Lexington Av local | Bleecker St | Astor Pl | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,294 | 86% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 1:30 PM to 2:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,708 | 75% | 3,600 | 39% | 7,000 | 30% | 9,060 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,021 | 75% | 9,360 | 39% | 18,200 | 30% | 23,556 |
| Broadway-7 Av local | 23 St | 28 St | 6:30 PM to 7:30 PM | 8.7 ![1](/src/mta_od_data/bullets/1.svg) | 8.7 | 3,672 | 85% | 4,333 | 39% | 9,533 | 29% | 12,567 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 3,212 | 74% | 4,320 | 38% | 8,400 | 30% | 10,872 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 6:15 PM to 7:15 PM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 4,012 | 84% | 4,778 | 38% | 10,511 | 29% | 13,856 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,804 | 100% | 5,789 | 38% | 15,263 | 27% | 21,202 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 1:15 PM to 2:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,159 | 83% | 5,000 | 38% | 11,000 | 29% | 14,500 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,378 | 85% | 6,350 | 38% | 14,250 | 28% | 18,885 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 11:00 PM to 12:00 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,492 | 99% | 2,506 | 38% | 6,606 | 27% | 9,225 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,640 | 73% | 3,600 | 38% | 7,000 | 29% | 9,060 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 11:00 PM to 12:00 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,487 | 99% | 2,506 | 38% | 6,606 | 27% | 9,225 |
| 8 Av local | 23 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,187 | 99% | 5,239 | 38% | 13,813 | 27% | 18,877 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 10:45 AM to 11:45 AM | 9.6 ![7](/src/mta_od_data/bullets/7.svg) | 9.6 | 4,323 | 82% | 5,256 | 37% | 11,562 | 28% | 15,241 |
| Broadway-7 Av local | 79 St | 86 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,111 | 82% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,709 | 99% | 2,750 | 37% | 7,250 | 27% | 10,125 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,698 | 98% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| Broadway-7 Av express | 14 St | Chambers St | 5:45 PM to 6:45 PM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 6.4 ![3](/src/mta_od_data/bullets/3.svg) | 13.1 | 5,353 | 82% | 6,556 | 37% | 14,422 | 28% | 19,011 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,115 | 98% | 5,239 | 37% | 13,813 | 27% | 18,877 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 3:00 PM to 4:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,621 | 72% | 5,040 | 37% | 9,800 | 29% | 12,684 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 11:00 AM to 12:00 PM | 9.1 ![7](/src/mta_od_data/bullets/7.svg) | 9.1 | 4,068 | 81% | 5,011 | 37% | 11,024 | 28% | 14,532 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,205 | 97% | 3,300 | 37% | 8,700 | 26% | 12,150 |
| 8 Av local | 14 St | 23 St | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,083 | 97% | 5,239 | 37% | 13,813 | 27% | 18,877 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,575 | 72% | 3,600 | 37% | 7,000 | 28% | 9,060 |
| Broadway local | Times Sq-42 St | 49 St | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,239 | 83% | 6,350 | 37% | 14,250 | 28% | 18,885 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 10:45 PM to 11:45 PM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,428 | 97% | 2,506 | 37% | 6,606 | 26% | 9,225 |
| Queens Blvd local | 36 St | Steinway St | 10:45 PM to 11:45 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) 4.4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,787 | 97% | 4,950 | 37% | 13,050 | 27% | 17,685 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 10:45 AM to 11:45 AM | 9.1 ![7](/src/mta_od_data/bullets/7.svg) | 9.1 | 4,041 | 81% | 5,011 | 37% | 11,024 | 28% | 14,532 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,417 | 96% | 2,506 | 37% | 6,606 | 26% | 9,225 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,651 | 96% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,419 | 80% | 5,500 | 37% | 12,100 | 28% | 15,950 |
| Broadway-7 Av express | 72 St | 96 St | 10:15 PM to 11:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 4,016 | 80% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| Broadway-7 Av express | Chambers St | 14 St | 4:45 PM to 5:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 5,216 | 80% | 6,500 | 36% | 14,300 | 28% | 18,850 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,006 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Lexington Av local | 51 St | 59 St | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,004 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,997 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Queens Blvd local | Steinway St | 46 St | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 4,738 | 96% | 4,950 | 36% | 13,050 | 27% | 17,685 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 10:15 AM to 11:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,390 | 80% | 5,500 | 36% | 12,100 | 28% | 15,950 |
| Culver local | Bergen St | Jay St-MetroTech | 12:30 PM to 1:30 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 2,389 | 95% | 2,506 | 36% | 6,606 | 27% | 8,952 |
| 8 Av express | Canal St | Chambers St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,135 | 95% | 3,300 | 36% | 8,700 | 26% | 12,150 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 6:00 PM to 7:00 PM | 7.6 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.6 | 3,808 | 70% | 5,440 | 36% | 10,578 | 28% | 13,691 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,144 | 79% | 6,500 | 36% | 14,300 | 27% | 18,850 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 11:15 PM to 12:15 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) | 4.6 | 1,799 | 79% | 2,278 | 36% | 5,011 | 27% | 6,606 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 9:15 AM to 10:15 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 4,332 | 79% | 5,500 | 36% | 12,100 | 27% | 15,950 |
| Lexington Av express | Grand Central-42 St | 59 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5.6 ![5](/src/mta_od_data/bullets/5.svg) | 13.6 | 5,323 | 79% | 6,778 | 36% | 14,911 | 27% | 19,656 |
| Queens Blvd local | 46 St | Northern Blvd | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 9.6 | 4,941 | 94% | 5,256 | 36% | 13,856 | 26% | 18,777 |
| Lexington Av express | 59 St | Grand Central-42 St | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,485 | 78% | 7,000 | 36% | 15,400 | 27% | 20,300 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 6:45 PM to 7:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5.6 ![2](/src/mta_od_data/bullets/2.svg) | 11.6 | 4,515 | 78% | 5,778 | 36% | 12,711 | 27% | 16,756 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 10:15 AM to 11:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,487 | 69% | 3,600 | 36% | 7,000 | 27% | 9,060 |
| Broadway express | Canal St | 14 St-Union Sq | 2:00 PM to 3:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,481 | 69% | 5,040 | 36% | 9,800 | 27% | 12,684 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 10:30 PM to 11:30 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 3,054 | 78% | 3,911 | 35% | 8,604 | 27% | 11,342 |
| Broadway-7 Av express | 96 St | 72 St | 1:15 PM to 2:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5.4 ![3](/src/mta_od_data/bullets/3.svg) | 13.4 | 5,243 | 78% | 6,722 | 35% | 14,789 | 27% | 19,494 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 6:00 PM to 7:00 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 3,553 | 78% | 4,556 | 35% | 10,022 | 27% | 13,211 |
| Broadway-7 Av local | 79 St | 72 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,893 | 78% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,637 | 93% | 1,760 | 35% | 4,640 | 26% | 6,288 |
| Canarsie | Bedford Av | Lorimer St | 11:00 PM to 12:00 AM | 7.7 ![L](/src/mta_od_data/bullets/L.svg) | 7.7 | 3,136 | 93% | 3,373 | 35% | 8,893 | 26% | 12,052 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,451 | 68% | 5,040 | 35% | 9,800 | 27% | 12,684 |
| 8 Av local | 72 St | 81 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,308 | 93% | 2,489 | 35% | 6,563 | 25% | 9,052 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 11:30 PM to 12:30 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) | 4.6 | 1,760 | 77% | 2,278 | 35% | 5,011 | 27% | 6,606 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,543 | 92% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 5.4 ![E](/src/mta_od_data/bullets/E.svg) | 5.4 | 2,766 | 92% | 2,994 | 35% | 7,894 | 26% | 10,698 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,539 | 92% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| Broadway-7 Av local | 18 St | 23 St | 6:30 PM to 7:30 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 3,507 | 77% | 4,556 | 35% | 10,022 | 27% | 13,211 |
| Lexington Av local | 59 St | 51 St | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,835 | 77% | 5,000 | 35% | 11,000 | 26% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 11:15 PM to 12:15 AM | 4.6 ![4](/src/mta_od_data/bullets/4.svg) | 4.6 | 1,746 | 77% | 2,278 | 35% | 5,011 | 26% | 6,606 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,918 | 68% | 4,320 | 35% | 8,400 | 27% | 10,872 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 10:15 AM to 11:15 AM | 9.6 ![7](/src/mta_od_data/bullets/7.svg) | 9.6 | 4,005 | 76% | 5,256 | 35% | 11,562 | 26% | 15,241 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5.6 ![N](/src/mta_od_data/bullets/N.svg) | 11.6 | 5,603 | 67% | 8,320 | 35% | 16,178 | 27% | 20,939 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,272 | 91% | 2,506 | 34% | 6,606 | 25% | 9,225 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 7:00 PM to 8:00 PM | 5.6 ![G](/src/mta_od_data/bullets/G.svg) | 5.6 | 1,382 | 90% | 1,528 | 34% | 4,028 | 25% | 5,625 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 6:30 PM to 7:30 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 3,432 | 75% | 4,556 | 34% | 10,022 | 26% | 13,211 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 5:15 AM to 6:15 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,128 | 75% | 1,500 | 34% | 3,300 | 26% | 4,350 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,865 | 77% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Queens Blvd local | Northern Blvd | 65 St | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,946 | 90% | 5,500 | 34% | 14,500 | 25% | 19,650 |
| Crosstown | Fulton St | Clinton-Washington Avs | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,480 | 90% | 1,650 | 34% | 4,350 | 24% | 6,075 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 5:00 AM to 6:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,121 | 75% | 1,500 | 34% | 3,300 | 26% | 4,350 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,803 | 66% | 5,760 | 34% | 11,200 | 26% | 14,496 |
| Astoria | 36 Av | Broadway | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,376 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| 8 Av local | Chambers St | Canal St | 12:30 PM to 1:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,218 | 89% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 1:15 PM to 2:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,358 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 5:00 AM to 6:00 AM | 3.6 ![7](/src/mta_od_data/bullets/7.svg) | 3.6 | 1,449 | 74% | 1,956 | 34% | 4,302 | 26% | 5,671 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 6:00 PM to 7:00 PM | 8.7 ![1](/src/mta_od_data/bullets/1.svg) | 8.7 | 3,207 | 74% | 4,333 | 34% | 9,533 | 26% | 12,567 |
| Broadway-7 Av local | 14 St | 18 St | 6:30 PM to 7:30 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 3,365 | 74% | 4,556 | 34% | 10,022 | 25% | 13,211 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,920 | 88% | 3,300 | 34% | 8,700 | 24% | 12,150 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,855 | 88% | 5,500 | 33% | 14,500 | 25% | 19,650 |
| 8 Av local | Canal St | Chambers St | 5:30 PM to 6:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,196 | 88% | 2,489 | 33% | 6,563 | 24% | 9,052 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,736 | 75% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,792 | 65% | 4,320 | 33% | 8,400 | 26% | 10,872 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 4,740 | 73% | 6,500 | 33% | 14,300 | 25% | 18,850 |
| Brighton local | Prospect Park | Parkside Av | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,248 | 64% | 5,040 | 33% | 9,800 | 26% | 12,684 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,248 | 64% | 5,040 | 33% | 9,800 | 26% | 12,684 |
| 4 Av local | Union St | 4 Av-9 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,402 | 87% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,102 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| Lexington Av local | 68 St-Hunter College | 77 St | 10:45 PM to 11:45 PM | 5.7 ![6](/src/mta_od_data/bullets/6.svg) | 5.7 | 2,063 | 73% | 2,833 | 33% | 6,233 | 25% | 8,217 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 4.6 ![D](/src/mta_od_data/bullets/D.svg) | 10.6 | 4,983 | 76% | 6,580 | 33% | 15,078 | 24% | 20,405 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,313 | 64% | 3,600 | 33% | 7,000 | 26% | 9,060 |
| 8 Av local | 34 St-Penn Station | 23 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,562 | 87% | 5,239 | 33% | 13,813 | 24% | 18,877 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 5:00 AM to 6:00 AM | 3.6 ![7](/src/mta_od_data/bullets/7.svg) | 3.6 | 1,420 | 73% | 1,956 | 33% | 4,302 | 25% | 5,671 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,392 | 87% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,165 | 87% | 2,489 | 33% | 6,563 | 24% | 9,052 |
| Broadway-7 Av local | 86 St | 96 St | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,621 | 72% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 6:30 PM to 7:30 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 3,293 | 72% | 4,556 | 33% | 10,022 | 25% | 13,211 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 10:00 PM to 11:00 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 2,818 | 72% | 3,911 | 33% | 8,604 | 25% | 11,342 |
| Broadway local | Prince St | 8 St-NYU | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,666 | 73% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 1:15 PM to 2:15 PM | 9.7 ![7](/src/mta_od_data/bullets/7.svg) | 9.7 | 3,826 | 72% | 5,317 | 33% | 11,697 | 25% | 15,418 |
| Broadway local | 57 St-7 Av | 49 St | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,644 | 73% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,628 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,818 | 85% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| 53 St | 7 Av | 50 St | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,349 | 85% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| 4 Av express | 36 St | Atlantic Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,531 | 63% | 7,200 | 32% | 14,000 | 25% | 18,120 |
| Crosstown | Clinton-Washington Avs | Classon Av | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,405 | 85% | 1,650 | 32% | 4,350 | 23% | 6,075 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,808 | 85% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,159 | 63% | 5,040 | 32% | 9,800 | 25% | 12,684 |
| Canarsie | Lorimer St | Graham Av | 11:00 PM to 12:00 AM | 7.7 ![L](/src/mta_od_data/bullets/L.svg) | 7.7 | 2,865 | 85% | 3,373 | 32% | 8,893 | 24% | 12,052 |
| Jamaica local | Marcy Av | Hewes St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,495 | 85% | 1,760 | 32% | 4,640 | 24% | 6,288 |
| Canarsie | 1 Av | 3 Av | 10:45 AM to 11:45 AM | 12.6 ![L](/src/mta_od_data/bullets/L.svg) | 12.6 | 4,684 | 85% | 5,524 | 32% | 14,564 | 24% | 19,737 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:45 PM to 6:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,659 | 85% | 5,500 | 32% | 14,500 | 24% | 19,650 |
| Lexington Av local | 77 St | 68 St-Hunter College | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,534 | 71% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| 8 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,437 | 85% | 5,239 | 32% | 13,813 | 24% | 18,877 |
| Fulton St local | Franklin Av | Nostrand Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,327 | 85% | 2,750 | 32% | 7,250 | 23% | 10,125 |
| 4 Av express | 59 St | 36 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,246 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,785 | 84% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 7:30 PM to 8:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,752 | 70% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 12:00 PM to 1:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,861 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:30 PM to 2:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,997 | 72% | 6,900 | 32% | 15,700 | 24% | 21,210 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 6:45 PM to 7:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5.6 ![2](/src/mta_od_data/bullets/2.svg) | 11.6 | 4,041 | 70% | 5,778 | 32% | 12,711 | 24% | 16,756 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 8:45 AM to 9:45 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 2,486 | 70% | 3,556 | 32% | 7,822 | 24% | 10,311 |
| 8 Av express | 125 St | 145 St | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,224 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,840 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,078 | 83% | 2,489 | 32% | 6,563 | 23% | 9,052 |
| Flushing local | 111 St | 103 St-Corona Plaza | 10:00 PM to 11:00 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 2,719 | 70% | 3,911 | 32% | 8,604 | 24% | 11,342 |
| Canarsie | 3 Av | 14 St-Union Sq | 10:45 AM to 11:45 AM | 12.6 ![L](/src/mta_od_data/bullets/L.svg) | 12.6 | 4,599 | 83% | 5,524 | 32% | 14,564 | 23% | 19,737 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,499 | 71% | 6,350 | 32% | 14,250 | 24% | 18,885 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 2:45 PM to 3:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,508 | 69% | 6,500 | 32% | 14,300 | 24% | 18,850 |
| Canarsie | Bedford Av | 1 Av | 10:00 AM to 11:00 AM | 12.1 ![L](/src/mta_od_data/bullets/L.svg) | 12.1 | 4,426 | 83% | 5,329 | 32% | 14,049 | 23% | 19,039 |
| Broadway-7 Av local | 28 St | 23 St | 5:45 PM to 6:45 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 3,157 | 69% | 4,556 | 32% | 10,022 | 24% | 13,211 |
| Jamaica local | Hewes St | Lorimer St | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,458 | 83% | 1,760 | 31% | 4,640 | 23% | 6,288 |
| Concourse local | 145 St | 155 St | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,196 | 61% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:00 PM to 5:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 2,406 | 69% | 3,500 | 31% | 7,700 | 24% | 10,150 |
| Crosstown | Nassau Av | Metropolitan Av | 4:45 PM to 5:45 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,711 | 82% | 2,078 | 31% | 5,478 | 22% | 7,650 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,440 | 70% | 6,350 | 31% | 14,250 | 24% | 18,885 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 5:00 AM to 6:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,028 | 69% | 1,500 | 31% | 3,300 | 24% | 4,350 |
| Flushing local | 69 St | 61 St-Woodside | 5:00 AM to 6:00 AM | 3.6 ![7](/src/mta_od_data/bullets/7.svg) | 3.6 | 1,336 | 68% | 1,956 | 31% | 4,302 | 24% | 5,671 |
| Lexington Av express | 86 St | 59 St | 2:45 PM to 3:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,426 | 68% | 6,500 | 31% | 14,300 | 23% | 18,850 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:15 PM to 12:15 AM | 3.6 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.6 | 1,540 | 60% | 2,560 | 31% | 4,978 | 24% | 6,443 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 8:45 AM to 9:45 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 2,418 | 68% | 3,556 | 31% | 7,822 | 23% | 10,311 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,159 | 60% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Canarsie | 6 Av | 14 St-Union Sq | 6:15 PM to 7:15 PM | 14.1 ![L](/src/mta_od_data/bullets/L.svg) | 14.1 | 5,045 | 81% | 6,209 | 31% | 16,369 | 23% | 22,183 |
| 8 Av express | 125 St | 145 St | 6:15 PM to 7:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,676 | 81% | 3,300 | 31% | 8,700 | 22% | 12,150 |
| Lexington Av local | Astor Pl | Bleecker St | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,380 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 5.7 ![2](/src/mta_od_data/bullets/2.svg) | 5.7 | 1,915 | 68% | 2,833 | 31% | 6,233 | 23% | 8,217 |
| 8 Av local | 81 St | 86 St | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 2,028 | 81% | 2,506 | 31% | 6,606 | 22% | 9,225 |
| Brighton local | Parkside Av | Church Av | 5:30 PM to 6:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,005 | 60% | 5,040 | 31% | 9,800 | 24% | 12,684 |
| 8 Av local | 86 St | 81 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,012 | 81% | 2,489 | 31% | 6,563 | 22% | 9,052 |
| Jamaica local | Lorimer St | Flushing Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,421 | 81% | 1,760 | 31% | 4,640 | 23% | 6,288 |
| Canarsie | Graham Av | Grand St | 11:00 PM to 12:00 AM | 7.7 ![L](/src/mta_od_data/bullets/L.svg) | 7.7 | 2,721 | 81% | 3,373 | 31% | 8,893 | 23% | 12,052 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 4:00 PM to 5:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,370 | 67% | 6,500 | 31% | 14,300 | 23% | 18,850 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 12:00 AM to 1:00 AM | 3.6 ![2](/src/mta_od_data/bullets/2.svg) | 3.6 | 1,193 | 67% | 1,778 | 30% | 3,911 | 23% | 5,156 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 8:45 AM to 9:45 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 2,381 | 67% | 3,556 | 30% | 7,822 | 23% | 10,311 |
| Lexington Av local | 77 St | 86 St | 10:45 PM to 11:45 PM | 5.7 ![6](/src/mta_od_data/bullets/6.svg) | 5.7 | 1,891 | 67% | 2,833 | 30% | 6,233 | 23% | 8,217 |
| 4 Av local | Prospect Av | 25 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,196 | 80% | 2,750 | 30% | 7,250 | 22% | 9,825 |
| Broadway local | 49 St | 57 St-7 Av | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,315 | 68% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 7:15 PM to 8:15 PM | 5.6 ![G](/src/mta_od_data/bullets/G.svg) | 5.6 | 1,218 | 80% | 1,528 | 30% | 4,028 | 22% | 5,625 |
| Broadway-7 Av local | 86 St | 79 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,321 | 66% | 5,000 | 30% | 11,000 | 23% | 14,500 |
| Astoria | Broadway | 36 Av | 1:15 PM to 2:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,110 | 59% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,155 | 79% | 5,239 | 30% | 13,813 | 22% | 18,877 |
| Flushing local | 74 St-Broadway | 69 St | 4:45 AM to 5:45 AM | 3.6 ![7](/src/mta_od_data/bullets/7.svg) | 3.6 | 1,293 | 66% | 1,956 | 30% | 4,302 | 23% | 5,671 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,574 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 8:45 AM to 9:45 AM | 6.6 ![1](/src/mta_od_data/bullets/1.svg) | 6.6 | 2,161 | 66% | 3,278 | 30% | 7,211 | 23% | 9,506 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,269 | 67% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 12:15 PM to 1:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,561 | 79% | 5,789 | 30% | 15,263 | 22% | 21,202 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 4.4 ![D](/src/mta_od_data/bullets/D.svg) | 4.4 | 1,859 | 58% | 3,200 | 30% | 6,222 | 23% | 8,053 |
| 4 Av express | 36 St | 59 St | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,087 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Nostrand Av | President St | Sterling St | 7:30 PM to 8:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,639 | 66% | 2,500 | 30% | 5,500 | 23% | 7,250 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:45 PM to 6:45 PM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 3,129 | 65% | 4,778 | 30% | 10,511 | 23% | 13,856 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,167 | 58% | 7,200 | 30% | 14,000 | 23% | 18,120 |
| Concourse local | 155 St | 145 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,077 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| Crosstown | Metropolitan Av | Broadway | 7:30 PM to 8:30 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,290 | 78% | 1,650 | 30% | 4,350 | 21% | 6,075 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 6:45 PM to 7:45 PM | 5.6 ![2](/src/mta_od_data/bullets/2.svg) 5.4 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 3,585 | 65% | 5,500 | 30% | 12,100 | 22% | 15,950 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 8:00 AM to 9:00 AM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 1,981 | 65% | 3,056 | 29% | 6,722 | 22% | 8,861 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 2:30 PM to 3:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,560 | 78% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,132 | 78% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| Canarsie | Grand St | Montrose Av | 10:45 PM to 11:45 PM | 8.2 ![L](/src/mta_od_data/bullets/L.svg) | 8.2 | 2,804 | 78% | 3,618 | 29% | 9,538 | 22% | 12,925 |
| Crosstown | Broadway | Metropolitan Av | 7:00 PM to 8:00 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 1,278 | 77% | 1,650 | 29% | 4,350 | 21% | 6,075 |
| 8 Av express | Chambers St | Canal St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,548 | 77% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,050 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,048 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| 4 Av local | Union St | Atlantic Av | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,119 | 77% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| Broadway-7 Av local | 23 St | 18 St | 6:15 PM to 7:15 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 2,927 | 64% | 4,556 | 29% | 10,022 | 22% | 13,211 |
| 8 Av local | 86 St | 96 St | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,928 | 77% | 2,506 | 29% | 6,606 | 21% | 9,225 |
| Crosstown | Metropolitan Av | Nassau Av | 7:15 PM to 8:15 PM | 5.6 ![G](/src/mta_od_data/bullets/G.svg) | 5.6 | 1,175 | 77% | 1,528 | 29% | 4,028 | 21% | 5,625 |
| Jamaica local | Flushing Av | Myrtle Av | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,353 | 77% | 1,760 | 29% | 4,640 | 22% | 6,288 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 8:45 AM to 9:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 2,242 | 64% | 3,500 | 29% | 7,700 | 22% | 10,150 |
| Fulton St express | Nostrand Av | Utica Av | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,532 | 77% | 3,300 | 29% | 8,700 | 21% | 12,150 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:00 PM to 4:00 PM | 10.2 ![7](/src/mta_od_data/bullets/7.svg) | 10.2 | 3,592 | 64% | 5,622 | 29% | 12,369 | 22% | 16,304 |
| Lexington Av express | 125 St | 86 St | 5:30 AM to 6:30 AM | 3.1 ![4](/src/mta_od_data/bullets/4.svg) 1.1 ![5](/src/mta_od_data/bullets/5.svg) | 4.2 | 1,347 | 64% | 2,111 | 29% | 4,644 | 22% | 6,122 |
| Flushing local | Mets-Willets Point | 111 St | 10:00 PM to 11:00 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 2,491 | 64% | 3,911 | 29% | 8,604 | 22% | 11,342 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 5:30 PM to 6:30 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 2,901 | 64% | 4,556 | 29% | 10,022 | 22% | 13,211 |
| Canarsie | Lorimer St | Bedford Av | 10:00 AM to 11:00 AM | 11.6 ![L](/src/mta_od_data/bullets/L.svg) | 11.6 | 3,873 | 76% | 5,084 | 29% | 13,404 | 21% | 18,165 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 7:00 PM to 8:00 PM | 5.6 ![G](/src/mta_od_data/bullets/G.svg) | 5.6 | 1,163 | 76% | 1,528 | 29% | 4,028 | 21% | 5,625 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 5:15 PM to 6:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 4,300 | 63% | 6,778 | 29% | 14,911 | 22% | 19,656 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,086 | 76% | 2,750 | 29% | 7,250 | 21% | 9,825 |
| White Plains Rd local | Jackson Av | Prospect Av | 12:00 AM to 1:00 AM | 3.6 ![2](/src/mta_od_data/bullets/2.svg) | 3.6 | 1,124 | 63% | 1,778 | 29% | 3,911 | 22% | 5,156 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,159 | 63% | 5,000 | 29% | 11,000 | 22% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,000 | 56% | 3,600 | 29% | 7,000 | 22% | 9,060 |
| 4 Av local | 25 St | 36 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,070 | 75% | 2,750 | 29% | 7,250 | 21% | 9,825 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,994 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Crosstown | Flushing Av | Broadway | 7:00 PM to 8:00 PM | 5.6 ![G](/src/mta_od_data/bullets/G.svg) | 5.6 | 1,147 | 75% | 1,528 | 28% | 4,028 | 20% | 5,625 |
| Crosstown | Greenpoint Av | Nassau Av | 4:45 PM to 5:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,442 | 75% | 1,925 | 28% | 5,075 | 20% | 7,088 |
| Broadway local | 8 St-NYU | Prince St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,048 | 64% | 6,350 | 28% | 14,250 | 21% | 18,885 |
| 8 Av express | 145 St | 125 St | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,985 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| 8 Av express | 145 St | 125 St | 1:30 PM to 2:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,466 | 75% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Crosstown | 21 St | Greenpoint Av | 4:15 PM to 5:15 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,550 | 75% | 2,078 | 28% | 5,478 | 20% | 7,650 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 7:00 PM to 8:00 PM | 5.6 ![G](/src/mta_od_data/bullets/G.svg) | 5.6 | 1,136 | 74% | 1,528 | 28% | 4,028 | 20% | 5,625 |
| Crosstown | Nassau Av | Greenpoint Av | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,541 | 74% | 2,078 | 28% | 5,478 | 20% | 7,650 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 2,165 | 62% | 3,500 | 28% | 7,700 | 21% | 10,150 |
| 8 Av local | 96 St | 103 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,856 | 74% | 2,506 | 28% | 6,606 | 20% | 9,225 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,965 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Lexington Av express | 86 St | 125 St | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,006 | 62% | 6,500 | 28% | 14,300 | 21% | 18,850 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,436 | 74% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 11:30 PM to 12:30 AM | 5.1 ![4](/src/mta_od_data/bullets/4.svg) | 5.1 | 1,573 | 62% | 2,556 | 28% | 5,622 | 21% | 7,411 |
| Brighton local | Parkside Av | Prospect Park | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,349 | 54% | 4,320 | 28% | 8,400 | 22% | 10,872 |
| Lexington Av local | Spring St | Bleecker St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,072 | 61% | 5,000 | 28% | 11,000 | 21% | 14,500 |
| Sea Beach | 59 St | 8 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,948 | 54% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Lexington Av local | 86 St | 96 St | 11:00 PM to 12:00 AM | 5.7 ![6](/src/mta_od_data/bullets/6.svg) | 5.7 | 1,731 | 61% | 2,833 | 28% | 6,233 | 21% | 8,217 |
| Crosstown | Broadway | Flushing Av | 5:15 PM to 6:15 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,518 | 73% | 2,078 | 28% | 5,478 | 20% | 7,650 |
| Queens Blvd local | 36 St | Queens Plaza | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,009 | 73% | 2,750 | 28% | 7,250 | 20% | 9,825 |
| Queens Blvd local | Steinway St | 36 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,997 | 73% | 2,750 | 28% | 7,250 | 20% | 9,825 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,395 | 73% | 3,300 | 28% | 8,700 | 20% | 12,150 |
| Canarsie | Montrose Av | Morgan Av | 11:00 PM to 12:00 AM | 7.7 ![L](/src/mta_od_data/bullets/L.svg) | 7.7 | 2,444 | 72% | 3,373 | 27% | 8,893 | 20% | 12,052 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,923 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Broadway-7 Av local | 18 St | 14 St | 6:15 PM to 7:15 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 2,746 | 60% | 4,556 | 27% | 10,022 | 21% | 13,211 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 10:45 AM to 11:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,795 | 72% | 2,489 | 27% | 6,563 | 20% | 9,052 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:15 PM to 6:15 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,496 | 72% | 2,078 | 27% | 5,478 | 20% | 7,650 |
| Crosstown | Court Sq | 21 St | 4:15 PM to 5:15 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,493 | 72% | 2,078 | 27% | 5,478 | 20% | 7,650 |
| 8 Av express | 145 St | 168 St | 6:00 PM to 7:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,371 | 72% | 3,300 | 27% | 8,700 | 20% | 12,150 |
| Sea Beach | 8 Av | 59 St | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,903 | 53% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 7:45 PM to 8:45 PM | 5.6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 10.6 | 3,151 | 60% | 5,278 | 27% | 11,611 | 21% | 15,306 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,962 | 71% | 2,750 | 27% | 7,250 | 19% | 10,125 |
| Crosstown | Greenpoint Av | 21 St | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,477 | 71% | 2,078 | 27% | 5,478 | 19% | 7,650 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 8:15 AM to 9:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4.1 ![F](/src/mta_od_data/bullets/F.svg) | 9.1 | 3,553 | 71% | 5,011 | 27% | 13,211 | 20% | 17,903 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:00 AM to 8:00 AM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 1,805 | 59% | 3,056 | 27% | 6,722 | 20% | 8,861 |
| 8 Av local | 103 St | 110 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,759 | 70% | 2,506 | 27% | 6,606 | 19% | 9,225 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 2:45 PM to 3:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,350 | 70% | 1,925 | 27% | 5,075 | 19% | 7,088 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,855 | 70% | 5,500 | 27% | 14,500 | 20% | 19,650 |
| Canarsie | Graham Av | Lorimer St | 9:45 AM to 10:45 AM | 11.1 ![L](/src/mta_od_data/bullets/L.svg) | 11.1 | 3,422 | 70% | 4,889 | 27% | 12,889 | 20% | 17,467 |
| Nassau St | Canal St | Bowery | 6:15 PM to 7:15 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 2,018 | 70% | 2,884 | 27% | 7,604 | 20% | 10,305 |
| White Plains Rd local | Prospect Av | Intervale Av | 12:00 AM to 1:00 AM | 3.6 ![2](/src/mta_od_data/bullets/2.svg) | 3.6 | 1,038 | 58% | 1,778 | 27% | 3,911 | 20% | 5,156 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,452 | 70% | 2,078 | 27% | 5,478 | 19% | 7,650 |
| 4 Av local | 36 St | 45 St | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,921 | 70% | 2,750 | 26% | 7,250 | 20% | 9,825 |
| 8 Av local | 96 St | 86 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,733 | 70% | 2,489 | 26% | 6,563 | 19% | 9,052 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,843 | 51% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,635 | 69% | 5,239 | 26% | 13,813 | 19% | 18,877 |
| Queens Blvd local | 46 St | Steinway St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,907 | 69% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Canarsie | 14 St-Union Sq | 6 Av | 3:15 PM to 4:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 4,574 | 69% | 6,600 | 26% | 17,400 | 19% | 23,580 |
| Crosstown | 21 St | Court Sq | 4:15 PM to 5:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,334 | 69% | 1,925 | 26% | 5,075 | 19% | 7,088 |
| Nassau St | Bowery | Delancey St-Essex St | 6:15 PM to 7:15 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 1,998 | 69% | 2,884 | 26% | 7,604 | 19% | 10,305 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,838 | 51% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 7:15 PM to 8:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 4.6 ![2](/src/mta_od_data/bullets/2.svg) | 10.6 | 3,045 | 58% | 5,278 | 26% | 11,611 | 20% | 15,306 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:30 PM to 7:30 PM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 1,762 | 58% | 3,056 | 26% | 6,722 | 20% | 8,861 |
| Fulton St express | Utica Av | Broadway Junction | 4:30 PM to 5:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,273 | 69% | 3,300 | 26% | 8,700 | 19% | 12,150 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 6:45 PM to 7:45 PM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) 5.4 ![3](/src/mta_od_data/bullets/3.svg) | 11.6 | 3,319 | 57% | 5,778 | 26% | 12,711 | 20% | 16,756 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,781 | 69% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| Crosstown | Clinton-Washington Avs | Fulton St | 2:15 PM to 3:15 PM | 7.4 ![G](/src/mta_od_data/bullets/G.svg) | 7.4 | 1,406 | 69% | 2,047 | 26% | 5,397 | 19% | 7,538 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 5:00 AM to 6:00 AM | 3.6 ![2](/src/mta_od_data/bullets/2.svg) | 3.6 | 1,018 | 57% | 1,778 | 26% | 3,911 | 20% | 5,156 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 7:45 PM to 8:45 PM | 5.6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 10.6 | 3,023 | 57% | 5,278 | 26% | 11,611 | 20% | 15,306 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,421 | 68% | 2,078 | 26% | 5,478 | 19% | 7,650 |
| Brighton local | Church Av | Parkside Av | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 2,175 | 50% | 4,320 | 26% | 8,400 | 20% | 10,872 |
| Brighton local | Church Av | Beverley Rd | 5:45 PM to 6:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,898 | 50% | 5,760 | 26% | 11,200 | 20% | 14,496 |
| Culver local | Bergen St | Carroll St | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.6 | 3,291 | 68% | 4,828 | 26% | 12,728 | 19% | 17,475 |
| Lexington Av local | 96 St | 86 St | 7:15 AM to 8:15 AM | 5.7 ![6](/src/mta_od_data/bullets/6.svg) | 5.7 | 1,609 | 57% | 2,833 | 26% | 6,233 | 20% | 8,217 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,872 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Astoria | Broadway | 30 Av | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,805 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Crosstown | Classon Av | Clinton-Washington Avs | 4:15 PM to 5:15 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,411 | 68% | 2,078 | 26% | 5,478 | 18% | 7,650 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,267 | 57% | 4,000 | 26% | 8,800 | 20% | 11,600 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:45 PM to 6:45 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 2,580 | 57% | 4,556 | 26% | 10,022 | 20% | 13,211 |
| 4 Av local | 4 Av-9 St | Union St | 1:45 PM to 2:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,866 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 5:15 PM to 6:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,833 | 57% | 6,778 | 26% | 14,911 | 19% | 19,656 |
| Fulton St local | Nostrand Av | Franklin Av | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,685 | 68% | 2,489 | 26% | 6,563 | 19% | 9,052 |
| Nostrand Av | Sterling St | Winthrop St | 7:30 PM to 8:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,411 | 56% | 2,500 | 26% | 5,500 | 19% | 7,250 |
| Broadway-7 Av local | 96 St | 86 St | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,820 | 56% | 5,000 | 26% | 11,000 | 19% | 14,500 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 10:30 AM to 11:30 AM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) | 6.1 | 1,717 | 56% | 3,056 | 26% | 6,722 | 19% | 8,861 |
| 4 Av local | Prospect Av | 4 Av-9 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,852 | 67% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| Lexington Av local | 86 St | 77 St | 9:00 AM to 10:00 AM | 6.6 ![6](/src/mta_od_data/bullets/6.svg) | 6.6 | 1,838 | 56% | 3,278 | 25% | 7,211 | 19% | 9,506 |
| White Plains Rd local | Intervale Av | Simpson St | 12:00 AM to 1:00 AM | 3.6 ![2](/src/mta_od_data/bullets/2.svg) | 3.6 | 995 | 56% | 1,778 | 25% | 3,911 | 19% | 5,156 |
| Canarsie | Morgan Av | Jefferson St | 11:00 PM to 12:00 AM | 8.2 ![L](/src/mta_od_data/bullets/L.svg) | 8.2 | 2,419 | 67% | 3,618 | 25% | 9,538 | 19% | 12,925 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 7:15 PM to 8:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,065 | 56% | 5,500 | 25% | 12,100 | 19% | 15,950 |
| Canarsie | Grand St | Graham Av | 9:30 AM to 10:30 AM | 11.1 ![L](/src/mta_od_data/bullets/L.svg) | 11.1 | 3,257 | 67% | 4,889 | 25% | 12,889 | 19% | 17,467 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 11:30 PM to 12:30 AM | 5.1 ![4](/src/mta_od_data/bullets/4.svg) | 5.1 | 1,413 | 55% | 2,556 | 25% | 5,622 | 19% | 7,411 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 8:15 AM to 9:15 AM | 5.6 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 10.1 | 3,683 | 66% | 5,561 | 25% | 14,661 | 19% | 19,868 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 7:15 PM to 8:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,039 | 55% | 5,500 | 25% | 12,100 | 19% | 15,950 |
| Eastern Pkwy local | Hoyt St | Nevins St | 7:00 PM to 8:00 PM | 5.6 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![3](/src/mta_od_data/bullets/3.svg) | 11.1 | 3,059 | 55% | 5,556 | 25% | 12,222 | 19% | 16,111 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,810 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,019 | 55% | 5,500 | 25% | 12,100 | 19% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,744 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:00 PM to 4:00 PM | 10.2 ![7](/src/mta_od_data/bullets/7.svg) | 10.2 | 3,076 | 55% | 5,622 | 25% | 12,369 | 19% | 16,304 |
| Concourse local | 167 St | 170 St | 5:30 PM to 6:30 PM | 5.1 ![D](/src/mta_od_data/bullets/D.svg) | 5.1 | 1,777 | 48% | 3,680 | 25% | 7,156 | 19% | 9,261 |
| White Plains Rd local | Prospect Av | Jackson Av | 5:00 AM to 6:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,091 | 55% | 2,000 | 25% | 4,400 | 19% | 5,800 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,797 | 65% | 2,750 | 25% | 7,250 | 18% | 10,125 |
| Fulton St express | Utica Av | Nostrand Av | 8:15 AM to 9:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,151 | 65% | 3,300 | 25% | 8,700 | 18% | 12,150 |
| Lexington Av local | 96 St | 103 St | 11:00 PM to 12:00 AM | 5.7 ![6](/src/mta_od_data/bullets/6.svg) | 5.7 | 1,539 | 54% | 2,833 | 25% | 6,233 | 19% | 8,217 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 7:15 AM to 8:15 AM | 4.6 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 9.1 | 3,258 | 65% | 5,011 | 25% | 13,211 | 18% | 17,903 |
| Eastern Pkwy express | Borough Hall | Nevins St | 6:30 PM to 7:30 PM | 7.1 ![4](/src/mta_od_data/bullets/4.svg) | 7.1 | 1,929 | 54% | 3,556 | 25% | 7,822 | 19% | 10,311 |
| Canarsie | Montrose Av | Grand St | 9:30 AM to 10:30 AM | 11.1 ![L](/src/mta_od_data/bullets/L.svg) | 11.1 | 3,177 | 65% | 4,889 | 25% | 12,889 | 18% | 17,467 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,432 | 54% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 9:15 AM to 10:15 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,714 | 48% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6.4 ![5](/src/mta_od_data/bullets/5.svg) | 13.4 | 3,615 | 54% | 6,722 | 24% | 14,789 | 19% | 19,494 |
| Brighton local | Beverley Rd | Cortelyou Rd | 6:15 PM to 7:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,389 | 47% | 5,040 | 24% | 9,800 | 19% | 12,684 |
| White Plains Rd local | Intervale Av | Prospect Av | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 801 | 53% | 1,500 | 24% | 3,300 | 18% | 4,350 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,699 | 47% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Lexington Av local | 103 St | 96 St | 5:15 AM to 6:15 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) 2.4 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,599 | 53% | 3,000 | 24% | 6,600 | 18% | 8,700 |
| Culver local | Carroll St | Bergen St | 12:00 PM to 1:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,977 | 64% | 4,675 | 24% | 12,325 | 18% | 16,912 |
| Nostrand Av | Sterling St | President St | 10:30 AM to 11:30 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 1,771 | 53% | 3,333 | 24% | 7,333 | 18% | 9,667 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,914 | 53% | 5,500 | 24% | 12,100 | 18% | 15,950 |
| 8 Av local | 110 St | 116 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,590 | 63% | 2,506 | 24% | 6,606 | 17% | 9,225 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 2,645 | 53% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| 8 Av express | 168 St | 145 St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,090 | 63% | 3,300 | 24% | 8,700 | 17% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:45 PM to 6:45 PM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 2,523 | 53% | 4,778 | 24% | 10,511 | 18% | 13,856 |
| Queens Blvd local | Northern Blvd | 46 St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,737 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,666 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| Lexington Av local | 110 St | 103 St | 5:15 AM to 6:15 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) 2.4 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,566 | 52% | 3,000 | 24% | 6,600 | 18% | 8,700 |
| 4 Av local | 25 St | Prospect Av | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,719 | 63% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Jerome Av local | 170 St | 167 St | 7:00 AM to 8:00 AM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 1,591 | 52% | 3,056 | 24% | 6,722 | 18% | 8,861 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 8:30 AM to 9:30 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 1,848 | 52% | 3,556 | 24% | 7,822 | 18% | 10,311 |
| Canarsie | Morgan Av | Montrose Av | 9:30 AM to 10:30 AM | 11.1 ![L](/src/mta_od_data/bullets/L.svg) | 11.1 | 3,038 | 62% | 4,889 | 24% | 12,889 | 17% | 17,467 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,650 | 46% | 3,600 | 24% | 7,000 | 18% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,704 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 9:15 AM to 10:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,641 | 46% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| 8 Av local | 103 St | 96 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,535 | 62% | 2,489 | 23% | 6,563 | 17% | 9,052 |
| White Plains Rd local | Simpson St | Intervale Av | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 772 | 51% | 1,500 | 23% | 3,300 | 18% | 4,350 |
| Jerome Av local | 167 St | 170 St | 4:30 PM to 5:30 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,796 | 51% | 3,500 | 23% | 7,700 | 18% | 10,150 |
| 4 Av local | 45 St | 36 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,690 | 61% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 4:30 PM to 5:30 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) | 7.6 | 1,275 | 61% | 2,078 | 23% | 5,478 | 17% | 7,650 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,626 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Lexington Av local | 116 St | 110 St | 5:15 AM to 6:15 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) 2.4 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,533 | 51% | 3,000 | 23% | 6,600 | 18% | 8,700 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 9:00 AM to 10:00 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.7 | 2,975 | 51% | 5,833 | 23% | 12,833 | 18% | 16,917 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:00 AM to 8:00 AM | 3.3 ![5](/src/mta_od_data/bullets/5.svg) | 3.3 | 847 | 51% | 1,667 | 23% | 3,667 | 18% | 4,833 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,612 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,612 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Lexington Av local | 125 St | 116 St | 5:15 AM to 6:15 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) 2.4 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 1,512 | 50% | 3,000 | 23% | 6,600 | 17% | 8,700 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 12:00 PM to 1:00 PM | 12 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12.0 | 1,812 | 50% | 3,600 | 23% | 7,920 | 17% | 10,440 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,511 | 50% | 5,000 | 23% | 11,000 | 17% | 14,500 |
| Fulton St express | Broadway Junction | Utica Av | 8:00 AM to 9:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,984 | 60% | 3,300 | 23% | 8,700 | 16% | 12,150 |
| Concourse local | 170 St | 167 St | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,593 | 44% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 4.6 ![E](/src/mta_od_data/bullets/E.svg) | 9.6 | 2,994 | 60% | 4,995 | 23% | 13,169 | 17% | 18,004 |
| 8 Av local | 116 St | 125 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,500 | 60% | 2,506 | 23% | 6,606 | 16% | 9,225 |
| Astoria | 30 Av | Broadway | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,587 | 44% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Lexington Av local | 103 St | 110 St | 11:00 PM to 12:00 AM | 6.1 ![6](/src/mta_od_data/bullets/6.svg) | 6.1 | 1,523 | 50% | 3,056 | 23% | 6,722 | 17% | 8,861 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,640 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 11:30 PM to 12:30 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 8.6 | 2,128 | 50% | 4,278 | 23% | 9,411 | 17% | 12,406 |
| Broadway-7 Av local | Canal St | Houston St | 5:15 PM to 6:15 PM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 2,367 | 50% | 4,778 | 23% | 10,511 | 17% | 13,856 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,575 | 44% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| 4 Av local | 45 St | 53 St | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,630 | 59% | 2,750 | 22% | 7,250 | 17% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,573 | 44% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Canarsie | Jefferson St | DeKalb Av | 11:15 PM to 12:15 AM | 7.7 ![L](/src/mta_od_data/bullets/L.svg) | 7.7 | 1,995 | 59% | 3,373 | 22% | 8,893 | 17% | 12,052 |
| Culver local | Carroll St | Smith-9 Sts | 4:30 PM to 5:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,923 | 59% | 4,950 | 22% | 13,050 | 16% | 17,925 |
| Brighton local | Beverley Rd | Church Av | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,879 | 43% | 4,320 | 22% | 8,400 | 17% | 10,872 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 2:45 PM to 3:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,621 | 59% | 2,750 | 22% | 7,250 | 17% | 9,825 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 6:15 PM to 7:15 PM | 6.9 ![G](/src/mta_od_data/bullets/G.svg) | 6.9 | 1,117 | 59% | 1,894 | 22% | 4,994 | 16% | 6,975 |
| 4 Av local | 36 St | 25 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,620 | 59% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Broadway local | Canal St | Prince St | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,619 | 59% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Flushing local | 111 St | Mets-Willets Point | 1:15 PM to 2:15 PM | 9.1 ![7](/src/mta_od_data/bullets/7.svg) | 9.1 | 2,457 | 49% | 5,011 | 22% | 11,024 | 17% | 14,532 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,556 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 2,888 | 58% | 4,950 | 22% | 13,050 | 16% | 17,985 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,604 | 58% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 6:15 PM to 7:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,166 | 43% | 5,040 | 22% | 9,800 | 17% | 12,684 |
| White Plains Rd local | Simpson St | Freeman St | 12:00 AM to 1:00 AM | 3.6 ![2](/src/mta_od_data/bullets/2.svg) | 3.6 | 864 | 49% | 1,778 | 22% | 3,911 | 17% | 5,156 |
| SAS Phase 1 | 86 St | 72 St | 10:15 AM to 11:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,855 | 43% | 4,320 | 22% | 8,400 | 17% | 10,872 |
| Queens Blvd local | 65 St | Northern Blvd | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,600 | 58% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Canarsie | Jefferson St | Morgan Av | 9:30 AM to 10:30 AM | 11.6 ![L](/src/mta_od_data/bullets/L.svg) | 11.6 | 2,957 | 58% | 5,084 | 22% | 13,404 | 16% | 18,165 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 6:00 AM to 7:00 AM | 1.7 ![4](/src/mta_od_data/bullets/4.svg) | 1.7 | 402 | 48% | 833 | 22% | 1,833 | 17% | 2,417 |
| Nassau St | Delancey St-Essex St | Bowery | 2:15 PM to 3:15 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 1,657 | 57% | 2,884 | 22% | 7,604 | 16% | 10,305 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 1,465 | 48% | 3,056 | 22% | 6,722 | 17% | 8,861 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 12:00 AM to 1:00 AM | 3.7 ![4](/src/mta_od_data/bullets/4.svg) | 3.7 | 876 | 48% | 1,833 | 22% | 4,033 | 16% | 5,317 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 2:30 PM to 3:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,239 | 48% | 6,778 | 22% | 14,911 | 16% | 19,656 |
| Nassau St | Bowery | Canal St | 2:15 PM to 3:15 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 1,649 | 57% | 2,884 | 22% | 7,604 | 16% | 10,305 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 9:00 AM to 10:00 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.7 | 2,780 | 48% | 5,833 | 22% | 12,833 | 16% | 16,917 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 10:30 PM to 11:30 PM | 5.4 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,139 | 57% | 5,500 | 22% | 14,500 | 16% | 19,650 |
| Concourse local | 170 St | 174-175 Sts | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,514 | 42% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 11:30 PM to 12:30 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) 4 ![3](/src/mta_od_data/bullets/3.svg) | 8.6 | 2,018 | 47% | 4,278 | 21% | 9,411 | 16% | 12,406 |
| Broadway local | Prince St | Canal St | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,552 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 2:30 PM to 3:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,545 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,085 | 56% | 5,500 | 21% | 14,500 | 16% | 19,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 1:45 PM to 2:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,635 | 47% | 3,500 | 21% | 7,700 | 16% | 10,150 |
| Jerome Av local | 170 St | Mt Eden Av | 4:30 PM to 5:30 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,634 | 47% | 3,500 | 21% | 7,700 | 16% | 10,150 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 8:30 AM to 9:30 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,538 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 8:30 AM to 9:30 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 1,658 | 47% | 3,556 | 21% | 7,822 | 16% | 10,311 |
| Lexington Av local | Bleecker St | Spring St | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,331 | 47% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Brighton local | Cortelyou Rd | Beverley Rd | 9:15 AM to 10:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,779 | 41% | 4,320 | 21% | 8,400 | 16% | 10,872 |
| 8 Av local | 125 St | 135 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,396 | 56% | 2,506 | 21% | 6,606 | 15% | 9,225 |
| SAS Phase 1 | 72 St | 86 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,366 | 41% | 5,760 | 21% | 11,200 | 16% | 14,496 |
| Canarsie | DeKalb Av | Jefferson St | 7:45 AM to 8:45 AM | 8.7 ![L](/src/mta_od_data/bullets/L.svg) | 8.7 | 2,121 | 56% | 3,813 | 21% | 10,053 | 16% | 13,624 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 5:45 PM to 6:45 PM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 2,214 | 46% | 4,778 | 21% | 10,511 | 16% | 13,856 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 1:30 PM to 2:30 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,619 | 46% | 3,500 | 21% | 7,700 | 16% | 10,150 |
| 8 Av local | Spring St | Canal St | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 2,740 | 55% | 4,950 | 21% | 13,050 | 15% | 17,985 |
| Sea Beach | New Utrecht Av | 18 Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,469 | 41% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 4:15 PM to 5:15 PM | 7.4 ![G](/src/mta_od_data/bullets/G.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,517 | 55% | 4,553 | 21% | 12,003 | 15% | 16,489 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,818 | 55% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 1:45 PM to 2:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,114 | 46% | 6,778 | 21% | 14,911 | 16% | 19,656 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 5:30 AM to 6:30 AM | 1.9 ![A](/src/mta_od_data/bullets/A.svg) 1.1 ![C](/src/mta_od_data/bullets/C.svg) | 3.0 | 876 | 55% | 1,592 | 21% | 4,197 | 15% | 5,837 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,812 | 55% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| Culver local | Smith-9 Sts | Carroll St | 5:15 PM to 6:15 PM | 7.4 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.4 | 2,630 | 55% | 4,797 | 21% | 12,647 | 15% | 17,362 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 9.6 | 2,876 | 55% | 5,256 | 21% | 13,856 | 15% | 18,777 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 2:30 PM to 3:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,085 | 46% | 6,778 | 21% | 14,911 | 16% | 19,656 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,500 | 55% | 2,750 | 21% | 7,250 | 15% | 9,825 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 9:15 AM to 10:15 AM | 7.1 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![3](/src/mta_od_data/bullets/3.svg) | 12.7 | 2,882 | 46% | 6,333 | 21% | 13,933 | 16% | 18,367 |
| 8 Av local | 110 St | 103 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,357 | 55% | 2,489 | 21% | 6,563 | 15% | 9,052 |
| White Plains Rd local | Freeman St | Simpson St | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 682 | 45% | 1,500 | 21% | 3,300 | 16% | 4,350 |
| Fulton St local | Utica Av | Ralph Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,496 | 54% | 2,750 | 21% | 7,250 | 15% | 10,125 |
| Nostrand Av | Winthrop St | Sterling St | 10:30 AM to 11:30 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 1,513 | 45% | 3,333 | 21% | 7,333 | 16% | 9,667 |
| Nostrand Av | Winthrop St | Church Av | 7:30 PM to 8:30 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,134 | 45% | 2,500 | 21% | 5,500 | 16% | 7,250 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,440 | 40% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 8:30 AM to 9:30 AM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 1,379 | 45% | 3,056 | 21% | 6,722 | 16% | 8,861 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 7:00 AM to 8:00 AM | 5.7 ![2](/src/mta_od_data/bullets/2.svg) 4.1 ![3](/src/mta_od_data/bullets/3.svg) | 9.8 | 2,201 | 45% | 4,889 | 20% | 10,756 | 16% | 14,178 |
| Eastern Pkwy local | Nevins St | Hoyt St | 9:15 AM to 10:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![3](/src/mta_od_data/bullets/3.svg) | 12.2 | 2,741 | 45% | 6,111 | 20% | 13,444 | 15% | 17,722 |
| Broadway local | Canal St | City Hall | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,477 | 54% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Jerome Av local | 176 St | Mt Eden Av | 7:00 AM to 8:00 AM | 6.2 ![4](/src/mta_od_data/bullets/4.svg) | 6.2 | 1,388 | 45% | 3,111 | 20% | 6,844 | 15% | 9,022 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,468 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,412 | 39% | 3,600 | 20% | 7,000 | 16% | 9,060 |
| White Plains Rd local | Freeman St | 174 St | 11:45 PM to 12:45 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) | 4.6 | 1,010 | 44% | 2,278 | 20% | 5,011 | 15% | 6,606 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,331 | 53% | 2,506 | 20% | 6,606 | 14% | 9,225 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 2:45 PM to 3:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 5.4 ![5](/src/mta_od_data/bullets/5.svg) | 12.4 | 2,758 | 44% | 6,222 | 20% | 13,689 | 15% | 18,044 |
| 8 Av local | Canal St | Spring St | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,781 | 53% | 5,239 | 20% | 13,813 | 15% | 18,877 |
| Broadway local | City Hall | Canal St | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,457 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| Broadway-7 Av local | Franklin St | Canal St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,211 | 44% | 5,000 | 20% | 11,000 | 15% | 14,500 |
| Lexington Av local | 110 St | 116 St | 11:00 PM to 12:00 AM | 6.1 ![6](/src/mta_od_data/bullets/6.svg) | 6.1 | 1,349 | 44% | 3,056 | 20% | 6,722 | 15% | 8,861 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 5:30 AM to 6:30 AM | 1.9 ![A](/src/mta_od_data/bullets/A.svg) 1.1 ![C](/src/mta_od_data/bullets/C.svg) | 3.0 | 841 | 53% | 1,592 | 20% | 4,197 | 14% | 5,837 |
| Concourse local | 174-175 Sts | Tremont Av | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,401 | 39% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Concourse local | 174-175 Sts | 170 St | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,398 | 39% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,755 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 5:15 PM to 6:15 PM | 9.6 ![1](/src/mta_od_data/bullets/1.svg) | 9.6 | 2,086 | 44% | 4,778 | 20% | 10,511 | 15% | 13,856 |
| Eastern Pkwy express | Nevins St | Borough Hall | 10:30 AM to 11:30 AM | 7.4 ![4](/src/mta_od_data/bullets/4.svg) | 7.4 | 1,623 | 44% | 3,722 | 20% | 8,189 | 15% | 10,794 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 1:45 PM to 2:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.4 | 2,930 | 44% | 6,722 | 20% | 14,789 | 15% | 19,494 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 4:45 PM to 5:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,307 | 44% | 3,000 | 20% | 6,600 | 15% | 8,700 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 1:00 PM to 2:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,436 | 52% | 4,675 | 20% | 12,325 | 14% | 16,912 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 7:30 AM to 8:30 AM | 6.2 ![2](/src/mta_od_data/bullets/2.svg) 4.6 ![3](/src/mta_od_data/bullets/3.svg) | 10.8 | 2,339 | 43% | 5,389 | 20% | 11,856 | 15% | 15,628 |
| Sea Beach | 18 Av | New Utrecht Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,381 | 38% | 3,600 | 20% | 7,000 | 15% | 9,060 |
| Fulton St local | Ralph Av | Rockaway Av | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,295 | 52% | 2,506 | 20% | 6,606 | 14% | 9,225 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 9:30 AM to 10:30 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 1,533 | 43% | 3,556 | 20% | 7,822 | 15% | 10,311 |
| 4 Av local | 53 St | 45 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,410 | 51% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Broadway local | City Hall | Cortlandt St | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,408 | 51% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,357 | 38% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 9:30 AM to 10:30 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 11.7 | 2,481 | 43% | 5,833 | 19% | 12,833 | 15% | 16,917 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 9:00 AM to 10:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,619 | 37% | 4,320 | 19% | 8,400 | 15% | 10,872 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:30 PM to 11:30 PM | 5.4 ![E](/src/mta_od_data/bullets/E.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,786 | 51% | 5,500 | 19% | 14,500 | 14% | 19,650 |
| Jamaica local | Myrtle Av | Kosciuszko St | 11:15 PM to 12:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 1,111 | 51% | 2,200 | 19% | 5,800 | 14% | 7,860 |
| White Plains Rd local | 174 St | Freeman St | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 631 | 42% | 1,500 | 19% | 3,300 | 15% | 4,350 |
| Brighton local | Newkirk Plaza | Avenue H | 6:15 PM to 7:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,874 | 37% | 5,040 | 19% | 9,800 | 15% | 12,684 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 11:15 PM to 12:15 AM | 7.7 ![L](/src/mta_od_data/bullets/L.svg) | 7.7 | 1,700 | 50% | 3,373 | 19% | 8,893 | 14% | 12,052 |
| Lexington Av local | Canal St | Spring St | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,081 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| 4 Av local | 53 St | 59 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,352 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 8:15 AM to 9:15 AM | 6.6 ![1](/src/mta_od_data/bullets/1.svg) | 6.6 | 1,342 | 41% | 3,278 | 19% | 7,211 | 14% | 9,506 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 613 | 41% | 1,500 | 19% | 3,300 | 14% | 4,350 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 7:45 AM to 8:45 AM | 8.7 ![L](/src/mta_od_data/bullets/L.svg) | 8.7 | 1,866 | 49% | 3,813 | 19% | 10,053 | 14% | 13,624 |
| Broadway local | Cortlandt St | City Hall | 2:15 PM to 3:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,344 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 8:30 AM to 9:30 AM | 6.6 ![1](/src/mta_od_data/bullets/1.svg) | 6.6 | 1,337 | 41% | 3,278 | 19% | 7,211 | 14% | 9,506 |
| Broadway local | Cortlandt St | Rector St | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,341 | 49% | 2,750 | 18% | 7,250 | 14% | 9,825 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 1:45 PM to 2:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.1 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 2,755 | 41% | 6,778 | 18% | 14,911 | 14% | 19,656 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 9:30 PM to 10:30 PM | 6 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 6.0 | 731 | 41% | 1,800 | 18% | 3,960 | 14% | 5,220 |
| Brighton local | Avenue H | Avenue J | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,063 | 36% | 5,760 | 18% | 11,200 | 14% | 14,496 |
| Fulton St local | Ralph Av | Utica Av | 5:30 AM to 6:30 AM | 1.9 ![A](/src/mta_od_data/bullets/A.svg) 1.1 ![C](/src/mta_od_data/bullets/C.svg) | 3.0 | 772 | 49% | 1,592 | 18% | 4,197 | 13% | 5,837 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 386 | 36% | 1,080 | 18% | 2,100 | 14% | 2,718 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,334 | 49% | 2,750 | 18% | 7,250 | 14% | 9,825 |
| Sea Beach | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,281 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Concourse local | Tremont Av | 174-175 Sts | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,279 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Jerome Av local | Burnside Av | 176 St | 7:15 AM to 8:15 AM | 6.2 ![4](/src/mta_od_data/bullets/4.svg) | 6.2 | 1,247 | 40% | 3,111 | 18% | 6,844 | 14% | 9,022 |
| Fulton St local | Broadway Junction | Rockaway Av | 5:00 AM to 6:00 AM | 2.4 ![A](/src/mta_od_data/bullets/A.svg) | 2.4 | 645 | 48% | 1,344 | 18% | 3,544 | 13% | 4,950 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:15 PM to 12:15 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 1,200 | 48% | 2,506 | 18% | 6,606 | 13% | 9,225 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 11:45 PM to 12:45 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) | 4.6 | 910 | 40% | 2,278 | 18% | 5,011 | 14% | 6,606 |
| Broadway-7 Av local | Chambers St | Franklin St | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,997 | 40% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,598 | 40% | 4,000 | 18% | 8,800 | 14% | 11,600 |
| Fulton St express | Euclid Av | Broadway Junction | 7:15 AM to 8:15 AM | 5.6 ![A](/src/mta_od_data/bullets/A.svg) | 5.6 | 1,457 | 48% | 3,056 | 18% | 8,056 | 13% | 11,250 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 1,070 | 48% | 2,249 | 18% | 5,929 | 13% | 8,035 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 1:15 PM to 2:15 PM | 9.1 ![7](/src/mta_od_data/bullets/7.svg) | 9.1 | 1,989 | 40% | 5,011 | 18% | 11,024 | 14% | 14,532 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 4.1 ![A](/src/mta_od_data/bullets/A.svg) | 4.1 | 1,073 | 47% | 2,261 | 18% | 5,961 | 13% | 8,325 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,303 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 6:30 PM to 7:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,185 | 39% | 3,000 | 18% | 6,600 | 14% | 8,700 |
| Fulton St express | Broadway Junction | Euclid Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,558 | 47% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 5:30 AM to 6:30 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 0.6 ![3](/src/mta_od_data/bullets/3.svg) | 3.6 | 699 | 39% | 1,778 | 18% | 3,911 | 14% | 5,156 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,961 | 39% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:30 AM to 8:30 AM | 5.6 ![J](/src/mta_od_data/bullets/J.svg) | 5.6 | 1,148 | 47% | 2,444 | 18% | 6,444 | 13% | 8,733 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 5:45 AM to 6:45 AM | 1.1 ![4](/src/mta_od_data/bullets/4.svg) | 1.1 | 217 | 39% | 556 | 18% | 1,222 | 13% | 1,611 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 7:15 AM to 8:15 AM | 5.7 ![2](/src/mta_od_data/bullets/2.svg) 2.8 ![3](/src/mta_od_data/bullets/3.svg) 1.8 ![4](/src/mta_od_data/bullets/4.svg) | 10.2 | 1,978 | 39% | 5,111 | 18% | 11,244 | 13% | 14,822 |
| Canarsie | 8 Av | 6 Av | 6:00 PM to 7:00 PM | 14.6 ![L](/src/mta_od_data/bullets/L.svg) | 14.6 | 2,969 | 46% | 6,404 | 18% | 16,884 | 13% | 22,881 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:15 AM to 6:15 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) | 3.6 | 688 | 39% | 1,778 | 18% | 3,911 | 13% | 5,156 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,932 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 5:30 AM to 6:30 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 0.6 ![3](/src/mta_od_data/bullets/3.svg) | 3.6 | 681 | 38% | 1,778 | 17% | 3,911 | 13% | 5,156 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 2,272 | 46% | 4,950 | 17% | 13,050 | 13% | 17,685 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 574 | 38% | 1,500 | 17% | 3,300 | 13% | 4,350 |
| Brighton local | Avenue J | Avenue M | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,700 | 34% | 5,040 | 17% | 9,800 | 13% | 12,684 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 363 | 34% | 1,080 | 17% | 2,100 | 13% | 2,718 |
| Fulton St local | Rockaway Av | Ralph Av | 5:30 AM to 6:30 AM | 1.9 ![A](/src/mta_od_data/bullets/A.svg) 1.1 ![C](/src/mta_od_data/bullets/C.svg) | 3.0 | 726 | 46% | 1,592 | 17% | 4,197 | 12% | 5,837 |
| Lexington Av local | 116 St | 125 St | 11:00 PM to 12:00 AM | 5.6 ![6](/src/mta_od_data/bullets/6.svg) | 5.6 | 1,054 | 38% | 2,778 | 17% | 6,111 | 13% | 8,056 |
| Culver local | 7 Av | 4 Av-9 St | 12:00 PM to 1:00 PM | 7.4 ![G](/src/mta_od_data/bullets/G.svg) 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,315 | 45% | 5,103 | 17% | 13,453 | 13% | 18,454 |
| Broadway local | Rector St | Whitehall St-South Ferry | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,245 | 45% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Astoria | 30 Av | Astoria Blvd | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,192 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 7:00 AM to 8:00 AM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 1,125 | 45% | 2,506 | 17% | 6,606 | 13% | 8,952 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 1,009 | 45% | 2,249 | 17% | 5,929 | 13% | 8,035 |
| Sea Beach | 20 Av | 18 Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,187 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 5:45 PM to 6:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,863 | 37% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 12:30 PM to 1:30 PM | 9.1 ![7](/src/mta_od_data/bullets/7.svg) | 9.1 | 1,865 | 37% | 5,011 | 17% | 11,024 | 13% | 14,532 |
| Brighton local | Avenue H | Newkirk Plaza | 8:45 AM to 9:45 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,414 | 33% | 4,320 | 17% | 8,400 | 13% | 10,872 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 5:30 AM to 6:30 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) 0.6 ![3](/src/mta_od_data/bullets/3.svg) | 3.6 | 657 | 37% | 1,778 | 17% | 3,911 | 13% | 5,156 |
| Culver local | 4 Av-9 St | 7 Av | 4:45 PM to 5:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,055 | 44% | 4,675 | 17% | 12,325 | 12% | 16,912 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,411 | 44% | 5,500 | 17% | 14,500 | 12% | 19,650 |
| Nostrand Av | Church Av | Winthrop St | 10:30 AM to 11:30 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 1,218 | 37% | 3,333 | 17% | 7,333 | 13% | 9,667 |
| Jamaica local | Kosciuszko St | Gates Av | 11:15 PM to 12:15 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 961 | 44% | 2,200 | 17% | 5,800 | 12% | 7,860 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 11:45 PM to 12:45 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) | 4.6 | 828 | 36% | 2,278 | 17% | 5,011 | 13% | 6,606 |
| Broadway local | Rector St | Cortlandt St | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,195 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 1,193 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Pelham local | Brook Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 6.1 ![6](/src/mta_od_data/bullets/6.svg) | 6.1 | 1,106 | 36% | 3,056 | 16% | 6,722 | 12% | 8,861 |
| Brighton local | Avenue M | Kings Hwy | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,604 | 32% | 5,040 | 16% | 9,800 | 13% | 12,684 |
| Concourse local | Tremont Av | 182-183 Sts | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,145 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 7:00 PM to 8:00 PM | 5.4 ![3](/src/mta_od_data/bullets/3.svg) | 5.4 | 974 | 36% | 2,722 | 16% | 5,989 | 12% | 7,894 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,180 | 43% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Brighton local | Avenue J | Avenue H | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,364 | 32% | 4,320 | 16% | 8,400 | 13% | 10,872 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,136 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 12:45 PM to 1:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,406 | 43% | 3,300 | 16% | 8,700 | 12% | 12,150 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 338 | 31% | 1,080 | 16% | 2,100 | 12% | 2,718 |
| Fulton St local | Broadway Junction | Rockaway Av | 5:30 AM to 6:30 AM | 1.9 ![A](/src/mta_od_data/bullets/A.svg) 1.1 ![C](/src/mta_od_data/bullets/C.svg) | 3.0 | 675 | 42% | 1,592 | 16% | 4,197 | 12% | 5,837 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,166 | 42% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Broadway-7 Av local | Houston St | Canal St | 9:30 AM to 10:30 AM | 7.6 ![1](/src/mta_od_data/bullets/1.svg) | 7.6 | 1,334 | 35% | 3,778 | 16% | 8,311 | 12% | 10,956 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 6:30 PM to 7:30 PM | 6.6 ![4](/src/mta_od_data/bullets/4.svg) | 6.6 | 1,157 | 35% | 3,278 | 16% | 7,211 | 12% | 9,506 |
| Pelham local | 3 Av-138 St | Brook Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,765 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 7:15 AM to 8:15 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 951 | 42% | 2,249 | 16% | 5,929 | 12% | 8,035 |
| Pelham local | Cypress Av | Brook Av | 7:00 AM to 8:00 AM | 6.7 ![6](/src/mta_od_data/bullets/6.svg) | 6.7 | 1,172 | 35% | 3,333 | 16% | 7,333 | 12% | 9,667 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,386 | 42% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 4:45 AM to 5:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 525 | 35% | 1,500 | 16% | 3,300 | 12% | 4,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 8:30 AM to 9:30 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 1,238 | 35% | 3,556 | 16% | 7,822 | 12% | 10,311 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 7:00 AM to 8:00 AM | 6.7 ![6](/src/mta_od_data/bullets/6.svg) | 6.7 | 1,156 | 35% | 3,333 | 16% | 7,333 | 12% | 9,667 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:30 PM to 12:30 AM | 4.1 ![A](/src/mta_od_data/bullets/A.svg) 0.6 ![C](/src/mta_od_data/bullets/C.svg) | 4.7 | 1,051 | 41% | 2,538 | 16% | 6,690 | 11% | 9,331 |
| Sea Beach | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,098 | 30% | 3,600 | 16% | 7,000 | 12% | 9,060 |
| Jerome Av local | 183 St | Burnside Av | 7:15 AM to 8:15 AM | 6.7 ![4](/src/mta_od_data/bullets/4.svg) | 6.7 | 1,148 | 34% | 3,333 | 16% | 7,333 | 12% | 9,667 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 7:00 AM to 8:00 AM | 5.7 ![6](/src/mta_od_data/bullets/6.svg) | 5.7 | 976 | 34% | 2,833 | 16% | 6,233 | 12% | 8,217 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:30 AM to 8:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,359 | 41% | 3,300 | 16% | 8,700 | 11% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 9:00 AM to 10:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,092 | 30% | 3,600 | 16% | 7,000 | 12% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 12:00 PM to 1:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,124 | 41% | 2,750 | 16% | 7,250 | 11% | 9,825 |
| Canarsie | 6 Av | 8 Av | 6:15 PM to 7:15 PM | 14.1 ![L](/src/mta_od_data/bullets/L.svg) | 14.1 | 2,536 | 41% | 6,209 | 15% | 16,369 | 11% | 22,183 |
| Pelham local | Longwood Av | E 149 St | 5:00 AM to 6:00 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) | 3.6 | 605 | 34% | 1,778 | 15% | 3,911 | 12% | 5,156 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,120 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Astoria | Astoria Blvd | 30 Av | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,080 | 30% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,340 | 41% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| Jerome Av local | Burnside Av | 183 St | 3:45 PM to 4:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,186 | 34% | 3,500 | 15% | 7,700 | 12% | 10,150 |
| Brighton local | Avenue M | Avenue J | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,294 | 30% | 4,320 | 15% | 8,400 | 12% | 10,872 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 11:00 AM to 12:00 PM | 9.6 ![7](/src/mta_od_data/bullets/7.svg) | 9.6 | 1,776 | 34% | 5,256 | 15% | 11,562 | 12% | 15,241 |
| Pelham local | Hunts Point Av | Longwood Av | 5:00 AM to 6:00 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) | 3.6 | 597 | 34% | 1,778 | 15% | 3,911 | 12% | 5,156 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 1:30 PM to 2:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 2,403 | 40% | 6,013 | 15% | 15,853 | 11% | 21,484 |
| Lexington Av local | Spring St | Canal St | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,663 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| 4 Av local | 59 St | 53 St | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,096 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Concourse local | 182-183 Sts | Tremont Av | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,053 | 29% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Pelham local | Brook Av | Cypress Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,653 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 7:15 AM to 8:15 AM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 988 | 39% | 2,506 | 15% | 6,606 | 11% | 8,952 |
| Nassau St | Canal St | Chambers St | 2:30 PM to 3:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 1,234 | 39% | 3,129 | 15% | 8,249 | 11% | 11,179 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:30 AM to 8:30 AM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) | 6.1 | 1,005 | 33% | 3,056 | 15% | 6,722 | 11% | 8,861 |
| Nassau St | Chambers St | Canal St | 3:15 PM to 4:15 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 1,231 | 39% | 3,129 | 15% | 8,249 | 11% | 11,179 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:15 AM to 8:15 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 883 | 39% | 2,249 | 15% | 5,929 | 11% | 8,035 |
| Nostrand Av | Church Av | Beverly Rd | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 813 | 33% | 2,500 | 15% | 5,500 | 11% | 7,250 |
| Broadway local | Whitehall St-South Ferry | Rector St | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,070 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:00 AM to 6:00 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) | 3.6 | 575 | 32% | 1,778 | 15% | 3,911 | 11% | 5,156 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,616 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Jamaica local | Kosciuszko St | Myrtle Av | 8:30 AM to 9:30 AM | 5.6 ![J](/src/mta_od_data/bullets/J.svg) | 5.6 | 944 | 39% | 2,444 | 15% | 6,444 | 11% | 8,733 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 12:00 PM to 1:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,060 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,608 | 32% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Brighton local | Kings Hwy | Avenue M | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 1,225 | 28% | 4,320 | 15% | 8,400 | 11% | 10,872 |
| Broadway-7 Av local | Canal St | Franklin St | 9:30 AM to 10:30 AM | 7.6 ![1](/src/mta_od_data/bullets/1.svg) | 7.6 | 1,212 | 32% | 3,778 | 15% | 8,311 | 11% | 10,956 |
| 8 Av local | 116 St | 110 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 955 | 38% | 2,489 | 15% | 6,563 | 11% | 9,052 |
| Sea Beach | Bay Pkwy | 20 Av | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,014 | 28% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| Pelham local | Elder Av | Whitlock Av | 5:00 AM to 6:00 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) | 3.6 | 567 | 32% | 1,778 | 14% | 3,911 | 11% | 5,156 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 2:30 PM to 3:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 303 | 28% | 1,080 | 14% | 2,100 | 11% | 2,718 |
| Fulton St local | Broadway Junction | Liberty Av | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 946 | 38% | 2,506 | 14% | 6,606 | 10% | 9,225 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 623 | 38% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 5:00 PM to 6:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 939 | 31% | 3,000 | 14% | 6,600 | 11% | 8,700 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,564 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,154 | 37% | 3,080 | 14% | 8,120 | 10% | 11,004 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 3:45 PM to 4:45 PM | 5.4 ![3](/src/mta_od_data/bullets/3.svg) | 5.4 | 851 | 31% | 2,722 | 14% | 5,989 | 11% | 7,894 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 617 | 37% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Jamaica local | Gates Av | Halsey St | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 657 | 37% | 1,760 | 14% | 4,640 | 10% | 6,288 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 4:00 PM to 5:00 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 1,240 | 37% | 3,324 | 14% | 8,764 | 10% | 11,877 |
| Concourse local | 182-183 Sts | Fordham Rd | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 988 | 27% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) 0.6 ![C](/src/mta_od_data/bullets/C.svg) | 5.1 | 1,031 | 37% | 2,782 | 14% | 7,335 | 10% | 10,231 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,544 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:00 AM to 8:00 AM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) | 6.1 | 943 | 31% | 3,056 | 14% | 6,722 | 11% | 8,861 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:00 AM to 8:00 AM | 5.6 ![A](/src/mta_od_data/bullets/A.svg) | 5.6 | 1,125 | 37% | 3,056 | 14% | 8,056 | 10% | 11,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 607 | 37% | 1,650 | 14% | 4,350 | 10% | 6,075 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,534 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,198 | 36% | 3,300 | 14% | 8,700 | 10% | 12,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 3.8 ![3](/src/mta_od_data/bullets/3.svg) 1.8 ![4](/src/mta_od_data/bullets/4.svg) | 5.6 | 832 | 30% | 2,778 | 14% | 6,111 | 10% | 8,056 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 899 | 36% | 2,506 | 14% | 6,606 | 10% | 9,225 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 2:30 PM to 3:30 PM | 10.2 ![7](/src/mta_od_data/bullets/7.svg) | 10.2 | 1,675 | 30% | 5,622 | 14% | 12,369 | 10% | 16,304 |
| Pelham local | E 149 St | Longwood Av | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,489 | 30% | 5,000 | 14% | 11,000 | 10% | 14,500 |
| Jerome Av local | Fordham Rd | 183 St | 7:00 AM to 8:00 AM | 5.7 ![4](/src/mta_od_data/bullets/4.svg) | 5.7 | 839 | 30% | 2,833 | 13% | 6,233 | 10% | 8,217 |
| Jerome Av local | 183 St | Fordham Rd | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,184 | 30% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 7:30 AM to 8:30 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 797 | 35% | 2,249 | 13% | 5,929 | 10% | 8,035 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 584 | 35% | 1,650 | 13% | 4,350 | 10% | 6,075 |
| Nassau St | Fulton St | Chambers St | 5:30 PM to 6:30 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 1,176 | 35% | 3,324 | 13% | 8,764 | 10% | 11,877 |
| Jamaica local | Gates Av | Kosciuszko St | 8:30 AM to 9:30 AM | 5 ![J](/src/mta_od_data/bullets/J.svg) | 5.0 | 777 | 35% | 2,200 | 13% | 5,800 | 10% | 7,860 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,086 | 35% | 3,080 | 13% | 8,120 | 10% | 11,004 |
| Culver local | 15 St-Prospect Park | 7 Av | 10:00 AM to 11:00 AM | 6.6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 11.6 | 1,597 | 35% | 4,553 | 13% | 12,003 | 10% | 16,462 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 964 | 35% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 4:30 PM to 5:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 279 | 26% | 1,080 | 13% | 2,100 | 10% | 2,718 |
| Broadway-7 Av local | Franklin St | Chambers St | 9:15 AM to 10:15 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 1,018 | 29% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 7:30 AM to 8:30 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 778 | 35% | 2,249 | 13% | 5,929 | 10% | 8,035 |
| Pelham local | Longwood Av | Hunts Point Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,439 | 29% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| 8 Av local | 125 St | 116 St | 9:45 AM to 10:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 858 | 34% | 2,489 | 13% | 6,563 | 9% | 9,052 |
| Jamaica local | Hewes St | Marcy Av | 11:45 AM to 12:45 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 2,069 | 34% | 6,013 | 13% | 15,853 | 10% | 21,484 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,597 | 34% | 4,675 | 13% | 12,325 | 9% | 16,912 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 939 | 34% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 563 | 34% | 1,650 | 13% | 4,350 | 9% | 6,075 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,423 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Culver local | Ditmas Av | Church Av | 8:15 AM to 9:15 AM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 851 | 34% | 2,506 | 13% | 6,606 | 10% | 8,952 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 3:00 PM to 4:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 270 | 25% | 1,080 | 13% | 2,100 | 10% | 2,718 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 927 | 34% | 2,750 | 13% | 7,250 | 9% | 9,825 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:30 PM to 12:30 AM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 842 | 34% | 2,506 | 13% | 6,606 | 9% | 9,225 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,031 | 33% | 3,080 | 13% | 8,120 | 9% | 11,004 |
| Brighton local | Kings Hwy | Avenue U | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,244 | 25% | 5,040 | 13% | 9,800 | 10% | 12,684 |
| Concourse local | Fordham Rd | 182-183 Sts | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 888 | 25% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:30 PM to 6:30 PM | 5.6 ![D](/src/mta_od_data/bullets/D.svg) | 5.6 | 983 | 25% | 4,000 | 13% | 7,778 | 10% | 10,067 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:00 AM to 6:00 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) | 3.6 | 492 | 28% | 1,778 | 13% | 3,911 | 10% | 5,156 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,380 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Jamaica local | Lorimer St | Hewes St | 10:30 AM to 11:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 6.1 ![M](/src/mta_od_data/bullets/M.svg) | 13.1 | 1,904 | 33% | 5,769 | 13% | 15,209 | 9% | 20,611 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 8:15 AM to 9:15 AM | 4.3 ![4](/src/mta_od_data/bullets/4.svg) | 4.3 | 596 | 28% | 2,167 | 13% | 4,767 | 9% | 6,283 |
| Nostrand Av | Beverly Rd | Church Av | 8:15 AM to 9:15 AM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) | 6.1 | 834 | 27% | 3,056 | 12% | 6,722 | 9% | 8,861 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:15 AM to 9:15 AM | 5.1 ![G](/src/mta_od_data/bullets/G.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 9.7 | 1,278 | 33% | 3,911 | 12% | 10,311 | 9% | 14,127 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 536 | 32% | 1,650 | 12% | 4,350 | 9% | 6,075 |
| 8 Av local | 135 St | 125 St | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 807 | 32% | 2,489 | 12% | 6,563 | 9% | 9,052 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:30 PM to 5:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 1,020 | 27% | 3,778 | 12% | 8,311 | 9% | 10,956 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,064 | 32% | 3,300 | 12% | 8,700 | 9% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:00 AM to 8:00 AM | 5.6 ![A](/src/mta_od_data/bullets/A.svg) | 5.6 | 981 | 32% | 3,056 | 12% | 8,056 | 9% | 11,250 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 10:00 AM to 11:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 883 | 32% | 2,750 | 12% | 7,250 | 9% | 9,825 |
| Nassau St | Chambers St | Fulton St | 4:30 PM to 5:30 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 1,067 | 32% | 3,324 | 12% | 8,764 | 9% | 11,877 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 847 | 24% | 3,600 | 12% | 7,000 | 9% | 9,060 |
| Jamaica local | Flushing Av | Lorimer St | 7:15 AM to 8:15 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) 2.8 ![M](/src/mta_od_data/bullets/M.svg) | 7.9 | 1,101 | 32% | 3,471 | 12% | 9,151 | 9% | 12,401 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 5:30 PM to 6:30 PM | 5.4 ![J](/src/mta_od_data/bullets/J.svg) | 5.4 | 757 | 32% | 2,396 | 12% | 6,316 | 9% | 8,559 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 7:30 AM to 8:30 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 709 | 32% | 2,249 | 12% | 5,929 | 9% | 8,035 |
| Queens Blvd local | 169 St | Parsons Blvd | 7:00 AM to 8:00 AM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 784 | 31% | 2,506 | 12% | 6,606 | 9% | 8,952 |
| Brighton local | Avenue U | Kings Hwy | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 992 | 23% | 4,320 | 12% | 8,400 | 9% | 10,872 |
| Sea Beach | Bay Pkwy | Kings Hwy | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 826 | 23% | 3,600 | 12% | 7,000 | 9% | 9,060 |
| Jamaica local | Halsey St | Chauncey St | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 547 | 31% | 1,760 | 12% | 4,640 | 9% | 6,288 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 4:00 PM to 5:00 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) | 7.6 | 1,032 | 31% | 3,324 | 12% | 8,764 | 9% | 11,877 |
| Pelham local | Hunts Point Av | Whitlock Av | 11:30 PM to 12:30 AM | 5.1 ![6](/src/mta_od_data/bullets/6.svg) | 5.1 | 661 | 26% | 2,556 | 12% | 5,622 | 9% | 7,411 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 11:15 PM to 12:15 AM | 8.2 ![L](/src/mta_od_data/bullets/L.svg) | 8.2 | 1,121 | 31% | 3,618 | 12% | 9,538 | 9% | 12,925 |
| Fulton St local | Shepherd Av | Euclid Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 851 | 31% | 2,750 | 12% | 7,250 | 8% | 10,125 |
| Jamaica local | Halsey St | Gates Av | 8:30 AM to 9:30 AM | 5.6 ![J](/src/mta_od_data/bullets/J.svg) | 5.6 | 754 | 31% | 2,444 | 12% | 6,444 | 9% | 8,733 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:00 AM to 8:00 AM | 5.7 ![2](/src/mta_od_data/bullets/2.svg) | 5.7 | 728 | 26% | 2,833 | 12% | 6,233 | 9% | 8,217 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 6:30 AM to 7:30 AM | 6.1 ![L](/src/mta_od_data/bullets/L.svg) | 6.1 | 827 | 31% | 2,689 | 12% | 7,089 | 9% | 9,607 |
| Jamaica local | Myrtle Av | Flushing Av | 5:15 AM to 6:15 AM | 3.6 ![J](/src/mta_od_data/bullets/J.svg) | 3.6 | 481 | 31% | 1,564 | 12% | 4,124 | 9% | 5,589 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 8:00 PM to 9:00 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 639 | 26% | 2,500 | 12% | 5,500 | 9% | 7,250 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 808 | 31% | 2,640 | 12% | 6,960 | 9% | 9,432 |
| Jamaica local | Broadway Junction | Chauncey St | 10:00 PM to 11:00 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 538 | 31% | 1,760 | 12% | 4,640 | 9% | 6,288 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 763 | 25% | 3,000 | 12% | 6,600 | 9% | 8,700 |
| Pelham local | Whitlock Av | Elder Av | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,269 | 25% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 9:30 AM to 10:30 AM | 7.6 ![1](/src/mta_od_data/bullets/1.svg) | 7.6 | 956 | 25% | 3,778 | 12% | 8,311 | 9% | 10,956 |
| Fulton St local | Euclid Av | Shepherd Av | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 500 | 30% | 1,650 | 12% | 4,350 | 8% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:15 AM to 8:15 AM | 3.2 ![3](/src/mta_od_data/bullets/3.svg) 1.8 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 627 | 25% | 2,500 | 11% | 5,500 | 9% | 7,250 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 5:15 PM to 6:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 947 | 25% | 3,778 | 11% | 8,311 | 9% | 10,956 |
| Culver local | 18 Av | Ditmas Av | 8:00 AM to 9:00 AM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 748 | 30% | 2,506 | 11% | 6,606 | 8% | 8,952 |
| Culver local | Church Av | Ditmas Av | 6:00 PM to 7:00 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 746 | 30% | 2,506 | 11% | 6,606 | 8% | 8,952 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 785 | 30% | 2,640 | 11% | 6,960 | 8% | 9,432 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 980 | 30% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,236 | 25% | 5,000 | 11% | 11,000 | 9% | 14,500 |
| Jamaica local | Chauncey St | Halsey St | 10:00 PM to 11:00 PM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 521 | 30% | 1,760 | 11% | 4,640 | 8% | 6,288 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 8:00 AM to 9:00 AM | 4.6 ![J](/src/mta_od_data/bullets/J.svg) | 4.6 | 592 | 30% | 2,004 | 11% | 5,284 | 8% | 7,161 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 3:00 PM to 4:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 968 | 29% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 484 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 484 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 8:00 AM to 9:00 AM | 4.6 ![J](/src/mta_od_data/bullets/J.svg) | 4.6 | 586 | 29% | 2,004 | 11% | 5,284 | 8% | 7,161 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,363 | 29% | 4,675 | 11% | 12,325 | 8% | 16,912 |
| Jamaica local | Chauncey St | Broadway Junction | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 511 | 29% | 1,760 | 11% | 4,640 | 8% | 6,288 |
| Brighton local | Avenue U | Neck Rd | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,077 | 21% | 5,040 | 11% | 9,800 | 8% | 12,684 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 764 | 29% | 2,640 | 11% | 6,960 | 8% | 9,432 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:45 AM to 8:45 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 955 | 29% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 762 | 29% | 2,640 | 11% | 6,960 | 8% | 9,432 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:15 AM to 9:15 AM | 5.1 ![G](/src/mta_od_data/bullets/G.svg) 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 9.7 | 1,129 | 29% | 3,911 | 11% | 10,311 | 8% | 14,127 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,200 | 24% | 5,000 | 11% | 11,000 | 8% | 14,500 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 8:15 AM to 9:15 AM | 4.6 ![J](/src/mta_od_data/bullets/J.svg) | 4.6 | 575 | 29% | 2,004 | 11% | 5,284 | 8% | 7,161 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 4:00 PM to 5:00 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 893 | 29% | 3,129 | 11% | 8,249 | 8% | 11,179 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:00 AM to 6:00 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) | 3.6 | 422 | 24% | 1,778 | 11% | 3,911 | 8% | 5,156 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,176 | 24% | 5,000 | 11% | 11,000 | 8% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 462 | 28% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 8:00 AM to 9:00 AM | 4.1 ![J](/src/mta_od_data/bullets/J.svg) | 4.1 | 504 | 28% | 1,809 | 11% | 4,769 | 8% | 6,463 |
| 8 Av local | 145 St | 135 St | 9:45 AM to 10:45 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 693 | 28% | 2,489 | 11% | 6,563 | 8% | 9,052 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 3:45 PM to 4:45 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) | 7.1 | 869 | 28% | 3,129 | 11% | 8,249 | 8% | 11,179 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 6:30 AM to 7:30 AM | 4.1 ![E](/src/mta_od_data/bullets/E.svg) | 4.1 | 624 | 28% | 2,261 | 10% | 5,961 | 8% | 8,078 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 5.7 ![4](/src/mta_od_data/bullets/4.svg) | 5.7 | 652 | 23% | 2,833 | 10% | 6,233 | 8% | 8,217 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 10:30 PM to 11:30 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) 3.6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 8.6 | 1,285 | 27% | 4,706 | 10% | 12,406 | 8% | 16,812 |
| Sea Beach | Kings Hwy | Bay Pkwy | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 723 | 20% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 894 | 27% | 3,300 | 10% | 8,700 | 7% | 12,150 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 788 | 23% | 3,500 | 10% | 7,700 | 8% | 10,150 |
| Pelham local | Elder Av | Morrison Av-Soundview | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,124 | 22% | 5,000 | 10% | 11,000 | 8% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 8:00 AM to 9:00 AM | 4.6 ![J](/src/mta_od_data/bullets/J.svg) | 4.6 | 536 | 27% | 2,004 | 10% | 5,284 | 7% | 7,161 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 10:30 PM to 11:30 PM | 4.6 ![E](/src/mta_od_data/bullets/E.svg) 3.6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 9.1 | 1,336 | 27% | 5,011 | 10% | 13,211 | 7% | 17,903 |
| Culver local | Avenue I | 18 Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 728 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Canarsie | Wilson Av | Halsey St | 6:30 AM to 7:30 AM | 6.1 ![L](/src/mta_od_data/bullets/L.svg) | 6.1 | 711 | 26% | 2,689 | 10% | 7,089 | 7% | 9,607 |
| White Plains Rd local | Burke Av | Allerton Av | 7:00 AM to 8:00 AM | 5.7 ![2](/src/mta_od_data/bullets/2.svg) | 5.7 | 622 | 22% | 2,833 | 10% | 6,233 | 8% | 8,217 |
| Brighton local | Neck Rd | Avenue U | 8:15 AM to 9:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 838 | 19% | 4,320 | 10% | 8,400 | 8% | 10,872 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 8:00 AM to 9:00 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 731 | 22% | 3,333 | 10% | 7,333 | 8% | 9,667 |
| Myrtle Av | Myrtle Av | Central Av | 7:30 PM to 8:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 693 | 26% | 2,640 | 10% | 6,960 | 7% | 9,432 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 695 | 19% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 719 | 26% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:45 PM to 6:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 762 | 22% | 3,500 | 10% | 7,700 | 8% | 10,150 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 3:45 PM to 4:45 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 745 | 26% | 2,884 | 10% | 7,604 | 7% | 10,305 |
| Culver local | Bay Pkwy | Avenue I | 8:00 AM to 9:00 AM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 646 | 26% | 2,506 | 10% | 6,606 | 7% | 8,952 |
| Brighton local | Neck Rd | Sheepshead Bay | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 956 | 19% | 5,040 | 10% | 9,800 | 8% | 12,684 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 678 | 19% | 3,600 | 10% | 7,000 | 7% | 9,060 |
| Canarsie | Halsey St | Wilson Av | 11:00 PM to 12:00 AM | 8.1 ![L](/src/mta_od_data/bullets/L.svg) | 8.1 | 911 | 26% | 3,569 | 10% | 9,409 | 7% | 12,751 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 5:15 PM to 6:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 631 | 21% | 3,000 | 10% | 6,600 | 7% | 8,700 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 792 | 21% | 3,778 | 10% | 8,311 | 7% | 10,956 |
| Culver local | Ditmas Av | 18 Av | 6:00 PM to 7:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 690 | 25% | 2,750 | 10% | 7,250 | 7% | 9,825 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 8:00 AM to 9:00 AM | 5.1 ![J](/src/mta_od_data/bullets/J.svg) | 5.1 | 561 | 25% | 2,249 | 9% | 5,929 | 7% | 8,035 |
| Culver local | Avenue N | Bay Pkwy | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 683 | 25% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| 8 Av local | 155 St | 145 St | 11:30 AM to 12:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 614 | 25% | 2,489 | 9% | 6,563 | 7% | 9,052 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:45 PM to 6:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 653 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,025 | 20% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:15 AM to 8:15 AM | 3.2 ![3](/src/mta_od_data/bullets/3.svg) 1.8 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 512 | 20% | 2,500 | 9% | 5,500 | 7% | 7,250 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 6:00 PM to 7:00 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 764 | 24% | 3,129 | 9% | 8,249 | 7% | 11,179 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 647 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 6:15 AM to 7:15 AM | 6.1 ![L](/src/mta_od_data/bullets/L.svg) | 6.1 | 655 | 24% | 2,689 | 9% | 7,089 | 7% | 9,607 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 9:15 AM to 10:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 668 | 24% | 2,750 | 9% | 7,250 | 7% | 9,825 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 1:00 PM to 2:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 644 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 643 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 6:30 PM to 7:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 637 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| Pelham local | Parkchester | St Lawrence Av | 5:15 AM to 6:15 AM | 4.1 ![6](/src/mta_od_data/bullets/6.svg) | 4.1 | 412 | 20% | 2,056 | 9% | 4,522 | 7% | 5,961 |
| Myrtle Av | Central Av | Myrtle Av | 2:00 PM to 3:00 PM | 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 6.6 | 690 | 24% | 2,884 | 9% | 7,604 | 7% | 10,305 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 7:00 AM to 8:00 AM | 6.2 ![2](/src/mta_od_data/bullets/2.svg) | 6.2 | 618 | 20% | 3,111 | 9% | 6,844 | 7% | 9,022 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 1:00 AM to 2:00 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 6.6 | 650 | 20% | 3,278 | 9% | 7,211 | 7% | 9,506 |
| Myrtle Av | Central Av | Knickerbocker Av | 7:30 PM to 8:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 624 | 24% | 2,640 | 9% | 6,960 | 7% | 9,432 |
| Culver local | Fort Hamilton Pkwy | Church Av | 6:00 PM to 7:00 PM | 7.6 ![G](/src/mta_od_data/bullets/G.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 12.6 | 1,140 | 24% | 4,828 | 9% | 12,728 | 7% | 17,475 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 9:30 AM to 10:30 AM | 7.6 ![1](/src/mta_od_data/bullets/1.svg) | 7.6 | 744 | 20% | 3,778 | 9% | 8,311 | 7% | 10,956 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 981 | 20% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:30 AM to 9:30 AM | 6.6 ![1](/src/mta_od_data/bullets/1.svg) | 6.6 | 640 | 20% | 3,278 | 9% | 7,211 | 7% | 9,506 |
| Myrtle Av | Knickerbocker Av | Central Av | 2:00 PM to 3:00 PM | 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 6.6 | 663 | 23% | 2,884 | 9% | 7,604 | 6% | 10,305 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:00 AM to 8:00 AM | 7.1 ![L](/src/mta_od_data/bullets/L.svg) | 7.1 | 720 | 23% | 3,129 | 9% | 8,249 | 6% | 11,179 |
| Brighton local | Sheepshead Bay | Neck Rd | 3:15 PM to 4:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 976 | 17% | 5,760 | 9% | 11,200 | 7% | 14,496 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 756 | 23% | 3,300 | 9% | 8,700 | 6% | 12,150 |
| Culver local | Avenue P | Avenue N | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 629 | 23% | 2,750 | 9% | 7,250 | 6% | 9,825 |
| SAS Phase 1 | 96 St | 86 St | 10:15 AM to 11:15 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 728 | 17% | 4,320 | 9% | 8,400 | 7% | 10,872 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 943 | 19% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 7:15 PM to 8:15 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 595 | 23% | 2,640 | 9% | 6,960 | 6% | 9,432 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 370 | 22% | 1,650 | 9% | 4,350 | 6% | 6,075 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 11:00 PM to 12:00 AM | 8.1 ![L](/src/mta_od_data/bullets/L.svg) | 8.1 | 796 | 22% | 3,569 | 8% | 9,409 | 6% | 12,751 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:00 PM to 5:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 558 | 19% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Queens Blvd local | 169 St | Jamaica-179 St | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 611 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Culver local | 18 Av | Avenue I | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 610 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Queens Blvd local | Jamaica-179 St | 169 St | 7:00 AM to 8:00 AM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 555 | 22% | 2,506 | 8% | 6,606 | 6% | 8,952 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 588 | 16% | 3,600 | 8% | 7,000 | 6% | 9,060 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 5:30 AM to 6:30 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) 2.4 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 544 | 18% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Culver local | Kings Hwy | Avenue P | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 596 | 22% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| White Plains Rd local | Allerton Av | Burke Av | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 678 | 18% | 3,778 | 8% | 8,311 | 6% | 10,956 |
| Culver local | Avenue I | Bay Pkwy | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 591 | 21% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 443 | 18% | 2,500 | 8% | 5,500 | 6% | 7,250 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 1:30 PM to 2:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 531 | 18% | 3,000 | 8% | 6,600 | 6% | 8,700 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 8:30 AM to 9:30 AM | 5.6 ![M](/src/mta_od_data/bullets/M.svg) | 5.6 | 518 | 21% | 2,444 | 8% | 6,444 | 6% | 8,733 |
| Pelham local | St Lawrence Av | Parkchester | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 875 | 18% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 10:30 PM to 11:30 PM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 526 | 21% | 2,506 | 8% | 6,606 | 6% | 9,225 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 11:30 AM to 12:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 514 | 21% | 2,489 | 8% | 6,563 | 6% | 9,052 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 677 | 21% | 3,300 | 8% | 8,700 | 6% | 12,150 |
| Culver local | Bay Pkwy | Avenue N | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 562 | 20% | 2,750 | 8% | 7,250 | 6% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 336 | 20% | 1,650 | 8% | 4,350 | 6% | 6,075 |
| SAS Phase 1 | 86 St | 96 St | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 862 | 15% | 5,760 | 8% | 11,200 | 6% | 14,496 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 11:00 PM to 12:00 AM | 8.2 ![L](/src/mta_od_data/bullets/L.svg) | 8.2 | 732 | 20% | 3,618 | 8% | 9,538 | 6% | 12,925 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 616 | 16% | 3,778 | 7% | 8,311 | 6% | 10,956 |
| Myrtle Av | Seneca Av | Forest Av | 6:15 PM to 7:15 PM | 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 6.6 | 556 | 19% | 2,884 | 7% | 7,604 | 5% | 10,305 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 3:30 PM to 4:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 712 | 14% | 5,040 | 7% | 9,800 | 6% | 12,684 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 558 | 16% | 3,500 | 7% | 7,700 | 5% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 8:15 AM to 9:15 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 566 | 16% | 3,556 | 7% | 7,822 | 5% | 10,311 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 805 | 14% | 5,760 | 7% | 11,200 | 6% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 7:30 AM to 8:30 AM | 4.7 ![1](/src/mta_od_data/bullets/1.svg) | 4.7 | 364 | 16% | 2,333 | 7% | 5,133 | 5% | 6,767 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:15 AM to 8:15 AM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 472 | 15% | 3,056 | 7% | 6,722 | 5% | 8,861 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 509 | 19% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Dyre Av | E 180 St | Morris Park | 4:45 PM to 5:45 PM | 5.6 ![5](/src/mta_od_data/bullets/5.svg) | 5.6 | 428 | 15% | 2,778 | 7% | 6,111 | 5% | 8,056 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 305 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 1:00 PM to 2:00 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) | 7.4 | 571 | 15% | 3,722 | 7% | 8,189 | 5% | 10,794 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 300 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Canarsie | Atlantic Av | Broadway Junction | 6:30 AM to 7:30 AM | 6.7 ![L](/src/mta_od_data/bullets/L.svg) | 6.7 | 528 | 18% | 2,933 | 7% | 7,733 | 5% | 10,480 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:15 AM to 8:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 498 | 15% | 3,333 | 7% | 7,333 | 5% | 9,667 |
| Culver local | Avenue N | Avenue P | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 488 | 18% | 2,750 | 7% | 7,250 | 5% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:15 PM to 6:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 292 | 18% | 1,650 | 7% | 4,350 | 5% | 6,075 |
| Sea Beach | Avenue U | Kings Hwy | 9:00 AM to 10:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 463 | 13% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 457 | 13% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 3:15 PM to 4:15 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 425 | 17% | 2,506 | 6% | 6,606 | 5% | 8,952 |
| Canarsie | Sutter Av | Atlantic Av | 5:45 AM to 6:45 AM | 5.1 ![L](/src/mta_od_data/bullets/L.svg) | 5.1 | 378 | 17% | 2,249 | 6% | 5,929 | 5% | 8,035 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 446 | 12% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| Myrtle Av | Forest Av | Seneca Av | 8:15 AM to 9:15 AM | 5.7 ![M](/src/mta_od_data/bullets/M.svg) | 5.7 | 419 | 17% | 2,493 | 6% | 6,573 | 5% | 8,908 |
| Dyre Av | Morris Park | E 180 St | 6:30 AM to 7:30 AM | 4.7 ![5](/src/mta_od_data/bullets/5.svg) | 4.7 | 317 | 14% | 2,333 | 6% | 5,133 | 5% | 6,767 |
| Canarsie | Broadway Junction | Atlantic Av | 7:15 AM to 8:15 AM | 5.7 ![L](/src/mta_od_data/bullets/L.svg) | 5.7 | 398 | 16% | 2,493 | 6% | 6,573 | 4% | 8,908 |
| Sea Beach | Avenue U | 86 St | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 414 | 11% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 5:15 PM to 6:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 390 | 13% | 3,000 | 6% | 6,600 | 4% | 8,700 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 255 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| Canarsie | Livonia Av | Sutter Av | 6:00 AM to 7:00 AM | 5.1 ![L](/src/mta_od_data/bullets/L.svg) | 5.1 | 347 | 15% | 2,249 | 6% | 5,929 | 4% | 8,035 |
| Canarsie | Atlantic Av | Sutter Av | 7:15 AM to 8:15 AM | 5.7 ![L](/src/mta_od_data/bullets/L.svg) | 5.7 | 383 | 15% | 2,493 | 6% | 6,573 | 4% | 8,908 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 7:15 AM to 8:15 AM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) | 6.7 | 423 | 13% | 3,333 | 6% | 7,333 | 4% | 9,667 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:00 AM to 8:00 AM | 2.8 ![3](/src/mta_od_data/bullets/3.svg) 1.8 ![4](/src/mta_od_data/bullets/4.svg) | 4.6 | 287 | 13% | 2,278 | 6% | 5,011 | 4% | 6,606 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 3:15 PM to 4:15 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 460 | 15% | 3,056 | 6% | 8,056 | 4% | 10,917 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:30 PM to 6:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 413 | 15% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| Culver local | Avenue P | Kings Hwy | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 411 | 15% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 246 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:00 PM to 5:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 469 | 12% | 3,778 | 6% | 8,311 | 4% | 10,956 |
| Dyre Av | Morris Park | Pelham Pkwy | 4:45 PM to 5:45 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 372 | 12% | 3,000 | 6% | 6,600 | 4% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 244 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 1:15 PM to 2:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 243 | 15% | 1,650 | 6% | 4,350 | 4% | 6,075 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 8:30 AM to 9:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 388 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 387 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| Canarsie | Sutter Av | Livonia Av | 7:15 AM to 8:15 AM | 5.7 ![L](/src/mta_od_data/bullets/L.svg) | 5.7 | 362 | 15% | 2,493 | 6% | 6,573 | 4% | 8,908 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 8:00 AM to 9:00 AM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 368 | 12% | 3,056 | 5% | 6,722 | 4% | 8,861 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 3:30 PM to 4:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 535 | 11% | 5,040 | 5% | 9,800 | 4% | 12,684 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 8:15 AM to 9:15 AM | 6.6 ![6](/src/mta_od_data/bullets/6.svg) | 6.6 | 390 | 12% | 3,278 | 5% | 7,211 | 4% | 9,506 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 11:15 AM to 12:15 PM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 450 | 10% | 4,320 | 5% | 8,400 | 4% | 10,872 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 384 | 14% | 2,750 | 5% | 7,250 | 4% | 9,825 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 4:15 PM to 5:15 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 407 | 12% | 3,500 | 5% | 7,700 | 4% | 10,150 |
| Dyre Av | Pelham Pkwy | Morris Park | 6:30 AM to 7:30 AM | 4.7 ![5](/src/mta_od_data/bullets/5.svg) | 4.7 | 269 | 12% | 2,333 | 5% | 5,133 | 4% | 6,767 |
| Canarsie | New Lots Av | Livonia Av | 6:00 AM to 7:00 AM | 5.7 ![L](/src/mta_od_data/bullets/L.svg) | 5.7 | 333 | 13% | 2,493 | 5% | 6,573 | 4% | 8,908 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 553 | 11% | 5,000 | 5% | 11,000 | 4% | 14,500 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 3:45 PM to 4:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 348 | 10% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 7:00 PM to 8:00 PM | 4.6 ![E](/src/mta_od_data/bullets/E.svg) | 4.6 | 328 | 13% | 2,506 | 5% | 6,606 | 4% | 8,952 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 11:15 AM to 12:15 PM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 415 | 10% | 4,320 | 5% | 8,400 | 4% | 10,872 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 3:30 PM to 4:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 482 | 10% | 5,040 | 5% | 9,800 | 4% | 12,684 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 5:00 PM to 6:00 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 407 | 11% | 3,778 | 5% | 8,311 | 4% | 10,956 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 7:30 AM to 8:30 AM | 4.7 ![1](/src/mta_od_data/bullets/1.svg) | 4.7 | 250 | 11% | 2,333 | 5% | 5,133 | 4% | 6,767 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 408 | 12% | 3,300 | 5% | 8,700 | 3% | 12,150 |
| Canarsie | Livonia Av | New Lots Av | 7:15 AM to 8:15 AM | 5.1 ![L](/src/mta_od_data/bullets/L.svg) | 5.1 | 276 | 12% | 2,249 | 5% | 5,929 | 3% | 8,035 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 201 | 12% | 1,650 | 5% | 4,350 | 3% | 6,075 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 3:30 PM to 4:30 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 253 | 10% | 2,500 | 5% | 5,500 | 3% | 7,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 7:15 AM to 8:15 AM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) | 6.1 | 307 | 10% | 3,056 | 5% | 6,722 | 3% | 8,861 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 6:15 PM to 7:15 PM | 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 6.6 | 341 | 12% | 2,884 | 4% | 7,604 | 3% | 10,305 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 6:15 PM to 7:15 PM | 4.6 ![F](/src/mta_od_data/bullets/F.svg) | 4.6 | 295 | 12% | 2,506 | 4% | 6,606 | 3% | 8,952 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 192 | 12% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 6:30 AM to 7:30 AM | 4.7 ![5](/src/mta_od_data/bullets/5.svg) | 4.7 | 226 | 10% | 2,333 | 4% | 5,133 | 3% | 6,767 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 382 | 12% | 3,300 | 4% | 8,700 | 3% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 1:30 PM to 2:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 191 | 12% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 190 | 12% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 8:15 AM to 9:15 AM | 5.6 ![M](/src/mta_od_data/bullets/M.svg) | 5.6 | 272 | 11% | 2,444 | 4% | 6,444 | 3% | 8,733 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:00 PM to 6:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 182 | 11% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 5:15 PM to 6:15 PM | 5.9 ![3](/src/mta_od_data/bullets/3.svg) | 5.9 | 271 | 9% | 2,944 | 4% | 6,478 | 3% | 8,539 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 8:15 AM to 9:15 AM | 6.6 ![6](/src/mta_od_data/bullets/6.svg) | 6.6 | 298 | 9% | 3,278 | 4% | 7,211 | 3% | 9,506 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 8:15 AM to 9:15 AM | 7.1 ![1](/src/mta_od_data/bullets/1.svg) | 7.1 | 322 | 9% | 3,556 | 4% | 7,822 | 3% | 10,311 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 6:45 AM to 7:45 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 89 | 11% | 825 | 4% | 2,175 | 3% | 3,038 |
| Canarsie | East 105 St | New Lots Av | 6:00 AM to 7:00 AM | 5.7 ![L](/src/mta_od_data/bullets/L.svg) | 5.7 | 267 | 11% | 2,493 | 4% | 6,573 | 3% | 8,908 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 1:15 PM to 2:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 261 | 9% | 3,000 | 4% | 6,600 | 3% | 8,700 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 326 | 9% | 3,778 | 4% | 8,311 | 3% | 10,956 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 437 | 8% | 5,760 | 4% | 11,200 | 3% | 14,496 |
| Sea Beach | 86 St | Avenue U | 3:15 PM to 4:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 273 | 8% | 3,600 | 4% | 7,000 | 3% | 9,060 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 3:00 PM to 4:00 PM | 4.4 ![F](/src/mta_od_data/bullets/F.svg) | 4.4 | 250 | 10% | 2,444 | 4% | 6,444 | 3% | 8,733 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 9:00 AM to 10:00 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 213 | 9% | 2,500 | 4% | 5,500 | 3% | 7,250 |
| Canarsie | New Lots Av | East 105 St | 7:00 AM to 8:00 AM | 5.1 ![L](/src/mta_od_data/bullets/L.svg) | 5.1 | 229 | 10% | 2,249 | 4% | 5,929 | 3% | 8,035 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:00 PM to 6:00 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 255 | 9% | 3,000 | 4% | 6,600 | 3% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 167 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 421 | 8% | 5,000 | 4% | 11,000 | 3% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 3:15 PM to 4:15 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 166 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 3:30 PM to 4:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 158 | 10% | 1,650 | 4% | 4,350 | 3% | 6,075 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 6:00 PM to 7:00 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 292 | 10% | 3,056 | 4% | 8,056 | 3% | 10,917 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 352 | 7% | 5,040 | 4% | 9,800 | 3% | 12,684 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 8:00 AM to 9:00 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 278 | 8% | 3,556 | 4% | 7,822 | 3% | 10,311 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:45 AM to 8:45 AM | 5.6 ![J](/src/mta_od_data/bullets/J.svg) | 5.6 | 226 | 9% | 2,444 | 4% | 6,444 | 3% | 8,733 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 5:45 AM to 6:45 AM | 4.7 ![L](/src/mta_od_data/bullets/L.svg) | 4.7 | 190 | 9% | 2,053 | 4% | 5,413 | 3% | 7,336 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 3:30 PM to 4:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 253 | 9% | 2,750 | 3% | 7,250 | 3% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 8:45 AM to 9:45 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 239 | 7% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 372 | 7% | 5,000 | 3% | 11,000 | 3% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 234 | 7% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 4:00 PM to 5:00 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 85 | 9% | 978 | 3% | 2,578 | 2% | 3,600 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 230 | 6% | 3,600 | 3% | 7,000 | 3% | 9,060 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 237 | 9% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 139 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 223 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 7:30 AM to 8:30 AM | 6.1 ![L](/src/mta_od_data/bullets/L.svg) | 6.1 | 221 | 8% | 2,689 | 3% | 7,089 | 2% | 9,607 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 6:00 PM to 7:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 225 | 8% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 7:30 AM to 8:30 AM | 4.7 ![1](/src/mta_od_data/bullets/1.svg) | 4.7 | 158 | 7% | 2,333 | 3% | 5,133 | 2% | 6,767 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 213 | 6% | 3,600 | 3% | 7,000 | 2% | 9,060 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:15 AM to 8:15 AM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) | 6.1 | 203 | 7% | 3,056 | 3% | 6,722 | 2% | 8,861 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 131 | 8% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Dyre Av | Gun Hill Rd | Baychester Av | 4:15 PM to 5:15 PM | 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 6.6 | 205 | 6% | 3,278 | 3% | 7,211 | 2% | 9,506 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 6:30 PM to 7:30 PM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 155 | 6% | 2,500 | 3% | 5,500 | 2% | 7,250 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:15 PM to 6:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 183 | 6% | 3,000 | 3% | 6,600 | 2% | 8,700 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:00 AM to 8:00 AM | 2.8 ![3](/src/mta_od_data/bullets/3.svg) 1.8 ![4](/src/mta_od_data/bullets/4.svg) | 4.6 | 137 | 6% | 2,278 | 3% | 5,011 | 2% | 6,606 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 3:00 PM to 4:00 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 119 | 7% | 1,650 | 3% | 4,350 | 2% | 6,075 |
| Dyre Av | Baychester Av | Gun Hill Rd | 6:30 AM to 7:30 AM | 4.1 ![5](/src/mta_od_data/bullets/5.svg) | 4.1 | 123 | 6% | 2,056 | 3% | 4,522 | 2% | 5,961 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 197 | 7% | 2,750 | 3% | 7,250 | 2% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 8:15 AM to 9:15 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 211 | 6% | 3,556 | 3% | 7,822 | 2% | 10,311 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 219 | 6% | 3,778 | 3% | 8,311 | 2% | 10,956 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 114 | 6% | 2,000 | 3% | 4,400 | 2% | 5,800 |
| Nassau St | Broad St | Fulton St | 6:30 PM to 7:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 179 | 7% | 2,640 | 3% | 6,960 | 2% | 9,432 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 222 | 6% | 4,000 | 3% | 8,800 | 2% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 2:45 PM to 3:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 181 | 7% | 2,750 | 2% | 7,250 | 2% | 9,825 |
| Nassau St | Fulton St | Broad St | 2:45 PM to 3:45 PM | 6.6 ![J](/src/mta_od_data/bullets/J.svg) | 6.6 | 188 | 7% | 2,884 | 2% | 7,604 | 2% | 10,305 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 3:15 PM to 4:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 166 | 5% | 3,600 | 2% | 7,000 | 2% | 9,060 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 7:00 AM to 8:00 AM | 4.6 ![6](/src/mta_od_data/bullets/6.svg) | 4.6 | 111 | 5% | 2,278 | 2% | 5,011 | 2% | 6,606 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 8:15 AM to 9:15 AM | 7.1 ![6](/src/mta_od_data/bullets/6.svg) | 7.1 | 173 | 5% | 3,556 | 2% | 7,822 | 2% | 10,311 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 8:30 AM to 9:30 AM | 5 ![3](/src/mta_od_data/bullets/3.svg) | 5.0 | 120 | 5% | 2,500 | 2% | 5,500 | 2% | 7,250 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 11:15 AM to 12:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 229 | 5% | 5,000 | 2% | 11,000 | 2% | 14,500 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 3:15 PM to 4:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 53 | 5% | 978 | 2% | 2,578 | 1% | 3,600 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 1:15 PM to 2:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 172 | 4% | 4,320 | 2% | 8,400 | 2% | 10,872 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:45 PM to 6:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 134 | 4% | 3,000 | 2% | 6,600 | 2% | 8,700 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:15 AM to 8:15 AM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) | 6.1 | 134 | 4% | 3,056 | 2% | 6,722 | 2% | 8,861 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 139 | 5% | 2,750 | 2% | 7,250 | 1% | 9,825 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 4:15 PM to 5:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 47 | 5% | 978 | 2% | 2,578 | 1% | 3,600 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 3:45 PM to 4:45 PM | 5.4 ![5](/src/mta_od_data/bullets/5.svg) | 5.4 | 100 | 4% | 2,722 | 2% | 5,989 | 1% | 7,894 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 6:30 AM to 7:30 AM | 4.1 ![5](/src/mta_od_data/bullets/5.svg) | 4.1 | 74 | 4% | 2,056 | 2% | 4,522 | 1% | 5,961 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 6:00 AM to 7:00 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 53 | 4% | 1,500 | 2% | 3,300 | 1% | 4,350 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 3:15 PM to 4:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 41 | 4% | 978 | 2% | 2,578 | 1% | 3,600 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 4:15 PM to 5:15 PM | 7.6 ![M](/src/mta_od_data/bullets/M.svg) | 7.6 | 135 | 4% | 3,324 | 2% | 8,764 | 1% | 11,877 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 7:00 AM to 8:00 AM | 4.6 ![6](/src/mta_od_data/bullets/6.svg) | 4.6 | 77 | 3% | 2,278 | 2% | 5,011 | 1% | 6,606 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 1:30 PM to 2:30 PM | 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 7.1 | 117 | 4% | 3,129 | 1% | 8,249 | 1% | 11,179 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 4:15 PM to 5:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 35 | 4% | 978 | 1% | 2,578 | 1% | 3,600 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 8:00 AM to 9:00 AM | 6.6 ![6](/src/mta_od_data/bullets/6.svg) | 6.6 | 96 | 3% | 3,278 | 1% | 7,211 | 1% | 9,506 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 3:15 PM to 4:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 34 | 3% | 978 | 1% | 2,578 | 1% | 3,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 4:15 PM to 5:15 PM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.6 | 27 | 3% | 978 | 1% | 2,578 | 1% | 3,600 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) | 53% | 34% | 140% | 90% | 39% | 25% | 52% | 32% |
| ![E](/src/mta_od_data/bullets/E.svg) | 5:15 PM to 6:15 PM | ![E](/src/mta_od_data/bullets/E.svg) | 43% | 34% | 114% | 89% | 32% | 25% | 37% | 28% |
| ![C](/src/mta_od_data/bullets/C.svg) | 4:45 PM to 5:45 PM | ![C](/src/mta_od_data/bullets/C.svg) | 39% | 26% | 102% | 68% | 28% | 19% | 36% | 24% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:00 PM to 6:00 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 37% | 28% | 72% | 55% | 29% | 22% | 33% | 24% |
| ![1](/src/mta_od_data/bullets/1.svg) | 4:30 PM to 5:30 PM | ![1](/src/mta_od_data/bullets/1.svg) | 34% | 26% | 75% | 57% | 26% | 20% | 32% | 23% |
| ![7](/src/mta_od_data/bullets/7.svg) | 4:45 PM to 5:45 PM | ![7](/src/mta_od_data/bullets/7.svg) | 34% | 29% | 75% | 64% | 26% | 22% | 29% | 24% |
| ![4](/src/mta_od_data/bullets/4.svg) | 3:45 PM to 4:45 PM | ![4](/src/mta_od_data/bullets/4.svg) | 32% | 25% | 71% | 54% | 25% | 19% | 32% | 24% |
| ![N](/src/mta_od_data/bullets/N.svg) | 4:15 PM to 5:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 32% | 26% | 63% | 51% | 25% | 20% | 32% | 25% |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:30 PM to 6:30 PM | ![L](/src/mta_od_data/bullets/L.svg) | 32% | 19% | 83% | 51% | 23% | 14% | 27% | 16% |
| ![2](/src/mta_od_data/bullets/2.svg) | 4:45 PM to 5:45 PM | ![2](/src/mta_od_data/bullets/2.svg) | 31% | 22% | 69% | 48% | 24% | 17% | 30% | 22% |
| ![A](/src/mta_od_data/bullets/A.svg) | 4:15 PM to 5:15 PM | ![A](/src/mta_od_data/bullets/A.svg) | 31% | 23% | 81% | 61% | 22% | 17% | 28% | 21% |
| ![D](/src/mta_od_data/bullets/D.svg) | 4:30 PM to 5:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 29% | 22% | 57% | 43% | 23% | 17% | 29% | 21% |
| ![3](/src/mta_od_data/bullets/3.svg) | 4:00 PM to 5:00 PM | ![3](/src/mta_od_data/bullets/3.svg) | 29% | 20% | 64% | 44% | 22% | 15% | 28% | 18% |
| ![6](/src/mta_od_data/bullets/6.svg) | 4:15 PM to 5:15 PM | ![6](/src/mta_od_data/bullets/6.svg) | 29% | 19% | 64% | 42% | 22% | 15% | 29% | 17% |
| ![R](/src/mta_od_data/bullets/R.svg) | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) | 29% | 23% | 75% | 59% | 21% | 17% | 27% | 22% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12:00 PM to 1:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 27% | 23% | 58% | 50% | 20% | 17% | 24% | 19% |
| ![G](/src/mta_od_data/bullets/G.svg) | 4:30 PM to 5:30 PM | ![G](/src/mta_od_data/bullets/G.svg) | 27% | 22% | 70% | 57% | 19% | 15% | 27% | 21% |
| ![5](/src/mta_od_data/bullets/5.svg) | 4:00 PM to 5:00 PM | ![5](/src/mta_od_data/bullets/5.svg) | 23% | 16% | 50% | 35% | 17% | 12% | 23% | 15% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 4:30 PM to 5:30 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 19% | 16% | 37% | 31% | 15% | 12% | 17% | 14% |
| ![J](/src/mta_od_data/bullets/J.svg) | 5:45 PM to 6:45 PM | ![J](/src/mta_od_data/bullets/J.svg) | 18% | 14% | 47% | 36% | 13% | 10% | 16% | 13% |
| ![M](/src/mta_od_data/bullets/M.svg) | 5:15 PM to 6:15 PM | ![M](/src/mta_od_data/bullets/M.svg) | 10% | 8% | 27% | 20% | 7% | 6% | 9% | 7% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3:15 PM to 4:15 PM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4% | 2% | 9% | 7% | 3% | 2% | 3% | 2% |
| **All, each in its peak hour** | | | 34% | 23% | 80% | 54% | 25% | 17% | 32% | 21% |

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
| 6 Av local | 5:00 PM to 6:00 PM | ![F](/src/mta_od_data/bullets/F.svg) | 77% | 74% | 203% | 196% | 57% | 55% | 74% | 71% |
| 53 St | 4:45 PM to 5:45 PM | ![E](/src/mta_od_data/bullets/E.svg) | 59% | 58% | 156% | 154% | 44% | 43% | 51% | 47% |
| 63 St | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 57% | 50% | 147% | 125% | 43% | 37% | 50% | 44% |
| 6 Av, other tracks | 4:15 PM to 5:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) | 56% | 51% | 142% | 125% | 42% | 38% | 57% | 51% |
| Queens Blvd, other tracks | 9:15 AM to 10:15 AM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) | 52% | 39% | 138% | 102% | 39% | 29% | 44% | 25% |
| Broadway express | 5:45 PM to 6:45 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 48% | 45% | 94% | 87% | 37% | 35% | 43% | 39% |
| 6 Av express | 4:30 PM to 5:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 48% | 44% | 92% | 86% | 37% | 34% | 45% | 43% |
| Broadway-7 Av express | 5:00 PM to 6:00 PM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 42% | 39% | 93% | 86% | 32% | 30% | 43% | 39% |
| Broadway-7 Av local | 4:30 PM to 5:30 PM | ![1](/src/mta_od_data/bullets/1.svg) | 41% | 36% | 89% | 80% | 31% | 27% | 39% | 33% |
| Queens Blvd express | 5:15 PM to 6:15 PM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 40% | 37% | 105% | 98% | 29% | 28% | 35% | 31% |
| Lexington Av express | 3:45 PM to 4:45 PM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 37% | 32% | 82% | 71% | 28% | 25% | 37% | 32% |
| Broadway local | 5:30 PM to 6:30 PM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) | 37% | 32% | 84% | 75% | 28% | 24% | 35% | 30% |
| Manhattan Bridge | 5:00 PM to 6:00 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) | 37% | 35% | 72% | 68% | 28% | 27% | 32% | 28% |
| 8 Av local | 4:15 PM to 5:15 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 37% | 28% | 97% | 73% | 27% | 20% | 38% | 27% |
| Brighton, other tracks | 6:15 PM to 7:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 35% | 22% | 68% | 43% | 27% | 17% | 30% | 18% |
| Lexington Av local | 4:00 PM to 5:00 PM | ![6](/src/mta_od_data/bullets/6.svg) | 35% | 28% | 76% | 62% | 26% | 21% | 35% | 27% |
| Flushing, other tracks | 4:45 PM to 5:45 PM | ![7](/src/mta_od_data/bullets/7.svg) | 35% | 29% | 76% | 65% | 26% | 22% | 29% | 24% |
| Broadway, other tracks | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) | 34% | 28% | 75% | 63% | 26% | 21% | 30% | 25% |
| 8 Av, other tracks | 4:15 PM to 5:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 34% | 25% | 89% | 65% | 24% | 18% | 29% | 22% |
| Flushing local | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) | 33% | 28% | 73% | 63% | 25% | 22% | 28% | 24% |
| 4 Av express | 9:15 AM to 10:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 33% | 32% | 64% | 63% | 25% | 25% | 28% | 20% |
| Astoria | 5:15 PM to 6:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 33% | 28% | 63% | 54% | 25% | 22% | 29% | 24% |
| 8 Av express | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 32% | 31% | 78% | 76% | 24% | 23% | 32% | 29% |
| Canarsie | 5:30 PM to 6:30 PM | ![L](/src/mta_od_data/bullets/L.svg) | 32% | 19% | 83% | 51% | 23% | 14% | 27% | 16% |
| 4 Av local | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) | 31% | 29% | 81% | 76% | 23% | 21% | 27% | 24% |
| Crosstown | 5:00 PM to 6:00 PM | ![G](/src/mta_od_data/bullets/G.svg) | 29% | 28% | 77% | 73% | 21% | 20% | 29% | 27% |
| Queens Blvd local | 10:15 PM to 11:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) | 28% | 22% | 75% | 59% | 21% | 16% | 25% | 16% |
| Fulton St express | 4:30 PM to 5:30 PM | ![A](/src/mta_od_data/bullets/A.svg) | 28% | 26% | 75% | 69% | 20% | 19% | 25% | 22% |
| Fulton St local | 11:15 PM to 12:15 AM | ![A](/src/mta_od_data/bullets/A.svg) | 28% | 23% | 74% | 59% | 20% | 16% | 24% | 16% |
| Lexington Av, other tracks | 4:00 PM to 5:00 PM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 28% | 22% | 61% | 49% | 21% | 17% | 27% | 22% |
| SAS Phase 1 | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 28% | 22% | 54% | 42% | 22% | 17% | 27% | 21% |
| 42 St Shuttle | 12:00 PM to 1:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 27% | 23% | 58% | 50% | 20% | 17% | 24% | 19% |
| Broadway-7 Av, other tracks | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 27% | 20% | 58% | 43% | 20% | 15% | 25% | 18% |
| Fulton St, other tracks | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 26% | 18% | 68% | 46% | 18% | 13% | 23% | 15% |
| Concourse local | 5:00 PM to 6:00 PM | ![D](/src/mta_od_data/bullets/D.svg) | 25% | 21% | 48% | 40% | 19% | 16% | 21% | 17% |
| Lenox Av | 2:15 PM to 3:15 PM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 25% | 19% | 55% | 42% | 19% | 14% | 22% | 17% |
| Jerome Av local | 4:30 PM to 5:30 PM | ![4](/src/mta_od_data/bullets/4.svg) | 24% | 18% | 53% | 39% | 18% | 13% | 20% | 15% |
| Eastern Pkwy local | 4:30 PM to 5:30 PM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 23% | 21% | 50% | 46% | 17% | 16% | 20% | 18% |
| Eastern Pkwy, other tracks | 5:15 PM to 6:15 PM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 23% | 18% | 50% | 40% | 17% | 14% | 21% | 16% |
| West End | 9:00 AM to 10:00 AM | ![D](/src/mta_od_data/bullets/D.svg) | 22% | 16% | 44% | 31% | 17% | 12% | 19% | 10% |
| Brighton local | 6:15 PM to 7:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 22% | 19% | 43% | 37% | 17% | 15% | 19% | 15% |
| Sea Beach | 5:30 PM to 6:30 PM | ![N](/src/mta_od_data/bullets/N.svg) | 22% | 16% | 43% | 31% | 17% | 12% | 18% | 12% |
| Nassau St | 5:30 PM to 6:30 PM | ![J](/src/mta_od_data/bullets/J.svg) | 22% | 16% | 57% | 43% | 16% | 12% | 19% | 14% |
| Culver local | 1:15 PM to 2:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 21% | 14% | 55% | 37% | 15% | 10% | 18% | 12% |
| 4 Av, other tracks | 5:15 PM to 6:15 PM | ![R](/src/mta_od_data/bullets/R.svg) | 20% | 15% | 53% | 39% | 15% | 11% | 18% | 13% |
| Eastern Pkwy express | 1:00 PM to 2:00 PM | ![4](/src/mta_od_data/bullets/4.svg) | 20% | 18% | 44% | 39% | 15% | 13% | 16% | 13% |
| White Plains Rd, other tracks | 4:45 PM to 5:45 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 20% | 11% | 43% | 24% | 15% | 8% | 17% | 10% |
| Franklin Av Shuttle | 4:30 PM to 5:30 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 19% | 16% | 37% | 31% | 15% | 12% | 17% | 14% |
| Nostrand Av | 6:15 PM to 7:15 PM | ![2](/src/mta_od_data/bullets/2.svg) | 19% | 16% | 42% | 35% | 14% | 12% | 16% | 13% |
| White Plains Rd local | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 17% | 15% | 37% | 34% | 13% | 12% | 15% | 13% |
| Jamaica, other tracks | 5:15 PM to 6:15 PM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) | 15% | 12% | 40% | 32% | 11% | 9% | 14% | 12% |
| Jamaica local | 6:15 PM to 7:15 PM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) | 15% | 13% | 39% | 34% | 11% | 9% | 13% | 11% |
| Pelham, other tracks | 4:45 PM to 5:45 PM | ![6](/src/mta_od_data/bullets/6.svg) | 14% | 6% | 31% | 14% | 11% | 5% | 11% | 5% |
| Pelham local | 4:30 PM to 5:30 PM | ![6](/src/mta_od_data/bullets/6.svg) | 14% | 12% | 30% | 27% | 10% | 9% | 11% | 9% |
| Culver, other tracks | 4:45 PM to 5:45 PM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 13% | 10% | 36% | 25% | 10% | 7% | 14% | 9% |
| Rockaway | 3:15 PM to 4:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 9% | 6% | 25% | 16% | 7% | 4% | 8% | 6% |
| Myrtle Av | 6:15 PM to 7:15 PM | ![M](/src/mta_od_data/bullets/M.svg) | 8% | 7% | 21% | 18% | 6% | 5% | 8% | 6% |
| Dyre Av | 4:15 PM to 5:15 PM | ![5](/src/mta_od_data/bullets/5.svg) | 5% | 4% | 12% | 9% | 4% | 3% | 5% | 4% |
| Concourse, other tracks | 4:45 PM to 5:45 PM | ![D](/src/mta_od_data/bullets/D.svg) | 3% | 3% | 7% | 6% | 3% | 2% | 3% | 3% |
| **All, each in its peak hour** | | | 34% | 24% | 80% | 55% | 26% | 18% | 32% | 21% |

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
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5.6 ![N](/src/mta_od_data/bullets/N.svg) | 11.6 | 5,603 | 67% | 8,320 | 35% | 16,178 | 27% | 20,939 |
| Canarsie | Bedford Av | 1 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,255 | 80% | 6,600 | 30% | 17,400 | 22% | 23,580 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,092 | 185% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,015 | 91% | 5,500 | 41% | 12,100 | 31% | 15,950 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,840 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,838 | 140% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6.6 ![5](/src/mta_od_data/bullets/5.svg) | 14.6 | 3,457 | 47% | 7,278 | 22% | 16,011 | 16% | 21,106 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 12:45 PM to 1:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,285 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 12:45 PM to 1:45 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 2,419 | 39% | 6,258 | 15% | 16,498 | 11% | 22,357 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 2:15 PM to 3:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,199 | 55% | 4,000 | 25% | 8,800 | 19% | 11,600 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,048 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,965 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 1:15 PM to 2:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,833 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 8:45 AM to 9:45 AM | 7.6 ![6](/src/mta_od_data/bullets/6.svg) | 7.6 | 1,284 | 34% | 3,778 | 15% | 8,311 | 12% | 10,956 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 939 | 34% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 889 | 18% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| **All, in its busiest hour** | | | 1:15 PM to 2:15 PM | | 163.2 | 54,475 | 62% | 88,074 | 27% | 202,641 | 20% | 269,834 |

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
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,092 | 185% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,838 | 140% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9.6 ![7](/src/mta_od_data/bullets/7.svg) | 9.6 | 4,937 | 94% | 5,256 | 43% | 11,562 | 32% | 15,241 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5.6 ![N](/src/mta_od_data/bullets/N.svg) | 11.6 | 5,603 | 67% | 8,320 | 35% | 16,178 | 27% | 20,939 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 5:00 AM to 6:00 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,121 | 75% | 1,500 | 34% | 3,300 | 26% | 4,350 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,840 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| Canarsie | Bedford Av | 1 Av | 10:00 AM to 11:00 AM | 12.1 ![L](/src/mta_od_data/bullets/L.svg) | 12.1 | 4,426 | 83% | 5,329 | 32% | 14,049 | 23% | 19,039 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:15 AM to 8:15 AM | 5.7 ![2](/src/mta_od_data/bullets/2.svg) | 5.7 | 1,915 | 68% | 2,833 | 31% | 6,233 | 23% | 8,217 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,048 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,965 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 2:30 PM to 3:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,239 | 48% | 6,778 | 22% | 14,911 | 16% | 19,656 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 1:45 PM to 2:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,635 | 47% | 3,500 | 21% | 7,700 | 16% | 10,150 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 5:15 AM to 6:15 AM | 3.6 ![6](/src/mta_od_data/bullets/6.svg) | 3.6 | 688 | 39% | 1,778 | 18% | 3,911 | 13% | 5,156 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 1:30 PM to 2:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 2,403 | 40% | 6,013 | 15% | 15,853 | 11% | 21,484 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 939 | 34% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 8:30 AM to 9:30 AM | 6.6 ![1](/src/mta_od_data/bullets/1.svg) | 6.6 | 640 | 20% | 3,278 | 9% | 7,211 | 7% | 9,506 |
| **All, in its busiest hour** | | | 9:15 AM to 10:15 AM | | 148.1 | 51,097 | 64% | 80,443 | 28% | 185,196 | 21% | 246,677 |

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
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,021 | 75% | 9,360 | 39% | 18,200 | 30% | 23,556 |
| Canarsie | 1 Av | Bedford Av | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,722 | 102% | 6,600 | 39% | 17,400 | 29% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:45 PM to 5:45 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,165 | 82% | 7,517 | 37% | 16,537 | 28% | 21,798 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,804 | 100% | 5,789 | 38% | 15,263 | 27% | 21,202 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,855 | 177% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:00 PM to 5:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,717 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,698 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,599 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:45 PM to 6:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 14.1 | 2,800 | 45% | 6,209 | 17% | 16,369 | 13% | 22,183 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 2,288 | 58% | 3,920 | 30% | 7,622 | 23% | 9,865 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:30 PM to 5:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) | 7.6 | 2,228 | 59% | 3,778 | 27% | 8,311 | 20% | 10,956 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:30 PM to 5:30 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 2,220 | 57% | 3,920 | 29% | 7,622 | 23% | 9,865 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 7.6 ![4](/src/mta_od_data/bullets/4.svg) | 7.6 | 2,078 | 55% | 3,778 | 25% | 8,311 | 19% | 10,956 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,932 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,120 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 943 | 19% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 170.7 | 65,825 | 72% | 91,885 | 31% | 211,323 | 23% | 281,345 |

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
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,855 | 177% | 2,750 | 67% | 7,250 | 49% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:00 PM to 11:00 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,718 | 121% | 3,911 | 55% | 8,604 | 42% | 11,342 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,599 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Canarsie | 1 Av | Bedford Av | 11:00 PM to 12:00 AM | 7.7 ![L](/src/mta_od_data/bullets/L.svg) | 7.7 | 3,551 | 105% | 3,373 | 40% | 8,893 | 29% | 12,052 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,021 | 75% | 9,360 | 39% | 18,200 | 30% | 23,556 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,804 | 100% | 5,789 | 38% | 15,263 | 27% | 21,202 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 11:15 PM to 12:15 AM | 4.6 ![2](/src/mta_od_data/bullets/2.svg) | 4.6 | 1,799 | 79% | 2,278 | 36% | 5,011 | 27% | 6,606 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,637 | 93% | 1,760 | 35% | 4,640 | 26% | 6,288 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,159 | 60% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 4.4 ![D](/src/mta_od_data/bullets/D.svg) | 4.4 | 1,859 | 58% | 3,200 | 30% | 6,222 | 23% | 8,053 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:30 PM to 7:30 PM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 1,762 | 58% | 3,056 | 26% | 6,722 | 20% | 8,861 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 6:45 PM to 7:45 PM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) 5.4 ![3](/src/mta_od_data/bullets/3.svg) | 11.6 | 3,319 | 57% | 5,778 | 26% | 12,711 | 20% | 16,756 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6.4 ![5](/src/mta_od_data/bullets/5.svg) | 13.4 | 3,615 | 54% | 6,722 | 24% | 14,789 | 19% | 19,494 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,932 | 39% | 5,000 | 18% | 11,000 | 13% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,120 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 4:45 PM to 5:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 943 | 19% | 5,000 | 9% | 11,000 | 7% | 14,500 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 168.7 | 65,372 | 72% | 90,916 | 31% | 209,150 | 23% | 278,471 |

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
| Broadway-7 Av express | 72 St | Times Sq-42 St | 1:30 PM to 2:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,430 | 95% | 6,778 | 43% | 14,911 | 33% | 19,656 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5.6 ![N](/src/mta_od_data/bullets/N.svg) | 11.6 | 5,603 | 67% | 8,320 | 35% | 16,178 | 27% | 20,939 |
| Canarsie | Bedford Av | 1 Av | 2:00 PM to 3:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 5,255 | 80% | 6,600 | 30% | 17,400 | 22% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,015 | 91% | 5,500 | 41% | 12,100 | 31% | 15,950 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:30 PM to 2:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,997 | 72% | 6,900 | 32% | 15,700 | 24% | 21,210 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,840 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,731 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Lexington Av express | 86 St | 59 St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,679 | 67% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,492 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,104 | 149% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,906 | 157% | 2,489 | 60% | 6,563 | 43% | 9,052 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,838 | 140% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,611 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 12:45 PM to 1:45 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,285 | 47% | 7,000 | 21% | 15,400 | 16% | 20,300 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 12:45 PM to 1:45 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 7.1 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 2,419 | 39% | 6,258 | 15% | 16,498 | 11% | 22,357 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,965 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 1:15 PM to 2:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,833 | 46% | 4,000 | 21% | 8,800 | 16% | 11,600 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 939 | 34% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| **All, in its busiest hour** | | | 1:15 PM to 2:15 PM | | 188.3 | 75,903 | 74% | 102,459 | 32% | 235,526 | 24% | 314,032 |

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
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,906 | 157% | 2,489 | 60% | 6,563 | 43% | 9,052 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,104 | 149% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,838 | 140% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.7 | 6,192 | 98% | 6,333 | 44% | 13,933 | 34% | 18,367 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 6:00 PM to 7:00 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 4,430 | 97% | 4,556 | 44% | 10,022 | 34% | 13,211 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9.6 ![7](/src/mta_od_data/bullets/7.svg) | 9.6 | 4,937 | 94% | 5,256 | 43% | 11,562 | 32% | 15,241 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,492 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 9:30 AM to 10:30 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) 5.6 ![N](/src/mta_od_data/bullets/N.svg) | 11.6 | 5,603 | 67% | 8,320 | 35% | 16,178 | 27% | 20,939 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,248 | 64% | 5,040 | 33% | 9,800 | 26% | 12,684 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:30 PM to 2:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,997 | 72% | 6,900 | 32% | 15,700 | 24% | 21,210 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 1:00 PM to 2:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 4,840 | 84% | 5,789 | 32% | 15,263 | 23% | 21,202 |
| Canarsie | Bedford Av | 1 Av | 10:00 AM to 11:00 AM | 12.1 ![L](/src/mta_od_data/bullets/L.svg) | 12.1 | 4,426 | 83% | 5,329 | 32% | 14,049 | 23% | 19,039 |
| Lexington Av express | 86 St | 59 St | 2:45 PM to 3:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,426 | 68% | 6,500 | 31% | 14,300 | 23% | 18,850 |
| Manhattan Bridge: Grand St to DeKalb Av | Atlantic Av / DeKalb Av | Grand St | 9:30 AM to 10:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,965 | 55% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 2:30 PM to 3:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 3,239 | 48% | 6,778 | 22% | 14,911 | 16% | 19,656 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 1:45 PM to 2:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 1,635 | 47% | 3,500 | 21% | 7,700 | 16% | 10,150 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 1:30 PM to 2:30 PM | 7.1 ![J](/src/mta_od_data/bullets/J.svg) 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 2,403 | 40% | 6,013 | 15% | 15,853 | 11% | 21,484 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 11:15 AM to 12:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 939 | 34% | 2,750 | 13% | 7,250 | 10% | 9,825 |
| **All, in its busiest hour** | | | 1:15 PM to 2:15 PM | | 188.3 | 75,903 | 74% | 102,459 | 32% | 235,526 | 24% | 314,032 |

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
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,021 | 75% | 9,360 | 39% | 18,200 | 30% | 23,556 |
| Canarsie | 1 Av | Bedford Av | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,722 | 102% | 6,600 | 39% | 17,400 | 29% | 23,580 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:00 PM to 6:00 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,592 | 94% | 7,000 | 43% | 15,400 | 32% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:45 PM to 5:45 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,165 | 82% | 7,517 | 37% | 16,537 | 28% | 21,798 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,804 | 100% | 5,789 | 38% | 15,263 | 27% | 21,202 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 11.4 | 5,379 | 74% | 7,220 | 33% | 16,322 | 24% | 22,015 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,188 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,102 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,125 | 150% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,006 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,698 | 53% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,628 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,599 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,990 | 120% | 2,489 | 46% | 6,563 | 33% | 9,052 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:45 PM to 6:45 PM | 7.6 ![J](/src/mta_od_data/bullets/J.svg) 6.6 ![M](/src/mta_od_data/bullets/M.svg) | 14.1 | 2,800 | 45% | 6,209 | 17% | 16,369 | 13% | 22,183 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 4:30 PM to 5:30 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 2,220 | 57% | 3,920 | 29% | 7,622 | 23% | 9,865 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:00 PM to 7:00 PM | 7.6 ![4](/src/mta_od_data/bullets/4.svg) | 7.6 | 2,078 | 55% | 3,778 | 25% | 8,311 | 19% | 10,956 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,120 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 193.7 | 85,065 | 81% | 105,343 | 35% | 242,046 | 26% | 322,668 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,125 | 150% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:00 PM to 11:00 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,718 | 121% | 3,911 | 55% | 8,604 | 42% | 11,342 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,599 | 131% | 2,750 | 50% | 7,250 | 37% | 9,825 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,188 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,990 | 120% | 2,489 | 46% | 6,563 | 33% | 9,052 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,465 | 95% | 6,778 | 43% | 14,911 | 33% | 19,656 |
| Canarsie | 1 Av | Bedford Av | 11:00 PM to 12:00 AM | 7.7 ![L](/src/mta_od_data/bullets/L.svg) | 7.7 | 3,551 | 105% | 3,373 | 40% | 8,893 | 29% | 12,052 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 5 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,021 | 75% | 9,360 | 39% | 18,200 | 30% | 23,556 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 11.0 | 5,804 | 100% | 5,789 | 38% | 15,263 | 27% | 21,202 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,006 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 11:30 PM to 12:30 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,637 | 93% | 1,760 | 35% | 4,640 | 26% | 6,288 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,102 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 4.6 ![D](/src/mta_od_data/bullets/D.svg) | 10.6 | 4,983 | 76% | 6,580 | 33% | 15,078 | 24% | 20,405 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,628 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | Atlantic Av / DeKalb Av | 5:15 PM to 6:15 PM | 4.4 ![D](/src/mta_od_data/bullets/D.svg) | 4.4 | 1,859 | 58% | 3,200 | 30% | 6,222 | 23% | 8,053 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 6:30 PM to 7:30 PM | 6.1 ![4](/src/mta_od_data/bullets/4.svg) | 6.1 | 1,762 | 58% | 3,056 | 26% | 6,722 | 20% | 8,861 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 6:45 PM to 7:45 PM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) 5.4 ![3](/src/mta_od_data/bullets/3.svg) | 11.6 | 3,319 | 57% | 5,778 | 26% | 12,711 | 20% | 16,756 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,120 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 193.7 | 85,065 | 81% | 105,343 | 35% | 242,046 | 26% | 322,668 |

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
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:45 PM to 5:45 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,699 | 99% | 6,778 | 45% | 14,911 | 34% | 19,656 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,692 | 105% | 6,350 | 47% | 14,250 | 35% | 18,885 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 1:30 PM to 2:30 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,430 | 95% | 6,778 | 43% | 14,911 | 33% | 19,656 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,297 | 90% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| 8 Av local | 23 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,187 | 99% | 5,239 | 38% | 13,813 | 27% | 18,877 |
| 6 Av local | 23 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,104 | 186% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 10:30 AM to 11:30 AM | 10 ![7](/src/mta_od_data/bullets/7.svg) | 10.0 | 5,015 | 91% | 5,500 | 41% | 12,100 | 31% | 15,950 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:30 PM to 2:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,997 | 72% | 6,900 | 32% | 15,700 | 24% | 21,210 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,731 | 95% | 5,000 | 43% | 11,000 | 33% | 14,500 |
| Lexington Av express | 86 St | 59 St | 2:30 PM to 3:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,679 | 67% | 7,000 | 30% | 15,400 | 23% | 20,300 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,492 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,476 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,417 | 77% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,246 | 85% | 5,000 | 39% | 11,000 | 29% | 14,500 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,104 | 149% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,906 | 157% | 2,489 | 60% | 6,563 | 43% | 9,052 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,611 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 3:15 PM to 4:15 PM | 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 5.4 | 3,033 | 77% | 3,920 | 40% | 7,622 | 31% | 9,865 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,818 | 85% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| **All, in its busiest hour** | | | 3:30 PM to 4:30 PM | | 193.9 | 92,924 | 87% | 107,385 | 38% | 242,059 | 29% | 321,680 |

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
| 6 Av local | 23 St | 34 St-Herald Sq | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,104 | 186% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,906 | 157% | 2,489 | 60% | 6,563 | 43% | 9,052 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,104 | 149% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 9:45 AM to 10:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,739 | 136% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,692 | 105% | 6,350 | 47% | 14,250 | 35% | 18,885 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 4:00 PM to 5:00 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 5.6 ![3](/src/mta_od_data/bullets/3.svg) | 13.0 | 6,429 | 99% | 6,500 | 45% | 14,300 | 34% | 18,850 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 6.7 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.7 | 6,192 | 98% | 6,333 | 44% | 13,933 | 34% | 18,367 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 6:00 PM to 7:00 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 4,430 | 97% | 4,556 | 44% | 10,022 | 34% | 13,211 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 11:00 AM to 12:00 PM | 9.6 ![7](/src/mta_od_data/bullets/7.svg) | 9.6 | 4,937 | 94% | 5,256 | 43% | 11,562 | 32% | 15,241 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 4.6 ![D](/src/mta_od_data/bullets/D.svg) | 4.6 | 2,658 | 81% | 3,280 | 42% | 6,378 | 32% | 8,255 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 3:45 PM to 4:45 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,297 | 90% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Lexington Av local | 68 St-Hunter College | 59 St | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,492 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Lexington Av local | 28 St | 33 St | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,476 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 9.1 ![1](/src/mta_od_data/bullets/1.svg) | 9.1 | 4,022 | 88% | 4,556 | 40% | 10,022 | 30% | 13,211 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 4:15 PM to 5:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,417 | 77% | 5,760 | 39% | 11,200 | 30% | 14,496 |
| 8 Av local | 23 St | 34 St-Penn Station | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,187 | 99% | 5,239 | 38% | 13,813 | 27% | 18,877 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 10:00 AM to 11:00 AM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,993 | 79% | 6,350 | 35% | 14,250 | 26% | 18,885 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 6:00 PM to 7:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,248 | 64% | 5,040 | 33% | 9,800 | 26% | 12,684 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,818 | 85% | 3,300 | 32% | 8,700 | 23% | 12,150 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 1:30 PM to 2:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 11.0 | 4,997 | 72% | 6,900 | 32% | 15,700 | 24% | 21,210 |
| Lexington Av express | 86 St | 59 St | 2:45 PM to 3:45 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,426 | 68% | 6,500 | 31% | 14,300 | 23% | 18,850 |
| **All, in its busiest hour** | | | 3:15 PM to 4:15 PM | | 193.3 | 92,743 | 87% | 106,935 | 38% | 241,171 | 29% | 320,529 |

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
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:00 PM to 6:00 PM | 7.4 ![2](/src/mta_od_data/bullets/2.svg) 6.6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 6,592 | 94% | 7,000 | 43% | 15,400 | 32% | 20,300 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,539 | 96% | 6,778 | 44% | 14,911 | 33% | 19,656 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,375 | 91% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Broadway local | 34 St-Herald Sq | 28 St | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,263 | 89% | 7,070 | 40% | 15,650 | 30% | 20,697 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 4:45 PM to 5:45 PM | 13.7 ![7](/src/mta_od_data/bullets/7.svg) | 13.7 | 6,165 | 82% | 7,517 | 37% | 16,537 | 28% | 21,798 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 5,819 | 101% | 5,760 | 52% | 11,200 | 40% | 14,496 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,652 | 206% | 2,750 | 78% | 7,250 | 58% | 9,825 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 5.4 ![D](/src/mta_od_data/bullets/D.svg) | 11.4 | 5,379 | 74% | 7,220 | 33% | 16,322 | 24% | 22,015 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,188 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,102 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| Lexington Av local | 33 St | 28 St | 12:15 PM to 1:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,880 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| 8 Av local | 34 St-Penn Station | 23 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,562 | 87% | 5,239 | 33% | 13,813 | 24% | 18,877 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,125 | 150% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,006 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,729 | 113% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,628 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,574 | 71% | 5,000 | 32% | 11,000 | 25% | 14,500 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,001 | 83% | 3,600 | 43% | 7,000 | 33% | 9,060 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,990 | 120% | 2,489 | 46% | 6,563 | 33% | 9,052 |
| **All, in its busiest hour** | | | 4:15 PM to 5:15 PM | | 195.2 | 100,026 | 93% | 107,951 | 41% | 243,407 | 31% | 323,477 |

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
| 6 Av local | 34 St-Herald Sq | 23 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,652 | 206% | 2,750 | 78% | 7,250 | 58% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,613 | 168% | 2,750 | 64% | 7,250 | 47% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,125 | 150% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 10:00 PM to 11:00 PM | 7.1 ![7](/src/mta_od_data/bullets/7.svg) | 7.1 | 4,718 | 121% | 3,911 | 55% | 8,604 | 42% | 11,342 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,188 | 103% | 5,040 | 53% | 9,800 | 41% | 12,684 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,188 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,990 | 120% | 2,489 | 46% | 6,563 | 33% | 9,052 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 6:15 PM to 7:15 PM | 6.1 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 12.1 | 6,066 | 100% | 6,056 | 46% | 13,322 | 35% | 17,561 |
| Lexington Av local | 33 St | 28 St | 12:15 PM to 1:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,880 | 98% | 5,000 | 44% | 11,000 | 34% | 14,500 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 4:15 PM to 5:15 PM | 7.6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 13.6 | 6,465 | 95% | 6,778 | 43% | 14,911 | 33% | 19,656 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,001 | 83% | 3,600 | 43% | 7,000 | 33% | 9,060 |
| 8 Av express | 34 St-Penn Station | 14 St | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,729 | 113% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| Broadway local | 34 St-Herald Sq | 28 St | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,099 | 96% | 6,350 | 43% | 14,250 | 32% | 18,885 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 4:30 PM to 5:30 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,375 | 91% | 7,000 | 41% | 15,400 | 31% | 20,300 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,442 | 86% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Lexington Av local | 59 St | 68 St-Hunter College | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,006 | 80% | 5,000 | 36% | 11,000 | 28% | 14,500 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 6:00 PM to 7:00 PM | 8.7 ![1](/src/mta_od_data/bullets/1.svg) | 8.7 | 3,207 | 74% | 4,333 | 34% | 9,533 | 26% | 12,567 |
| Lexington Av express | 59 St | 86 St | 4:15 PM to 5:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,102 | 73% | 7,000 | 33% | 15,400 | 25% | 20,300 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) 4.6 ![D](/src/mta_od_data/bullets/D.svg) | 10.6 | 4,983 | 76% | 6,580 | 33% | 15,078 | 24% | 20,405 |
| 8 Av local | 34 St-Penn Station | 23 St | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,562 | 87% | 5,239 | 33% | 13,813 | 24% | 18,877 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 4:00 PM to 5:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,628 | 63% | 5,760 | 32% | 11,200 | 25% | 14,496 |
| **All, in its busiest hour** | | | 4:30 PM to 5:30 PM | | 194.7 | 99,986 | 93% | 107,796 | 41% | 242,963 | 31% | 322,873 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
