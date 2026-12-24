# Peak Loads

Riders, including fare evaders, are averaged over 103 weekdays, 20 Saturdays, and 20 Sundays from 2025-08-19 to 2025-12-22, as `raptor assign-range` routes them. For each load, the highest of its weekday, Saturday, and Sunday averages is shown.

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

(0.0%) 0 of the 206,675 daily train runs between two stops are on no track in `lines.json5`, for example because of reroutes. The track, interstation, and line numbers leave them out.

Produced by `mta-od-data peak-loads --markdown-out src/mta_od_data/ridership/peak_loads.md`.

<details>
<summary><h2>By Route</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Route | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 16,295 | 70% | 23,200 | 70% | 23,200 | 52% | 31,440 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17.4 ![L](/src/mta_od_data/bullets/L.svg) | 17.4 | 15,868 | 79% | 20,204 | 79% | 20,204 | 58% | 27,380 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 14,481 | 67% | 21,750 | 67% | 21,750 | 49% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 13,192 | 61% | 21,750 | 61% | 21,750 | 45% | 29,475 |
| ![7](/src/mta_od_data/bullets/7.svg) | 46 St-Bliss St | 40 St-Lowery St | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 14,182 | 40% | 35,090 | 40% | 35,090 | 31% | 46,255 |
| ![7](/src/mta_od_data/bullets/7.svg) | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| ![A](/src/mta_od_data/bullets/A.svg) | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,888 | 47% | 23,200 | 47% | 23,200 | 34% | 32,400 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) | 14.4 | 9,881 | 48% | 20,672 | 47% | 20,905 | 34% | 29,195 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/63 St | Roosevelt Island | Weekday | 5:15 PM to 6:15 PM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) | 10.9 | 9,790 | 69% | 14,117 | 62% | 15,767 | 46% | 21,367 |
| ![F](/src/mta_od_data/bullets/F.svg) | Roosevelt Island | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) | 11.7 | 9,614 | 62% | 15,553 | 57% | 16,893 | 42% | 22,893 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,789 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,724 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,853 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,029 | 43% | 18,700 | 43% | 18,700 | 33% | 24,650 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 8,656 | 77% | 11,300 | 72% | 12,100 | 54% | 15,950 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,426 | 61% | 13,900 | 59% | 14,300 | 45% | 18,850 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 8,008 | 64% | 12,600 | 61% | 13,200 | 46% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 7,213 | 64% | 11,300 | 60% | 12,100 | 45% | 15,950 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,941 | 64% | 12,400 | 57% | 14,000 | 44% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | Canal St | DeKalb Av | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,135 | 58% | 12,400 | 51% | 14,000 | 39% | 18,120 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 7,877 | 57% | 13,900 | 55% | 14,300 | 42% | 18,850 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 7,438 | 54% | 13,900 | 52% | 14,300 | 39% | 18,850 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 6,781 | 60% | 11,300 | 56% | 12,100 | 43% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 5,764 | 65% | 8,800 | 58% | 9,900 | 44% | 13,050 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,722 | 54% | 12,500 | 46% | 14,500 | 33% | 20,250 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,309 | 58% | 10,850 | 48% | 13,050 | 35% | 18,225 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,267 | 51% | 12,400 | 45% | 14,000 | 35% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,920 | 48% | 12,400 | 42% | 14,000 | 33% | 18,120 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,207 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,498 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| ![N](/src/mta_od_data/bullets/N.svg) | 36 St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,095 | 56% | 10,840 | 48% | 12,600 | 37% | 16,308 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,987 | 55% | 10,840 | 48% | 12,600 | 37% | 16,308 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 5,827 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | Weekday | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 4,150 | 52% | 8,000 | 42% | 9,800 | 33% | 12,684 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,498 | 181% | 2,489 | 69% | 6,563 | 50% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 3,943 | 58% | 6,853 | 46% | 8,640 | 33% | 11,917 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,163 | 33% | 12,540 | 33% | 12,540 | 25% | 16,530 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | Weekday | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,665 | 21% | 12,540 | 21% | 12,540 | 16% | 16,530 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,145 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:15 PM to 6:15 PM | 7.8 ![M](/src/mta_od_data/bullets/M.svg) | 7.8 | 3,953 | 55% | 7,155 | 44% | 9,021 | 32% | 12,225 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,525 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Clinton-Washington Avs | Classon Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,288 | 71% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| ![J](/src/mta_od_data/bullets/J.svg) | Myrtle Av | Marcy Av | Weekday | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,441 | 47% | 7,360 | 37% | 9,280 | 27% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | Weekday | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,221 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | Weekday | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,391 | 43% | 5,520 | 34% | 6,960 | 25% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Broadway Junction | Alabama Av | Weekday | 5:15 PM to 6:15 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 1,947 | 35% | 5,520 | 28% | 6,960 | 21% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | Weekday | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 484 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 372 | 22% | 1,680 | 18% | 2,100 | 14% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | Saturday | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 159 | 14% | 1,100 | 5% | 2,900 | 4% | 3,930 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | Sunday | 11:45 AM to 12:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 152 | 18% | 825 | 7% | 2,175 | 5% | 2,948 |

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
| ![7](/src/mta_od_data/bullets/7.svg) | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 7,785 | 109% | 7,150 | 92% | 8,470 | 70% | 11,165 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 10,754 | 70% | 15,290 | 68% | 15,730 | 52% | 20,735 |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | Weekday | 5:15 PM to 6:15 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 15,003 | 79% | 19,044 | 79% | 19,044 | 58% | 25,808 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 16,273 | 71% | 23,009 | 71% | 23,009 | 52% | 31,181 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 7,655 | 87% | 8,800 | 77% | 9,900 | 59% | 13,050 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 7,744 | 77% | 10,000 | 70% | 11,000 | 53% | 14,500 |
| ![F](/src/mta_od_data/bullets/F.svg) | Broadway-Lafayette St | 2 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,499 | 200% | 2,750 | 76% | 7,250 | 56% | 9,825 |
| ![F](/src/mta_od_data/bullets/F.svg) | 2 Av | Broadway-Lafayette St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,412 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 5,574 | 86% | 6,500 | 72% | 7,700 | 55% | 10,150 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 7:45 AM to 8:45 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 6,489 | 74% | 8,800 | 66% | 9,900 | 50% | 13,050 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,498 | 181% | 2,489 | 69% | 6,563 | 50% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 59 St-Columbus Circle | Saturday | 1:45 PM to 2:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,245 | 130% | 2,489 | 49% | 6,563 | 36% | 9,052 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 11,662 | 72% | 16,200 | 67% | 17,400 | 49% | 23,580 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 12,528 | 63% | 19,900 | 62% | 20,300 | 46% | 27,510 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,214 | 80% | 4,025 | 63% | 5,075 | 45% | 7,088 |
| ![G](/src/mta_od_data/bullets/G.svg) | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,018 | 75% | 4,025 | 59% | 5,075 | 43% | 7,088 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 6,911 | 69% | 10,000 | 63% | 11,000 | 48% | 14,500 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 8,008 | 64% | 12,600 | 61% | 13,200 | 46% | 17,400 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,310 | 120% | 3,600 | 62% | 7,000 | 48% | 9,060 |
| ![D](/src/mta_od_data/bullets/D.svg) | 47-50 Sts-Rockefeller Ctr | 7 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,285 | 91% | 3,600 | 47% | 7,000 | 36% | 9,060 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 6,661 | 72% | 9,280 | 59% | 11,200 | 46% | 14,496 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,781 | 63% | 10,840 | 54% | 12,600 | 42% | 16,308 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | 28 St | Saturday | 4:00 PM to 5:00 PM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 3,278 | 114% | 2,880 | 59% | 5,600 | 45% | 7,248 |
| ![N](/src/mta_od_data/bullets/N.svg) | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 3,695 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 5,764 | 65% | 8,800 | 58% | 9,900 | 44% | 13,050 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 6,781 | 60% | 11,300 | 56% | 12,100 | 43% | 15,950 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | Weekday | 6:45 AM to 7:45 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,998 | 66% | 7,600 | 57% | 8,800 | 43% | 11,600 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,767 | 115% | 5,000 | 52% | 11,000 | 40% | 14,500 |
| ![A](/src/mta_od_data/bullets/A.svg) | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 7.6 ![A](/src/mta_od_data/bullets/A.svg) | 7.6 | 6,153 | 71% | 8,720 | 56% | 10,995 | 40% | 15,355 |
| ![A](/src/mta_od_data/bullets/A.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:45 AM to 9:45 AM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) | 10.4 | 7,468 | 56% | 13,272 | 49% | 15,105 | 35% | 21,095 |
| ![R](/src/mta_od_data/bullets/R.svg) | 34 St-Herald Sq | Times Sq-42 St | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 3,862 | 140% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| ![R](/src/mta_od_data/bullets/R.svg) | 49 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,797 | 102% | 2,750 | 39% | 7,250 | 28% | 9,825 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 5,827 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | Weekday | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 4,150 | 52% | 8,000 | 42% | 9,800 | 33% | 12,684 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 5,763 | 63% | 9,200 | 50% | 11,600 | 36% | 16,200 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,309 | 58% | 10,850 | 48% | 13,050 | 35% | 18,225 |
| ![6](/src/mta_od_data/bullets/6.svg) | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,851 | 55% | 8,800 | 49% | 9,900 | 37% | 13,050 |
| ![6](/src/mta_od_data/bullets/6.svg) | Hunts Point Av | 3 Av-138 St | Weekday | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 530 | 106% | 500 | 48% | 1,100 | 37% | 1,450 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,789 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| ![M](/src/mta_od_data/bullets/M.svg) | Roosevelt Island | Lexington Av/63 St | Weekday | 8:15 AM to 9:15 AM | 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 1.8 | 1,008 | 61% | 1,643 | 49% | 2,072 | 36% | 2,808 |
| ![M](/src/mta_od_data/bullets/M.svg) | Lexington Av/63 St | Roosevelt Island | Weekday | 4:30 PM to 5:30 PM | 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 1.8 | 1,005 | 61% | 1,643 | 49% | 2,072 | 36% | 2,808 |
| ![M](/src/mta_od_data/bullets/M.svg) | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,605 | 56% | 6,431 | 44% | 8,109 | 33% | 10,989 |
| ![M](/src/mta_od_data/bullets/M.svg) | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,834 | 52% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Gates Av | Kosciuszko St | Weekday | 8:00 AM to 9:00 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 961 | 52% | 1,840 | 41% | 2,320 | 31% | 3,144 |
| ![J](/src/mta_od_data/bullets/J.svg) | Marcy Av | Delancey St-Essex St | Weekday | 8:45 AM to 9:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,276 | 51% | 6,440 | 40% | 8,120 | 30% | 11,004 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | Saturday | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,649 | 94% | 1,760 | 36% | 4,640 | 26% | 6,288 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Van Siclen Av | Alabama Av | Weekday | 6:45 AM to 7:45 AM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 460 | 50% | 920 | 40% | 1,160 | 29% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | Weekday | 7:30 AM to 8:30 AM | 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 4.0 | 1,689 | 46% | 3,680 | 36% | 4,640 | 27% | 6,288 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Alabama Av | Van Siclen Av | Weekday | 4:30 PM to 5:30 PM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 421 | 46% | 920 | 36% | 1,160 | 27% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | Weekday | 5:30 PM to 6:30 PM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,092 | 40% | 2,760 | 31% | 3,480 | 23% | 4,716 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,142 | 35% | 11,880 | 35% | 11,880 | 26% | 15,660 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | Weekday | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,637 | 22% | 11,880 | 22% | 11,880 | 17% | 15,660 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | Weekday | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 484 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 372 | 22% | 1,680 | 18% | 2,100 | 14% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 157 | 19% | 825 | 7% | 2,175 | 5% | 2,948 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | Sunday | 11:45 AM to 12:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 152 | 18% | 825 | 7% | 2,175 | 5% | 2,948 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.3 | 19,164 | 63% | 30,183 | 58% | 33,266 | 43% | 45,081 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 23.6 | 17,385 | 57% | 30,347 | 53% | 32,590 | 39% | 44,165 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 18.1 | 16,722 | 66% | 25,345 | 64% | 26,283 | 47% | 35,618 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 18.3 | 14,505 | 57% | 25,602 | 55% | 26,607 | 40% | 36,057 |
| Canarsie | 3 Av | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 16,295 | 70% | 23,200 | 70% | 23,200 | 52% | 31,440 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17.4 ![L](/src/mta_od_data/bullets/L.svg) | 17.4 | 15,868 | 79% | 20,204 | 79% | 20,204 | 58% | 27,380 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 16,210 | 58% | 27,800 | 57% | 28,600 | 43% | 37,700 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 15,189 | 52% | 29,100 | 51% | 29,700 | 39% | 39,150 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 14,182 | 40% | 35,090 | 40% | 35,090 | 31% | 46,255 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 14,141 | 46% | 30,487 | 44% | 32,388 | 31% | 45,073 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 12,938 | 45% | 28,603 | 43% | 30,390 | 31% | 42,292 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 20.8 | 12,601 | 46% | 27,353 | 43% | 29,329 | 31% | 40,814 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,637 | 55% | 24,800 | 49% | 28,000 | 38% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,684 | 63% | 20,100 | 58% | 22,000 | 44% | 29,000 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,769 | 59% | 21,680 | 51% | 25,200 | 39% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,711 | 47% | 24,800 | 42% | 28,000 | 32% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,336 | 36% | 28,410 | 33% | 31,250 | 25% | 41,241 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 12,281 | 53% | 23,340 | 45% | 27,100 | 34% | 36,558 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 11,526 | 50% | 23,250 | 43% | 27,050 | 32% | 36,345 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,823 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 4:45 PM to 5:45 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.4 | 9,622 | 43% | 22,552 | 37% | 26,305 | 27% | 35,591 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 11,737 | 39% | 30,400 | 38% | 30,800 | 29% | 40,600 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,385 | 43% | 23,900 | 41% | 25,300 | 31% | 33,350 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 11,641 | 50% | 23,240 | 44% | 26,600 | 34% | 34,428 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,244 | 51% | 20,120 | 43% | 23,800 | 33% | 30,804 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8.6 ![B](/src/mta_od_data/bullets/B.svg) | 17.6 | 11,422 | 54% | 21,001 | 46% | 25,045 | 34% | 33,688 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 9.4 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 18.4 | 10,911 | 49% | 22,341 | 42% | 26,234 | 31% | 35,289 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 11,407 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,401 | 59% | 17,600 | 53% | 19,800 | 40% | 26,100 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7.2 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.2 | 10,960 | 48% | 22,845 | 43% | 25,779 | 31% | 34,935 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Weekday | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8.2 ![M](/src/mta_od_data/bullets/M.svg) | 23.2 | 10,118 | 34% | 29,405 | 32% | 31,289 | 24% | 42,402 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,888 | 47% | 23,200 | 47% | 23,200 | 34% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,432 | 43% | 21,750 | 43% | 21,750 | 31% | 30,375 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Weekday | 5:15 PM to 6:15 PM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 12.9 | 10,785 | 68% | 15,965 | 60% | 18,098 | 44% | 24,526 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 10,571 | 61% | 17,402 | 55% | 19,224 | 41% | 26,052 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 10,754 | 70% | 15,290 | 68% | 15,730 | 52% | 20,735 |
| Flushing local | 69 St | 74 St-Broadway | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 23.0 | 9,472 | 34% | 27,830 | 34% | 27,830 | 26% | 36,685 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,789 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| Lexington Av local | Grand Central-42 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,724 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Weekday | 5:15 PM to 6:15 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 9,670 | 56% | 17,402 | 50% | 19,224 | 37% | 26,052 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Weekday | 8:15 AM to 9:15 AM | 10.1 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 11.9 | 9,096 | 64% | 14,323 | 54% | 16,713 | 40% | 22,649 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Weekday | 5:15 PM to 6:15 PM | 10.8 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.8 | 9,612 | 61% | 15,787 | 56% | 17,076 | 42% | 23,141 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,371 | 52% | 16,200 | 48% | 17,400 | 35% | 23,580 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 25.0 | 9,510 | 36% | 26,500 | 35% | 27,500 | 26% | 36,250 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 22.0 | 7,659 | 34% | 22,700 | 32% | 24,200 | 24% | 31,900 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 9,338 | 38% | 24,900 | 33% | 28,500 | 24% | 38,370 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,940 | 41% | 21,690 | 35% | 25,650 | 26% | 34,533 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,254 | 46% | 20,130 | 38% | 24,250 | 28% | 32,721 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 8,728 | 37% | 23,340 | 32% | 27,100 | 24% | 36,558 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,202 | 29% | 31,850 | 27% | 34,050 | 21% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,593 | 25% | 30,130 | 23% | 32,650 | 18% | 43,053 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10.4 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.4 | 9,017 | 42% | 21,359 | 42% | 21,359 | 32% | 28,155 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,719 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,853 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,600 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Eastern Pkwy express | Nevins St | Borough Hall | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 8,709 | 36% | 23,900 | 34% | 25,300 | 26% | 33,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 6,618 | 28% | 23,900 | 26% | 25,300 | 20% | 33,350 |
| 8 Av local | 42 St-PABT | 50 St | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,466 | 30% | 27,996 | 29% | 29,626 | 21% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | Weekday | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![C](/src/mta_od_data/bullets/C.svg) | 17.4 | 7,709 | 35% | 21,840 | 31% | 24,511 | 23% | 33,388 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,357 | 41% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,982 | 39% | 17,920 | 33% | 20,880 | 25% | 28,296 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,314 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,007 | 36% | 19,280 | 36% | 19,600 | 28% | 25,368 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,205 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,029 | 43% | 18,700 | 43% | 18,700 | 33% | 24,650 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,201 | 46% | 17,740 | 39% | 21,300 | 29% | 28,458 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,001 | 46% | 17,330 | 37% | 21,350 | 28% | 28,671 |
| Culver local | Carroll St | Bergen St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,868 | 40% | 19,775 | 35% | 22,475 | 26% | 30,728 |
| Culver local | Bergen St | Carroll St | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,976 | 35% | 17,100 | 29% | 20,300 | 22% | 27,750 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9.2 ![M](/src/mta_od_data/bullets/M.svg) | 19.2 | 7,827 | 36% | 21,475 | 31% | 25,199 | 23% | 34,149 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7.4 ![M](/src/mta_od_data/bullets/M.svg) | 16.4 | 6,601 | 37% | 17,701 | 30% | 21,688 | 22% | 29,391 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 8:15 AM to 9:15 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 7,727 | 32% | 23,900 | 31% | 25,300 | 23% | 33,350 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,457 | 37% | 20,100 | 34% | 22,000 | 26% | 29,000 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:30 AM to 9:30 AM | 10.1 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 11.9 | 7,579 | 53% | 14,323 | 45% | 16,713 | 33% | 22,649 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Weekday | 5:00 PM to 6:00 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 13.4 | 7,478 | 43% | 17,197 | 39% | 18,965 | 29% | 25,701 |
| Flushing express | 74 St-Broadway | Junction Blvd | Weekday | 5:15 PM to 6:15 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 7,525 | 49% | 15,290 | 48% | 15,730 | 36% | 20,735 |
| Flushing express | Junction Blvd | 61 St-Woodside | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 5,215 | 29% | 18,150 | 29% | 18,150 | 22% | 23,925 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,398 | 55% | 13,520 | 48% | 15,400 | 37% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,664 | 56% | 11,960 | 48% | 14,000 | 37% | 18,120 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,259 | 54% | 13,520 | 47% | 15,400 | 36% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,395 | 47% | 13,520 | 42% | 15,400 | 32% | 19,932 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 7,244 | 30% | 23,900 | 29% | 25,300 | 22% | 33,350 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,721 | 35% | 16,400 | 31% | 18,700 | 23% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,232 | 41% | 17,800 | 37% | 19,800 | 28% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 7,182 | 47% | 15,200 | 47% | 15,400 | 35% | 20,300 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 6,683 | 53% | 12,600 | 51% | 13,200 | 38% | 17,400 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,597 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,820 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,207 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,862 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:45 AM to 8:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,041 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,283 | 32% | 16,500 | 28% | 18,700 | 21% | 24,650 |
| Nostrand Av | Sterling St | President St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 5,890 | 31% | 18,800 | 28% | 20,900 | 21% | 27,550 |
| Nostrand Av | President St | Sterling St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 4,757 | 29% | 16,500 | 25% | 18,700 | 19% | 24,650 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,788 | 53% | 10,850 | 44% | 13,050 | 32% | 18,225 |
| Brighton express | Prospect Park | Church Av | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,789 | 44% | 10,850 | 37% | 13,050 | 26% | 18,225 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,751 | 25% | 23,200 | 25% | 23,200 | 18% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,411 | 22% | 19,900 | 22% | 20,300 | 16% | 28,350 |
| White Plains Rd local | Jackson Av | Prospect Av | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,683 | 40% | 14,100 | 34% | 16,500 | 26% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,342 | 33% | 13,300 | 28% | 15,400 | 21% | 20,300 |
| 4 Av local | Union St | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,629 | 45% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| 4 Av local | Atlantic Av | Union St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,394 | 35% | 12,500 | 30% | 14,500 | 22% | 19,650 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 5:15 PM to 6:15 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,531 | 23% | 24,200 | 23% | 24,200 | 17% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,491 | 23% | 24,200 | 23% | 24,200 | 17% | 31,900 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,338 | 33% | 16,200 | 31% | 17,400 | 23% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,859 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,251 | 48% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,765 | 38% | 12,400 | 34% | 14,000 | 26% | 18,120 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,223 | 42% | 12,500 | 36% | 14,500 | 27% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,498 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,145 | 46% | 11,300 | 43% | 12,100 | 32% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,989 | 35% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,113 | 41% | 12,600 | 39% | 13,200 | 29% | 17,400 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,784 | 38% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 7:30 AM to 8:30 AM | 9.4 ![D](/src/mta_od_data/bullets/D.svg) | 9.4 | 5,022 | 44% | 11,491 | 38% | 13,184 | 29% | 17,064 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:00 PM to 6:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,500 | 36% | 12,400 | 32% | 14,000 | 25% | 18,120 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,012 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,414 | 27% | 16,200 | 25% | 17,400 | 19% | 23,580 |
| Sea Beach | 8 Av | 59 St | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,745 | 38% | 12,400 | 34% | 14,000 | 26% | 18,120 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,302 | 40% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 7:00 AM to 8:00 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,630 | 30% | 15,200 | 30% | 15,400 | 23% | 20,300 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 3,834 | 28% | 13,900 | 27% | 14,300 | 20% | 18,850 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 6.2 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 9.3 | 4,621 | 50% | 9,312 | 39% | 11,741 | 29% | 15,911 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 4:45 PM to 5:45 PM | 6.2 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 9.6 | 4,188 | 44% | 9,568 | 35% | 12,065 | 26% | 16,350 |
| Jamaica local | Kosciuszko St | Myrtle Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,494 | 35% | 12,960 | 32% | 13,920 | 24% | 18,864 |
| Jamaica local | Myrtle Av | Kosciuszko St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,531 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,425 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,735 | 19% | 19,800 | 19% | 19,800 | 14% | 26,100 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,312 | 38% | 11,480 | 34% | 12,760 | 25% | 17,292 |
| Nassau St | Bowery | Delancey St-Essex St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,258 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,163 | 33% | 12,540 | 33% | 12,540 | 25% | 16,530 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,665 | 21% | 12,540 | 21% | 12,540 | 16% | 16,530 |
| Concourse local | 145 St | 155 St | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,158 | 53% | 7,790 | 24% | 17,050 | 18% | 22,809 |
| Concourse local | 155 St | 145 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,454 | 43% | 8,050 | 34% | 10,150 | 24% | 14,175 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,146 | 36% | 11,480 | 32% | 12,760 | 24% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,489 | 35% | 10,000 | 30% | 11,600 | 22% | 15,720 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,145 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,703 | 50% | 7,360 | 40% | 9,280 | 29% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 8:00 AM to 9:00 AM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 4,116 | 36% | 11,539 | 30% | 13,655 | 22% | 19,070 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:30 PM to 6:30 PM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 3,853 | 33% | 11,539 | 28% | 13,655 | 20% | 19,070 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | Weekday | 7:15 AM to 8:15 AM | 6.2 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.2 | 3,939 | 38% | 10,330 | 33% | 11,859 | 25% | 16,071 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,579 | 28% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,565 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,251 | 26% | 12,500 | 22% | 14,500 | 17% | 19,650 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,556 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| Concourse express | 145 St | Tremont Av | Weekday | 5:15 PM to 6:15 PM | 8.4 ![D](/src/mta_od_data/bullets/D.svg) | 8.4 | 2,751 | 28% | 9,931 | 23% | 11,784 | 18% | 15,252 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,525 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Crosstown | Clinton-Washington Avs | Classon Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,288 | 71% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 3,418 | 50% | 6,853 | 40% | 8,640 | 29% | 11,917 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Weekday | 5:30 PM to 6:30 PM | 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 6.4 | 2,850 | 43% | 6,681 | 34% | 8,424 | 25% | 11,618 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,334 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,675 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 2,976 | 32% | 9,200 | 27% | 11,000 | 21% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 5:00 PM to 6:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,350 | 32% | 7,400 | 27% | 8,800 | 20% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 7:15 AM to 8:15 AM | 11.4 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.4 | 2,939 | 25% | 11,843 | 23% | 12,559 | 18% | 16,555 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,120 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 8:00 AM to 9:00 AM | 8.8 ![M](/src/mta_od_data/bullets/M.svg) | 8.8 | 2,459 | 29% | 8,385 | 24% | 10,181 | 18% | 13,797 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:30 PM to 6:30 PM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,134 | 32% | 6,645 | 25% | 8,379 | 19% | 11,355 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,403 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,224 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Dyre Av | Morris Park | E 180 St | Weekday | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,356 | 31% | 7,600 | 27% | 8,800 | 20% | 11,600 |
| Dyre Av | E 180 St | Morris Park | Weekday | 4:30 PM to 5:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,603 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | Weekday | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,059 | 9% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | Weekday | 5:30 PM to 6:30 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8.6 ![B](/src/mta_od_data/bullets/B.svg) | 17.6 | 1,816 | 9% | 21,001 | 7% | 25,045 | 5% | 33,688 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,027 | 37% | 5,425 | 31% | 6,525 | 22% | 9,112 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,743 | 38% | 4,600 | 30% | 5,800 | 22% | 8,100 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 5:15 PM to 6:15 PM | 7.8 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.8 | 1,953 | 15% | 12,630 | 14% | 13,661 | 11% | 18,513 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 4:15 PM to 5:15 PM | 8.8 ![J](/src/mta_od_data/bullets/J.svg) | 8.8 | 1,935 | 23% | 8,385 | 19% | 10,181 | 14% | 13,797 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 7:00 AM to 8:00 AM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 1,763 | 15% | 11,539 | 13% | 13,655 | 9% | 19,070 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,476 | 14% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,704 | 10% | 16,700 | 9% | 18,700 | 7% | 24,650 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,286 | 9% | 14,500 | 8% | 16,500 | 6% | 21,750 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,571 | 8% | 19,900 | 8% | 20,300 | 6% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:15 AM to 9:15 AM | 14.4 ![E](/src/mta_od_data/bullets/E.svg) | 14.4 | 1,470 | 7% | 20,672 | 7% | 20,905 | 5% | 28,330 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,351 | 59% | 2,300 | 47% | 2,900 | 34% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 886 | 39% | 2,300 | 31% | 2,900 | 23% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,071 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 757 | 9% | 8,050 | 7% | 10,150 | 6% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 857 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 837 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 747 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:30 PM to 5:30 PM | 7.6 ![D](/src/mta_od_data/bullets/D.svg) | 7.6 | 580 | 7% | 8,746 | 5% | 10,616 | 4% | 13,740 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 484 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 372 | 22% | 1,680 | 18% | 2,100 | 14% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 447 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:00 PM to 6:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 253 | 3% | 8,050 | 2% | 10,150 | 2% | 13,755 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Weekday | 7:15 AM to 8:15 AM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 6.6 | 218 | 4% | 5,510 | 3% | 6,947 | 2% | 9,595 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Weekday | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 201 | 3% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 10:00 AM to 11:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 142 | 6% | 2,500 | 3% | 5,500 | 2% | 7,250 |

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
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 7,785 | 109% | 7,150 | 92% | 8,470 | 70% | 11,165 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 10,754 | 70% | 15,290 | 68% | 15,730 | 52% | 20,735 |
| Canarsie | 14 St-Union Sq | 3 Av | Weekday | 5:15 PM to 6:15 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 15,003 | 79% | 19,044 | 79% | 19,044 | 58% | 25,808 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 16,273 | 71% | 23,009 | 71% | 23,009 | 52% | 31,181 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,499 | 200% | 2,750 | 76% | 7,250 | 56% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,412 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,460 | 199% | 2,750 | 75% | 7,250 | 56% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,348 | 194% | 2,750 | 74% | 7,250 | 54% | 9,825 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 12,986 | 85% | 15,300 | 74% | 17,600 | 56% | 23,200 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 7:45 AM to 8:45 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 14,499 | 68% | 21,400 | 63% | 23,100 | 48% | 30,450 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 10:00 AM to 11:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,226 | 190% | 2,750 | 72% | 7,250 | 53% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,149 | 187% | 2,750 | 71% | 7,250 | 52% | 9,825 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) 2.9 ![F](/src/mta_od_data/bullets/F.svg) | 14.9 | 14,381 | 74% | 19,538 | 67% | 21,609 | 49% | 29,284 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 2.7 ![F](/src/mta_od_data/bullets/F.svg) | 14.7 | 12,046 | 62% | 19,282 | 57% | 21,285 | 42% | 28,845 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,214 | 80% | 4,025 | 63% | 5,075 | 45% | 7,088 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,018 | 75% | 4,025 | 59% | 5,075 | 43% | 7,088 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,479 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Saturday | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,464 | 162% | 2,750 | 62% | 7,250 | 45% | 9,825 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,310 | 120% | 3,600 | 62% | 7,000 | 48% | 9,060 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Sunday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,212 | 89% | 3,600 | 46% | 7,000 | 35% | 9,060 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2.9 ![F](/src/mta_od_data/bullets/F.svg) | 22.9 | 18,920 | 68% | 27,819 | 61% | 31,168 | 45% | 42,238 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,395 | 160% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,284 | 156% | 2,750 | 59% | 7,250 | 44% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,258 | 155% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 11,038 | 67% | 16,400 | 59% | 18,700 | 45% | 24,650 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 5,153 | 129% | 4,000 | 59% | 8,800 | 44% | 11,600 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 7,182 | 47% | 15,200 | 47% | 15,400 | 35% | 20,300 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,839 | 154% | 2,489 | 58% | 6,563 | 42% | 9,052 |
| 8 Av local | 50 St | 59 St-Columbus Circle | Saturday | 1:45 PM to 2:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,245 | 130% | 2,489 | 49% | 6,563 | 36% | 9,052 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | Weekday | 6:45 AM to 7:45 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,998 | 66% | 7,600 | 57% | 8,800 | 43% | 11,600 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,767 | 115% | 5,000 | 52% | 11,000 | 40% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | Saturday | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,464 | 124% | 4,400 | 56% | 9,680 | 43% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,426 | 115% | 3,850 | 52% | 8,470 | 40% | 11,165 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 4:30 PM to 5:30 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,564 | 54% | 13,900 | 53% | 14,300 | 40% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,468 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,401 | 59% | 17,600 | 53% | 19,800 | 40% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 6:45 AM to 7:45 AM | 9 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,457 | 56% | 13,300 | 48% | 15,400 | 37% | 20,300 |
| Flushing express | 74 St-Broadway | Junction Blvd | Weekday | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 11.0 | 6,978 | 56% | 12,430 | 52% | 13,310 | 40% | 17,545 |
| Flushing express | Junction Blvd | 61 St-Woodside | Weekday | 7:45 AM to 8:45 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 5,136 | 31% | 16,720 | 30% | 16,940 | 23% | 22,330 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,590 | 61% | 12,500 | 52% | 14,500 | 37% | 20,250 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:00 AM to 8:00 AM | 12.4 ![A](/src/mta_od_data/bullets/A.svg) | 12.4 | 8,898 | 52% | 16,972 | 49% | 18,005 | 35% | 25,145 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Sunday | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,127 | 102% | 5,040 | 52% | 9,800 | 40% | 12,684 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,106 | 64% | 8,000 | 52% | 9,800 | 40% | 12,684 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,391 | 62% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 7.6 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.6 | 10,740 | 64% | 16,720 | 52% | 20,795 | 38% | 28,039 |
| 8 Av express | Canal St | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,268 | 57% | 9,200 | 45% | 11,600 | 33% | 16,200 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Saturday | 3:45 PM to 4:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,595 | 100% | 3,600 | 51% | 7,000 | 40% | 9,060 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,285 | 91% | 3,600 | 47% | 7,000 | 36% | 9,060 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,292 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,439 | 101% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,447 | 59% | 10,840 | 51% | 12,600 | 40% | 16,308 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,013 | 58% | 10,400 | 48% | 12,600 | 37% | 16,308 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 11,595 | 63% | 18,480 | 51% | 22,800 | 38% | 30,696 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,475 | 55% | 17,330 | 44% | 21,350 | 33% | 28,671 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 728 | 63% | 1,150 | 50% | 1,450 | 37% | 1,965 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 459 | 40% | 1,150 | 32% | 1,450 | 23% | 1,965 |
| 4 Av express | 59 St | 36 St | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 4,916 | 61% | 8,000 | 50% | 9,800 | 39% | 12,684 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,244 | 51% | 20,120 | 43% | 23,800 | 33% | 30,804 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,851 | 55% | 8,800 | 49% | 9,900 | 37% | 13,050 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,789 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 530 | 106% | 500 | 48% | 1,100 | 37% | 1,450 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 3,543 | 55% | 6,500 | 46% | 7,700 | 35% | 10,150 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,746 | 49% | 7,600 | 43% | 8,800 | 32% | 11,600 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:45 AM to 9:45 AM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.4 | 11,003 | 56% | 19,519 | 48% | 22,981 | 34% | 31,958 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 5.4 ![C](/src/mta_od_data/bullets/C.svg) | 15.4 | 9,797 | 54% | 18,140 | 45% | 21,611 | 33% | 30,058 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,658 | 54% | 12,400 | 48% | 14,000 | 37% | 18,120 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,849 | 56% | 10,400 | 46% | 12,600 | 36% | 16,308 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,929 | 50% | 20,000 | 45% | 22,000 | 34% | 29,000 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Sunday | 6:30 AM to 7:30 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,868 | 93% | 2,000 | 42% | 4,400 | 32% | 5,800 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:45 PM to 6:45 PM | 12.6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.6 | 11,291 | 48% | 23,524 | 43% | 26,120 | 31% | 36,342 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 491 | 98% | 500 | 45% | 1,100 | 34% | 1,450 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 8,382 | 39% | 21,400 | 36% | 23,100 | 28% | 30,450 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 6:30 PM to 7:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,727 | 72% | 8,000 | 33% | 17,600 | 25% | 23,200 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,788 | 53% | 10,850 | 44% | 13,050 | 32% | 18,225 |
| Brighton express | Prospect Park | Church Av | Weekday | 4:45 PM to 5:45 PM | 6.4 ![B](/src/mta_od_data/bullets/B.svg) | 6.4 | 3,669 | 50% | 7,380 | 39% | 9,305 | 28% | 12,995 |
| Culver local | Bergen St | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,061 | 49% | 14,350 | 44% | 15,950 | 33% | 21,615 |
| Culver local | Jay St-MetroTech | Bergen St | Saturday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,644 | 96% | 2,750 | 36% | 7,250 | 27% | 9,825 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Weekday | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 606 | 84% | 720 | 43% | 1,400 | 33% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,403 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,224 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,207 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 4:15 PM to 5:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,484 | 38% | 9,200 | 30% | 11,600 | 22% | 15,720 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10.4 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.4 | 9,017 | 42% | 21,359 | 42% | 21,359 | 32% | 28,155 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,719 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 8:30 AM to 9:30 AM | 6.6 ![D](/src/mta_od_data/bullets/D.svg) | 6.6 | 3,882 | 52% | 7,466 | 42% | 9,216 | 33% | 11,928 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 6:00 PM to 7:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,518 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,388 | 53% | 6,440 | 42% | 8,120 | 31% | 11,004 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,145 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,251 | 48% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,623 | 50% | 9,280 | 41% | 11,200 | 32% | 14,496 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 3:15 PM to 4:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 3,195 | 91% | 3,500 | 41% | 7,700 | 31% | 10,150 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 6:45 AM to 7:45 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 5,264 | 42% | 12,600 | 40% | 13,200 | 30% | 17,400 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,614 | 48% | 7,600 | 41% | 8,800 | 31% | 11,600 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,710 | 42% | 11,300 | 39% | 12,100 | 30% | 15,950 |
| 4 Av local | Union St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,317 | 49% | 10,850 | 41% | 13,050 | 30% | 17,685 |
| 4 Av local | Atlantic Av | Union St | Saturday | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,593 | 94% | 2,750 | 36% | 7,250 | 26% | 9,825 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,812 | 78% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,314 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 9:00 AM to 10:00 AM | 6.2 ![M](/src/mta_od_data/bullets/M.svg) 2.5 ![F](/src/mta_od_data/bullets/F.svg) | 8.7 | 4,312 | 50% | 8,541 | 40% | 10,769 | 30% | 14,594 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 5:15 PM to 6:15 PM | 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 8.6 | 4,029 | 47% | 8,597 | 37% | 10,840 | 27% | 14,690 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 3,418 | 50% | 6,853 | 40% | 8,640 | 29% | 11,917 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,786 | 101% | 2,750 | 38% | 7,250 | 28% | 10,125 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,408 | 85% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,257 | 44% | 16,500 | 39% | 18,700 | 29% | 24,650 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,826 | 39% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Queens Blvd local | 36 St | Steinway St | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 5,033 | 102% | 4,950 | 39% | 13,050 | 28% | 17,685 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Saturday | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,557 | 93% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,024 | 46% | 10,850 | 38% | 13,050 | 28% | 17,685 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,498 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,542 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Jamaica local | Marcy Av | Hewes St | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,939 | 46% | 6,440 | 36% | 8,120 | 27% | 11,004 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,254 | 46% | 20,130 | 38% | 24,250 | 28% | 32,721 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:30 AM to 9:30 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 8,226 | 41% | 20,130 | 34% | 24,250 | 25% | 32,721 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,963 | 46% | 17,360 | 38% | 20,880 | 28% | 28,296 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,647 | 94% | 1,760 | 36% | 4,640 | 26% | 6,288 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,334 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,675 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 3,748 | 44% | 8,500 | 38% | 9,900 | 29% | 13,050 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,951 | 35% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| Sea Beach | 8 Av | 59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,184 | 45% | 9,280 | 37% | 11,200 | 29% | 14,496 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,825 | 41% | 9,280 | 34% | 11,200 | 26% | 14,496 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,441 | 47% | 7,360 | 37% | 9,280 | 27% | 12,576 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,579 | 84% | 3,080 | 32% | 8,120 | 23% | 11,004 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 9:00 AM to 10:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,992 | 46% | 6,440 | 37% | 8,120 | 27% | 11,004 |
| Nassau St | Canal St | Bowery | Saturday | 6:30 PM to 7:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,950 | 74% | 2,640 | 28% | 6,960 | 21% | 9,432 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) | 13.0 | 5,267 | 44% | 11,900 | 37% | 14,300 | 28% | 18,850 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,775 | 71% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | Weekday | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 2,976 | 46% | 6,440 | 37% | 8,120 | 27% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,990 | 41% | 7,360 | 32% | 9,280 | 24% | 12,576 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 8,858 | 44% | 20,130 | 37% | 24,250 | 27% | 32,721 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,621 | 43% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| Concourse local | 155 St | 145 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,557 | 71% | 3,600 | 37% | 7,000 | 28% | 9,060 |
| Concourse local | 145 St | 155 St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,249 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:00 AM to 8:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,060 | 46% | 6,720 | 36% | 8,400 | 28% | 10,872 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:00 PM to 5:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,214 | 33% | 6,720 | 26% | 8,400 | 20% | 10,872 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,597 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | Weekday | 4:30 PM to 5:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,082 | 39% | 5,400 | 32% | 6,600 | 24% | 8,700 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,142 | 35% | 11,880 | 35% | 11,880 | 26% | 15,660 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,637 | 22% | 11,880 | 22% | 11,880 | 17% | 15,660 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:15 AM to 6:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 501 | 91% | 550 | 35% | 1,450 | 25% | 1,965 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,411 | 85% | 1,650 | 32% | 4,350 | 24% | 5,895 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,955 | 32% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 378 | 42% | 900 | 34% | 1,100 | 26% | 1,450 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 6:30 AM to 7:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,209 | 33% | 12,600 | 32% | 13,200 | 24% | 17,400 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 4:15 PM to 5:15 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,489 | 33% | 7,600 | 28% | 8,800 | 21% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,623 | 40% | 6,500 | 34% | 7,700 | 26% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 4:30 PM to 5:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,014 | 37% | 5,400 | 31% | 6,600 | 23% | 8,700 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,724 | 43% | 4,025 | 34% | 5,075 | 24% | 7,088 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,933 | 42% | 4,600 | 33% | 5,800 | 24% | 8,100 |
| Nostrand Av | Sterling St | President St | Weekday | 7:00 AM to 8:00 AM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,213 | 40% | 13,000 | 34% | 15,400 | 26% | 20,300 |
| Nostrand Av | President St | Sterling St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,664 | 67% | 2,500 | 30% | 5,500 | 23% | 7,250 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,855 | 42% | 9,200 | 33% | 11,600 | 24% | 16,200 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:45 PM to 6:45 PM | 8.4 ![A](/src/mta_od_data/bullets/A.svg) | 8.4 | 3,454 | 35% | 9,889 | 28% | 12,205 | 20% | 17,045 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,721 | 35% | 16,400 | 31% | 18,700 | 23% | 24,650 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 8:30 AM to 9:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 6,052 | 32% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| Dyre Av | Morris Park | E 180 St | Weekday | 6:45 AM to 7:45 AM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,621 | 36% | 4,500 | 29% | 5,500 | 22% | 7,250 |
| Dyre Av | E 180 St | Morris Park | Weekday | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,562 | 24% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 6:00 AM to 7:00 AM | 8.4 ![A](/src/mta_od_data/bullets/A.svg) | 8.4 | 3,568 | 77% | 4,630 | 29% | 12,205 | 21% | 17,045 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,318 | 36% | 9,200 | 29% | 11,600 | 20% | 16,200 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,012 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,742 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 7:15 AM to 8:15 AM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,297 | 35% | 6,645 | 27% | 8,379 | 20% | 11,355 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:30 PM to 6:30 PM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,134 | 32% | 6,645 | 25% | 8,379 | 19% | 11,355 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,547 | 33% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 4:15 PM to 5:15 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,590 | 32% | 8,050 | 26% | 10,150 | 19% | 13,755 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 5:45 AM to 6:45 AM | 2.8 ![J](/src/mta_od_data/bullets/J.svg) | 2.8 | 868 | 71% | 1,222 | 27% | 3,221 | 20% | 4,365 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 6:00 AM to 7:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,128 | 64% | 1,760 | 24% | 4,640 | 18% | 6,288 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,514 | 27% | 5,520 | 22% | 6,960 | 16% | 9,432 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,425 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Saturday | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,754 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,932 | 30% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,120 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 4:00 PM to 5:00 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 4,790 | 23% | 20,570 | 23% | 20,570 | 18% | 27,115 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:15 AM to 9:15 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 18.0 | 4,983 | 23% | 21,780 | 23% | 21,780 | 17% | 28,710 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 484 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 372 | 22% | 1,680 | 18% | 2,100 | 14% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,120 | 51% | 2,200 | 19% | 5,800 | 14% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 4:00 PM to 5:00 PM | 4.4 ![A](/src/mta_od_data/bullets/A.svg) | 4.4 | 1,169 | 23% | 5,080 | 18% | 6,405 | 13% | 8,945 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,238 | 16% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,127 | 13% | 8,800 | 11% | 9,900 | 9% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,018 | 13% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,264 | 12% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 840 | 12% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 728 | 11% | 6,900 | 8% | 8,700 | 6% | 11,790 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:15 PM to 6:15 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 1,474 | 8% | 18,050 | 8% | 18,850 | 6% | 25,545 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:15 AM to 9:15 AM | 14.4 ![E](/src/mta_od_data/bullets/E.svg) | 14.4 | 1,470 | 7% | 20,672 | 7% | 20,905 | 5% | 28,330 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 641 | 10% | 6,720 | 8% | 8,400 | 6% | 10,872 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:45 PM to 5:45 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 549 | 7% | 8,000 | 6% | 9,800 | 4% | 12,684 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 157 | 19% | 825 | 7% | 2,175 | 5% | 2,948 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Sunday | 11:45 AM to 12:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 152 | 18% | 825 | 7% | 2,175 | 5% | 2,948 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 704 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 784 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Saturday | 3:00 PM to 4:00 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 233 | 11% | 2,200 | 4% | 5,800 | 3% | 7,860 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 239 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 8:00 PM to 9:00 PM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 37 | 7% | 500 | 3% | 1,100 | 3% | 1,450 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 10:30 AM to 11:30 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 99 | 7% | 1,500 | 3% | 3,300 | 2% | 4,350 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.3 | 19,164 | 63% | 30,183 | 58% | 33,266 | 43% | 45,081 |
| 53 St | Queens Plaza | Court Sq-23 St | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 25.3 | 17,537 | 55% | 32,033 | 51% | 34,716 | 37% | 47,046 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 23.6 | 17,385 | 57% | 30,347 | 53% | 32,590 | 39% | 44,165 |
| 53 St | Court Sq-23 St | Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6.2 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.6 | 16,844 | 54% | 31,318 | 50% | 33,815 | 37% | 45,825 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 18.1 | 16,722 | 66% | 25,345 | 64% | 26,283 | 47% | 35,618 |
| Canarsie | 3 Av | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 16,295 | 70% | 23,200 | 70% | 23,200 | 52% | 31,440 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 16,273 | 71% | 23,009 | 71% | 23,009 | 52% | 31,181 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 16,210 | 58% | 27,800 | 57% | 28,600 | 43% | 37,700 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17.4 ![L](/src/mta_od_data/bullets/L.svg) | 17.4 | 15,868 | 79% | 20,204 | 79% | 20,204 | 58% | 27,380 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:00 AM to 9:00 AM | 20.4 ![L](/src/mta_od_data/bullets/L.svg) | 20.4 | 15,506 | 65% | 23,684 | 65% | 23,684 | 48% | 32,096 |
| Canarsie | 14 St-Union Sq | 3 Av | Weekday | 5:30 PM to 6:30 PM | 17.6 ![L](/src/mta_od_data/bullets/L.svg) | 17.6 | 15,397 | 75% | 20,396 | 75% | 20,396 | 56% | 27,640 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 15,189 | 52% | 29,100 | 51% | 29,700 | 39% | 39,150 |
| Lexington Av express | 125 St | 86 St | Weekday | 7:15 AM to 8:15 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 14,699 | 51% | 29,100 | 49% | 29,700 | 38% | 39,150 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 18.3 | 14,505 | 57% | 25,602 | 55% | 26,607 | 40% | 36,057 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | Weekday | 4:45 PM to 5:45 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6.2 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.6 | 14,450 | 46% | 31,318 | 43% | 33,815 | 32% | 45,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 14,182 | 40% | 35,090 | 40% | 35,090 | 31% | 46,255 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 14,141 | 46% | 30,487 | 44% | 32,388 | 31% | 45,073 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 14,137 | 72% | 19,720 | 72% | 19,720 | 53% | 26,724 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | Weekday | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 14,079 | 32% | 43,500 | 32% | 43,500 | 24% | 58,950 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6.2 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 22.3 | 14,073 | 51% | 27,362 | 46% | 30,591 | 34% | 41,456 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 7:30 AM to 8:30 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 14,041 | 41% | 33,880 | 41% | 33,880 | 31% | 44,660 |
| Lexington Av express | Grand Central-42 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 13,991 | 50% | 27,800 | 49% | 28,600 | 37% | 37,700 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 13,836 | 46% | 30,400 | 45% | 30,800 | 34% | 40,600 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,637 | 55% | 24,800 | 49% | 28,000 | 38% | 36,240 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,486 | 47% | 28,603 | 44% | 30,390 | 32% | 42,292 |
| Lexington Av express | 59 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 13,408 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | Weekday | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 13,160 | 40% | 32,670 | 40% | 32,670 | 31% | 43,065 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,114 | 47% | 27,800 | 46% | 28,600 | 35% | 37,700 |
| Lexington Av express | 59 St | Grand Central-42 St | Weekday | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,012 | 47% | 27,800 | 45% | 28,600 | 35% | 37,700 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 12,938 | 45% | 28,603 | 43% | 30,390 | 31% | 42,292 |
| Canarsie | Lorimer St | Bedford Av | Weekday | 8:00 AM to 9:00 AM | 20.4 ![L](/src/mta_od_data/bullets/L.svg) | 20.4 | 12,934 | 55% | 23,684 | 55% | 23,684 | 40% | 32,096 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 12,922 | 30% | 43,500 | 30% | 43,500 | 22% | 58,950 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,769 | 59% | 21,680 | 51% | 25,200 | 39% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,751 | 39% | 32,670 | 39% | 32,670 | 30% | 43,065 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,751 | 39% | 32,670 | 39% | 32,670 | 30% | 43,065 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,684 | 63% | 20,100 | 58% | 22,000 | 44% | 29,000 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 12,657 | 56% | 22,600 | 52% | 24,200 | 40% | 31,900 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,633 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 20.8 | 12,601 | 46% | 27,353 | 43% | 29,329 | 31% | 40,814 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 12,593 | 53% | 23,900 | 50% | 25,300 | 38% | 33,350 |
| Broadway express | 14 St-Union Sq | Canal St | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 12,490 | 54% | 23,240 | 47% | 26,600 | 36% | 34,428 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 12,281 | 53% | 23,340 | 45% | 27,100 | 34% | 36,558 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 12,095 | 64% | 18,800 | 58% | 20,900 | 44% | 27,550 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 12,039 | 43% | 27,800 | 42% | 28,600 | 32% | 37,700 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | Weekday | 5:00 PM to 6:00 PM | 15.6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 11,935 | 41% | 28,841 | 39% | 30,470 | 28% | 42,417 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,823 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,747 | 54% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 11,737 | 39% | 30,400 | 38% | 30,800 | 29% | 40,600 |
| Lexington Av express | 86 St | 125 St | Weekday | 4:45 PM to 5:45 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 10 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 11,725 | 47% | 25,200 | 44% | 26,400 | 34% | 34,800 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,711 | 47% | 24,800 | 42% | 28,000 | 32% | 36,240 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | Weekday | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 11,675 | 39% | 30,250 | 39% | 30,250 | 29% | 39,875 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 11,641 | 50% | 23,240 | 44% | 26,600 | 34% | 34,428 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,527 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 11,526 | 50% | 23,250 | 43% | 27,050 | 32% | 36,345 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8.6 ![B](/src/mta_od_data/bullets/B.svg) | 17.6 | 11,422 | 54% | 21,001 | 46% | 25,045 | 34% | 33,688 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8.6 ![B](/src/mta_od_data/bullets/B.svg) | 17.6 | 11,414 | 54% | 21,001 | 46% | 25,045 | 34% | 33,688 |
| Canarsie | Bedford Av | Lorimer St | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 11,414 | 58% | 19,720 | 58% | 19,720 | 43% | 26,724 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 11,407 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 11,386 | 39% | 29,040 | 39% | 29,040 | 30% | 38,280 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 11,334 | 57% | 20,040 | 47% | 24,200 | 35% | 32,508 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 11,289 | 33% | 33,880 | 33% | 33,880 | 25% | 44,660 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,258 | 45% | 24,800 | 40% | 28,000 | 31% | 36,240 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,241 | 56% | 20,100 | 51% | 22,000 | 39% | 29,000 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,209 | 52% | 21,690 | 44% | 25,650 | 32% | 34,533 |
| Canarsie | Graham Av | Lorimer St | Weekday | 8:00 AM to 9:00 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 11,161 | 49% | 23,009 | 49% | 23,009 | 36% | 31,181 |
| Broadway-7 Av express | 14 St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 11,134 | 49% | 22,600 | 46% | 24,200 | 35% | 31,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,084 | 35% | 31,460 | 35% | 31,460 | 27% | 41,470 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7.2 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.2 | 10,960 | 48% | 22,845 | 43% | 25,779 | 31% | 34,935 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 9.4 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 18.4 | 10,911 | 49% | 22,341 | 42% | 26,234 | 31% | 35,289 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,888 | 47% | 23,200 | 47% | 23,200 | 34% | 32,400 |
| Broadway-7 Av express | 96 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 10,837 | 48% | 22,600 | 45% | 24,200 | 34% | 31,900 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Weekday | 5:15 PM to 6:15 PM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 12.9 | 10,785 | 68% | 15,965 | 60% | 18,098 | 44% | 24,526 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 10,754 | 70% | 15,290 | 68% | 15,730 | 52% | 20,735 |
| Broadway-7 Av express | Chambers St | 14 St | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 10,665 | 53% | 20,100 | 48% | 22,000 | 37% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 10,644 | 31% | 33,880 | 31% | 33,880 | 24% | 44,660 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 10,632 | 31% | 33,880 | 31% | 33,880 | 24% | 44,660 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 10,603 | 37% | 29,040 | 37% | 29,040 | 28% | 38,280 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 10,571 | 61% | 17,402 | 55% | 19,224 | 41% | 26,052 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 10,508 | 35% | 30,250 | 35% | 30,250 | 26% | 39,875 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | Weekday | 5:15 PM to 6:15 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 10,474 | 60% | 17,402 | 54% | 19,224 | 40% | 26,052 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:15 PM to 6:15 PM | 10.2 ![F](/src/mta_od_data/bullets/F.svg) 7.8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,414 | 48% | 21,918 | 41% | 25,295 | 30% | 34,279 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,401 | 59% | 17,600 | 53% | 19,800 | 40% | 26,100 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,385 | 43% | 23,900 | 41% | 25,300 | 31% | 33,350 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,336 | 36% | 28,410 | 33% | 31,250 | 25% | 41,241 |
| Canarsie | Grand St | Graham Av | Weekday | 8:00 AM to 9:00 AM | 20.4 ![L](/src/mta_od_data/bullets/L.svg) | 20.4 | 10,307 | 44% | 23,684 | 44% | 23,684 | 32% | 32,096 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 15.6 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.6 | 10,298 | 34% | 29,882 | 32% | 31,783 | 23% | 44,228 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 23.0 | 10,293 | 37% | 27,830 | 37% | 27,830 | 28% | 36,685 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | Weekday | 8:15 AM to 9:15 AM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 12.7 | 10,265 | 65% | 15,760 | 58% | 17,839 | 42% | 24,175 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,244 | 51% | 20,120 | 43% | 23,800 | 33% | 30,804 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | Weekday | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 10,214 | 44% | 23,340 | 38% | 27,100 | 28% | 36,558 |
| 53 St | 7 Av | 5 Av/53 St | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 10,144 | 47% | 21,750 | 47% | 21,750 | 34% | 29,475 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Weekday | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8.2 ![M](/src/mta_od_data/bullets/M.svg) | 23.2 | 10,118 | 34% | 29,405 | 32% | 31,289 | 24% | 42,402 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,104 | 32% | 31,460 | 32% | 31,460 | 24% | 41,470 |
| 6 Av local | 34 St-Herald Sq | 23 St | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,084 | 45% | 22,640 | 40% | 25,520 | 29% | 34,584 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,042 | 32% | 31,460 | 32% | 31,460 | 24% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 10,004 | 30% | 33,880 | 30% | 33,880 | 22% | 44,660 |
| 6 Av local | 23 St | 14 St | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,934 | 44% | 22,640 | 39% | 25,520 | 29% | 34,584 |
| Canarsie | Lorimer St | Graham Av | Weekday | 5:15 PM to 6:15 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 9,886 | 52% | 19,044 | 52% | 19,044 | 38% | 25,808 |
| Canarsie | Montrose Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 9,883 | 43% | 23,200 | 43% | 23,200 | 31% | 31,440 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,865 | 45% | 21,690 | 38% | 25,650 | 29% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 9,834 | 45% | 21,690 | 38% | 25,650 | 28% | 34,533 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 9,805 | 64% | 15,290 | 62% | 15,730 | 47% | 20,735 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,790 | 35% | 27,996 | 33% | 29,626 | 24% | 41,238 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,789 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| Lexington Av local | 77 St | 68 St-Hunter College | Weekday | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 9,783 | 44% | 22,000 | 44% | 22,000 | 34% | 29,000 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,758 | 45% | 21,690 | 38% | 25,650 | 28% | 34,533 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Weekday | 5:15 PM to 6:15 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 9,670 | 56% | 17,402 | 50% | 19,224 | 37% | 26,052 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 4:45 PM to 5:45 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.4 | 9,622 | 43% | 22,552 | 37% | 26,305 | 27% | 35,591 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Weekday | 5:15 PM to 6:15 PM | 10.8 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.8 | 9,612 | 61% | 15,787 | 56% | 17,076 | 42% | 23,141 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 25.0 | 9,510 | 36% | 26,500 | 35% | 27,500 | 26% | 36,250 |
| 6 Av local | 14 St | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,495 | 42% | 22,640 | 37% | 25,520 | 27% | 34,584 |
| Flushing local | 69 St | 74 St-Broadway | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 23.0 | 9,472 | 34% | 27,830 | 34% | 27,830 | 26% | 36,685 |
| Flushing local | 61 St-Woodside | 69 St | Weekday | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) 11 ![7](/src/mta_od_data/bullets/7.svg) | 23.0 | 9,440 | 34% | 27,830 | 34% | 27,830 | 26% | 36,685 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,432 | 43% | 21,750 | 43% | 21,750 | 31% | 30,375 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,410 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 9,364 | 30% | 31,460 | 30% | 31,460 | 23% | 41,470 |
| Fulton St express | Utica Av | Nostrand Av | Weekday | 7:30 AM to 8:30 AM | 15.6 ![A](/src/mta_od_data/bullets/A.svg) | 15.6 | 9,346 | 41% | 22,595 | 41% | 22,595 | 30% | 31,555 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 9,338 | 38% | 24,900 | 33% | 28,500 | 24% | 38,370 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,254 | 46% | 20,130 | 38% | 24,250 | 28% | 32,721 |
| Canarsie | Morgan Av | Montrose Av | Weekday | 7:45 AM to 8:45 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 9,254 | 40% | 23,009 | 40% | 23,009 | 30% | 31,181 |
| Broadway-7 Av express | 72 St | 96 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 9,206 | 46% | 20,100 | 42% | 22,000 | 32% | 29,000 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,202 | 29% | 31,850 | 27% | 34,050 | 21% | 44,865 |
| Canarsie | Graham Av | Grand St | Weekday | 5:15 PM to 6:15 PM | 16.8 ![L](/src/mta_od_data/bullets/L.svg) | 16.8 | 9,182 | 47% | 19,529 | 47% | 19,529 | 35% | 26,465 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Weekday | 8:15 AM to 9:15 AM | 10.1 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 11.9 | 9,096 | 64% | 14,323 | 54% | 16,713 | 40% | 22,649 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,052 | 45% | 20,130 | 37% | 24,250 | 28% | 32,721 |
| Lexington Av local | 59 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 9.4 ![6](/src/mta_od_data/bullets/6.svg) 9.4 ![6X](/src/mta_od_data/bullets/6X.svg) | 18.8 | 9,045 | 44% | 20,718 | 44% | 20,718 | 33% | 27,311 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 9,037 | 40% | 22,640 | 35% | 25,520 | 26% | 34,584 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10.4 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.4 | 9,017 | 42% | 21,359 | 42% | 21,359 | 32% | 28,155 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | Weekday | 5:00 PM to 6:00 PM | 14.8 ![F](/src/mta_od_data/bullets/F.svg) 8.2 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 8,952 | 31% | 28,992 | 29% | 30,965 | 21% | 41,963 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,940 | 41% | 21,690 | 35% | 25,650 | 26% | 34,533 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,853 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| Canarsie | Jefferson St | Morgan Av | Weekday | 7:45 AM to 8:45 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 8,841 | 38% | 23,200 | 38% | 23,200 | 28% | 31,440 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 8,728 | 37% | 23,340 | 32% | 27,100 | 24% | 36,558 |
| Eastern Pkwy express | Nevins St | Borough Hall | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 8,709 | 36% | 23,900 | 34% | 25,300 | 26% | 33,350 |
| Canarsie | Grand St | Montrose Av | Weekday | 5:00 PM to 6:00 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 8,700 | 46% | 19,044 | 46% | 19,044 | 34% | 25,808 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,694 | 29% | 30,130 | 27% | 32,650 | 20% | 43,053 |
| Lexington Av local | 86 St | 77 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9.6 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.6 | 8,681 | 40% | 21,541 | 40% | 21,541 | 31% | 28,395 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 8,556 | 102% | 8,360 | 88% | 9,680 | 67% | 12,760 |
| 53 St | 5 Av/53 St | 7 Av | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 8,553 | 43% | 19,900 | 42% | 20,300 | 31% | 27,510 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,509 | 38% | 22,600 | 35% | 24,200 | 27% | 31,900 |
| Eastern Pkwy express | Atlantic Av | Nevins St | Weekday | 8:15 AM to 9:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,492 | 38% | 22,600 | 35% | 24,200 | 27% | 31,900 |
| 8 Av local | 42 St-PABT | 50 St | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,466 | 30% | 27,996 | 29% | 29,626 | 21% | 40,338 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,420 | 51% | 16,500 | 51% | 16,500 | 39% | 21,750 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,371 | 52% | 16,200 | 48% | 17,400 | 35% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,357 | 41% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,314 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| Lexington Av local | Grand Central-42 St | 33 St | Weekday | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 8,266 | 40% | 20,900 | 40% | 20,900 | 30% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | Weekday | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 8,257 | 33% | 25,200 | 31% | 26,400 | 24% | 34,800 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Weekday | 8:15 AM to 9:15 AM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 1.6 ![M](/src/mta_od_data/bullets/M.svg) | 12.4 | 8,238 | 53% | 15,555 | 47% | 17,580 | 35% | 23,824 |
| Canarsie | Montrose Av | Morgan Av | Weekday | 5:00 PM to 6:00 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 8,216 | 43% | 19,044 | 43% | 19,044 | 32% | 25,808 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,205 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,201 | 46% | 17,740 | 39% | 21,300 | 29% | 28,458 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | Weekday | 8:15 AM to 9:15 AM | 11.8 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.8 | 8,197 | 34% | 24,467 | 30% | 27,516 | 22% | 37,289 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,179 | 26% | 31,850 | 24% | 34,050 | 18% | 44,865 |
| Canarsie | DeKalb Av | Jefferson St | Weekday | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 8,142 | 35% | 23,200 | 35% | 23,200 | 26% | 31,440 |
| Fulton St express | Nostrand Av | Utica Av | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,139 | 37% | 21,750 | 37% | 21,750 | 27% | 30,375 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | Weekday | 4:00 PM to 5:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 8,109 | 84% | 9,680 | 74% | 10,890 | 56% | 14,355 |
| 6 Av local | 14 St | 23 St | Weekday | 8:30 AM to 9:30 AM | 11.8 ![F](/src/mta_od_data/bullets/F.svg) 8.2 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,104 | 35% | 23,442 | 30% | 26,615 | 22% | 36,068 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,051 | 37% | 21,780 | 31% | 25,700 | 23% | 34,746 |
| 6 Av local | 23 St | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 11.2 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.2 | 8,050 | 34% | 23,443 | 30% | 26,714 | 22% | 36,202 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,029 | 43% | 18,700 | 43% | 18,700 | 33% | 24,650 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,001 | 46% | 17,330 | 37% | 21,350 | 28% | 28,671 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,977 | 52% | 15,290 | 51% | 15,730 | 38% | 20,735 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 7,951 | 23% | 35,090 | 23% | 35,090 | 17% | 46,255 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 7,919 | 55% | 14,350 | 50% | 15,950 | 37% | 21,615 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | Weekday | 8:15 AM to 9:15 AM | 8.6 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.6 | 7,907 | 43% | 18,239 | 36% | 22,166 | 27% | 29,727 |
| Fulton St express | Broadway Junction | Utica Av | Weekday | 7:15 AM to 8:15 AM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) | 14.4 | 7,905 | 38% | 20,672 | 38% | 20,905 | 27% | 29,195 |
| Culver local | Carroll St | Bergen St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,868 | 40% | 19,775 | 35% | 22,475 | 26% | 30,728 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,851 | 48% | 16,500 | 48% | 16,500 | 36% | 21,750 |
| 6 Av local | W 4 St-Wash Sq | 14 St | Weekday | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 7,849 | 33% | 23,560 | 29% | 26,680 | 22% | 36,156 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9.2 ![M](/src/mta_od_data/bullets/M.svg) | 19.2 | 7,827 | 36% | 21,475 | 31% | 25,199 | 23% | 34,149 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 13.4 | 7,823 | 45% | 17,197 | 41% | 18,965 | 30% | 25,701 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | Weekday | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 7,756 | 30% | 26,146 | 28% | 28,176 | 20% | 38,373 |
| Astoria | 36 Av | 39 Av-Dutch Kills | Weekday | 8:15 AM to 9:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 7,734 | 35% | 22,400 | 35% | 22,400 | 27% | 28,992 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 8:15 AM to 9:15 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 7,727 | 32% | 23,900 | 31% | 25,300 | 23% | 33,350 |
| Lexington Av local | Grand Central-42 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,724 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| 8 Av local | 50 St | 42 St-PABT | Weekday | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![C](/src/mta_od_data/bullets/C.svg) | 17.4 | 7,709 | 35% | 21,840 | 31% | 24,511 | 23% | 33,388 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,688 | 35% | 21,750 | 35% | 21,750 | 25% | 30,375 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 22.0 | 7,659 | 34% | 22,700 | 32% | 24,200 | 24% | 31,900 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,600 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,593 | 25% | 30,130 | 23% | 32,650 | 18% | 43,053 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:30 AM to 9:30 AM | 10.1 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 11.9 | 7,579 | 53% | 14,323 | 45% | 16,713 | 33% | 22,649 |
| Canarsie | 6 Av | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 17.4 ![L](/src/mta_od_data/bullets/L.svg) | 17.4 | 7,537 | 37% | 20,204 | 37% | 20,204 | 28% | 27,380 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 7,537 | 33% | 22,600 | 31% | 24,200 | 24% | 31,900 |
| Flushing express | 74 St-Broadway | Junction Blvd | Weekday | 5:15 PM to 6:15 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 7,525 | 49% | 15,290 | 48% | 15,730 | 36% | 20,735 |
| Canarsie | Morgan Av | Jefferson St | Weekday | 5:15 PM to 6:15 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 7,522 | 39% | 19,044 | 39% | 19,044 | 29% | 25,808 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | Weekday | 5:15 PM to 6:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 7,503 | 46% | 16,180 | 38% | 19,900 | 28% | 26,646 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Weekday | 5:00 PM to 6:00 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 13.4 | 7,478 | 43% | 17,197 | 39% | 18,965 | 29% | 25,701 |
| Lexington Av local | 51 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,473 | 36% | 20,900 | 36% | 20,900 | 27% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,457 | 37% | 20,100 | 34% | 22,000 | 26% | 29,000 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | Weekday | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 7,440 | 28% | 26,500 | 27% | 27,500 | 21% | 36,250 |
| Lexington Av local | 33 St | 28 St | Weekday | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,425 | 34% | 22,000 | 34% | 22,000 | 26% | 29,000 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,422 | 46% | 16,200 | 43% | 17,400 | 31% | 23,580 |
| Broadway local | 57 St-7 Av | 49 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 7,421 | 23% | 31,850 | 22% | 34,050 | 17% | 44,865 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,399 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,398 | 55% | 13,520 | 48% | 15,400 | 37% | 19,932 |
| Broadway-7 Av local | 72 St | 79 St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,357 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| Astoria | Broadway | 36 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,294 | 35% | 21,000 | 35% | 21,000 | 27% | 27,180 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,292 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,288 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,283 | 39% | 18,700 | 39% | 18,700 | 30% | 24,650 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,259 | 54% | 13,520 | 47% | 15,400 | 36% | 19,932 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,257 | 44% | 16,500 | 39% | 18,700 | 29% | 24,650 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | Weekday | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 7,246 | 33% | 21,750 | 33% | 21,750 | 25% | 29,475 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 7,244 | 30% | 23,900 | 29% | 25,300 | 22% | 33,350 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,232 | 41% | 17,800 | 37% | 19,800 | 28% | 26,100 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,214 | 39% | 18,700 | 39% | 18,700 | 29% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 7,182 | 47% | 15,200 | 47% | 15,400 | 35% | 20,300 |
| 8 Av local | 23 St | 34 St-Penn Station | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6.2 ![C](/src/mta_od_data/bullets/C.svg) | 19.2 | 7,175 | 29% | 24,468 | 27% | 26,942 | 20% | 36,706 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,148 | 50% | 14,350 | 45% | 15,950 | 33% | 21,615 |
| Fulton St express | Utica Av | Broadway Junction | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,142 | 33% | 21,750 | 33% | 21,750 | 24% | 30,375 |
| Broadway local | 23 St | 28 St | Saturday | 4:00 PM to 5:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,137 | 101% | 7,070 | 46% | 15,650 | 34% | 20,697 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | Weekday | 7:30 AM to 8:30 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 7,135 | 32% | 22,040 | 32% | 22,040 | 24% | 29,868 |
| Broadway local | 49 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,126 | 24% | 30,130 | 22% | 32,650 | 17% | 43,053 |
| Lexington Av local | 33 St | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,124 | 34% | 20,900 | 34% | 20,900 | 26% | 27,550 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,113 | 43% | 16,500 | 43% | 16,500 | 33% | 21,750 |
| Culver local | Bergen St | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,061 | 49% | 14,350 | 44% | 15,950 | 33% | 21,615 |
| Lexington Av local | 28 St | 23 St-Baruch College | Weekday | 4:45 PM to 5:45 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,033 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | Weekday | 8:30 AM to 9:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,028 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | Weekday | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 7,020 | 35% | 20,200 | 32% | 22,000 | 24% | 29,000 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,007 | 36% | 19,280 | 36% | 19,600 | 28% | 25,368 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | Weekday | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,994 | 35% | 19,800 | 35% | 19,800 | 27% | 26,100 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,982 | 39% | 17,920 | 33% | 20,880 | 25% | 28,296 |
| Canarsie | 14 St-Union Sq | 6 Av | Weekday | 8:15 AM to 9:15 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 6,975 | 30% | 23,009 | 30% | 23,009 | 22% | 31,181 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,965 | 32% | 21,750 | 32% | 21,750 | 23% | 30,375 |
| Canarsie | Jefferson St | DeKalb Av | Weekday | 4:45 PM to 5:45 PM | 15.4 ![L](/src/mta_od_data/bullets/L.svg) | 15.4 | 6,934 | 39% | 17,884 | 39% | 17,884 | 29% | 24,236 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,932 | 43% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| 53 St | 50 St | 7 Av | Weekday | 4:45 PM to 5:45 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,896 | 32% | 21,750 | 32% | 21,750 | 23% | 29,475 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,881 | 42% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 6,879 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| 8 Av local | 14 St | 23 St | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 6,838 | 28% | 24,296 | 26% | 26,726 | 19% | 36,408 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,838 | 82% | 8,360 | 71% | 9,680 | 54% | 12,760 |
| 8 Av express | Chambers St | Canal St | Weekday | 8:15 AM to 9:15 AM | 15.6 ![A](/src/mta_od_data/bullets/A.svg) | 15.6 | 6,790 | 30% | 22,595 | 30% | 22,595 | 22% | 31,555 |
| Flushing local | 74 St-Broadway | 69 St | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,777 | 44% | 15,290 | 43% | 15,730 | 33% | 20,735 |
| Flushing local | 69 St | 61 St-Woodside | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,777 | 44% | 15,290 | 43% | 15,730 | 33% | 20,735 |
| 8 Av express | 14 St | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,769 | 31% | 21,750 | 31% | 21,750 | 22% | 30,375 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | Weekday | 8:00 AM to 9:00 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 6,768 | 28% | 23,900 | 27% | 25,300 | 20% | 33,350 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | Weekday | 8:15 AM to 9:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,748 | 54% | 12,500 | 47% | 14,500 | 33% | 20,250 |
| Lexington Av local | 68 St-Hunter College | 77 St | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,743 | 32% | 20,900 | 32% | 20,900 | 24% | 27,550 |
| Broadway-7 Av local | 79 St | 72 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,720 | 34% | 19,800 | 34% | 19,800 | 26% | 26,100 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,719 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,712 | 22% | 30,130 | 21% | 32,650 | 16% | 43,053 |
| Culver local | Smith-9 Sts | Carroll St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 6,690 | 34% | 19,775 | 30% | 22,475 | 22% | 30,728 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 6,683 | 53% | 12,600 | 51% | 13,200 | 38% | 17,400 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,681 | 41% | 16,200 | 38% | 17,400 | 28% | 23,580 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,664 | 56% | 11,960 | 48% | 14,000 | 37% | 18,120 |
| 8 Av express | Canal St | Chambers St | Weekday | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) | 14.4 | 6,653 | 32% | 20,672 | 32% | 20,905 | 23% | 29,195 |
| Broadway local | 23 St | 14 St-Union Sq | Saturday | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,650 | 94% | 7,070 | 42% | 15,650 | 32% | 20,697 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 6,618 | 28% | 23,900 | 26% | 25,300 | 20% | 33,350 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,611 | 55% | 11,960 | 47% | 14,000 | 36% | 18,120 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7.4 ![M](/src/mta_od_data/bullets/M.svg) | 16.4 | 6,601 | 37% | 17,701 | 30% | 21,688 | 22% | 29,391 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,600 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,597 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Astoria | 39 Av-Dutch Kills | 36 Av | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,587 | 34% | 19,280 | 34% | 19,600 | 26% | 25,368 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,579 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 6,561 | 58% | 11,300 | 54% | 12,100 | 41% | 15,950 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,555 | 46% | 14,350 | 41% | 15,950 | 30% | 21,615 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | Weekday | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 6,552 | 27% | 23,900 | 26% | 25,300 | 20% | 33,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 6,531 | 35% | 18,700 | 35% | 18,700 | 26% | 24,650 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,484 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 6,465 | 23% | 28,603 | 21% | 30,390 | 16% | 41,392 |
| Broadway local | 14 St-Union Sq | 23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,445 | 101% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,439 | 101% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| Queens Blvd local | 36 St | Steinway St | Weekday | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 6,436 | 73% | 8,800 | 28% | 23,200 | 20% | 31,440 |
| Culver local | 4 Av-9 St | Smith-9 Sts | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,425 | 34% | 18,950 | 30% | 21,750 | 22% | 29,715 |
| Lexington Av local | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,407 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,395 | 47% | 13,520 | 42% | 15,400 | 32% | 19,932 |
| 53 St | 7 Av | 50 St | Weekday | 5:00 PM to 6:00 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 6,393 | 35% | 18,050 | 34% | 18,850 | 25% | 25,545 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,385 | 42% | 15,200 | 41% | 15,400 | 31% | 20,300 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | Weekday | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,385 | 32% | 20,100 | 29% | 22,000 | 22% | 29,000 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | Weekday | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,376 | 36% | 17,600 | 36% | 17,600 | 27% | 23,200 |
| Fulton St express | Euclid Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,376 | 29% | 21,750 | 29% | 21,750 | 21% | 30,375 |
| Broadway-7 Av local | 79 St | 86 St | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,369 | 42% | 15,200 | 41% | 15,400 | 31% | 20,300 |
| Lexington Av local | 103 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 6,337 | 29% | 22,000 | 29% | 22,000 | 22% | 29,000 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 6,334 | 38% | 16,500 | 38% | 16,500 | 29% | 21,750 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,318 | 36% | 17,600 | 32% | 19,800 | 24% | 26,100 |
| 8 Av express | W 4 St-Wash Sq | Canal St | Weekday | 5:00 PM to 6:00 PM | 14.6 ![A](/src/mta_od_data/bullets/A.svg) | 14.6 | 6,307 | 30% | 20,978 | 30% | 21,145 | 21% | 29,530 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,296 | 38% | 16,500 | 38% | 16,500 | 29% | 21,750 |
| Flushing express | Junction Blvd | Mets-Willets Point | Weekday | 5:15 PM to 6:15 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 6,281 | 45% | 13,860 | 43% | 14,520 | 33% | 19,140 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7.6 ![3](/src/mta_od_data/bullets/3.svg) | 17.6 | 6,253 | 36% | 17,141 | 32% | 19,341 | 25% | 25,495 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,234 | 46% | 13,520 | 40% | 15,400 | 31% | 19,932 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,216 | 21% | 30,130 | 19% | 32,650 | 14% | 43,053 |
| Eastern Pkwy express | Nevins St | Atlantic Av | Weekday | 6:00 PM to 7:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,208 | 33% | 18,900 | 30% | 20,900 | 23% | 27,550 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,207 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| Eastern Pkwy express | Borough Hall | Nevins St | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,200 | 33% | 18,900 | 30% | 20,900 | 23% | 27,550 |
| Broadway-7 Av local | 86 St | 79 St | Weekday | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,199 | 31% | 19,800 | 31% | 19,800 | 24% | 26,100 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,185 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,185 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Broadway local | 28 St | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,177 | 97% | 6,350 | 43% | 14,250 | 33% | 18,885 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,159 | 40% | 15,290 | 39% | 15,730 | 30% | 20,735 |
| Eastern Pkwy local | Hoyt St | Borough Hall | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,146 | 37% | 16,500 | 33% | 18,700 | 25% | 24,650 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,136 | 57% | 10,840 | 49% | 12,600 | 38% | 16,308 |
| 8 Av express | Canal St | W 4 St-Wash Sq | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,121 | 26% | 23,200 | 26% | 23,200 | 19% | 32,400 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,115 | 56% | 10,840 | 49% | 12,600 | 37% | 16,308 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Culver local | 7 Av | 4 Av-9 St | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 6,099 | 29% | 20,800 | 26% | 23,200 | 19% | 31,680 |
| Lexington Av local | 28 St | 33 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,091 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,066 | 30% | 20,100 | 28% | 22,000 | 21% | 29,000 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | Weekday | 7:00 AM to 8:00 AM | 9.2 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.2 | 6,058 | 31% | 19,825 | 26% | 23,749 | 19% | 32,184 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:45 AM to 8:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,041 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Eastern Pkwy local | Atlantic Av | Nevins St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,038 | 37% | 16,500 | 32% | 18,700 | 24% | 24,650 |
| 4 Av express | 59 St | 36 St | Weekday | 7:15 AM to 8:15 AM | 11 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,022 | 43% | 14,120 | 39% | 15,400 | 30% | 19,932 |
| 8 Av express | 145 St | 125 St | Weekday | 8:15 AM to 9:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,022 | 48% | 12,500 | 42% | 14,500 | 30% | 20,250 |
| Astoria | 36 Av | Broadway | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 5,996 | 31% | 19,280 | 31% | 19,600 | 24% | 25,368 |
| Culver local | Bergen St | Carroll St | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,976 | 35% | 17,100 | 29% | 20,300 | 22% | 27,750 |
| Lexington Av local | 86 St | 96 St | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,968 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,966 | 27% | 21,750 | 27% | 21,750 | 20% | 29,475 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | Weekday | 5:15 PM to 6:15 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 5,947 | 31% | 19,044 | 31% | 19,044 | 23% | 25,808 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,919 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| 8 Av local | 34 St-Penn Station | 23 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 20.6 | 5,906 | 22% | 26,753 | 20% | 28,940 | 15% | 39,427 |
| Nostrand Av | Sterling St | President St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 5,890 | 31% | 18,800 | 28% | 20,900 | 21% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | Weekday | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,863 | 30% | 19,800 | 30% | 19,800 | 22% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,858 | 39% | 15,200 | 38% | 15,400 | 29% | 20,300 |
| Queens Blvd local | Steinway St | 46 St | Weekday | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,850 | 71% | 8,250 | 27% | 21,750 | 20% | 29,475 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,848 | 35% | 16,500 | 35% | 16,500 | 27% | 21,750 |
| Broadway local | Times Sq-42 St | 49 St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 5,838 | 19% | 30,130 | 18% | 32,650 | 14% | 43,053 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,820 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Lexington Av local | 110 St | 103 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,816 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,814 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,788 | 53% | 10,850 | 44% | 13,050 | 32% | 18,225 |
| Lexington Av local | 77 St | 86 St | Weekday | 4:45 PM to 5:45 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,773 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | Weekday | 8:30 AM to 9:30 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,760 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,751 | 25% | 23,200 | 25% | 23,200 | 18% | 32,400 |
| Jerome Av local | 170 St | 167 St | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 5,747 | 38% | 15,200 | 37% | 15,400 | 28% | 20,300 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,737 | 69% | 8,360 | 59% | 9,680 | 45% | 12,760 |
| Eastern Pkwy local | Borough Hall | Hoyt St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,726 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,721 | 35% | 16,400 | 31% | 18,700 | 23% | 24,650 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 5,715 | 25% | 22,600 | 24% | 24,200 | 18% | 31,900 |
| White Plains Rd local | Jackson Av | Prospect Av | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,683 | 40% | 14,100 | 34% | 16,500 | 26% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | Weekday | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,683 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,673 | 28% | 20,100 | 26% | 22,000 | 20% | 29,000 |
| Broadway-7 Av local | 86 St | 96 St | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,668 | 37% | 15,200 | 37% | 15,400 | 28% | 20,300 |
| Culver local | Jay St-MetroTech | Bergen St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 5,649 | 39% | 14,350 | 35% | 15,950 | 26% | 21,615 |
| 4 Av local | Union St | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,629 | 45% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| Queens Blvd local | 46 St | Northern Blvd | Weekday | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,626 | 68% | 8,250 | 26% | 21,750 | 19% | 29,475 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | Weekday | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,623 | 50% | 11,300 | 46% | 12,100 | 35% | 15,950 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,623 | 37% | 15,200 | 37% | 15,400 | 28% | 20,300 |
| Lexington Av local | 23 St-Baruch College | 28 St | Weekday | 8:15 AM to 9:15 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,610 | 27% | 20,900 | 27% | 20,900 | 20% | 27,550 |
| Eastern Pkwy local | Bergen St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,599 | 32% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| 8 Av express | 168 St | 145 St | Weekday | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,598 | 45% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| Lexington Av local | 96 St | 103 St | Weekday | 4:45 PM to 5:45 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 5,577 | 28% | 19,800 | 28% | 19,800 | 21% | 26,100 |
| Astoria | 30 Av | Broadway | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,561 | 26% | 21,000 | 26% | 21,000 | 20% | 27,180 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | Weekday | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,557 | 43% | 13,000 | 36% | 15,400 | 27% | 20,300 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | Saturday | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,556 | 88% | 6,350 | 39% | 14,250 | 29% | 18,885 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 4:30 PM to 5:30 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) | 10.4 | 5,543 | 42% | 13,272 | 37% | 15,105 | 26% | 21,095 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 5:15 PM to 6:15 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,531 | 23% | 24,200 | 23% | 24,200 | 17% | 31,900 |
| Lexington Av local | 103 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,527 | 30% | 18,700 | 30% | 18,700 | 22% | 24,650 |
| Queens Blvd local | Steinway St | 36 St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 5,526 | 28% | 19,530 | 24% | 23,490 | 17% | 31,833 |
| Jerome Av local | Mt Eden Av | 170 St | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 5,525 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Queens Blvd local | Northern Blvd | 65 St | Weekday | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,519 | 67% | 8,250 | 25% | 21,750 | 19% | 29,475 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | Weekday | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,501 | 67% | 8,250 | 25% | 21,750 | 19% | 29,475 |
| 8 Av local | W 4 St-Wash Sq | 14 St | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 5,493 | 23% | 24,296 | 21% | 26,726 | 15% | 36,408 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,491 | 23% | 24,200 | 23% | 24,200 | 17% | 31,900 |
| Broadway-7 Av local | 23 St | 28 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,424 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| SAS Phase 1 | 86 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,422 | 40% | 13,520 | 35% | 15,400 | 27% | 19,932 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,418 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Brighton express | Newkirk Plaza | Church Av | Weekday | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 5,406 | 43% | 12,500 | 37% | 14,500 | 27% | 20,250 |
| Eastern Pkwy local | Nevins St | Atlantic Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,405 | 31% | 17,600 | 27% | 19,800 | 21% | 26,100 |
| Lexington Av local | 116 St | 110 St | Weekday | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,391 | 26% | 20,900 | 26% | 20,900 | 20% | 27,550 |
| Nostrand Av | Winthrop St | Sterling St | Weekday | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,389 | 33% | 16,400 | 29% | 18,700 | 22% | 24,650 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Weekday | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,381 | 38% | 14,296 | 30% | 18,026 | 21% | 25,038 |
| Fulton St express | Broadway Junction | Euclid Av | Weekday | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,352 | 23% | 23,200 | 23% | 23,200 | 17% | 32,400 |
| 8 Av local | 23 St | 14 St | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,348 | 19% | 27,996 | 18% | 29,626 | 13% | 40,338 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,338 | 33% | 16,200 | 31% | 17,400 | 23% | 23,580 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Weekday | 4:30 PM to 5:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 15.6 | 5,337 | 30% | 17,703 | 25% | 21,690 | 18% | 30,142 |
| 8 Av express | 125 St | 145 St | Weekday | 5:15 PM to 6:15 PM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 5,319 | 46% | 11,539 | 39% | 13,655 | 28% | 19,070 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | Weekday | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 5,306 | 32% | 16,560 | 25% | 20,880 | 19% | 28,296 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | Weekday | 5:00 PM to 6:00 PM | 9.6 ![A](/src/mta_od_data/bullets/A.svg) | 9.6 | 5,285 | 45% | 11,811 | 38% | 13,895 | 27% | 19,405 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,283 | 32% | 16,500 | 28% | 18,700 | 21% | 24,650 |
| Broadway-7 Av local | 96 St | 86 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,281 | 27% | 19,800 | 27% | 19,800 | 20% | 26,100 |
| Broadway local | 49 St | 57 St-7 Av | Weekday | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 5,251 | 18% | 28,480 | 17% | 31,200 | 13% | 41,088 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,251 | 48% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| Eastern Pkwy local | Atlantic Av | Bergen St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,233 | 30% | 17,600 | 26% | 19,800 | 20% | 26,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,223 | 42% | 12,500 | 36% | 14,500 | 27% | 19,650 |
| Lexington Av local | 125 St | 116 St | Weekday | 7:15 AM to 8:15 AM | 10.6 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.6 | 5,222 | 26% | 20,441 | 26% | 20,441 | 19% | 26,945 |
| Culver local | Smith-9 Sts | 4 Av-9 St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,219 | 28% | 18,950 | 24% | 21,750 | 18% | 29,715 |
| White Plains Rd local | Prospect Av | Intervale Av | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 5,216 | 37% | 14,100 | 32% | 16,500 | 24% | 21,750 |
| Flushing express | Junction Blvd | 61 St-Woodside | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 5,215 | 29% | 18,150 | 29% | 18,150 | 22% | 23,925 |
| Culver local | Carroll St | Smith-9 Sts | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,206 | 28% | 18,375 | 25% | 21,025 | 18% | 28,702 |
| 8 Av local | Spring St | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 5,188 | 21% | 24,296 | 19% | 26,726 | 14% | 36,408 |
| Jerome Av local | 176 St | Mt Eden Av | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 5,183 | 31% | 16,500 | 31% | 16,500 | 24% | 21,750 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | Weekday | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,179 | 26% | 19,900 | 26% | 20,300 | 19% | 27,510 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | Weekday | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,159 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | Weekday | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 5,148 | 24% | 21,750 | 24% | 21,750 | 17% | 29,475 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,145 | 46% | 11,300 | 43% | 12,100 | 32% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 5,138 | 27% | 18,700 | 27% | 18,700 | 21% | 24,650 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,113 | 41% | 12,600 | 39% | 13,200 | 29% | 17,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | Weekday | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,105 | 22% | 23,200 | 22% | 23,200 | 16% | 32,400 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,093 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| White Plains Rd local | Intervale Av | Simpson St | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 5,082 | 36% | 14,100 | 31% | 16,500 | 23% | 21,750 |
| 8 Av local | W 4 St-Wash Sq | Spring St | Weekday | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 20.6 | 5,072 | 19% | 26,753 | 18% | 28,940 | 13% | 39,427 |
| Lexington Av local | 110 St | 116 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7.4 ![6](/src/mta_od_data/bullets/6.svg) | 15.4 | 5,071 | 30% | 16,959 | 30% | 16,959 | 23% | 22,355 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 9.6 ![A](/src/mta_od_data/bullets/A.svg) | 9.6 | 5,065 | 43% | 11,811 | 36% | 13,895 | 26% | 19,405 |
| 4 Av local | 45 St | 36 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,062 | 40% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| 4 Av local | 4 Av-9 St | Union St | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,041 | 40% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| 8 Av local | 81 St | 72 St | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 14.4 | 5,024 | 32% | 15,881 | 25% | 20,024 | 18% | 27,818 |
| Broadway-7 Av local | 28 St | 23 St | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,023 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 7:30 AM to 8:30 AM | 9.4 ![D](/src/mta_od_data/bullets/D.svg) | 9.4 | 5,022 | 44% | 11,491 | 38% | 13,184 | 29% | 17,064 |
| Jerome Av local | 167 St | 170 St | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,019 | 44% | 11,300 | 41% | 12,100 | 31% | 15,950 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,015 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | Weekday | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,014 | 27% | 18,700 | 27% | 18,700 | 20% | 24,650 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,012 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,005 | 27% | 18,800 | 24% | 20,900 | 18% | 27,550 |
| Broadway local | Prince St | 8 St-NYU | Saturday | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,004 | 71% | 7,070 | 32% | 15,650 | 24% | 20,697 |
| 8 Av express | W 4 St-Wash Sq | 14 St | Weekday | 8:15 AM to 9:15 AM | 16.6 ![A](/src/mta_od_data/bullets/A.svg) | 16.6 | 4,992 | 21% | 24,045 | 21% | 24,045 | 15% | 33,580 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 4,988 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,955 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| 4 Av local | Prospect Av | 4 Av-9 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,952 | 46% | 10,850 | 38% | 13,050 | 28% | 17,685 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,940 | 30% | 16,500 | 26% | 18,700 | 20% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,939 | 32% | 15,200 | 32% | 15,400 | 24% | 20,300 |
| 8 Av express | 145 St | 168 St | Weekday | 5:15 PM to 6:15 PM | 9.6 ![A](/src/mta_od_data/bullets/A.svg) | 9.6 | 4,924 | 42% | 11,811 | 35% | 13,895 | 25% | 19,405 |
| Broadway-7 Av local | 18 St | 23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,919 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Queens Blvd local | 36 St | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6.2 ![M](/src/mta_od_data/bullets/M.svg) | 15.2 | 4,917 | 30% | 16,567 | 24% | 20,258 | 18% | 27,453 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | Weekday | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 4,895 | 23% | 21,750 | 23% | 21,750 | 17% | 29,475 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | Weekday | 7:30 AM to 8:30 AM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 4,885 | 26% | 19,044 | 26% | 19,044 | 19% | 25,808 |
| 4 Av express | 36 St | 59 St | Weekday | 5:45 PM to 6:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,884 | 45% | 10,840 | 39% | 12,600 | 30% | 16,308 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,859 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,810 | 39% | 12,400 | 34% | 14,000 | 27% | 18,120 |
| Brighton express | Prospect Park | Church Av | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,789 | 44% | 10,850 | 37% | 13,050 | 26% | 18,225 |
| Queens Blvd local | 46 St | Steinway St | Weekday | 8:15 AM to 9:15 AM | 8.8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.8 | 4,789 | 27% | 17,585 | 22% | 21,781 | 16% | 29,517 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,781 | 27% | 17,600 | 24% | 19,800 | 18% | 26,100 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,765 | 38% | 12,400 | 34% | 14,000 | 26% | 18,120 |
| Nostrand Av | President St | Sterling St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 4,757 | 29% | 16,500 | 25% | 18,700 | 19% | 24,650 |
| White Plains Rd local | Simpson St | Freeman St | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 4,750 | 34% | 14,100 | 29% | 16,500 | 22% | 21,750 |
| Sea Beach | 8 Av | 59 St | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,745 | 38% | 12,400 | 34% | 14,000 | 26% | 18,120 |
| Lexington Av local | 116 St | 125 St | Weekday | 4:45 PM to 5:45 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 4,736 | 24% | 19,800 | 24% | 19,800 | 18% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 4,727 | 25% | 18,800 | 23% | 20,900 | 17% | 27,550 |
| Nostrand Av | Church Av | Winthrop St | Weekday | 7:00 AM to 8:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,690 | 31% | 15,200 | 27% | 17,600 | 20% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,687 | 27% | 17,600 | 27% | 17,600 | 20% | 23,200 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | Weekday | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,669 | 26% | 18,050 | 25% | 18,850 | 18% | 25,545 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,652 | 23% | 19,800 | 23% | 19,800 | 18% | 26,100 |
| 4 Av local | 25 St | Prospect Av | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,636 | 39% | 11,970 | 32% | 14,450 | 24% | 19,497 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 7:00 AM to 8:00 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,630 | 30% | 15,200 | 30% | 15,400 | 23% | 20,300 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 6.2 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 9.3 | 4,621 | 50% | 9,312 | 39% | 11,741 | 29% | 15,911 |
| Astoria | Broadway | 30 Av | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 4,603 | 24% | 19,280 | 23% | 19,600 | 18% | 25,368 |
| Culver local | 15 St-Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,598 | 24% | 18,950 | 21% | 21,750 | 15% | 29,715 |
| Broadway local | 8 St-NYU | Prince St | Saturday | 3:30 PM to 4:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,596 | 65% | 7,070 | 29% | 15,650 | 22% | 20,697 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,585 | 37% | 12,400 | 33% | 14,000 | 25% | 18,120 |
| Brighton local | Church Av | Parkside Av | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,581 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | Weekday | 7:30 AM to 8:30 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,567 | 37% | 12,400 | 33% | 14,000 | 25% | 18,120 |
| Jerome Av local | 170 St | Mt Eden Av | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,566 | 40% | 11,300 | 38% | 12,100 | 29% | 15,950 |
| Broadway-7 Av local | 14 St | 18 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,551 | 28% | 16,500 | 28% | 16,500 | 21% | 21,750 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | Weekday | 5:15 AM to 6:15 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,531 | 63% | 7,150 | 24% | 18,850 | 18% | 25,545 |
| SAS Phase 1 | 72 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,524 | 38% | 11,960 | 32% | 14,000 | 25% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | Weekday | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,513 | 32% | 13,900 | 32% | 14,300 | 24% | 18,850 |
| Broadway-7 Av local | 23 St | 18 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,512 | 23% | 19,800 | 23% | 19,800 | 17% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 4,508 | 14% | 31,460 | 14% | 31,460 | 11% | 41,470 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:00 PM to 6:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,500 | 36% | 12,400 | 32% | 14,000 | 25% | 18,120 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,498 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Brighton local | Parkside Av | Church Av | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,496 | 41% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Jamaica local | Kosciuszko St | Myrtle Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,494 | 35% | 12,960 | 32% | 13,920 | 24% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,486 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| 8 Av local | 72 St | 81 St | Weekday | 5:30 PM to 6:30 PM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 12.6 | 4,484 | 33% | 13,753 | 26% | 17,340 | 19% | 24,067 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,452 | 36% | 12,400 | 32% | 14,000 | 25% | 18,120 |
| 4 Av local | 36 St | 25 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,448 | 37% | 11,970 | 31% | 14,450 | 23% | 19,497 |
| Lexington Av local | Bleecker St | Astor Pl | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 4,432 | 22% | 19,800 | 22% | 19,800 | 17% | 26,100 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,425 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,414 | 27% | 16,200 | 25% | 17,400 | 19% | 23,580 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,411 | 22% | 19,900 | 22% | 20,300 | 16% | 28,350 |
| Jerome Av local | Burnside Av | 176 St | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 4,395 | 29% | 15,200 | 29% | 15,400 | 22% | 20,300 |
| 4 Av local | Atlantic Av | Union St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,394 | 35% | 12,500 | 30% | 14,500 | 22% | 19,650 |
| 8 Av local | 14 St | W 4 St-Wash Sq | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,391 | 16% | 27,996 | 15% | 29,626 | 11% | 40,338 |
| 8 Av local | 86 St | 81 St | Weekday | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 4,378 | 29% | 15,337 | 23% | 19,338 | 16% | 26,848 |
| Lexington Av local | Astor Pl | Bleecker St | Weekday | 5:15 PM to 6:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 4,377 | 23% | 18,700 | 23% | 18,700 | 18% | 24,650 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,342 | 33% | 13,300 | 28% | 15,400 | 21% | 20,300 |
| 8 Av local | Canal St | Spring St | Weekday | 5:30 PM to 6:30 PM | 12.4 ![E](/src/mta_od_data/bullets/E.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,321 | 18% | 23,825 | 16% | 26,646 | 12% | 36,317 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,321 | 26% | 16,500 | 23% | 18,700 | 18% | 24,650 |
| Pelham express | Parkchester | Hunts Point Av | Weekday | 7:00 AM to 8:00 AM | 10.6 ![6X](/src/mta_od_data/bullets/6X.svg) | 10.6 | 4,320 | 40% | 10,757 | 37% | 11,641 | 28% | 15,345 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,319 | 25% | 17,600 | 22% | 19,800 | 17% | 26,100 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,312 | 38% | 11,480 | 34% | 12,760 | 25% | 17,292 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,302 | 40% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,292 | 35% | 12,400 | 31% | 14,000 | 24% | 18,120 |
| Culver local | 4 Av-9 St | 7 Av | Weekday | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,292 | 23% | 18,950 | 20% | 21,750 | 14% | 29,715 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | Weekday | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,283 | 22% | 19,900 | 21% | 20,300 | 15% | 28,350 |
| White Plains Rd local | Freeman St | 174 St | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,269 | 33% | 13,000 | 28% | 15,400 | 21% | 20,300 |
| Nostrand Av | Sterling St | Winthrop St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 4,260 | 26% | 16,500 | 23% | 18,700 | 17% | 24,650 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | Weekday | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 4,252 | 21% | 19,900 | 21% | 20,300 | 15% | 27,510 |
| Flushing express | Mets-Willets Point | Junction Blvd | Weekday | 7:30 AM to 8:30 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 4,236 | 25% | 16,720 | 25% | 16,940 | 19% | 22,330 |
| Brighton express | Church Av | Newkirk Plaza | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,230 | 39% | 10,850 | 32% | 13,050 | 23% | 18,225 |
| Brighton express | Kings Hwy | Newkirk Plaza | Weekday | 7:00 AM to 8:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,218 | 39% | 10,850 | 32% | 13,050 | 23% | 18,225 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 4,212 | 30% | 14,100 | 26% | 16,500 | 19% | 21,750 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 4:45 PM to 5:45 PM | 6.2 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 9.6 | 4,188 | 44% | 9,568 | 35% | 12,065 | 26% | 16,350 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,163 | 33% | 12,540 | 33% | 12,540 | 25% | 16,530 |
| Concourse local | 145 St | 155 St | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,158 | 53% | 7,790 | 24% | 17,050 | 18% | 22,809 |
| 4 Av local | 53 St | 45 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,152 | 35% | 11,970 | 29% | 14,450 | 21% | 19,497 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | Weekday | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 4,151 | 18% | 22,500 | 16% | 26,100 | 12% | 35,370 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,146 | 36% | 11,480 | 32% | 12,760 | 24% | 17,292 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,145 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,139 | 33% | 12,600 | 31% | 13,200 | 24% | 17,400 |
| 4 Av local | 36 St | 45 St | Weekday | 5:15 PM to 6:15 PM | 9.6 ![R](/src/mta_od_data/bullets/R.svg) | 9.6 | 4,137 | 35% | 11,811 | 30% | 13,895 | 22% | 18,830 |
| Nassau St | Bowery | Canal St | Weekday | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,136 | 32% | 12,960 | 30% | 13,920 | 22% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,127 | 27% | 15,200 | 27% | 15,400 | 20% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | Weekday | 7:00 AM to 8:00 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,125 | 38% | 10,840 | 33% | 12,600 | 25% | 16,308 |
| White Plains Rd local | Prospect Av | Jackson Av | Weekday | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,122 | 31% | 13,300 | 27% | 15,400 | 20% | 20,300 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 8:00 AM to 9:00 AM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 4,116 | 36% | 11,539 | 30% | 13,655 | 22% | 19,070 |
| Jerome Av local | Mt Eden Av | 176 St | Weekday | 5:00 PM to 6:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,101 | 36% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| White Plains Rd local | Intervale Av | Prospect Av | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,092 | 27% | 15,300 | 23% | 17,600 | 18% | 23,200 |
| Flushing local | 111 St | 103 St-Corona Plaza | Saturday | 7:00 PM to 8:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 4,088 | 57% | 7,150 | 26% | 15,730 | 20% | 20,735 |
| Canarsie | 8 Av | 6 Av | Weekday | 5:00 PM to 6:00 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 4,086 | 21% | 19,044 | 21% | 19,044 | 16% | 25,808 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,073 | 52% | 7,790 | 24% | 17,050 | 18% | 22,809 |
| Queens Blvd local | Northern Blvd | 46 St | Weekday | 7:15 AM to 8:15 AM | 9.2 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.2 | 4,062 | 20% | 19,825 | 17% | 23,749 | 13% | 32,184 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | Weekday | 8:15 AM to 9:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 4,057 | 12% | 32,670 | 12% | 32,670 | 9% | 43,065 |
| Flushing local | 103 St-Corona Plaza | 111 St | Saturday | 3:30 PM to 4:30 PM | 14 ![7](/src/mta_od_data/bullets/7.svg) | 14.0 | 4,049 | 53% | 7,700 | 24% | 16,940 | 18% | 22,330 |
| Broadway-7 Av local | 18 St | 14 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,048 | 20% | 19,800 | 20% | 19,800 | 16% | 26,100 |
| 8 Av local | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,027 | 28% | 14,296 | 22% | 18,026 | 16% | 25,038 |
| Canarsie | Wilson Av | Halsey St | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,018 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,017 | 23% | 17,600 | 20% | 19,800 | 15% | 26,100 |
| 4 Av local | Union St | 4 Av-9 St | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,016 | 37% | 10,850 | 31% | 13,050 | 23% | 17,685 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 5:30 PM to 6:30 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,004 | 26% | 15,200 | 26% | 15,400 | 20% | 20,300 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,989 | 35% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| White Plains Rd local | Simpson St | Intervale Av | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,978 | 26% | 15,300 | 23% | 17,600 | 17% | 23,200 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,969 | 28% | 14,100 | 24% | 16,500 | 18% | 21,750 |
| Jamaica local | Gates Av | Kosciuszko St | Weekday | 7:45 AM to 8:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,963 | 31% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| Queens Blvd local | Queens Plaza | 36 St | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 6.2 ![M](/src/mta_od_data/bullets/M.svg) | 14.2 | 3,959 | 27% | 14,917 | 21% | 18,808 | 16% | 25,488 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | Weekday | 5:00 PM to 6:00 PM | 13.6 ![A](/src/mta_od_data/bullets/A.svg) | 13.6 | 3,952 | 21% | 19,128 | 20% | 19,695 | 14% | 27,505 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,942 | 32% | 12,400 | 28% | 14,000 | 22% | 18,120 |
| Jerome Av local | 176 St | Burnside Av | Weekday | 4:15 PM to 5:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,941 | 35% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | Weekday | 7:15 AM to 8:15 AM | 6.2 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.2 | 3,939 | 38% | 10,330 | 33% | 11,859 | 25% | 16,071 |
| Brighton local | Beverley Rd | Church Av | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,939 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | Weekday | 5:15 PM to 6:15 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 3,935 | 21% | 19,044 | 21% | 19,044 | 15% | 25,808 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 3,929 | 26% | 15,200 | 26% | 15,400 | 19% | 20,300 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,928 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,926 | 22% | 17,600 | 22% | 17,600 | 17% | 23,200 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | Weekday | 7:00 AM to 8:00 AM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) | 14.4 | 3,925 | 19% | 20,672 | 19% | 20,905 | 13% | 29,195 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 3,924 | 24% | 16,500 | 21% | 18,700 | 16% | 24,650 |
| Flushing local | Mets-Willets Point | 111 St | Saturday | 7:00 PM to 8:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 3,920 | 55% | 7,150 | 25% | 15,730 | 19% | 20,735 |
| 8 Av local | 81 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,913 | 30% | 13,146 | 24% | 16,576 | 17% | 23,013 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,913 | 32% | 12,400 | 28% | 14,000 | 22% | 18,120 |
| 8 Av express | 145 St | 125 St | Weekday | 7:45 AM to 8:45 AM | 7.6 ![D](/src/mta_od_data/bullets/D.svg) | 7.6 | 3,886 | 44% | 8,746 | 37% | 10,616 | 28% | 13,740 |
| Jerome Av local | 183 St | Burnside Av | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 3,876 | 23% | 16,500 | 23% | 16,500 | 18% | 21,750 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,874 | 39% | 10,000 | 33% | 11,600 | 25% | 15,720 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | Weekday | 7:15 AM to 8:15 AM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 3,865 | 20% | 19,044 | 20% | 19,044 | 15% | 25,808 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | Weekday | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,862 | 31% | 12,400 | 28% | 14,000 | 21% | 18,120 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,862 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:30 PM to 6:30 PM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 3,853 | 33% | 11,539 | 28% | 13,655 | 20% | 19,070 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 3,849 | 20% | 18,950 | 18% | 21,750 | 13% | 29,715 |
| 4 Av local | Prospect Av | 25 St | Weekday | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,835 | 31% | 12,500 | 26% | 14,500 | 20% | 19,650 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 3,834 | 28% | 13,900 | 27% | 14,300 | 20% | 18,850 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,833 | 30% | 12,960 | 28% | 13,920 | 20% | 18,864 |
| 4 Av local | 4 Av-9 St | Prospect Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,787 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,784 | 38% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| Queens Blvd local | 65 St | Northern Blvd | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 3,781 | 18% | 21,180 | 15% | 24,940 | 11% | 33,798 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,774 | 30% | 12,400 | 27% | 14,000 | 21% | 18,120 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,735 | 19% | 19,800 | 19% | 19,800 | 14% | 26,100 |
| Jamaica local | Lorimer St | Hewes St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,729 | 43% | 8,680 | 36% | 10,440 | 26% | 14,148 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,720 | 34% | 10,840 | 30% | 12,600 | 23% | 16,308 |
| 8 Av local | Spring St | Canal St | Weekday | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 20.6 | 3,704 | 14% | 26,753 | 13% | 28,940 | 9% | 39,427 |
| White Plains Rd local | Bronx Park East | E 180 St | Weekday | 7:15 AM to 8:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,704 | 21% | 18,000 | 19% | 19,800 | 14% | 26,100 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,703 | 50% | 7,360 | 40% | 9,280 | 29% | 12,576 |
| Nostrand Av | Beverly Rd | Church Av | Weekday | 7:15 AM to 8:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,700 | 21% | 17,600 | 19% | 19,800 | 14% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,697 | 34% | 10,840 | 29% | 12,600 | 23% | 16,308 |
| Jamaica local | Myrtle Av | Flushing Av | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,696 | 43% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | Weekday | 5:45 PM to 6:45 PM | 8.2 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.2 | 3,694 | 22% | 16,855 | 17% | 21,139 | 13% | 28,647 |
| 8 Av local | 103 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,692 | 26% | 14,296 | 20% | 18,026 | 15% | 25,038 |
| Brighton local | Church Av | Beverley Rd | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,690 | 30% | 12,400 | 26% | 14,000 | 20% | 18,120 |
| Canarsie | 6 Av | 8 Av | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 3,689 | 16% | 23,200 | 16% | 23,200 | 12% | 31,440 |
| Nostrand Av | Winthrop St | Church Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,683 | 22% | 16,500 | 20% | 18,700 | 15% | 24,650 |
| Sea Beach | 18 Av | New Utrecht Av | Weekday | 7:15 AM to 8:15 AM | 11 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 3,674 | 26% | 14,120 | 24% | 15,400 | 18% | 19,932 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,671 | 32% | 11,480 | 29% | 12,760 | 21% | 17,292 |
| Astoria | Astoria Blvd | 30 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,664 | 17% | 21,000 | 17% | 21,000 | 13% | 27,180 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | Weekday | 7:00 AM to 8:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 3,641 | 26% | 14,120 | 24% | 15,400 | 18% | 19,932 |
| 4 Av local | 25 St | 36 St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,616 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,611 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Queens Blvd local | Briarwood | Sutphin Blvd | Weekday | 4:30 PM to 5:30 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,602 | 20% | 18,050 | 19% | 18,850 | 14% | 25,545 |
| Brighton local | Cortelyou Rd | Beverley Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,599 | 33% | 10,840 | 29% | 12,600 | 22% | 16,308 |
| Jamaica local | Flushing Av | Lorimer St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,597 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,579 | 28% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| Pelham express | Hunts Point Av | Parkchester | Weekday | 4:45 PM to 5:45 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 3,575 | 41% | 8,800 | 36% | 9,900 | 27% | 13,050 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,565 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,556 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| 8 Av local | 135 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5.6 ![C](/src/mta_od_data/bullets/C.svg) | 12.6 | 3,554 | 26% | 13,862 | 20% | 17,478 | 15% | 24,282 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,542 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Concourse local | 161 St-Yankee Stadium | 167 St | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,536 | 45% | 7,790 | 21% | 17,050 | 16% | 22,809 |
| Jamaica local | Myrtle Av | Kosciuszko St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,531 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,525 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,507 | 16% | 21,750 | 16% | 21,750 | 12% | 30,375 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,489 | 35% | 10,000 | 30% | 11,600 | 22% | 15,720 |
| 8 Av local | 86 St | 96 St | Weekday | 5:15 PM to 6:15 PM | 6.4 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 12.4 | 3,484 | 26% | 13,581 | 20% | 17,124 | 15% | 23,768 |
| 4 Av local | 59 St | 53 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,472 | 29% | 11,970 | 24% | 14,450 | 18% | 19,497 |
| Flushing local | 111 St | Mets-Willets Point | Saturday | 3:15 PM to 4:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 3,463 | 48% | 7,150 | 22% | 15,730 | 17% | 20,735 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,463 | 23% | 14,800 | 22% | 15,400 | 17% | 20,300 |
| Concourse local | 155 St | 145 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,454 | 43% | 8,050 | 34% | 10,150 | 24% | 14,175 |
| Jerome Av local | Fordham Rd | 183 St | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 3,444 | 21% | 16,500 | 21% | 16,500 | 16% | 21,750 |
| Brighton express | Newkirk Plaza | Kings Hwy | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 3,437 | 32% | 10,850 | 26% | 13,050 | 19% | 18,225 |
| Culver local | 7 Av | 15 St-Prospect Park | Weekday | 4:30 PM to 5:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,425 | 19% | 18,375 | 16% | 21,025 | 12% | 28,702 |
| 4 Av local | 45 St | 53 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,424 | 32% | 10,850 | 26% | 13,050 | 19% | 17,685 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,420 | 30% | 11,480 | 27% | 12,760 | 20% | 17,292 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 3,418 | 50% | 6,853 | 40% | 8,640 | 29% | 11,917 |
| Broadway-7 Av local | Canal St | Houston St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,414 | 21% | 16,500 | 21% | 16,500 | 16% | 21,750 |
| Queens Blvd local | Sutphin Blvd | Briarwood | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,406 | 19% | 18,050 | 18% | 18,850 | 13% | 25,545 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,405 | 27% | 12,400 | 24% | 14,000 | 19% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,391 | 19% | 17,600 | 19% | 17,600 | 15% | 23,200 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8.2 ![M](/src/mta_od_data/bullets/M.svg) | 18.2 | 3,387 | 17% | 20,155 | 14% | 24,039 | 10% | 32,577 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,377 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Culver local | Church Av | Fort Hamilton Pkwy | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,376 | 16% | 20,800 | 15% | 23,200 | 11% | 31,680 |
| White Plains Rd local | Freeman St | Simpson St | Weekday | 9:15 AM to 10:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,371 | 42% | 8,000 | 19% | 17,600 | 15% | 23,200 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,341 | 27% | 12,500 | 23% | 14,500 | 16% | 20,250 |
| Crosstown | Greenpoint Av | Nassau Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,340 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| 8 Av local | 110 St | 103 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,335 | 23% | 14,296 | 18% | 18,026 | 13% | 25,038 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,334 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Canarsie | Halsey St | Wilson Av | Weekday | 4:30 PM to 5:30 PM | 14.8 ![L](/src/mta_od_data/bullets/L.svg) | 14.8 | 3,332 | 19% | 17,156 | 19% | 17,209 | 14% | 23,321 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,329 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Jamaica local | Halsey St | Gates Av | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,326 | 29% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | Weekday | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,316 | 19% | 17,100 | 18% | 18,700 | 13% | 24,650 |
| Brighton local | Beverley Rd | Cortelyou Rd | Weekday | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 3,304 | 36% | 9,280 | 30% | 11,200 | 23% | 14,496 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,297 | 15% | 21,750 | 15% | 21,750 | 11% | 30,375 |
| Canarsie | Atlantic Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 3,296 | 17% | 19,044 | 17% | 19,044 | 13% | 25,808 |
| Crosstown | Clinton-Washington Avs | Classon Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,288 | 71% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 3,284 | 22% | 15,200 | 21% | 15,400 | 16% | 20,300 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,277 | 45% | 7,287 | 36% | 9,188 | 26% | 12,673 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,272 | 20% | 16,400 | 17% | 18,700 | 13% | 24,650 |
| Sea Beach | New Utrecht Av | 18 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,271 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| 8 Av express | 125 St | 145 St | Weekday | 4:30 PM to 5:30 PM | 7.6 ![D](/src/mta_od_data/bullets/D.svg) | 7.6 | 3,262 | 37% | 8,746 | 31% | 10,616 | 24% | 13,740 |
| White Plains Rd local | 174 St | Freeman St | Weekday | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,260 | 21% | 15,200 | 19% | 17,600 | 14% | 23,200 |
| Nassau St | Bowery | Delancey St-Essex St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,258 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| 8 Av local | 96 St | 103 St | Weekday | 5:15 PM to 6:15 PM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 12.6 | 3,254 | 24% | 13,753 | 19% | 17,340 | 14% | 24,067 |
| Crosstown | Clinton-Washington Avs | Fulton St | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,253 | 60% | 5,425 | 50% | 6,525 | 36% | 9,112 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,251 | 26% | 12,500 | 22% | 14,500 | 17% | 19,650 |
| Jerome Av local | Burnside Av | 183 St | Weekday | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,249 | 29% | 11,300 | 27% | 12,100 | 20% | 15,950 |
| 8 Av local | 50 St | 59 St-Columbus Circle | Saturday | 1:45 PM to 2:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,245 | 130% | 2,489 | 49% | 6,563 | 36% | 9,052 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,245 | 28% | 11,480 | 25% | 12,760 | 19% | 17,292 |
| Crosstown | Greenpoint Av | 21 St | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,244 | 71% | 4,600 | 56% | 5,800 | 40% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,231 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Crosstown | Nassau Av | Metropolitan Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,231 | 70% | 4,600 | 56% | 5,800 | 40% | 8,100 |
| Crosstown | Fulton St | Clinton-Washington Avs | Weekday | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,229 | 70% | 4,600 | 56% | 5,800 | 40% | 8,100 |
| Nassau St | Canal St | Bowery | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,217 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| 8 Av local | 59 St-Columbus Circle | 50 St | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,209 | 129% | 2,489 | 49% | 6,563 | 35% | 9,052 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | Weekday | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,175 | 34% | 9,280 | 28% | 11,200 | 22% | 14,496 |
| Crosstown | 21 St | Court Sq | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,170 | 69% | 4,600 | 55% | 5,800 | 39% | 8,100 |
| Crosstown | Broadway | Metropolitan Av | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,170 | 69% | 4,600 | 55% | 5,800 | 39% | 8,100 |
| Concourse local | 167 St | 170 St | Weekday | 3:15 PM to 4:15 PM | 7.4 ![D](/src/mta_od_data/bullets/D.svg) 4.6 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,166 | 40% | 7,861 | 19% | 17,029 | 14% | 22,720 |
| Pelham local | Longwood Av | E 149 St | Weekday | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,159 | 70% | 4,500 | 32% | 9,900 | 24% | 13,050 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | Weekday | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,155 | 17% | 18,050 | 17% | 18,850 | 12% | 25,545 |
| Crosstown | Court Sq | 21 St | Weekday | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,155 | 69% | 4,600 | 54% | 5,800 | 39% | 8,100 |
| Pelham local | Cypress Av | Brook Av | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,143 | 79% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | Weekday | 5:15 PM to 6:15 PM | 6.2 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.2 | 3,122 | 26% | 11,810 | 24% | 13,019 | 18% | 17,643 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | Weekday | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,117 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,106 | 18% | 17,600 | 16% | 19,800 | 12% | 26,100 |
| Crosstown | Classon Av | Clinton-Washington Avs | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,095 | 57% | 5,425 | 47% | 6,525 | 34% | 9,112 |
| Jamaica local | Chauncey St | Halsey St | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,090 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | Weekday | 5:00 PM to 6:00 PM | 15.8 ![L](/src/mta_od_data/bullets/L.svg) | 15.8 | 3,085 | 17% | 18,369 | 17% | 18,369 | 12% | 24,893 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Weekday | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,083 | 38% | 8,050 | 30% | 10,150 | 22% | 14,175 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | Weekday | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,078 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Crosstown | Metropolitan Av | Nassau Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,077 | 67% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,071 | 17% | 18,050 | 16% | 18,850 | 12% | 25,545 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,070 | 19% | 16,400 | 16% | 18,700 | 12% | 24,650 |
| Canarsie | Sutter Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,069 | 17% | 18,560 | 17% | 18,560 | 12% | 25,152 |
| Astoria | 30 Av | Astoria Blvd | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 3,063 | 16% | 19,280 | 16% | 19,600 | 12% | 25,368 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | Weekday | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,062 | 37% | 8,250 | 14% | 21,750 | 10% | 29,475 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,054 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| Sea Beach | 20 Av | 18 Av | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,053 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,051 | 66% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,031 | 23% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | Weekday | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 3,017 | 34% | 8,800 | 13% | 23,200 | 10% | 31,440 |
| Lexington Av local | Spring St | Bleecker St | Saturday | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,016 | 60% | 5,000 | 27% | 11,000 | 21% | 14,500 |
| Nassau St | Canal St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,011 | 26% | 11,480 | 24% | 12,760 | 17% | 17,292 |
| Pelham local | E 149 St | E 143 St-St Mary's St | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,009 | 75% | 4,000 | 34% | 8,800 | 26% | 11,600 |
| Crosstown | Metropolitan Av | Broadway | Weekday | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,995 | 65% | 4,600 | 52% | 5,800 | 37% | 8,100 |
| Crosstown | Nassau Av | Greenpoint Av | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,987 | 65% | 4,600 | 51% | 5,800 | 37% | 8,100 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,985 | 65% | 4,600 | 51% | 5,800 | 37% | 8,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 2,976 | 32% | 9,200 | 27% | 11,000 | 21% | 14,500 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,975 | 65% | 4,600 | 51% | 5,800 | 37% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,968 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| Jamaica local | Broadway Junction | Chauncey St | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,965 | 23% | 12,960 | 21% | 13,920 | 16% | 18,864 |
| Canarsie | Livonia Av | Sutter Av | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,961 | 15% | 19,720 | 15% | 19,720 | 11% | 26,724 |
| Crosstown | Flushing Av | Broadway | Weekday | 8:30 AM to 9:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,959 | 55% | 5,425 | 45% | 6,525 | 32% | 9,112 |
| Jamaica local | Marcy Av | Hewes St | Weekday | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,958 | 40% | 7,360 | 32% | 9,280 | 24% | 12,576 |
| Crosstown | Broadway | Flushing Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,956 | 64% | 4,600 | 51% | 5,800 | 36% | 8,100 |
| Jerome Av local | 183 St | Fordham Rd | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,954 | 26% | 11,300 | 24% | 12,100 | 19% | 15,950 |
| 8 Av local | 103 St | 110 St | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,949 | 21% | 14,296 | 16% | 18,026 | 12% | 25,038 |
| Pelham local | Hunts Point Av | Longwood Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,946 | 74% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 7:15 AM to 8:15 AM | 11.4 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.4 | 2,939 | 25% | 11,843 | 23% | 12,559 | 18% | 16,555 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | Weekday | 4:15 PM to 5:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 2,915 | 17% | 17,100 | 14% | 20,300 | 11% | 27,750 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | Weekday | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,897 | 23% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,893 | 23% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,891 | 22% | 12,960 | 21% | 13,920 | 15% | 18,864 |
| Jamaica local | Kosciuszko St | Gates Av | Weekday | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,889 | 29% | 10,000 | 25% | 11,600 | 18% | 15,720 |
| 4 Av local | 53 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,883 | 27% | 10,850 | 22% | 13,050 | 16% | 17,685 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,873 | 71% | 4,025 | 57% | 5,075 | 41% | 7,088 |
| Broadway-7 Av local | Franklin St | Canal St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,873 | 17% | 16,500 | 17% | 16,500 | 13% | 21,750 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | Weekday | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,867 | 31% | 9,280 | 26% | 11,200 | 20% | 14,496 |
| Broadway-7 Av local | Houston St | Canal St | Weekday | 9:00 AM to 10:00 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,867 | 17% | 16,500 | 17% | 16,500 | 13% | 21,750 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | Weekday | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 2,860 | 33% | 8,800 | 12% | 23,200 | 9% | 31,440 |
| Nostrand Av | Church Av | Beverly Rd | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,851 | 17% | 16,500 | 15% | 18,700 | 12% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,850 | 21% | 13,900 | 20% | 14,300 | 15% | 18,850 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Weekday | 5:30 PM to 6:30 PM | 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 6.4 | 2,850 | 43% | 6,681 | 34% | 8,424 | 25% | 11,618 |
| Jamaica local | Hewes St | Lorimer St | Weekday | 6:15 PM to 7:15 PM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 2,842 | 65% | 4,400 | 25% | 11,600 | 18% | 15,720 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,840 | 17% | 16,700 | 15% | 18,700 | 12% | 24,650 |
| White Plains Rd local | E 180 St | Bronx Park East | Weekday | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,837 | 20% | 14,200 | 17% | 16,500 | 13% | 21,750 |
| Culver local | Ditmas Av | Church Av | Weekday | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,828 | 17% | 16,200 | 16% | 17,400 | 12% | 23,580 |
| Jamaica local | Lorimer St | Flushing Av | Weekday | 8:00 PM to 9:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 2,827 | 54% | 5,280 | 20% | 13,920 | 15% | 18,864 |
| Sea Beach | 18 Av | 20 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,823 | 26% | 10,840 | 22% | 12,600 | 17% | 16,308 |
| Brighton local | Newkirk Plaza | Avenue H | Weekday | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,821 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| Brighton local | Avenue H | Newkirk Plaza | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,819 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,805 | 61% | 4,600 | 48% | 5,800 | 35% | 8,100 |
| 8 Av local | 116 St | 110 St | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 14.4 | 2,804 | 18% | 15,881 | 14% | 20,024 | 10% | 27,818 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | Weekday | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,800 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| 8 Av local | 125 St | 135 St | Weekday | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,794 | 20% | 14,296 | 16% | 18,026 | 11% | 25,038 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,789 | 16% | 17,600 | 16% | 17,600 | 12% | 23,200 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4.2 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.2 | 2,789 | 27% | 10,330 | 24% | 11,859 | 17% | 16,071 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,773 | 21% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Jamaica local | Flushing Av | Myrtle Av | Weekday | 8:00 PM to 9:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 2,767 | 52% | 5,280 | 20% | 13,920 | 15% | 18,864 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 2,757 | 17% | 16,200 | 16% | 17,400 | 12% | 23,580 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,755 | 100% | 2,750 | 38% | 7,250 | 27% | 10,125 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | Weekday | 5:00 PM to 6:00 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) | 10.4 | 2,752 | 21% | 13,272 | 18% | 15,105 | 13% | 21,095 |
| Concourse express | 145 St | Tremont Av | Weekday | 5:15 PM to 6:15 PM | 8.4 ![D](/src/mta_od_data/bullets/D.svg) | 8.4 | 2,751 | 28% | 9,931 | 23% | 11,784 | 18% | 15,252 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | Weekday | 7:45 AM to 8:45 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,748 | 51% | 5,425 | 42% | 6,525 | 30% | 9,112 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | Weekday | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,737 | 22% | 12,400 | 20% | 14,000 | 15% | 18,120 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,733 | 25% | 10,850 | 21% | 13,050 | 15% | 17,685 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,729 | 68% | 4,025 | 54% | 5,075 | 38% | 7,088 |
| Brighton local | Avenue H | Avenue J | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,708 | 22% | 12,400 | 19% | 14,000 | 15% | 18,120 |
| Pelham local | Elder Av | Whitlock Av | Weekday | 5:15 AM to 6:15 AM | 8.4 ![6](/src/mta_od_data/bullets/6.svg) | 8.4 | 2,704 | 64% | 4,209 | 29% | 9,259 | 22% | 12,205 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,700 | 59% | 4,600 | 47% | 5,800 | 33% | 8,100 |
| 8 Av local | 145 St | 135 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,698 | 34% | 8,050 | 27% | 10,150 | 19% | 14,175 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,680 | 23% | 11,480 | 21% | 12,760 | 16% | 17,292 |
| Pelham local | Whitlock Av | Hunts Point Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,677 | 67% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,675 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Concourse local | 170 St | 174-175 Sts | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,669 | 37% | 7,240 | 17% | 15,600 | 13% | 20,784 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 2,666 | 16% | 16,500 | 16% | 16,500 | 12% | 21,750 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,665 | 21% | 12,540 | 21% | 12,540 | 16% | 16,530 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,656 | 19% | 14,200 | 16% | 16,500 | 12% | 21,750 |
| 8 Av local | 125 St | 116 St | Weekday | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,645 | 19% | 14,296 | 15% | 18,026 | 11% | 25,038 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,638 | 26% | 10,300 | 22% | 12,100 | 17% | 15,950 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,635 | 41% | 6,500 | 34% | 7,700 | 26% | 10,150 |
| 8 Av local | 110 St | 116 St | Weekday | 4:15 PM to 5:15 PM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 2,617 | 17% | 15,446 | 13% | 19,476 | 10% | 27,063 |
| Queens Blvd local | Parsons Blvd | 169 St | Weekday | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,616 | 14% | 18,050 | 14% | 18,850 | 10% | 25,545 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,606 | 31% | 8,500 | 26% | 9,900 | 20% | 13,050 |
| Sea Beach | Bay Pkwy | 20 Av | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,585 | 21% | 12,400 | 18% | 14,000 | 14% | 18,120 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | Weekday | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,584 | 30% | 8,500 | 26% | 9,900 | 20% | 13,050 |
| Brighton local | Avenue J | Avenue H | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,583 | 21% | 12,400 | 18% | 14,000 | 14% | 18,120 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | Weekday | 7:30 AM to 8:30 AM | 11 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 2,571 | 11% | 23,030 | 10% | 26,390 | 7% | 35,763 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,554 | 20% | 12,960 | 18% | 13,920 | 14% | 18,864 |
| Concourse local | 174-175 Sts | Tremont Av | Weekday | 3:30 PM to 4:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5.4 ![B](/src/mta_od_data/bullets/B.svg) | 12.4 | 2,552 | 18% | 14,230 | 14% | 17,655 | 11% | 23,654 |
| Jamaica local | Gates Av | Halsey St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,544 | 22% | 11,480 | 20% | 12,760 | 15% | 17,292 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | Weekday | 5:15 PM to 6:15 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,543 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Broadway local | City Hall | Canal St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,535 | 13% | 20,130 | 10% | 24,250 | 8% | 32,181 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,530 | 35% | 7,287 | 28% | 9,188 | 20% | 12,673 |
| Culver local | Fort Hamilton Pkwy | Church Av | Weekday | 4:30 PM to 5:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 2,527 | 14% | 18,375 | 12% | 21,025 | 9% | 28,702 |
| Canarsie | Broadway Junction | Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 15.4 ![L](/src/mta_od_data/bullets/L.svg) | 15.4 | 2,527 | 14% | 17,884 | 14% | 17,884 | 10% | 24,236 |
| Brighton local | Avenue J | Avenue M | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,515 | 23% | 10,840 | 20% | 12,600 | 15% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | Weekday | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,513 | 15% | 16,500 | 15% | 16,500 | 12% | 21,750 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | Weekday | 5:15 PM to 6:15 PM | 6.2 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.2 | 2,512 | 21% | 11,810 | 19% | 13,019 | 14% | 17,643 |
| Broadway-7 Av local | Chambers St | Franklin St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,506 | 15% | 16,500 | 15% | 16,500 | 12% | 21,750 |
| Queens Blvd local | 169 St | Parsons Blvd | Weekday | 7:00 AM to 8:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 2,499 | 11% | 21,750 | 11% | 21,750 | 8% | 29,475 |
| Concourse express | Fordham Rd | Tremont Av | Weekday | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,496 | 27% | 9,280 | 22% | 11,200 | 17% | 14,496 |
| Concourse local | 167 St | 161 St-Yankee Stadium | Weekday | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,494 | 31% | 8,050 | 25% | 10,150 | 18% | 14,175 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,481 | 90% | 2,750 | 34% | 7,250 | 25% | 10,125 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | Weekday | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,481 | 20% | 12,500 | 17% | 14,500 | 13% | 19,650 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,460 | 15% | 16,500 | 15% | 16,500 | 11% | 21,750 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 8:00 AM to 9:00 AM | 8.8 ![M](/src/mta_od_data/bullets/M.svg) | 8.8 | 2,459 | 29% | 8,385 | 24% | 10,181 | 18% | 13,797 |
| Fulton St local | Nostrand Av | Franklin Av | Weekday | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,454 | 34% | 7,287 | 27% | 9,188 | 19% | 12,673 |
| Canarsie | Atlantic Av | Sutter Av | Weekday | 5:00 PM to 6:00 PM | 15.4 ![L](/src/mta_od_data/bullets/L.svg) | 15.4 | 2,441 | 14% | 17,884 | 14% | 17,884 | 10% | 24,236 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,430 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| 8 Av local | 116 St | 125 St | Weekday | 4:15 PM to 5:15 PM | 7.6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.6 | 2,420 | 16% | 14,966 | 13% | 18,870 | 9% | 26,217 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | Weekday | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,419 | 32% | 7,600 | 27% | 8,800 | 21% | 11,600 |
| Sea Beach | 20 Av | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,417 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Pelham local | Morrison Av-Soundview | Elder Av | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,412 | 54% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Pelham local | Brook Av | Cypress Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,412 | 32% | 7,600 | 27% | 8,800 | 21% | 11,600 |
| White Plains Rd local | Burke Av | Allerton Av | Weekday | 6:45 AM to 7:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,411 | 14% | 16,700 | 13% | 18,700 | 10% | 24,650 |
| Brighton express | Sheepshead Bay | Kings Hwy | Weekday | 7:15 AM to 8:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,406 | 19% | 12,500 | 17% | 14,500 | 12% | 20,250 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,403 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Fulton St local | Franklin Av | Nostrand Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,397 | 87% | 2,750 | 33% | 7,250 | 24% | 10,125 |
| Canarsie | New Lots Av | Livonia Av | Weekday | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,388 | 13% | 18,560 | 13% | 18,560 | 9% | 25,152 |
| Brighton local | Avenue U | Kings Hwy | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,381 | 19% | 12,400 | 17% | 14,000 | 13% | 18,120 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | Weekday | 5:45 PM to 6:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,375 | 14% | 16,500 | 13% | 18,700 | 10% | 24,650 |
| Broadway local | Whitehall St-South Ferry | Rector St | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,367 | 12% | 19,220 | 10% | 22,900 | 8% | 30,522 |
| Broadway local | Rector St | Whitehall St-South Ferry | Weekday | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,367 | 12% | 19,220 | 10% | 22,900 | 8% | 30,522 |
| Culver local | 18 Av | Ditmas Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,366 | 16% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| 8 Av local | Canal St | Chambers St | Weekday | 6:00 PM to 7:00 PM | 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 6.4 | 2,365 | 35% | 6,681 | 28% | 8,424 | 20% | 11,618 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,363 | 16% | 15,200 | 15% | 15,400 | 12% | 20,300 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,361 | 18% | 12,960 | 17% | 13,920 | 13% | 18,864 |
| Dyre Av | Morris Park | E 180 St | Weekday | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,356 | 31% | 7,600 | 27% | 8,800 | 20% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 5:00 PM to 6:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,350 | 32% | 7,400 | 27% | 8,800 | 20% | 11,600 |
| Broadway local | Rector St | Cortlandt St | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,346 | 12% | 19,220 | 10% | 22,900 | 8% | 30,522 |
| Broadway local | Cortlandt St | Rector St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,328 | 13% | 17,570 | 11% | 21,450 | 8% | 28,557 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,314 | 13% | 17,600 | 13% | 17,600 | 10% | 23,200 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | Saturday | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,314 | 46% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Broadway local | Canal St | Prince St | Weekday | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,309 | 11% | 20,130 | 10% | 24,250 | 7% | 32,181 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | Weekday | 7:00 AM to 8:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,304 | 31% | 7,360 | 25% | 9,280 | 18% | 12,576 |
| White Plains Rd local | Gun Hill Rd | Burke Av | Weekday | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,301 | 13% | 18,000 | 12% | 19,800 | 9% | 26,100 |
| Broadway-7 Av local | Canal St | Franklin St | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,297 | 35% | 6,500 | 16% | 14,300 | 12% | 18,850 |
| Lexington Av local | Bleecker St | Spring St | Saturday | 1:45 PM to 2:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,294 | 46% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | Weekday | 7:15 AM to 8:15 AM | 6.8 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.8 | 2,292 | 18% | 12,630 | 17% | 13,661 | 12% | 18,513 |
| Pelham local | E 143 St-St Mary's St | E 149 St | Weekday | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,275 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | Weekday | 7:30 AM to 8:30 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,252 | 21% | 10,840 | 18% | 12,600 | 14% | 16,308 |
| 8 Av local | Chambers St | Canal St | Sunday | 12:30 PM to 1:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,250 | 90% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| Jamaica local | Halsey St | Chauncey St | Weekday | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,248 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | Weekday | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,242 | 18% | 12,500 | 15% | 14,500 | 11% | 20,250 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,235 | 19% | 11,500 | 17% | 13,200 | 13% | 17,400 |
| Brighton local | Avenue M | Kings Hwy | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,235 | 21% | 10,840 | 18% | 12,600 | 14% | 16,308 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,224 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | Weekday | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,217 | 20% | 11,300 | 18% | 12,100 | 14% | 15,950 |
| Canarsie | Sutter Av | Livonia Av | Weekday | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,205 | 12% | 18,560 | 12% | 18,560 | 9% | 25,152 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,200 | 19% | 11,300 | 18% | 12,100 | 14% | 15,950 |
| Jamaica local | Chauncey St | Broadway Junction | Weekday | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,195 | 19% | 11,480 | 17% | 12,760 | 13% | 17,292 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | Weekday | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,190 | 30% | 7,287 | 24% | 9,188 | 17% | 12,673 |
| Broadway local | City Hall | Cortlandt St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,184 | 11% | 19,220 | 10% | 22,900 | 7% | 30,522 |
| Concourse local | Tremont Av | 182-183 Sts | Weekday | 3:30 PM to 4:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,184 | 15% | 14,900 | 12% | 18,500 | 9% | 24,834 |
| Concourse express | Tremont Av | Fordham Rd | Weekday | 5:00 PM to 6:00 PM | 8.6 ![D](/src/mta_od_data/bullets/D.svg) | 8.6 | 2,184 | 21% | 10,189 | 18% | 12,016 | 14% | 15,552 |
| Brighton local | Avenue M | Avenue J | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,183 | 20% | 10,840 | 17% | 12,600 | 13% | 16,308 |
| Concourse local | 170 St | 167 St | Weekday | 3:30 PM to 4:30 PM | 8.4 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.4 | 2,163 | 14% | 15,681 | 11% | 19,034 | 9% | 25,377 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | Weekday | 5:45 PM to 6:45 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,156 | 15% | 14,400 | 14% | 15,400 | 11% | 20,300 |
| 8 Av local | 135 St | 145 St | Weekday | 5:30 PM to 6:30 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,154 | 27% | 8,050 | 21% | 10,150 | 15% | 14,175 |
| Nassau St | Chambers St | Canal St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,153 | 22% | 10,000 | 19% | 11,600 | 14% | 15,720 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | Weekday | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,147 | 28% | 7,600 | 24% | 8,800 | 19% | 11,600 |
| Concourse local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,142 | 14% | 14,900 | 12% | 18,500 | 9% | 24,834 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:30 PM to 6:30 PM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,134 | 32% | 6,645 | 25% | 8,379 | 19% | 11,355 |
| Nassau St | Chambers St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,134 | 19% | 11,480 | 17% | 12,760 | 12% | 17,292 |
| Culver local | Avenue I | 18 Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,133 | 15% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Brighton local | Kings Hwy | Avenue U | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,126 | 23% | 9,280 | 19% | 11,200 | 15% | 14,496 |
| Canarsie | East 105 St | New Lots Av | Weekday | 7:15 AM to 8:15 AM | 16.6 ![L](/src/mta_od_data/bullets/L.svg) | 16.6 | 2,124 | 11% | 19,236 | 11% | 19,236 | 8% | 26,068 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,120 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,115 | 11% | 18,800 | 10% | 20,900 | 8% | 27,550 |
| Pelham local | E 149 St | Longwood Av | Saturday | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,115 | 42% | 5,000 | 19% | 11,000 | 15% | 14,500 |
| Myrtle Av | Knickerbocker Av | Central Av | Weekday | 7:30 AM to 8:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,098 | 29% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| SAS Phase 1 | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,093 | 15% | 13,520 | 14% | 15,400 | 11% | 19,932 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | Weekday | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,090 | 20% | 10,300 | 17% | 12,100 | 13% | 15,950 |
| Lexington Av local | Canal St | Spring St | Saturday | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,088 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,083 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,082 | 76% | 2,750 | 29% | 7,250 | 21% | 10,125 |
| Culver local | Bay Pkwy | Avenue I | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,079 | 14% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Broadway local | Prince St | Canal St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,069 | 12% | 17,570 | 10% | 21,450 | 7% | 28,557 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,066 | 75% | 2,750 | 29% | 7,250 | 21% | 9,825 |
| Culver local | Avenue N | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,065 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | Weekday | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,059 | 9% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Pelham local | Longwood Av | Hunts Point Av | Saturday | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,051 | 41% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,027 | 37% | 5,425 | 31% | 6,525 | 22% | 9,112 |
| Broadway local | Canal St | City Hall | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,014 | 10% | 19,220 | 9% | 22,900 | 7% | 30,522 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | Weekday | 5:15 PM to 6:15 PM | 9.4 ![D](/src/mta_od_data/bullets/D.svg) | 9.4 | 2,012 | 18% | 11,491 | 15% | 13,184 | 12% | 17,064 |
| Concourse local | 174-175 Sts | 170 St | Weekday | 5:15 AM to 6:15 AM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,010 | 32% | 6,350 | 14% | 14,250 | 10% | 19,185 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | Weekday | 7:45 PM to 8:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,010 | 37% | 5,500 | 14% | 14,500 | 10% | 19,650 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,009 | 10% | 19,800 | 10% | 19,800 | 8% | 26,100 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,003 | 17% | 11,480 | 16% | 12,760 | 12% | 17,292 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,999 | 15% | 12,960 | 14% | 13,920 | 11% | 18,864 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,996 | 16% | 12,500 | 14% | 14,500 | 10% | 19,650 |
| Queens Blvd local | 169 St | Jamaica-179 St | Weekday | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,976 | 11% | 18,050 | 10% | 18,850 | 8% | 25,545 |
| Brighton local | Kings Hwy | Avenue M | Weekday | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,974 | 16% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| Broadway local | Cortlandt St | City Hall | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 1,972 | 10% | 18,850 | 9% | 22,850 | 6% | 30,369 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,963 | 17% | 11,480 | 15% | 12,760 | 11% | 17,292 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | Weekday | 7:45 AM to 8:45 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 1,963 | 9% | 21,000 | 9% | 21,000 | 7% | 27,180 |
| Fulton St local | Utica Av | Kingston-Throop Avs | Weekday | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,961 | 73% | 2,698 | 28% | 7,113 | 20% | 9,910 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,958 | 15% | 12,960 | 14% | 13,920 | 10% | 18,864 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 1,955 | 43% | 4,500 | 20% | 9,900 | 15% | 13,050 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 1,954 | 12% | 16,500 | 12% | 16,500 | 9% | 21,750 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 5:15 PM to 6:15 PM | 7.8 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.8 | 1,953 | 15% | 12,630 | 14% | 13,661 | 11% | 18,513 |
| Culver local | Church Av | Ditmas Av | Weekday | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,942 | 12% | 16,200 | 11% | 17,400 | 8% | 23,580 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 4:15 PM to 5:15 PM | 8.8 ![J](/src/mta_od_data/bullets/J.svg) | 8.8 | 1,935 | 23% | 8,385 | 19% | 10,181 | 14% | 13,797 |
| Queens Blvd local | Jamaica-179 St | 169 St | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 1,925 | 11% | 18,050 | 10% | 18,850 | 8% | 25,545 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | Weekday | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,922 | 26% | 7,360 | 21% | 9,280 | 15% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,920 | 17% | 11,300 | 16% | 12,100 | 12% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,914 | 15% | 12,600 | 14% | 13,200 | 11% | 17,400 |
| Dyre Av | Pelham Pkwy | Morris Park | Weekday | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,913 | 25% | 7,600 | 22% | 8,800 | 16% | 11,600 |
| Fulton St local | Kingston-Throop Avs | Utica Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,906 | 69% | 2,750 | 26% | 7,250 | 19% | 10,125 |
| White Plains Rd local | Allerton Av | Burke Av | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,898 | 17% | 11,500 | 14% | 13,200 | 11% | 17,400 |
| Myrtle Av | Forest Av | Seneca Av | Weekday | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 1,881 | 22% | 8,680 | 18% | 10,440 | 13% | 14,148 |
| Broadway-7 Av local | Franklin St | Chambers St | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 1,880 | 29% | 6,500 | 13% | 14,300 | 10% | 18,850 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,880 | 29% | 6,500 | 24% | 7,700 | 19% | 10,150 |
| Concourse local | 182-183 Sts | Fordham Rd | Weekday | 3:30 PM to 4:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,861 | 12% | 14,900 | 10% | 18,500 | 7% | 24,834 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,859 | 15% | 12,400 | 13% | 14,000 | 10% | 18,120 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | Weekday | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,848 | 15% | 12,500 | 13% | 14,500 | 9% | 19,650 |
| Myrtle Av | Central Av | Knickerbocker Av | Weekday | 5:30 PM to 6:30 PM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 1,846 | 28% | 6,645 | 22% | 8,379 | 16% | 11,355 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 1,828 | 15% | 12,500 | 13% | 14,500 | 9% | 19,650 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | Weekday | 7:30 AM to 8:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,826 | 25% | 7,360 | 20% | 9,280 | 15% | 12,576 |
| Pelham local | Hunts Point Av | Whitlock Av | Saturday | 4:30 PM to 5:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,820 | 36% | 5,000 | 17% | 11,000 | 13% | 14,500 |
| Fulton St local | Ralph Av | Utica Av | Weekday | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,817 | 67% | 2,698 | 26% | 7,113 | 18% | 9,910 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | Weekday | 5:30 PM to 6:30 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8.6 ![B](/src/mta_od_data/bullets/B.svg) | 17.6 | 1,816 | 9% | 21,001 | 7% | 25,045 | 5% | 33,688 |
| Concourse local | Tremont Av | 174-175 Sts | Weekday | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,816 | 23% | 7,960 | 11% | 17,000 | 8% | 22,596 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | Weekday | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 1,814 | 11% | 16,500 | 11% | 16,500 | 8% | 21,750 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 1,814 | 9% | 19,280 | 9% | 19,600 | 7% | 25,368 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | Weekday | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,787 | 16% | 10,850 | 14% | 13,050 | 10% | 18,225 |
| Brighton local | Avenue U | Neck Rd | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,781 | 16% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| Nassau St | Fulton St | Chambers St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,774 | 15% | 11,480 | 14% | 12,760 | 10% | 17,292 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 7:00 AM to 8:00 AM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 1,763 | 15% | 11,539 | 13% | 13,655 | 9% | 19,070 |
| Canarsie | Livonia Av | New Lots Av | Weekday | 5:15 PM to 6:15 PM | 15.8 ![L](/src/mta_od_data/bullets/L.svg) | 15.8 | 1,762 | 10% | 18,369 | 10% | 18,369 | 7% | 24,893 |
| Pelham local | Whitlock Av | Elder Av | Saturday | 5:00 PM to 6:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,761 | 35% | 5,000 | 16% | 11,000 | 12% | 14,500 |
| Sea Beach | Kings Hwy | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,760 | 14% | 12,400 | 13% | 14,000 | 10% | 18,120 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,752 | 11% | 16,500 | 9% | 18,700 | 7% | 24,650 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | Weekday | 7:00 AM to 8:00 AM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 1,745 | 15% | 11,539 | 13% | 13,655 | 9% | 19,070 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,743 | 38% | 4,600 | 30% | 5,800 | 22% | 8,100 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | Weekday | 7:15 AM to 8:15 AM | 10.8 ![L](/src/mta_od_data/bullets/L.svg) | 10.8 | 1,734 | 15% | 11,236 | 14% | 12,569 | 10% | 17,033 |
| Fulton St local | Rockaway Av | Ralph Av | Weekday | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,726 | 64% | 2,698 | 24% | 7,113 | 17% | 9,910 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | Weekday | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,726 | 14% | 12,500 | 12% | 14,500 | 9% | 20,250 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | Weekday | 7:00 AM to 8:00 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 1,722 | 14% | 12,600 | 13% | 13,200 | 10% | 17,400 |
| Fulton St local | Utica Av | Ralph Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,720 | 53% | 3,248 | 20% | 8,563 | 14% | 11,935 |
| Culver local | Ditmas Av | 18 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,717 | 11% | 16,200 | 10% | 17,400 | 7% | 23,580 |
| Brighton express | Kings Hwy | Sheepshead Bay | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 1,715 | 16% | 10,850 | 13% | 13,050 | 9% | 18,225 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5.2 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.2 | 1,708 | 14% | 11,810 | 13% | 13,019 | 10% | 17,643 |
| Culver local | Avenue P | Avenue N | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,708 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,704 | 10% | 16,700 | 9% | 18,700 | 7% | 24,650 |
| White Plains Rd local | Burke Av | Gun Hill Rd | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,698 | 15% | 11,500 | 13% | 13,200 | 10% | 17,400 |
| Brighton local | Neck Rd | Avenue U | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,695 | 14% | 12,400 | 12% | 14,000 | 9% | 18,120 |
| Concourse local | Fordham Rd | Kingsbridge Rd | Weekday | 5:15 PM to 6:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,685 | 10% | 17,330 | 8% | 21,350 | 6% | 28,671 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | Weekday | 5:45 PM to 6:45 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,652 | 26% | 6,440 | 20% | 8,120 | 15% | 11,004 |
| Lexington Av local | Spring St | Canal St | Saturday | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,629 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | Weekday | 7:15 AM to 8:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 1,610 | 11% | 14,350 | 10% | 15,950 | 7% | 22,275 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | Weekday | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,609 | 17% | 9,200 | 15% | 11,000 | 11% | 14,500 |
| Culver local | Avenue I | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,607 | 9% | 18,050 | 9% | 18,850 | 6% | 25,545 |
| Dyre Av | E 180 St | Morris Park | Weekday | 4:30 PM to 5:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,603 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Sea Beach | Bay Pkwy | Kings Hwy | Weekday | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,598 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,592 | 29% | 5,500 | 11% | 14,500 | 8% | 19,650 |
| Pelham local | Elder Av | Morrison Av-Soundview | Saturday | 5:15 PM to 6:15 PM | 11 ![6](/src/mta_od_data/bullets/6.svg) | 11.0 | 1,590 | 29% | 5,500 | 13% | 12,100 | 10% | 15,950 |
| Fulton St local | Ralph Av | Rockaway Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,583 | 49% | 3,248 | 18% | 8,563 | 13% | 11,935 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | Weekday | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,580 | 14% | 11,300 | 13% | 12,100 | 10% | 15,950 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | Saturday | 10:45 PM to 11:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 1,572 | 29% | 5,500 | 11% | 14,500 | 8% | 19,650 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,571 | 8% | 19,900 | 8% | 20,300 | 6% | 27,510 |
| Fulton St local | Broadway Junction | Rockaway Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,568 | 71% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | Weekday | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 10.0 | 1,564 | 16% | 10,000 | 14% | 11,000 | 11% | 14,500 |
| Pelham local | Parkchester | St Lawrence Av | Weekday | 3:00 PM to 4:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 1,564 | 17% | 9,000 | 8% | 19,800 | 6% | 26,100 |
| Myrtle Av | Seneca Av | Forest Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,556 | 24% | 6,440 | 19% | 8,120 | 14% | 11,004 |
| Concourse local | 182-183 Sts | Tremont Av | Weekday | 3:15 PM to 4:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,548 | 18% | 8,510 | 8% | 18,450 | 6% | 24,621 |
| Culver local | 18 Av | Avenue I | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,526 | 9% | 16,200 | 9% | 17,400 | 6% | 23,580 |
| SAS Phase 1 | 86 St | 96 St | Weekday | 5:45 PM to 6:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,518 | 13% | 11,960 | 11% | 14,000 | 8% | 18,120 |
| Canarsie | New Lots Av | East 105 St | Weekday | 4:45 PM to 5:45 PM | 14.8 ![L](/src/mta_od_data/bullets/L.svg) | 14.8 | 1,507 | 9% | 17,156 | 9% | 17,209 | 6% | 23,321 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | Weekday | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,502 | 26% | 5,750 | 21% | 7,250 | 15% | 10,125 |
| Fulton St local | Liberty Av | Broadway Junction | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,500 | 68% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | Weekday | 5:30 PM to 6:30 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,493 | 12% | 12,400 | 11% | 14,000 | 8% | 18,120 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 1,485 | 12% | 12,600 | 11% | 13,200 | 9% | 17,400 |
| Culver local | Bay Pkwy | Avenue N | Weekday | 5:15 PM to 6:15 PM | 10.2 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,484 | 9% | 16,200 | 9% | 17,400 | 6% | 23,580 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | Weekday | 4:45 PM to 5:45 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,480 | 23% | 6,500 | 19% | 7,700 | 15% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,476 | 14% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,476 | 14% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:15 AM to 9:15 AM | 14.4 ![E](/src/mta_od_data/bullets/E.svg) | 14.4 | 1,470 | 7% | 20,672 | 7% | 20,905 | 5% | 28,330 |
| Fulton St local | Rockaway Av | Broadway Junction | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,463 | 45% | 3,248 | 17% | 8,563 | 12% | 11,935 |
| 8 Av local | 135 St | 145 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,459 | 53% | 2,750 | 20% | 7,250 | 14% | 10,125 |
| Fulton St local | Van Siclen Av | Liberty Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,451 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 1,432 | 7% | 19,800 | 7% | 19,800 | 5% | 26,100 |
| Myrtle Av | Fresh Pond Rd | Forest Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,424 | 19% | 7,360 | 15% | 9,280 | 11% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,423 | 19% | 7,600 | 16% | 8,800 | 12% | 11,600 |
| Brighton local | Neck Rd | Sheepshead Bay | Weekday | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,402 | 15% | 9,280 | 13% | 11,200 | 10% | 14,496 |
| Fulton St local | Shepherd Av | Van Siclen Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,391 | 52% | 2,698 | 20% | 7,113 | 14% | 9,910 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | Weekday | 7:30 AM to 8:30 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,389 | 18% | 7,600 | 16% | 8,800 | 12% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | Weekday | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,389 | 11% | 12,500 | 10% | 14,500 | 7% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | Weekday | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,385 | 13% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,373 | 8% | 16,700 | 7% | 18,700 | 6% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,355 | 8% | 17,600 | 8% | 17,600 | 6% | 23,200 |
| Dyre Av | Morris Park | Pelham Pkwy | Weekday | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,352 | 21% | 6,500 | 18% | 7,700 | 13% | 10,150 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,351 | 59% | 2,300 | 47% | 2,900 | 34% | 3,930 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,350 | 12% | 10,850 | 10% | 13,050 | 7% | 18,225 |
| Culver local | Kings Hwy | Avenue P | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,346 | 9% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 6.6 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 12.6 | 1,346 | 9% | 14,366 | 8% | 17,916 | 6% | 24,078 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | Saturday | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,342 | 27% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Concourse local | Fordham Rd | 182-183 Sts | Weekday | 3:15 PM to 4:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,337 | 16% | 8,510 | 7% | 18,450 | 5% | 24,621 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,318 | 12% | 11,300 | 11% | 12,100 | 8% | 15,950 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,313 | 11% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Fulton St local | Euclid Av | Shepherd Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,289 | 48% | 2,698 | 18% | 7,113 | 13% | 9,910 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,286 | 9% | 14,500 | 8% | 16,500 | 6% | 21,750 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | Weekday | 6:45 AM to 7:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,281 | 12% | 10,300 | 11% | 12,100 | 8% | 15,950 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | Weekday | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,269 | 22% | 5,750 | 18% | 7,250 | 13% | 10,125 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | Weekday | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,263 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | Weekday | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,251 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Culver local | Avenue N | Avenue P | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.8 | 1,250 | 8% | 15,787 | 7% | 17,076 | 5% | 23,141 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | Weekday | 5:30 PM to 6:30 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 1,244 | 7% | 19,044 | 7% | 19,044 | 5% | 25,808 |
| 8 Av local | 145 St | 155 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,215 | 44% | 2,750 | 17% | 7,250 | 12% | 10,125 |
| Pelham local | St Lawrence Av | Parkchester | Weekday | 8:00 AM to 9:00 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 1,214 | 7% | 16,500 | 7% | 16,500 | 6% | 21,750 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,204 | 37% | 3,248 | 14% | 8,563 | 10% | 11,935 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,201 | 17% | 6,900 | 14% | 8,700 | 10% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | Weekday | 6:45 AM to 7:45 AM | 6.4 ![A](/src/mta_od_data/bullets/A.svg) | 6.4 | 1,184 | 16% | 7,380 | 13% | 9,305 | 9% | 12,995 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 1,182 | 12% | 10,000 | 11% | 11,000 | 8% | 14,500 |
| Fulton St local | Broadway Junction | Liberty Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,177 | 36% | 3,248 | 14% | 8,563 | 10% | 11,935 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | Weekday | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,166 | 7% | 17,330 | 5% | 21,350 | 4% | 28,671 |
| Sea Beach | Kings Hwy | Avenue U | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,154 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Fulton St local | Liberty Av | Van Siclen Av | Weekday | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,136 | 30% | 3,850 | 11% | 10,150 | 8% | 14,175 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,135 | 15% | 7,600 | 13% | 8,800 | 10% | 11,600 |
| Sea Beach | Avenue U | Kings Hwy | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,132 | 9% | 12,400 | 8% | 14,000 | 6% | 18,120 |
| Brighton local | Sheepshead Bay | Neck Rd | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,129 | 10% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | Weekday | 6:45 AM to 7:45 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,108 | 6% | 18,000 | 6% | 19,800 | 4% | 26,100 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,095 | 10% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,092 | 8% | 14,200 | 7% | 16,500 | 5% | 21,750 |
| 8 Av local | 155 St | 145 St | Weekday | 7:45 AM to 8:45 AM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 1,088 | 16% | 6,853 | 13% | 8,640 | 9% | 11,917 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,086 | 9% | 12,600 | 8% | 13,200 | 6% | 17,400 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | Weekday | 5:00 PM to 6:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,085 | 12% | 9,200 | 9% | 11,600 | 7% | 16,200 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,076 | 33% | 3,248 | 13% | 8,563 | 9% | 11,935 |
| 8 Av local | 145 St | 135 St | Weekday | 4:30 PM to 5:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,074 | 11% | 9,696 | 9% | 12,226 | 6% | 16,938 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,071 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| Culver express | Church Av | 7 Av | Weekday | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,066 | 46% | 2,300 | 37% | 2,900 | 27% | 3,930 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,060 | 10% | 10,840 | 8% | 12,600 | 7% | 16,308 |
| Myrtle Av | Forest Av | Fresh Pond Rd | Weekday | 4:45 PM to 5:45 PM | 7.8 ![M](/src/mta_od_data/bullets/M.svg) | 7.8 | 1,060 | 15% | 7,155 | 12% | 9,021 | 9% | 12,225 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | Weekday | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,059 | 16% | 6,500 | 14% | 7,700 | 10% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | Weekday | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,046 | 13% | 8,050 | 10% | 10,150 | 7% | 14,175 |
| Fulton St local | Van Siclen Av | Shepherd Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,037 | 38% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,030 | 8% | 12,400 | 7% | 14,000 | 6% | 18,120 |
| Culver local | Avenue P | Kings Hwy | Weekday | 4:45 PM to 5:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,020 | 6% | 16,200 | 6% | 17,400 | 4% | 23,580 |
| Fulton St local | Shepherd Av | Euclid Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,019 | 31% | 3,248 | 12% | 8,563 | 9% | 11,935 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | Weekday | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,011 | 16% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Nassau St | Fulton St | Broad St | Weekday | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,007 | 9% | 11,480 | 8% | 12,760 | 6% | 17,292 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,003 | 15% | 6,900 | 12% | 8,700 | 8% | 12,150 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 968 | 8% | 12,500 | 7% | 14,500 | 5% | 20,250 |
| Nassau St | Broad St | Fulton St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 960 | 8% | 11,480 | 8% | 12,760 | 6% | 17,292 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 934 | 12% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | Weekday | 7:15 AM to 8:15 AM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 928 | 14% | 6,853 | 11% | 8,640 | 8% | 11,917 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | Weekday | 6:45 AM to 7:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 924 | 16% | 5,750 | 13% | 7,250 | 9% | 10,125 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | Weekday | 6:45 AM to 7:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 917 | 9% | 10,300 | 8% | 12,100 | 6% | 15,950 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 908 | 26% | 3,450 | 21% | 4,350 | 15% | 5,895 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 907 | 13% | 6,900 | 10% | 8,700 | 7% | 12,150 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 7:00 AM to 8:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 907 | 9% | 10,000 | 8% | 11,600 | 6% | 15,720 |
| Dyre Av | Baychester Av | Gun Hill Rd | Weekday | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 887 | 14% | 6,500 | 12% | 7,700 | 9% | 10,150 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 886 | 39% | 2,300 | 31% | 2,900 | 23% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | Weekday | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 881 | 5% | 16,200 | 5% | 17,400 | 4% | 23,580 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 859 | 6% | 14,200 | 5% | 16,500 | 4% | 21,750 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 857 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | Saturday | 1:00 PM to 2:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 841 | 17% | 5,000 | 8% | 11,000 | 6% | 14,500 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 837 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 824 | 7% | 12,400 | 6% | 14,000 | 5% | 18,120 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | Weekday | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 820 | 7% | 12,500 | 6% | 14,500 | 4% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | Weekday | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 789 | 10% | 8,050 | 8% | 10,150 | 6% | 14,175 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | Saturday | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 785 | 22% | 3,500 | 10% | 7,700 | 8% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 781 | 11% | 6,900 | 9% | 8,700 | 6% | 12,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 765 | 5% | 16,700 | 4% | 18,700 | 3% | 24,650 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 763 | 7% | 11,300 | 6% | 12,100 | 5% | 15,950 |
| Sea Beach | Avenue U | 86 St | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 760 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | Weekday | 5:15 PM to 6:15 PM | 5.6 ![A](/src/mta_od_data/bullets/A.svg) | 5.6 | 759 | 12% | 6,420 | 9% | 8,095 | 7% | 11,305 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 757 | 9% | 8,050 | 7% | 10,150 | 6% | 13,755 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | Weekday | 7:00 AM to 8:00 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 753 | 8% | 10,000 | 7% | 11,000 | 5% | 14,500 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 747 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | Weekday | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 746 | 5% | 13,900 | 5% | 14,300 | 4% | 18,850 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | Weekday | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 718 | 9% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| Culver express | 7 Av | Church Av | Weekday | 5:15 PM to 6:15 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 708 | 31% | 2,300 | 24% | 2,900 | 18% | 3,930 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | Weekday | 7:15 AM to 8:15 AM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 698 | 6% | 11,300 | 6% | 12,100 | 4% | 15,950 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 697 | 6% | 12,500 | 5% | 14,500 | 4% | 19,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | Weekday | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 684 | 7% | 9,400 | 6% | 11,000 | 5% | 14,500 |
| Sea Beach | 86 St | Avenue U | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 681 | 7% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | Weekday | 7:00 AM to 8:00 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 9.0 | 672 | 6% | 10,850 | 5% | 13,050 | 4% | 17,685 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 653 | 19% | 3,450 | 15% | 4,350 | 11% | 5,895 |
| Dyre Av | Gun Hill Rd | Baychester Av | Weekday | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 652 | 10% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | Weekday | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 635 | 6% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | Weekday | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 634 | 8% | 8,050 | 6% | 10,150 | 4% | 14,175 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 625 | 4% | 13,900 | 4% | 14,300 | 3% | 18,850 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | Weekday | 6:45 AM to 7:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 622 | 6% | 10,300 | 5% | 12,100 | 4% | 15,950 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 616 | 5% | 12,500 | 4% | 14,500 | 3% | 19,650 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | Weekday | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 608 | 11% | 5,750 | 8% | 7,250 | 6% | 10,125 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 589 | 9% | 6,900 | 7% | 8,700 | 5% | 11,790 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:30 PM to 5:30 PM | 7.6 ![D](/src/mta_od_data/bullets/D.svg) | 7.6 | 580 | 7% | 8,746 | 5% | 10,616 | 4% | 13,740 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | Weekday | 3:45 PM to 4:45 PM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 571 | 8% | 6,853 | 7% | 8,640 | 5% | 11,917 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | Weekday | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 568 | 5% | 12,100 | 4% | 14,300 | 3% | 18,850 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | Weekday | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 553 | 9% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | Weekday | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 552 | 6% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | Weekday | 5:30 PM to 6:30 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 540 | 5% | 11,300 | 4% | 12,100 | 3% | 15,950 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | Weekday | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 530 | 23% | 2,300 | 18% | 2,900 | 13% | 3,930 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | Weekday | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 529 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | Weekday | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 523 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | Weekday | 5:15 PM to 6:15 PM | 9.4 ![3](/src/mta_od_data/bullets/3.svg) | 9.4 | 522 | 6% | 9,301 | 5% | 10,359 | 4% | 13,655 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | Weekday | 5:30 PM to 6:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 519 | 9% | 5,750 | 7% | 7,250 | 5% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | Weekday | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 503 | 6% | 8,050 | 5% | 10,150 | 4% | 14,175 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | Weekday | 7:30 AM to 8:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 494 | 6% | 8,680 | 5% | 10,440 | 3% | 14,148 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | Weekday | 5:15 PM to 6:15 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 486 | 6% | 8,500 | 5% | 9,900 | 4% | 13,050 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 484 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | Weekday | 5:30 PM to 6:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 460 | 8% | 5,750 | 6% | 7,250 | 5% | 10,125 |
| Franklin Av Shuttle | Franklin Av | Park Pl | Weekday | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 459 | 27% | 1,680 | 22% | 2,100 | 17% | 2,718 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 455 | 5% | 9,280 | 4% | 11,200 | 3% | 14,496 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 447 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | Weekday | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 446 | 4% | 10,000 | 4% | 11,000 | 3% | 14,500 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 429 | 26% | 1,680 | 20% | 2,100 | 16% | 2,718 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 424 | 4% | 10,840 | 3% | 12,600 | 3% | 16,308 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | Weekday | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 421 | 6% | 7,360 | 5% | 9,280 | 3% | 12,576 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | Weekday | 4:45 PM to 5:45 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 410 | 5% | 7,600 | 5% | 8,800 | 4% | 11,600 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | Weekday | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 408 | 18% | 2,300 | 14% | 2,900 | 10% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 396 | 6% | 6,900 | 5% | 8,700 | 3% | 11,790 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 372 | 22% | 1,680 | 18% | 2,100 | 14% | 2,718 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 369 | 5% | 8,050 | 4% | 10,150 | 3% | 13,755 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | Weekday | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 357 | 4% | 9,280 | 3% | 11,200 | 2% | 14,496 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 352 | 21% | 1,680 | 17% | 2,100 | 13% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | Weekday | 5:30 PM to 6:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 348 | 6% | 5,750 | 5% | 7,250 | 3% | 10,125 |
| Franklin Av Shuttle | Park Pl | Franklin Av | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 346 | 21% | 1,680 | 16% | 2,100 | 13% | 2,718 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | Weekday | 7:30 AM to 8:30 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 343 | 5% | 6,500 | 4% | 7,700 | 3% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | Weekday | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 316 | 4% | 7,600 | 4% | 8,800 | 3% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 297 | 4% | 8,000 | 3% | 9,800 | 2% | 12,684 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | Weekday | 4:45 PM to 5:45 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 256 | 3% | 8,800 | 3% | 9,900 | 2% | 13,050 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:00 PM to 6:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 253 | 3% | 8,050 | 2% | 10,150 | 2% | 13,755 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Weekday | 7:15 AM to 8:15 AM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 6.6 | 218 | 4% | 5,510 | 3% | 6,947 | 2% | 9,595 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Weekday | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 201 | 3% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 10:00 AM to 11:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 142 | 6% | 2,500 | 3% | 5,500 | 2% | 7,250 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | Weekday | 7:15 AM to 8:15 AM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 6.6 | 136 | 2% | 5,510 | 2% | 6,947 | 1% | 9,595 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | Weekday | 5:45 PM to 6:45 PM | 3.6 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.6 | 107 | 2% | 5,845 | 1% | 7,370 | 1% | 10,202 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | Weekday | 7:00 AM to 8:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 107 | 2% | 6,325 | 1% | 7,975 | 1% | 11,048 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | Weekday | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 70 | 1% | 5,175 | 1% | 6,525 | 1% | 9,022 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | Weekday | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 68 | 1% | 5,750 | 1% | 7,250 | 1% | 10,005 |
| White Plains Rd express | E 180 St | Gun Hill Rd | Weekday | 9:15 AM to 10:15 AM | 2 ![5](/src/mta_od_data/bullets/5.svg) | 2.0 | 59 | 6% | 1,000 | 3% | 2,200 | 2% | 2,900 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | Weekday | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 48 | 1% | 5,175 | 1% | 6,525 | 1% | 9,022 |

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
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 7,785 | 109% | 7,150 | 92% | 8,470 | 70% | 11,165 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 7,160 | 100% | 7,150 | 85% | 8,470 | 64% | 11,165 |
| Canarsie | 14 St-Union Sq | 3 Av | Weekday | 5:15 PM to 6:15 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 15,003 | 79% | 19,044 | 79% | 19,044 | 58% | 25,808 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 17.4 ![L](/src/mta_od_data/bullets/L.svg) | 17.4 | 15,868 | 79% | 20,204 | 79% | 20,204 | 58% | 27,380 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,499 | 200% | 2,750 | 76% | 7,250 | 56% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,460 | 199% | 2,750 | 75% | 7,250 | 56% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,412 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,362 | 195% | 2,750 | 74% | 7,250 | 55% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,350 | 195% | 2,750 | 74% | 7,250 | 54% | 9,825 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 12,986 | 85% | 15,300 | 74% | 17,600 | 56% | 23,200 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,348 | 194% | 2,750 | 74% | 7,250 | 54% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 10:00 AM to 11:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,226 | 190% | 2,750 | 72% | 7,250 | 53% | 9,825 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | Weekday | 3:30 PM to 4:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 6,092 | 85% | 7,150 | 72% | 8,470 | 55% | 11,165 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 14,137 | 72% | 19,720 | 72% | 19,720 | 53% | 26,724 |
| 6 Av local | 23 St | 34 St-Herald Sq | Saturday | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,160 | 188% | 2,750 | 71% | 7,250 | 53% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,149 | 187% | 2,750 | 71% | 7,250 | 52% | 9,825 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 16,273 | 71% | 23,009 | 71% | 23,009 | 52% | 31,181 |
| Canarsie | 3 Av | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 16,295 | 70% | 23,200 | 70% | 23,200 | 52% | 31,440 |
| 6 Av local | W 4 St-Wash Sq | 14 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,067 | 184% | 2,750 | 70% | 7,250 | 52% | 9,825 |
| 6 Av local | 23 St | 14 St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,042 | 183% | 2,750 | 70% | 7,250 | 51% | 9,825 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,007 | 182% | 2,750 | 69% | 7,250 | 51% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,005 | 182% | 2,750 | 69% | 7,250 | 51% | 9,825 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 10,754 | 70% | 15,290 | 68% | 15,730 | 52% | 20,735 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Saturday | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,943 | 180% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av local | 14 St | W 4 St-Wash Sq | Saturday | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,892 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 6 Av local | 14 St | 23 St | Saturday | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,891 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,887 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 15,442 | 67% | 23,009 | 67% | 23,009 | 50% | 31,181 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) 2.9 ![F](/src/mta_od_data/bullets/F.svg) | 14.9 | 14,381 | 74% | 19,538 | 67% | 21,609 | 49% | 29,284 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,768 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,749 | 173% | 2,750 | 66% | 7,250 | 48% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,745 | 173% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | Weekday | 6:45 AM to 7:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 9,226 | 67% | 13,860 | 64% | 14,520 | 48% | 19,140 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,214 | 80% | 4,025 | 63% | 5,075 | 45% | 7,088 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 7:45 AM to 8:45 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 14,499 | 68% | 21,400 | 63% | 23,100 | 48% | 30,450 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,479 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Saturday | 9:00 AM to 10:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,464 | 162% | 2,750 | 62% | 7,250 | 45% | 9,825 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,310 | 120% | 3,600 | 62% | 7,000 | 48% | 9,060 |
| Crosstown | Court Sq | 21 St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,114 | 77% | 4,025 | 61% | 5,075 | 44% | 7,088 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2.9 ![F](/src/mta_od_data/bullets/F.svg) | 22.9 | 18,920 | 68% | 27,819 | 61% | 31,168 | 45% | 42,238 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,395 | 160% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,018 | 75% | 4,025 | 59% | 5,075 | 43% | 7,088 |
| Crosstown | Fulton St | Clinton-Washington Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,009 | 75% | 4,025 | 59% | 5,075 | 42% | 7,088 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,737 | 69% | 8,360 | 59% | 9,680 | 45% | 12,760 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,296 | 156% | 2,750 | 59% | 7,250 | 44% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Saturday | 3:15 PM to 4:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,284 | 156% | 2,750 | 59% | 7,250 | 44% | 9,825 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 11,038 | 67% | 16,400 | 59% | 18,700 | 45% | 24,650 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,258 | 155% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 5,153 | 129% | 4,000 | 59% | 8,800 | 44% | 11,600 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,839 | 154% | 2,489 | 58% | 6,563 | 42% | 9,052 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | Sunday | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,223 | 154% | 2,750 | 58% | 7,250 | 43% | 9,825 |
| Canarsie | Bedford Av | Lorimer St | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 11,414 | 58% | 19,720 | 58% | 19,720 | 43% | 26,724 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 12,095 | 64% | 18,800 | 58% | 20,900 | 44% | 27,550 |
| Crosstown | Greenpoint Av | Nassau Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,340 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| Crosstown | Broadway | Metropolitan Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,922 | 73% | 4,025 | 58% | 5,075 | 41% | 7,088 |
| Crosstown | Greenpoint Av | 21 St | Weekday | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,919 | 73% | 4,025 | 58% | 5,075 | 41% | 7,088 |
| 53 St | Court Sq-23 St | Queens Plaza | Sunday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,166 | 151% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| 53 St | 7 Av | 5 Av/53 St | Sunday | 5:00 PM to 6:00 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) | 4.0 | 3,325 | 151% | 2,200 | 57% | 5,800 | 42% | 7,860 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,151 | 151% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 6,277 | 63% | 10,000 | 57% | 11,000 | 43% | 14,500 |
| 53 St | Queens Plaza | Court Sq-23 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6.2 ![M](/src/mta_od_data/bullets/M.svg) 2.9 ![F](/src/mta_od_data/bullets/F.svg) | 22.1 | 17,197 | 63% | 27,105 | 57% | 30,267 | 42% | 41,017 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | Weekday | 6:45 AM to 7:45 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 4,998 | 66% | 7,600 | 57% | 8,800 | 43% | 11,600 |
| Crosstown | Clinton-Washington Avs | Classon Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,288 | 71% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| Canarsie | Lorimer St | Bedford Av | Weekday | 8:15 AM to 9:15 AM | 19.4 ![L](/src/mta_od_data/bullets/L.svg) | 19.4 | 12,766 | 57% | 22,524 | 57% | 22,524 | 42% | 30,524 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,873 | 71% | 4,025 | 57% | 5,075 | 41% | 7,088 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 2.7 ![F](/src/mta_od_data/bullets/F.svg) | 14.7 | 12,046 | 62% | 19,282 | 57% | 21,285 | 42% | 28,845 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,100 | 149% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | Saturday | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,464 | 124% | 4,400 | 56% | 9,680 | 43% | 12,760 |
| Crosstown | Nassau Av | Metropolitan Av | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,860 | 71% | 4,025 | 56% | 5,075 | 40% | 7,088 |
| Crosstown | Metropolitan Av | Nassau Av | Weekday | 5:15 PM to 6:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 2,433 | 71% | 3,450 | 56% | 4,350 | 40% | 6,075 |
| Crosstown | Flushing Av | Broadway | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,819 | 70% | 4,025 | 56% | 5,075 | 40% | 7,088 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,663 | 121% | 3,850 | 55% | 8,470 | 42% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,643 | 121% | 3,850 | 55% | 8,470 | 42% | 11,165 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 10,853 | 62% | 17,600 | 55% | 19,800 | 42% | 26,100 |
| Crosstown | 21 St | Court Sq | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,170 | 69% | 4,600 | 55% | 5,800 | 39% | 8,100 |
| Lexington Av express | Grand Central-42 St | 59 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 12,014 | 60% | 20,000 | 55% | 22,000 | 41% | 29,000 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,729 | 68% | 4,025 | 54% | 5,075 | 38% | 7,088 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,853 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| Lexington Av express | 59 St | 86 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 11,796 | 59% | 20,000 | 54% | 22,000 | 41% | 29,000 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,714 | 67% | 4,025 | 53% | 5,075 | 38% | 7,088 |
| Crosstown | Metropolitan Av | Broadway | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,709 | 67% | 4,025 | 53% | 5,075 | 38% | 7,088 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | Saturday | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,136 | 117% | 4,400 | 53% | 9,680 | 40% | 12,760 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | Weekday | 5:30 PM to 6:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,493 | 60% | 17,600 | 53% | 19,800 | 40% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 4:30 PM to 5:30 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 7,564 | 54% | 13,900 | 53% | 14,300 | 40% | 18,850 |
| Crosstown | Nassau Av | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,677 | 67% | 4,025 | 53% | 5,075 | 38% | 7,088 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,401 | 59% | 17,600 | 53% | 19,800 | 40% | 26,100 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,767 | 115% | 5,000 | 52% | 11,000 | 40% | 14,500 |
| Flushing express | 74 St-Broadway | Junction Blvd | Weekday | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 11.0 | 6,978 | 56% | 12,430 | 52% | 13,310 | 40% | 17,545 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,590 | 61% | 12,500 | 52% | 14,500 | 37% | 20,250 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Sunday | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,127 | 102% | 5,040 | 52% | 9,800 | 40% | 12,684 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 12,657 | 56% | 22,600 | 52% | 24,200 | 40% | 31,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,426 | 115% | 3,850 | 52% | 8,470 | 40% | 11,165 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,656 | 102% | 3,600 | 52% | 7,000 | 40% | 9,060 |
| Canarsie | Lorimer St | Graham Av | Weekday | 4:45 PM to 5:45 PM | 15.4 ![L](/src/mta_od_data/bullets/L.svg) | 15.4 | 9,327 | 52% | 17,884 | 52% | 17,884 | 38% | 24,236 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,106 | 64% | 8,000 | 52% | 9,800 | 40% | 12,684 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,391 | 62% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | Weekday | 6:45 AM to 7:45 AM | 12 ![7](/src/mta_od_data/bullets/7.svg) | 12.0 | 7,546 | 54% | 13,860 | 52% | 14,520 | 39% | 19,140 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Saturday | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,764 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 7.6 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.6 | 10,740 | 64% | 16,720 | 52% | 20,795 | 38% | 28,039 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,372 | 114% | 3,850 | 52% | 8,470 | 39% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,362 | 113% | 3,850 | 51% | 8,470 | 39% | 11,165 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Saturday | 3:45 PM to 4:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,595 | 100% | 3,600 | 51% | 7,000 | 40% | 9,060 |
| Broadway-7 Av express | Chambers St | 14 St | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 9,036 | 59% | 15,200 | 51% | 17,600 | 39% | 23,200 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,975 | 65% | 4,600 | 51% | 5,800 | 37% | 8,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | Weekday | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,958 | 113% | 4,400 | 51% | 9,680 | 39% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,336 | 113% | 3,850 | 51% | 8,470 | 39% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,336 | 113% | 3,850 | 51% | 8,470 | 39% | 11,165 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,292 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,447 | 59% | 10,840 | 51% | 12,600 | 40% | 16,308 |
| Crosstown | Broadway | Flushing Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,956 | 64% | 4,600 | 51% | 5,800 | 36% | 8,100 |
| Lexington Av express | 125 St | 86 St | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,426 | 53% | 25,200 | 51% | 26,400 | 39% | 34,800 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 11,595 | 63% | 18,480 | 51% | 22,800 | 38% | 30,696 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | Weekday | 7:30 AM to 8:30 AM | 8.4 ![A](/src/mta_od_data/bullets/A.svg) | 8.4 | 6,206 | 63% | 9,889 | 51% | 12,205 | 36% | 17,045 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,673 | 134% | 2,750 | 51% | 7,250 | 37% | 9,825 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | Weekday | 3:00 PM to 4:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 3,876 | 111% | 3,500 | 50% | 7,700 | 38% | 10,150 |
| Lexington Av express | 59 St | Grand Central-42 St | Weekday | 5:30 PM to 6:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 9,391 | 57% | 16,500 | 50% | 18,700 | 38% | 24,650 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 728 | 63% | 1,150 | 50% | 1,450 | 37% | 1,965 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | Saturday | 10:30 PM to 11:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,249 | 110% | 3,850 | 50% | 8,470 | 38% | 11,165 |
| 4 Av express | 59 St | 36 St | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 4,916 | 61% | 8,000 | 50% | 9,800 | 39% | 12,684 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,599 | 52% | 12,600 | 50% | 13,200 | 38% | 17,400 |
| Crosstown | Clinton-Washington Avs | Fulton St | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,895 | 63% | 4,600 | 50% | 5,800 | 36% | 8,100 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 12,593 | 53% | 23,900 | 50% | 25,300 | 38% | 33,350 |
| Fulton St express | Nostrand Av | Utica Av | Weekday | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,488 | 60% | 10,850 | 50% | 13,050 | 36% | 18,225 |
| Broadway local | 23 St | 28 St | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,081 | 112% | 6,350 | 50% | 14,250 | 37% | 18,885 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,069 | 111% | 6,350 | 50% | 14,250 | 37% | 18,885 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | Saturday | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,798 | 109% | 4,400 | 50% | 9,680 | 38% | 12,760 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | Weekday | 6:45 AM to 7:45 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,620 | 59% | 13,000 | 49% | 15,400 | 38% | 20,300 |
| 8 Av local | 50 St | 59 St-Columbus Circle | Saturday | 1:45 PM to 2:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,245 | 130% | 2,489 | 49% | 6,563 | 36% | 9,052 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:00 AM to 8:00 AM | 12.4 ![A](/src/mta_od_data/bullets/A.svg) | 12.4 | 8,898 | 52% | 16,972 | 49% | 18,005 | 35% | 25,145 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | Weekday | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,432 | 109% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,851 | 55% | 8,800 | 49% | 9,900 | 37% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | Saturday | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,740 | 108% | 4,400 | 49% | 9,680 | 37% | 12,760 |
| Canarsie | Graham Av | Lorimer St | Weekday | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 7,379 | 51% | 14,440 | 49% | 15,080 | 36% | 20,436 |
| 8 Av local | 59 St-Columbus Circle | 50 St | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,209 | 129% | 2,489 | 49% | 6,563 | 35% | 9,052 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | Saturday | 10:30 PM to 11:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,731 | 108% | 4,400 | 49% | 9,680 | 37% | 12,760 |
| Broadway express | 14 St-Union Sq | Canal St | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,308 | 57% | 21,680 | 49% | 25,200 | 38% | 32,616 |
| 8 Av express | 145 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,656 | 61% | 9,200 | 49% | 11,600 | 35% | 16,200 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,136 | 57% | 10,840 | 49% | 12,600 | 38% | 16,308 |
| Canarsie | Graham Av | Grand St | Weekday | 4:15 PM to 5:15 PM | 13.4 ![L](/src/mta_od_data/bullets/L.svg) | 13.4 | 7,560 | 50% | 15,058 | 49% | 15,564 | 36% | 21,092 |
| Lexington Av express | 86 St | 59 St | Weekday | 6:30 AM to 7:30 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 10,679 | 53% | 20,100 | 49% | 22,000 | 37% | 29,000 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | Saturday | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,326 | 107% | 5,000 | 48% | 11,000 | 37% | 14,500 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 6:45 AM to 7:45 AM | 9 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 7,457 | 56% | 13,300 | 48% | 15,400 | 37% | 20,300 |
| Lexington Av express | 86 St | 125 St | Weekday | 4:15 PM to 5:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 11,182 | 52% | 21,300 | 48% | 23,100 | 37% | 30,450 |
| Flushing local | 74 St-Broadway | 69 St | Weekday | 4:45 AM to 5:45 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,513 | 106% | 3,300 | 48% | 7,260 | 37% | 9,570 |
| Flushing local | 69 St | 61 St-Woodside | Weekday | 4:45 AM to 5:45 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,513 | 106% | 3,300 | 48% | 7,260 | 37% | 9,570 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 14.0 | 9,484 | 59% | 16,000 | 48% | 19,600 | 37% | 25,368 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,805 | 61% | 4,600 | 48% | 5,800 | 35% | 8,100 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Saturday | 4:00 PM to 5:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,383 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | Saturday | 10:00 PM to 11:00 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,092 | 106% | 3,850 | 48% | 8,470 | 37% | 11,165 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 530 | 106% | 500 | 48% | 1,100 | 37% | 1,450 |
| 8 Av local | 81 St | 72 St | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,149 | 126% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:45 AM to 9:45 AM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.4 | 11,003 | 56% | 19,519 | 48% | 22,981 | 34% | 31,958 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | Saturday | 1:15 PM to 2:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,471 | 126% | 2,750 | 48% | 7,250 | 35% | 9,825 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,013 | 58% | 10,400 | 48% | 12,600 | 37% | 16,308 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,658 | 54% | 12,400 | 48% | 14,000 | 37% | 18,120 |
| Crosstown | Classon Av | Clinton-Washington Avs | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,095 | 57% | 5,425 | 47% | 6,525 | 34% | 9,112 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | Saturday | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,580 | 104% | 4,400 | 47% | 9,680 | 36% | 12,760 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,611 | 55% | 11,960 | 47% | 14,000 | 36% | 18,120 |
| Fulton St express | Utica Av | Nostrand Av | Weekday | 6:15 AM to 7:15 AM | 8.6 ![A](/src/mta_od_data/bullets/A.svg) | 8.6 | 5,855 | 124% | 4,720 | 47% | 12,445 | 34% | 17,380 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | Weekday | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,197 | 49% | 12,600 | 47% | 13,200 | 36% | 17,400 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,285 | 91% | 3,600 | 47% | 7,000 | 36% | 9,060 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,972 | 103% | 3,850 | 47% | 8,470 | 36% | 11,165 |
| Broadway-7 Av local | 72 St | 79 St | Weekday | 4:15 PM to 5:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,670 | 50% | 11,300 | 47% | 12,100 | 36% | 15,950 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 11,334 | 57% | 20,040 | 47% | 24,200 | 35% | 32,508 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,789 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| Canarsie | Grand St | Montrose Av | Weekday | 4:15 PM to 5:15 PM | 13.8 ![L](/src/mta_od_data/bullets/L.svg) | 13.8 | 7,510 | 48% | 15,676 | 47% | 16,049 | 35% | 21,749 |
| 8 Av local | 42 St-PABT | 50 St | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 6,462 | 123% | 5,239 | 47% | 13,813 | 34% | 18,877 |
| 53 St | 50 St | 7 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,383 | 123% | 2,750 | 47% | 7,250 | 34% | 9,825 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 7,182 | 47% | 15,200 | 47% | 15,400 | 35% | 20,300 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,700 | 59% | 4,600 | 47% | 5,800 | 33% | 8,100 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,849 | 56% | 10,400 | 46% | 12,600 | 36% | 16,308 |
| Canarsie | Grand St | Graham Av | Weekday | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 6,997 | 48% | 14,440 | 46% | 15,080 | 34% | 20,436 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | Weekday | 8:30 AM to 9:30 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) 6.2 ![M](/src/mta_od_data/bullets/M.svg) 2.9 ![F](/src/mta_od_data/bullets/F.svg) | 21.1 | 13,266 | 53% | 25,255 | 46% | 28,817 | 34% | 39,052 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 3,543 | 55% | 6,500 | 46% | 7,700 | 35% | 10,150 |
| Broadway-7 Av express | 14 St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 11,134 | 49% | 22,600 | 46% | 24,200 | 35% | 31,900 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Sunday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,212 | 89% | 3,600 | 46% | 7,000 | 35% | 9,060 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 10,918 | 54% | 20,120 | 46% | 23,800 | 35% | 30,804 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,747 | 54% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,317 | 121% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,304 | 58% | 9,200 | 46% | 11,600 | 33% | 16,200 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 3:00 PM to 4:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,021 | 100% | 6,000 | 46% | 13,200 | 35% | 17,400 |
| 8 Av express | Canal St | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,268 | 57% | 9,200 | 45% | 11,600 | 33% | 16,200 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 4:00 PM to 5:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 5.4 ![C](/src/mta_od_data/bullets/C.svg) | 15.4 | 9,797 | 54% | 18,140 | 45% | 21,611 | 33% | 30,058 |
| Flushing local | 61 St-Woodside | 69 St | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,836 | 100% | 3,850 | 45% | 8,470 | 34% | 11,165 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,170 | 88% | 3,600 | 45% | 7,000 | 35% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,468 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| Lexington Av local | 77 St | 68 St-Hunter College | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,459 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| Broadway local | 14 St-Union Sq | 23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,445 | 101% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| Canarsie | Montrose Av | Grand St | Weekday | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,863 | 45% | 17,400 | 45% | 17,400 | 33% | 23,580 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,439 | 101% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,929 | 50% | 20,000 | 45% | 22,000 | 34% | 29,000 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,410 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,263 | 99% | 3,300 | 45% | 7,260 | 34% | 9,570 |
| Canarsie | Montrose Av | Morgan Av | Weekday | 4:15 PM to 5:15 PM | 13.8 ![L](/src/mta_od_data/bullets/L.svg) | 13.8 | 7,192 | 46% | 15,676 | 45% | 16,049 | 33% | 21,749 |
| Broadway-7 Av express | 96 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 10,837 | 48% | 22,600 | 45% | 24,200 | 34% | 31,900 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | Weekday | 3:15 PM to 4:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,418 | 99% | 5,500 | 45% | 12,100 | 34% | 15,950 |
| Flushing local | 69 St | 74 St-Broadway | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,787 | 98% | 3,850 | 45% | 8,470 | 34% | 11,165 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,592 | 56% | 4,600 | 45% | 5,800 | 32% | 8,100 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 491 | 98% | 500 | 45% | 1,100 | 34% | 1,450 |
| Fulton St express | Utica Av | Broadway Junction | Weekday | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,802 | 53% | 10,850 | 44% | 13,050 | 32% | 18,225 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,475 | 55% | 17,330 | 44% | 21,350 | 33% | 28,671 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,486 | 47% | 28,603 | 44% | 30,390 | 32% | 42,292 |
| Flushing express | Junction Blvd | Mets-Willets Point | Weekday | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 5,368 | 49% | 11,000 | 44% | 12,100 | 34% | 15,950 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,788 | 53% | 10,850 | 44% | 13,050 | 32% | 18,225 |
| 53 St | 5 Av/53 St | 7 Av | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 8,360 | 46% | 18,050 | 44% | 18,850 | 33% | 25,545 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,138 | 56% | 9,200 | 44% | 11,600 | 32% | 16,200 |
| Culver local | Bergen St | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,061 | 49% | 14,350 | 44% | 15,950 | 33% | 21,615 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,450 | 55% | 17,330 | 44% | 21,350 | 33% | 28,671 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,209 | 97% | 3,300 | 44% | 7,260 | 34% | 9,570 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,202 | 97% | 3,300 | 44% | 7,260 | 33% | 9,570 |
| Jerome Av local | 167 St | 170 St | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,833 | 48% | 10,000 | 44% | 11,000 | 33% | 14,500 |
| Lexington Av local | 51 St | 59 St | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,349 | 49% | 8,800 | 44% | 9,900 | 33% | 13,050 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | Saturday | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,823 | 96% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | Saturday | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,813 | 96% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Lexington Av local | 59 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 9.4 ![6](/src/mta_od_data/bullets/6.svg) 9.4 ![6X](/src/mta_od_data/bullets/6X.svg) | 18.8 | 9,045 | 44% | 20,718 | 44% | 20,718 | 33% | 27,311 |
| Broadway-7 Av local | 79 St | 86 St | Weekday | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,745 | 46% | 12,600 | 44% | 13,200 | 33% | 17,400 |
| Broadway local | 28 St | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,177 | 97% | 6,350 | 43% | 14,250 | 33% | 18,885 |
| Canarsie | Morgan Av | Montrose Av | Weekday | 7:00 AM to 8:00 AM | 15.4 ![L](/src/mta_od_data/bullets/L.svg) | 15.4 | 7,747 | 43% | 17,884 | 43% | 17,884 | 32% | 24,236 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Weekday | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 606 | 84% | 720 | 43% | 1,400 | 33% | 1,812 |
| Broadway-7 Av express | 72 St | 96 St | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,576 | 49% | 17,600 | 43% | 19,800 | 33% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,840 | 114% | 2,489 | 43% | 6,563 | 31% | 9,052 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:45 PM to 6:45 PM | 12.6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.6 | 11,291 | 48% | 23,524 | 43% | 26,120 | 31% | 36,342 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,244 | 51% | 20,120 | 43% | 23,800 | 33% | 30,804 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,116 | 113% | 2,750 | 43% | 7,250 | 32% | 9,825 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,207 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 9,755 | 53% | 18,480 | 43% | 22,800 | 32% | 30,696 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | Saturday | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) 4 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,490 | 98% | 5,630 | 43% | 12,850 | 32% | 17,073 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,746 | 49% | 7,600 | 43% | 8,800 | 32% | 11,600 |
| 8 Av express | 125 St | 145 St | Weekday | 5:45 PM to 6:45 PM | 7.6 ![A](/src/mta_od_data/bullets/A.svg) | 7.6 | 4,672 | 54% | 8,720 | 42% | 10,995 | 30% | 15,355 |
| Broadway local | 23 St | 14 St-Union Sq | Saturday | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,650 | 94% | 7,070 | 42% | 15,650 | 32% | 20,697 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Sunday | 6:30 AM to 7:30 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,868 | 93% | 2,000 | 42% | 4,400 | 32% | 5,800 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,961 | 82% | 3,600 | 42% | 7,000 | 33% | 9,060 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,917 | 49% | 11,960 | 42% | 14,000 | 33% | 18,120 |
| Fulton St express | Broadway Junction | Utica Av | Weekday | 6:30 AM to 7:30 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 6,736 | 47% | 14,350 | 42% | 15,950 | 30% | 22,275 |
| Canarsie | Morgan Av | Jefferson St | Weekday | 4:15 PM to 5:15 PM | 13.4 ![L](/src/mta_od_data/bullets/L.svg) | 13.4 | 6,571 | 44% | 15,058 | 42% | 15,564 | 31% | 21,092 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10.4 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.4 | 9,017 | 42% | 21,359 | 42% | 21,359 | 32% | 28,155 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 6.6 ![B](/src/mta_od_data/bullets/B.svg) | 14.6 | 8,750 | 52% | 16,850 | 42% | 20,745 | 31% | 27,826 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | Weekday | 8:15 AM to 9:15 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,101 | 45% | 11,300 | 42% | 12,100 | 32% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 8:30 AM to 9:30 AM | 6.6 ![D](/src/mta_od_data/bullets/D.svg) | 6.6 | 3,882 | 52% | 7,466 | 42% | 9,216 | 33% | 11,928 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,946 | 82% | 3,600 | 42% | 7,000 | 33% | 9,060 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | Sunday | 6:30 AM to 7:30 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,849 | 92% | 2,000 | 42% | 4,400 | 32% | 5,800 |
| Canarsie | Jefferson St | Morgan Av | Weekday | 6:45 AM to 7:45 AM | 13.4 ![L](/src/mta_od_data/bullets/L.svg) | 13.4 | 6,530 | 43% | 15,058 | 42% | 15,564 | 31% | 21,092 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | Weekday | 8:45 AM to 9:45 AM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 4,563 | 47% | 9,680 | 42% | 10,890 | 32% | 14,355 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | Weekday | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,438 | 42% | 15,200 | 42% | 15,400 | 32% | 20,300 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,388 | 53% | 6,440 | 42% | 8,120 | 31% | 11,004 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | Saturday | 4:00 PM to 5:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,756 | 110% | 5,239 | 42% | 13,813 | 30% | 18,877 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,251 | 48% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| 8 Av express | 145 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,499 | 52% | 6,720 | 42% | 8,400 | 32% | 10,872 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | Weekday | 5:30 PM to 6:30 PM | 13.4 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.4 | 11,378 | 45% | 25,069 | 42% | 27,331 | 30% | 38,033 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,492 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 10,464 | 48% | 21,680 | 42% | 25,200 | 32% | 32,616 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 3:15 PM to 4:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 3,195 | 91% | 3,500 | 41% | 7,700 | 31% | 10,150 |
| Lexington Av local | 68 St-Hunter College | 77 St | Weekday | 6:30 AM to 7:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,648 | 48% | 7,600 | 41% | 8,800 | 31% | 11,600 |
| Broadway local | 49 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,888 | 93% | 6,350 | 41% | 14,250 | 31% | 18,885 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,623 | 50% | 9,280 | 41% | 11,200 | 32% | 14,496 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | Weekday | 5:15 PM to 6:15 PM | 8.6 ![A](/src/mta_od_data/bullets/A.svg) | 8.6 | 5,136 | 51% | 10,161 | 41% | 12,445 | 30% | 17,380 |
| 4 Av express | 36 St | 59 St | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,622 | 50% | 9,280 | 41% | 11,200 | 32% | 14,496 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,991 | 109% | 2,750 | 41% | 7,250 | 30% | 10,125 |
| 8 Av express | Chambers St | Canal St | Weekday | 5:00 PM to 6:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,773 | 52% | 9,200 | 41% | 11,600 | 29% | 16,200 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,614 | 48% | 7,600 | 41% | 8,800 | 31% | 11,600 |
| Lexington Av local | Grand Central-42 St | 51 St | Weekday | 6:30 AM to 7:30 AM | 9.4 ![6](/src/mta_od_data/bullets/6.svg) | 9.4 | 4,230 | 45% | 9,301 | 41% | 10,359 | 31% | 13,655 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 8.4 ![A](/src/mta_od_data/bullets/A.svg) | 8.4 | 4,982 | 50% | 9,889 | 41% | 12,205 | 29% | 17,045 |
| Lexington Av local | 86 St | 77 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,523 | 41% | 20,900 | 41% | 20,900 | 31% | 27,550 |
| 4 Av local | Union St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,317 | 49% | 10,850 | 41% | 13,050 | 30% | 17,685 |
| Flushing local | 103 St-Corona Plaza | 111 St | Weekday | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,939 | 47% | 8,360 | 41% | 9,680 | 31% | 12,760 |
| Lexington Av local | Grand Central-42 St | 33 St | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,465 | 89% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Broadway-7 Av local | 86 St | 96 St | Weekday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,459 | 89% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Pelham express | Parkchester | Hunts Point Av | Weekday | 5:30 AM to 6:30 AM | 2 ![6X](/src/mta_od_data/bullets/6X.svg) | 2.0 | 891 | 89% | 1,000 | 41% | 2,200 | 31% | 2,900 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | Weekday | 5:15 PM to 6:15 PM | 8.4 ![A](/src/mta_od_data/bullets/A.svg) | 8.4 | 4,939 | 50% | 9,889 | 40% | 12,205 | 29% | 17,045 |
| Culver express | Church Av | 7 Av | Weekday | 7:30 AM to 8:30 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 586 | 51% | 1,150 | 40% | 1,450 | 30% | 1,965 |
| 8 Av express | 168 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,268 | 49% | 10,850 | 40% | 13,050 | 29% | 18,225 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | Sunday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,825 | 78% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,321 | 42% | 12,600 | 40% | 13,200 | 31% | 17,400 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,812 | 78% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 8.6 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.6 | 9,483 | 49% | 19,441 | 40% | 23,645 | 30% | 31,876 |
| Jerome Av local | 170 St | Mt Eden Av | Weekday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,528 | 88% | 4,000 | 40% | 8,800 | 30% | 11,600 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 9:00 AM to 10:00 AM | 6.2 ![M](/src/mta_od_data/bullets/M.svg) 2.5 ![F](/src/mta_od_data/bullets/F.svg) | 8.7 | 4,312 | 50% | 8,541 | 40% | 10,769 | 30% | 14,594 |
| Canarsie | DeKalb Av | Jefferson St | Weekday | 6:45 AM to 7:45 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,480 | 41% | 15,920 | 40% | 16,240 | 29% | 22,008 |
| Lexington Av local | Bleecker St | Astor Pl | Saturday | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,388 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 6:45 AM to 7:45 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 5,264 | 42% | 12,600 | 40% | 13,200 | 30% | 17,400 |
| Lexington Av local | 33 St | 28 St | Saturday | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,382 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | Weekday | 8:30 AM to 9:30 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 9,077 | 49% | 18,480 | 40% | 22,800 | 30% | 30,696 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 6,993 | 46% | 15,200 | 40% | 17,600 | 30% | 23,200 |
| Brighton express | Newkirk Plaza | Church Av | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,606 | 50% | 9,200 | 40% | 11,600 | 28% | 16,200 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,145 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | Saturday | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,364 | 87% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,314 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| 8 Av express | Canal St | Chambers St | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,869 | 104% | 2,750 | 40% | 7,250 | 28% | 10,125 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 3,418 | 50% | 6,853 | 40% | 8,640 | 29% | 11,917 |
| 8 Av local | 50 St | 42 St-PABT | Saturday | 4:45 PM to 5:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,459 | 104% | 5,239 | 40% | 13,813 | 29% | 18,877 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | Weekday | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,076 | 40% | 15,200 | 39% | 15,400 | 30% | 20,300 |
| Brighton express | Prospect Park | Church Av | Weekday | 4:45 PM to 5:45 PM | 6.4 ![B](/src/mta_od_data/bullets/B.svg) | 6.4 | 3,669 | 50% | 7,380 | 39% | 9,305 | 28% | 12,995 |
| Pelham express | Parkchester | Hunts Point Av | Weekday | 5:45 AM to 6:45 AM | 3 ![6X](/src/mta_od_data/bullets/6X.svg) | 3.0 | 1,296 | 86% | 1,500 | 39% | 3,300 | 30% | 4,350 |
| Broadway-7 Av local | 79 St | 72 St | Saturday | 12:30 PM to 1:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,302 | 86% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | Saturday | 3:00 PM to 4:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,299 | 86% | 5,000 | 39% | 11,000 | 30% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,868 | 44% | 8,800 | 39% | 9,900 | 30% | 13,050 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,438 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | Saturday | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,556 | 88% | 6,350 | 39% | 14,250 | 29% | 18,885 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,710 | 42% | 11,300 | 39% | 12,100 | 30% | 15,950 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Canarsie | Jefferson St | DeKalb Av | Weekday | 4:15 PM to 5:15 PM | 13.8 ![L](/src/mta_od_data/bullets/L.svg) | 13.8 | 6,235 | 40% | 15,676 | 39% | 16,049 | 29% | 21,749 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,257 | 44% | 16,500 | 39% | 18,700 | 29% | 24,650 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Saturday | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,267 | 85% | 5,000 | 39% | 11,000 | 29% | 14,500 |
| Lexington Av local | 28 St | 23 St-Baruch College | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,253 | 85% | 5,000 | 39% | 11,000 | 29% | 14,500 |
| 8 Av express | 14 St | W 4 St-Wash Sq | Saturday | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,358 | 102% | 3,300 | 39% | 8,700 | 28% | 12,150 |
| Queens Blvd local | 36 St | Steinway St | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 5,033 | 102% | 4,950 | 39% | 13,050 | 28% | 17,685 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,024 | 46% | 10,850 | 38% | 13,050 | 28% | 17,685 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,786 | 101% | 2,750 | 38% | 7,250 | 28% | 10,125 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,719 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,542 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,254 | 46% | 20,130 | 38% | 24,250 | 28% | 32,721 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,963 | 46% | 17,360 | 38% | 20,880 | 28% | 28,296 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,727 | 47% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | Weekday | 5:15 AM to 6:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 551 | 100% | 550 | 38% | 1,450 | 28% | 1,965 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,755 | 100% | 2,750 | 38% | 7,250 | 27% | 10,125 |
| Jerome Av local | Mt Eden Av | 176 St | Weekday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,342 | 84% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| 4 Av local | Prospect Av | 4 Av-9 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,952 | 46% | 10,850 | 38% | 13,050 | 28% | 17,685 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,408 | 85% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | Weekday | 8:45 AM to 9:45 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,987 | 48% | 6,246 | 38% | 7,876 | 27% | 10,863 |
| Astoria | 36 Av | 39 Av-Dutch Kills | Weekday | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,428 | 39% | 19,280 | 38% | 19,600 | 29% | 25,368 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,334 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | Weekday | 6:30 AM to 7:30 AM | 6 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,999 | 46% | 10,800 | 38% | 13,200 | 29% | 17,400 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 3,748 | 44% | 8,500 | 38% | 9,900 | 29% | 13,050 |
| Canarsie | 6 Av | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,463 | 38% | 19,720 | 38% | 19,720 | 28% | 26,724 |
| Brighton local | Parkside Av | Church Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,214 | 45% | 9,280 | 38% | 11,200 | 29% | 14,496 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | Weekday | 5:45 AM to 6:45 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,726 | 99% | 2,750 | 38% | 7,250 | 28% | 9,825 |
| Pelham express | Hunts Point Av | Parkchester | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,307 | 44% | 7,600 | 38% | 8,800 | 29% | 11,600 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,185 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | Weekday | 8:00 AM to 9:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 6,587 | 43% | 15,300 | 37% | 17,600 | 28% | 23,200 |
| Brighton local | Church Av | Parkside Av | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,190 | 45% | 9,280 | 37% | 11,200 | 29% | 14,496 |
| Jerome Av local | 170 St | 167 St | Weekday | 8:15 AM to 9:15 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,525 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| 8 Av express | W 4 St-Wash Sq | Canal St | Saturday | 4:00 PM to 5:00 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,252 | 99% | 3,300 | 37% | 8,700 | 27% | 12,150 |
| Sea Beach | 8 Av | 59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,184 | 45% | 9,280 | 37% | 11,200 | 29% | 14,496 |
| Astoria | 39 Av-Dutch Kills | 36 Av | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,613 | 73% | 3,600 | 37% | 7,000 | 29% | 9,060 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | Weekday | 6:30 AM to 7:30 AM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,515 | 40% | 11,300 | 37% | 12,100 | 28% | 15,950 |
| Queens Blvd local | Steinway St | 46 St | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 4,865 | 98% | 4,950 | 37% | 13,050 | 28% | 17,685 |
| Broadway local | Times Sq-42 St | 49 St | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,301 | 83% | 6,350 | 37% | 14,250 | 28% | 18,885 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,136 | 98% | 5,239 | 37% | 13,813 | 27% | 18,877 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 5:15 PM to 6:15 PM | 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 8.6 | 4,029 | 47% | 8,597 | 37% | 10,840 | 27% | 14,690 |
| 8 Av express | W 4 St-Wash Sq | 14 St | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,849 | 45% | 10,850 | 37% | 13,050 | 27% | 18,225 |
| Broadway-7 Av local | 23 St | 28 St | Saturday | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,087 | 82% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,938 | 42% | 16,500 | 37% | 18,700 | 28% | 24,650 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,441 | 47% | 7,360 | 37% | 9,280 | 27% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,629 | 45% | 8,000 | 37% | 9,800 | 29% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,661 | 42% | 8,800 | 37% | 9,900 | 28% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | Saturday | 2:30 PM to 3:30 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,919 | 81% | 6,050 | 37% | 13,310 | 28% | 17,545 |
| Broadway-7 Av local | 86 St | 79 St | Sunday | 9:45 AM to 10:45 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,248 | 81% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| 8 Av express | 145 St | 168 St | Weekday | 5:30 PM to 6:30 PM | 8.4 ![A](/src/mta_od_data/bullets/A.svg) | 8.4 | 4,504 | 46% | 9,889 | 37% | 12,205 | 26% | 17,045 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 9:00 AM to 10:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,992 | 46% | 6,440 | 37% | 8,120 | 27% | 11,004 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) | 13.0 | 5,267 | 44% | 11,900 | 37% | 14,300 | 28% | 18,850 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Sunday | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,616 | 81% | 2,000 | 37% | 4,400 | 28% | 5,800 |
| Lexington Av local | 33 St | Grand Central-42 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,038 | 81% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | Weekday | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 2,976 | 46% | 6,440 | 37% | 8,120 | 27% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,582 | 45% | 8,000 | 37% | 9,800 | 28% | 12,684 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 8,858 | 44% | 20,130 | 37% | 24,250 | 27% | 32,721 |
| Concourse local | 155 St | 145 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,557 | 71% | 3,600 | 37% | 7,000 | 28% | 9,060 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,819 | 80% | 6,000 | 37% | 13,200 | 28% | 17,400 |
| Culver local | Jay St-MetroTech | Bergen St | Saturday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 2,644 | 96% | 2,750 | 36% | 7,250 | 27% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,572 | 45% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:00 AM to 8:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,060 | 46% | 6,720 | 36% | 8,400 | 28% | 10,872 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,955 | 46% | 6,440 | 36% | 8,120 | 27% | 11,004 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | Weekday | 4:30 AM to 5:30 AM | 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,582 | 96% | 1,650 | 36% | 4,350 | 27% | 5,895 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 8,382 | 39% | 21,400 | 36% | 23,100 | 28% | 30,450 |
| Queens Blvd local | 46 St | Northern Blvd | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,258 | 96% | 5,500 | 36% | 14,500 | 27% | 19,650 |
| Jamaica local | Marcy Av | Hewes St | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,939 | 46% | 6,440 | 36% | 8,120 | 27% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,770 | 38% | 12,600 | 36% | 13,200 | 27% | 17,400 |
| 8 Av local | 23 St | 34 St-Penn Station | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,987 | 95% | 5,239 | 36% | 13,813 | 26% | 18,877 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | Weekday | 8:15 AM to 9:15 AM | 7.4 ![D](/src/mta_od_data/bullets/D.svg) | 7.4 | 3,748 | 44% | 8,534 | 36% | 10,384 | 28% | 13,440 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,523 | 70% | 3,600 | 36% | 7,000 | 28% | 9,060 |
| Jamaica local | Kosciuszko St | Myrtle Av | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,345 | 45% | 7,360 | 36% | 9,280 | 27% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 6:00 PM to 7:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,518 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| Lexington Av local | 28 St | 33 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,946 | 79% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| 4 Av local | 4 Av-9 St | Union St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,669 | 43% | 10,850 | 36% | 13,050 | 26% | 17,685 |
| 4 Av local | Atlantic Av | Union St | Saturday | 5:15 PM to 6:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,593 | 94% | 2,750 | 36% | 7,250 | 26% | 9,825 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,093 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Jamaica local | Lorimer St | Hewes St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,729 | 43% | 8,680 | 36% | 10,440 | 26% | 14,148 |
| Pelham local | Cypress Av | Brook Av | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,143 | 79% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,583 | 94% | 2,750 | 36% | 7,250 | 26% | 9,825 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,621 | 43% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| Jerome Av local | 176 St | Burnside Av | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 3,133 | 78% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Nassau St | Bowery | Canal St | Weekday | 9:00 AM to 10:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,889 | 45% | 6,440 | 36% | 8,120 | 26% | 11,004 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,647 | 94% | 1,760 | 36% | 4,640 | 26% | 6,288 |
| 8 Av local | 14 St | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,901 | 94% | 5,239 | 35% | 13,813 | 26% | 18,877 |
| Queens Blvd local | Northern Blvd | 65 St | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,142 | 93% | 5,500 | 35% | 14,500 | 26% | 19,650 |
| Eastern Pkwy express | Nevins St | Borough Hall | Weekday | 6:15 AM to 7:15 AM | 6 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,290 | 78% | 5,500 | 35% | 12,100 | 27% | 15,950 |
| Eastern Pkwy express | Atlantic Av | Nevins St | Weekday | 7:45 AM to 8:45 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 8,181 | 38% | 21,300 | 35% | 23,100 | 27% | 30,450 |
| Jamaica local | Myrtle Av | Flushing Av | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,696 | 43% | 8,680 | 35% | 10,440 | 26% | 14,148 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,167 | 78% | 1,500 | 35% | 3,300 | 27% | 4,350 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,961 | 43% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Fulton St express | Broadway Junction | Euclid Av | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,099 | 45% | 9,200 | 35% | 11,600 | 25% | 16,200 |
| White Plains Rd local | Jackson Av | Prospect Av | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 3,493 | 41% | 8,500 | 35% | 9,900 | 27% | 13,050 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,597 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Saturday | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,557 | 93% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | Weekday | 6:30 AM to 7:30 AM | 7 ![4](/src/mta_od_data/bullets/4.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,654 | 42% | 11,000 | 35% | 13,200 | 27% | 17,400 |
| SAS Phase 1 | 86 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,422 | 40% | 13,520 | 35% | 15,400 | 27% | 19,932 |
| Queens Blvd local | Queens Plaza | 36 St | Saturday | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,546 | 93% | 2,750 | 35% | 7,250 | 26% | 9,825 |
| Lexington Av local | 23 St-Baruch College | 28 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,862 | 77% | 5,000 | 35% | 11,000 | 27% | 14,500 |
| Culver local | Carroll St | Bergen St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,868 | 40% | 19,775 | 35% | 22,475 | 26% | 30,728 |
| 4 Av local | 45 St | 36 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,062 | 40% | 12,500 | 35% | 14,500 | 26% | 19,650 |
| Fulton St express | Euclid Av | Broadway Junction | Weekday | 5:30 AM to 6:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,530 | 92% | 2,750 | 35% | 7,250 | 25% | 10,125 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,142 | 35% | 11,880 | 35% | 11,880 | 26% | 15,660 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,055 | 92% | 5,500 | 35% | 14,500 | 26% | 19,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 6,502 | 39% | 16,500 | 35% | 18,700 | 26% | 24,650 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | Weekday | 6:45 AM to 7:45 AM | 13.6 ![L](/src/mta_od_data/bullets/L.svg) | 13.6 | 5,477 | 36% | 15,302 | 35% | 15,756 | 26% | 21,352 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | Saturday | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,822 | 76% | 5,000 | 35% | 11,000 | 26% | 14,500 |
| Astoria | Broadway | 36 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,294 | 35% | 21,000 | 35% | 21,000 | 27% | 27,180 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | Weekday | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,054 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| 4 Av local | 25 St | Prospect Av | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,526 | 42% | 10,850 | 35% | 13,050 | 26% | 17,685 |
| Broadway-7 Av local | 18 St | 23 St | Saturday | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,809 | 76% | 5,000 | 35% | 11,000 | 26% | 14,500 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:15 AM to 6:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 501 | 91% | 550 | 35% | 1,450 | 25% | 1,965 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,826 | 39% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Jamaica local | Flushing Av | Lorimer St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,597 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Pelham local | E 149 St | E 143 St-St Mary's St | Weekday | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,651 | 76% | 3,500 | 34% | 7,700 | 26% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | Weekday | 8:30 AM to 9:30 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,786 | 38% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| 4 Av local | 4 Av-9 St | Prospect Av | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,494 | 91% | 2,750 | 34% | 7,250 | 25% | 9,825 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 378 | 42% | 900 | 34% | 1,100 | 26% | 1,450 |
| 53 St | 7 Av | 50 St | Saturday | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,491 | 91% | 2,750 | 34% | 7,250 | 25% | 9,825 |
| Pelham local | Longwood Av | E 149 St | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,023 | 76% | 4,000 | 34% | 8,800 | 26% | 11,600 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,403 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| 8 Av local | Chambers St | Canal St | Sunday | 12:30 PM to 1:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,250 | 90% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | Weekday | 4:15 PM to 5:15 PM | 13.4 ![L](/src/mta_od_data/bullets/L.svg) | 13.4 | 5,336 | 35% | 15,058 | 34% | 15,564 | 25% | 21,092 |
| Broadway-7 Av local | 96 St | 86 St | Sunday | 10:00 AM to 11:00 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,015 | 75% | 4,000 | 34% | 8,800 | 26% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | Weekday | 6:30 AM to 7:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,382 | 43% | 5,520 | 34% | 6,960 | 25% | 9,432 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,481 | 90% | 2,750 | 34% | 7,250 | 25% | 10,125 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,635 | 41% | 6,500 | 34% | 7,700 | 26% | 10,150 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,825 | 41% | 9,280 | 34% | 11,200 | 26% | 14,496 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | Saturday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,945 | 90% | 5,500 | 34% | 14,500 | 25% | 19,650 |
| Broadway local | Prince St | 8 St-NYU | Saturday | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,858 | 77% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,623 | 40% | 6,500 | 34% | 7,700 | 26% | 10,150 |
| Eastern Pkwy local | Hoyt St | Borough Hall | Weekday | 8:00 AM to 9:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 5,992 | 39% | 15,300 | 34% | 17,600 | 26% | 23,200 |
| Jamaica local | Hewes St | Lorimer St | Weekday | 5:30 PM to 6:30 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,365 | 43% | 5,520 | 34% | 6,960 | 25% | 9,432 |
| Brighton express | Church Av | Newkirk Plaza | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,449 | 43% | 8,050 | 34% | 10,150 | 24% | 14,175 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,724 | 43% | 4,025 | 34% | 5,075 | 24% | 7,088 |
| Jerome Av local | Mt Eden Av | 170 St | Weekday | 8:15 AM to 9:15 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,734 | 37% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:30 AM to 9:30 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 8,226 | 41% | 20,130 | 34% | 24,250 | 25% | 32,721 |
| Eastern Pkwy local | Atlantic Av | Nevins St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 5,963 | 39% | 15,400 | 34% | 17,600 | 26% | 23,200 |
| Nostrand Av | Sterling St | President St | Weekday | 7:00 AM to 8:00 AM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,213 | 40% | 13,000 | 34% | 15,400 | 26% | 20,300 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | Saturday | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,724 | 74% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| 8 Av local | 72 St | 81 St | Saturday | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,219 | 89% | 2,489 | 34% | 6,563 | 25% | 9,052 |
| 8 Av local | Canal St | Chambers St | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,210 | 89% | 2,489 | 34% | 6,563 | 24% | 9,052 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 6:30 AM to 7:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,175 | 40% | 13,000 | 34% | 15,400 | 25% | 20,300 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | Weekday | 3:30 PM to 4:30 PM | 9 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,385 | 40% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Astoria | 36 Av | Broadway | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,349 | 65% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| Pelham local | Hunts Point Av | Longwood Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,946 | 74% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| Lexington Av local | 96 St | 86 St | Sunday | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,470 | 73% | 2,000 | 33% | 4,400 | 25% | 5,800 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,933 | 42% | 4,600 | 33% | 5,800 | 24% | 8,100 |
| Brighton local | Church Av | Beverley Rd | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,259 | 41% | 8,000 | 33% | 9,800 | 26% | 12,684 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | Weekday | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,218 | 38% | 16,400 | 33% | 18,700 | 25% | 24,650 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,855 | 42% | 9,200 | 33% | 11,600 | 24% | 16,200 |
| Broadway-7 Av local | 14 St | 18 St | Saturday | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,649 | 73% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| 4 Av local | 36 St | 25 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,315 | 40% | 10,850 | 33% | 13,050 | 24% | 17,685 |
| Fulton St local | Franklin Av | Nostrand Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,397 | 87% | 2,750 | 33% | 7,250 | 24% | 10,125 |
| Brighton express | Kings Hwy | Newkirk Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 3,833 | 42% | 9,200 | 33% | 11,600 | 24% | 16,200 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | Weekday | 9:00 AM to 10:00 AM | 10.6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 16.6 | 7,671 | 39% | 19,824 | 33% | 23,220 | 24% | 32,292 |
| Broadway local | 57 St-7 Av | 49 St | Saturday | 3:45 PM to 4:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,166 | 73% | 7,070 | 33% | 15,650 | 25% | 20,697 |
| Jamaica local | Flushing Av | Myrtle Av | Weekday | 5:15 PM to 6:15 PM | 6 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,294 | 42% | 5,520 | 33% | 6,960 | 24% | 9,432 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,418 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Lexington Av local | 86 St | 96 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,773 | 33% | 17,600 | 33% | 17,600 | 25% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,329 | 34% | 12,600 | 33% | 13,200 | 25% | 17,400 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,951 | 35% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,230 | 37% | 8,800 | 33% | 9,900 | 25% | 13,050 |
| Jamaica local | Lorimer St | Flushing Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,512 | 86% | 1,760 | 33% | 4,640 | 24% | 6,288 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 6:30 PM to 7:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,727 | 72% | 8,000 | 33% | 17,600 | 25% | 23,200 |
| 4 Av local | Union St | 4 Av-9 St | Saturday | 5:00 PM to 6:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,354 | 86% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,624 | 73% | 6,350 | 32% | 14,250 | 24% | 18,885 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,411 | 85% | 1,650 | 32% | 4,350 | 24% | 5,895 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 5,704 | 37% | 15,300 | 32% | 17,600 | 25% | 23,200 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,492 | 38% | 6,500 | 32% | 7,700 | 25% | 10,150 |
| SAS Phase 1 | 72 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,524 | 38% | 11,960 | 32% | 14,000 | 25% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,198 | 36% | 8,800 | 32% | 9,900 | 25% | 13,050 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,775 | 71% | 2,500 | 32% | 5,500 | 24% | 7,250 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,990 | 41% | 7,360 | 32% | 9,280 | 24% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,155 | 39% | 8,000 | 32% | 9,800 | 25% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,601 | 39% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| Queens Blvd local | 36 St | Queens Plaza | Weekday | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) 0.8 ![M](/src/mta_od_data/bullets/M.svg) | 3.8 | 1,688 | 85% | 1,992 | 32% | 5,251 | 24% | 7,116 |
| 8 Av local | 34 St-Penn Station | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,438 | 85% | 5,239 | 32% | 13,813 | 24% | 18,877 |
| Jamaica local | Gates Av | Kosciuszko St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,354 | 39% | 8,680 | 32% | 10,440 | 24% | 14,148 |
| Concourse local | 145 St | 155 St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,249 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,980 | 40% | 7,360 | 32% | 9,280 | 24% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,607 | 40% | 6,440 | 32% | 8,120 | 24% | 11,004 |
| 4 Av local | Prospect Av | 25 St | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,325 | 85% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| White Plains Rd local | Prospect Av | Intervale Av | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,230 | 38% | 11,200 | 32% | 13,200 | 24% | 17,400 |
| Broadway-7 Av local | 28 St | 23 St | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,581 | 70% | 6,500 | 32% | 14,300 | 24% | 18,850 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,568 | 70% | 6,500 | 32% | 14,300 | 24% | 18,850 |
| Lexington Av local | 103 St | 96 St | Sunday | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,404 | 70% | 2,000 | 32% | 4,400 | 24% | 5,800 |
| Lexington Av local | 77 St | 86 St | Sunday | 11:00 PM to 12:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,403 | 70% | 2,000 | 32% | 4,400 | 24% | 5,800 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 6:30 AM to 7:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,209 | 33% | 12,600 | 32% | 13,200 | 24% | 17,400 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | Weekday | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 0.6 ![C](/src/mta_od_data/bullets/C.svg) | 4.6 | 2,092 | 84% | 2,490 | 32% | 6,565 | 23% | 9,155 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | Weekday | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,567 | 38% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| Lexington Av local | 96 St | 103 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 5,251 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,224 | 62% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,940 | 36% | 16,500 | 32% | 18,700 | 24% | 24,650 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,579 | 84% | 3,080 | 32% | 8,120 | 23% | 11,004 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | Saturday | 2:30 PM to 3:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,511 | 71% | 6,350 | 32% | 14,250 | 24% | 18,885 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 459 | 40% | 1,150 | 32% | 1,450 | 23% | 1,965 |
| Flushing local | 111 St | 103 St-Corona Plaza | Weekday | 8:45 AM to 9:45 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,064 | 37% | 8,360 | 32% | 9,680 | 24% | 12,760 |
| 8 Av express | 125 St | 145 St | Weekday | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,100 | 39% | 8,000 | 32% | 9,800 | 24% | 12,684 |
| Jerome Av local | 176 St | Mt Eden Av | Weekday | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 4,867 | 32% | 15,200 | 32% | 15,400 | 24% | 20,300 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | Saturday | 2:30 PM to 3:30 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,202 | 69% | 6,050 | 32% | 13,310 | 24% | 17,545 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | Weekday | 4:30 PM to 5:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,082 | 39% | 5,400 | 32% | 6,600 | 24% | 8,700 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,204 | 61% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| 8 Av local | 23 St | 14 St | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,338 | 83% | 5,239 | 31% | 13,813 | 23% | 18,877 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,139 | 33% | 12,600 | 31% | 13,200 | 24% | 17,400 |
| Lexington Av local | 103 St | 110 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7.6 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.6 | 5,374 | 31% | 17,141 | 31% | 17,141 | 24% | 22,595 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,463 | 70% | 6,350 | 31% | 14,250 | 24% | 18,885 |
| Lexington Av local | 110 St | 103 St | Sunday | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,378 | 69% | 2,000 | 31% | 4,400 | 24% | 5,800 |
| Brighton local | Beverley Rd | Church Av | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,939 | 36% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | Weekday | 5:45 PM to 6:45 PM | 7.8 ![D](/src/mta_od_data/bullets/D.svg) | 7.8 | 3,416 | 38% | 9,069 | 31% | 10,969 | 24% | 14,197 |
| Nostrand Av | Winthrop St | Sterling St | Weekday | 6:45 AM to 7:45 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,101 | 38% | 10,800 | 31% | 13,200 | 24% | 17,400 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,498 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| White Plains Rd local | E 180 St | Bronx Park East | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,381 | 37% | 6,500 | 31% | 7,700 | 23% | 10,150 |
| White Plains Rd local | Intervale Av | Simpson St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,078 | 36% | 11,200 | 31% | 13,200 | 23% | 17,400 |
| Brighton local | Beverley Rd | Cortelyou Rd | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,024 | 38% | 8,000 | 31% | 9,800 | 24% | 12,684 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| 4 Av local | 36 St | 45 St | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,022 | 37% | 10,850 | 31% | 13,050 | 23% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,444 | 37% | 9,280 | 31% | 11,200 | 24% | 14,496 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | Weekday | 4:15 PM to 5:15 PM | 7.8 ![J](/src/mta_od_data/bullets/J.svg) | 7.8 | 2,770 | 39% | 7,155 | 31% | 9,021 | 23% | 12,225 |
| Fulton St local | Nostrand Av | Franklin Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,779 | 81% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,722 | 31% | 15,200 | 31% | 15,400 | 23% | 20,300 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,721 | 35% | 16,400 | 31% | 18,700 | 23% | 24,650 |
| 4 Av local | 25 St | 36 St | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,212 | 80% | 2,750 | 31% | 7,250 | 23% | 9,825 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 4:30 PM to 5:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 2,014 | 37% | 5,400 | 31% | 6,600 | 23% | 8,700 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,416 | 37% | 9,280 | 31% | 11,200 | 24% | 14,496 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,409 | 37% | 9,280 | 30% | 11,200 | 24% | 14,496 |
| Broadway local | 8 St-NYU | Prince St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,337 | 68% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| Pelham local | Whitlock Av | Hunts Point Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,677 | 67% | 4,000 | 30% | 8,800 | 23% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,675 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Flushing express | Junction Blvd | 61 St-Woodside | Weekday | 7:45 AM to 8:45 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 5,136 | 31% | 16,720 | 30% | 16,940 | 23% | 22,330 |
| Canarsie | 14 St-Union Sq | 6 Av | Weekday | 8:15 AM to 9:15 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 6,975 | 30% | 23,009 | 30% | 23,009 | 22% | 31,181 |
| Nostrand Av | President St | Sterling St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,664 | 67% | 2,500 | 30% | 5,500 | 23% | 7,250 |
| Broadway local | 49 St | 57 St-7 Av | Saturday | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,310 | 68% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,654 | 34% | 16,500 | 30% | 18,700 | 23% | 24,650 |
| White Plains Rd local | Prospect Av | Jackson Av | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,640 | 32% | 11,300 | 30% | 12,100 | 23% | 15,950 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 4:15 PM to 5:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,484 | 38% | 9,200 | 30% | 11,600 | 22% | 15,720 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,439 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Jamaica local | Myrtle Av | Kosciuszko St | Weekday | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,437 | 79% | 3,080 | 30% | 8,120 | 22% | 11,004 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | Saturday | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,274 | 67% | 6,350 | 30% | 14,250 | 23% | 18,885 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,931 | 33% | 17,800 | 30% | 19,800 | 23% | 26,100 |
| Concourse local | 161 St-Yankee Stadium | 167 St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,096 | 58% | 3,600 | 30% | 7,000 | 23% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | Weekday | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,353 | 36% | 9,280 | 30% | 11,200 | 23% | 14,496 |
| Lexington Av local | 116 St | 110 St | Sunday | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,317 | 66% | 2,000 | 30% | 4,400 | 23% | 5,800 |
| Lexington Av local | 110 St | 116 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7.4 ![6](/src/mta_od_data/bullets/6.svg) | 15.4 | 5,071 | 30% | 16,959 | 30% | 16,959 | 23% | 22,355 |
| Fulton St local | Ralph Av | Utica Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,731 | 79% | 2,200 | 30% | 5,800 | 21% | 8,100 |
| Queens Blvd local | Steinway St | 36 St | Weekday | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1.2 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 6.2 | 2,584 | 79% | 3,288 | 30% | 8,669 | 22% | 11,748 |
| Jerome Av local | Burnside Av | 183 St | Weekday | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,949 | 66% | 4,500 | 30% | 9,900 | 23% | 13,050 |
| Culver local | Smith-9 Sts | Carroll St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 6,690 | 34% | 19,775 | 30% | 22,475 | 22% | 30,728 |
| Eastern Pkwy express | Nevins St | Atlantic Av | Weekday | 6:00 PM to 7:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,208 | 33% | 18,900 | 30% | 20,900 | 23% | 27,550 |
| Eastern Pkwy express | Borough Hall | Nevins St | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,200 | 33% | 18,900 | 30% | 20,900 | 23% | 27,550 |
| Culver local | 4 Av-9 St | Smith-9 Sts | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,425 | 34% | 18,950 | 30% | 21,750 | 22% | 29,715 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,141 | 78% | 2,750 | 30% | 7,250 | 22% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,896 | 31% | 12,600 | 30% | 13,200 | 22% | 17,400 |
| 4 Av local | 53 St | 45 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,851 | 35% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,395 | 37% | 6,440 | 29% | 8,120 | 22% | 11,004 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 5,188 | 34% | 15,300 | 29% | 17,600 | 22% | 23,200 |
| Dyre Av | Morris Park | E 180 St | Weekday | 6:45 AM to 7:45 AM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,621 | 36% | 4,500 | 29% | 5,500 | 22% | 7,250 |
| Culver local | Bergen St | Carroll St | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,976 | 35% | 17,100 | 29% | 20,300 | 22% | 27,750 |
| 8 Av local | 81 St | 86 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,134 | 78% | 2,750 | 29% | 7,250 | 21% | 10,125 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,204 | 65% | 6,500 | 29% | 14,300 | 22% | 18,850 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,705 | 77% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Fulton St local | Utica Av | Kingston-Throop Avs | Weekday | 4:45 AM to 5:45 AM | 3.6 ![A](/src/mta_od_data/bullets/A.svg) | 3.6 | 1,527 | 77% | 1,970 | 29% | 5,195 | 21% | 7,255 |
| Lexington Av local | Astor Pl | Bleecker St | Saturday | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,230 | 65% | 5,000 | 29% | 11,000 | 22% | 14,500 |
| Flushing local | 111 St | Mets-Willets Point | Sunday | 12:45 PM to 1:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 2,839 | 65% | 4,400 | 29% | 9,680 | 22% | 12,760 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 6:00 AM to 7:00 AM | 8.4 ![A](/src/mta_od_data/bullets/A.svg) | 8.4 | 3,568 | 77% | 4,630 | 29% | 12,205 | 21% | 17,045 |
| Pelham local | Elder Av | Whitlock Av | Weekday | 5:15 AM to 6:15 AM | 8.4 ![6](/src/mta_od_data/bullets/6.svg) | 8.4 | 2,704 | 64% | 4,209 | 29% | 9,259 | 22% | 12,205 |
| White Plains Rd local | Simpson St | Freeman St | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,534 | 35% | 10,100 | 29% | 12,100 | 22% | 15,950 |
| Broadway-7 Av local | 23 St | 18 St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,852 | 64% | 6,000 | 29% | 13,200 | 22% | 17,400 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | Weekday | 5:00 AM to 6:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,806 | 77% | 4,950 | 29% | 13,050 | 22% | 17,685 |
| Eastern Pkwy local | Borough Hall | Hoyt St | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,440 | 33% | 16,400 | 29% | 18,700 | 22% | 24,650 |
| Jamaica local | Halsey St | Gates Av | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,029 | 35% | 8,680 | 29% | 10,440 | 21% | 14,148 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,234 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,232 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | Weekday | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 5,098 | 34% | 15,200 | 29% | 17,600 | 22% | 23,200 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 8:30 AM to 9:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 6,052 | 32% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | Saturday | 8:15 AM to 9:15 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,099 | 76% | 2,750 | 29% | 7,250 | 21% | 9,825 |
| 8 Av local | W 4 St-Wash Sq | 14 St | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,980 | 76% | 5,239 | 29% | 13,813 | 21% | 18,877 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,852 | 32% | 8,800 | 29% | 9,900 | 22% | 13,050 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,012 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Lexington Av local | 125 St | 116 St | Sunday | 7:00 AM to 8:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) | 4.0 | 1,267 | 63% | 2,000 | 29% | 4,400 | 22% | 5,800 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,212 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,082 | 76% | 2,750 | 29% | 7,250 | 21% | 10,125 |
| Jerome Av local | Burnside Av | 176 St | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 3,777 | 30% | 12,600 | 29% | 13,200 | 22% | 17,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,318 | 36% | 9,200 | 29% | 11,600 | 20% | 16,200 |
| Lexington Av local | 116 St | 125 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 4,714 | 29% | 16,500 | 29% | 16,500 | 22% | 21,750 |
| Brighton local | Cortelyou Rd | Beverley Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,599 | 33% | 10,840 | 29% | 12,600 | 22% | 16,308 |
| Fulton St local | Rockaway Av | Ralph Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,656 | 75% | 2,200 | 29% | 5,800 | 20% | 8,100 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,066 | 75% | 2,750 | 29% | 7,250 | 21% | 9,825 |
| White Plains Rd local | Intervale Av | Prospect Av | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,253 | 63% | 2,000 | 28% | 4,400 | 22% | 5,800 |
| Eastern Pkwy local | Bergen St | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,316 | 32% | 16,500 | 28% | 18,700 | 22% | 24,650 |
| Brighton express | Newkirk Plaza | Kings Hwy | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,883 | 36% | 8,050 | 28% | 10,150 | 20% | 14,175 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | Saturday | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,111 | 75% | 5,500 | 28% | 14,500 | 21% | 19,650 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | Weekday | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,175 | 34% | 9,280 | 28% | 11,200 | 22% | 14,496 |
| 8 Av local | 86 St | 81 St | Saturday | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,858 | 75% | 2,489 | 28% | 6,563 | 21% | 9,052 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:45 PM to 6:45 PM | 8.4 ![A](/src/mta_od_data/bullets/A.svg) | 8.4 | 3,454 | 35% | 9,889 | 28% | 12,205 | 20% | 17,045 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 4:15 PM to 5:15 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,489 | 33% | 7,600 | 28% | 8,800 | 21% | 11,600 |
| Eastern Pkwy local | Nevins St | Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,269 | 32% | 16,500 | 28% | 18,700 | 21% | 24,650 |
| 8 Av local | 86 St | 96 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,039 | 74% | 2,750 | 28% | 7,250 | 20% | 10,125 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | Weekday | 4:45 AM to 5:45 AM | 4 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,251 | 74% | 4,400 | 28% | 11,600 | 21% | 15,720 |
| Nassau St | Canal St | Bowery | Saturday | 6:30 PM to 7:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,950 | 74% | 2,640 | 28% | 6,960 | 21% | 9,432 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | Saturday | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,062 | 74% | 5,500 | 28% | 14,500 | 21% | 19,650 |
| Sea Beach | 18 Av | New Utrecht Av | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,743 | 34% | 8,000 | 28% | 9,800 | 22% | 12,684 |
| Nassau St | Bowery | Delancey St-Essex St | Saturday | 6:30 PM to 7:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,932 | 73% | 2,640 | 28% | 6,960 | 20% | 9,432 |
| White Plains Rd local | Freeman St | 174 St | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,269 | 33% | 13,000 | 28% | 15,400 | 21% | 20,300 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,236 | 35% | 6,440 | 28% | 8,120 | 20% | 11,004 |
| White Plains Rd local | Simpson St | Intervale Av | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,211 | 61% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| Queens Blvd local | 46 St | Steinway St | Weekday | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 2 ![R](/src/mta_od_data/bullets/R.svg) 1.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,780 | 72% | 3,838 | 27% | 10,119 | 20% | 13,713 |
| Nostrand Av | Church Av | Winthrop St | Weekday | 6:45 AM to 7:45 AM | 6 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,625 | 34% | 10,800 | 27% | 13,200 | 21% | 17,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | Weekday | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 3,323 | 29% | 11,300 | 27% | 12,100 | 21% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,114 | 33% | 6,500 | 27% | 7,700 | 21% | 10,150 |
| Lexington Av local | Spring St | Bleecker St | Saturday | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,016 | 60% | 5,000 | 27% | 11,000 | 21% | 14,500 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 7:15 AM to 8:15 AM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,297 | 35% | 6,645 | 27% | 8,379 | 20% | 11,355 |
| Pelham local | Brook Av | Cypress Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,412 | 32% | 7,600 | 27% | 8,800 | 21% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,684 | 34% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,955 | 32% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,547 | 33% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | Weekday | 8:30 AM to 9:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,680 | 30% | 18,800 | 27% | 20,900 | 21% | 27,550 |
| Fulton St local | Broadway Junction | Rockaway Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,568 | 71% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Broadway-7 Av local | 18 St | 14 St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,564 | 59% | 6,000 | 27% | 13,200 | 20% | 17,400 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | Weekday | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 4,382 | 28% | 15,920 | 27% | 16,240 | 20% | 22,008 |
| 8 Av local | 96 St | 103 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,956 | 71% | 2,750 | 27% | 7,250 | 19% | 10,125 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 5:45 AM to 6:45 AM | 2.8 ![J](/src/mta_od_data/bullets/J.svg) | 2.8 | 868 | 71% | 1,222 | 27% | 3,221 | 20% | 4,365 |
| Queens Blvd local | Northern Blvd | 46 St | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) 0.2 ![M](/src/mta_od_data/bullets/M.svg) | 6.2 | 2,405 | 71% | 3,398 | 27% | 8,959 | 20% | 12,141 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,425 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | Weekday | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 4,714 | 31% | 15,200 | 27% | 17,600 | 20% | 23,200 |
| Eastern Pkwy local | Atlantic Av | Bergen St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,994 | 30% | 16,500 | 27% | 18,700 | 20% | 24,650 |
| Concourse express | Fordham Rd | Tremont Av | Weekday | 5:30 AM to 6:30 AM | 1 ![D](/src/mta_od_data/bullets/D.svg) | 1.0 | 373 | 52% | 720 | 27% | 1,400 | 21% | 1,812 |
| Nostrand Av | Sterling St | Winthrop St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,465 | 59% | 2,500 | 27% | 5,500 | 20% | 7,250 |
| Concourse local | 167 St | 161 St-Yankee Stadium | Saturday | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,863 | 52% | 3,600 | 27% | 7,000 | 21% | 9,060 |
| 8 Av local | 145 St | 135 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,698 | 34% | 8,050 | 27% | 10,150 | 19% | 14,175 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | Weekday | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,691 | 70% | 3,850 | 27% | 10,150 | 19% | 14,175 |
| Astoria | 30 Av | Broadway | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 5,561 | 26% | 21,000 | 26% | 21,000 | 20% | 27,180 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | Weekday | 4:30 PM to 5:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,747 | 32% | 5,400 | 26% | 6,600 | 20% | 8,700 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,591 | 32% | 8,000 | 26% | 9,800 | 20% | 12,684 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,940 | 30% | 16,500 | 26% | 18,700 | 20% | 24,650 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,145 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | Weekday | 7:15 AM to 8:15 AM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,210 | 33% | 6,645 | 26% | 8,379 | 19% | 11,355 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:00 PM to 5:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,214 | 33% | 6,720 | 26% | 8,400 | 20% | 10,872 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 917 | 69% | 1,320 | 26% | 3,480 | 19% | 4,716 |
| Culver local | 7 Av | 4 Av-9 St | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 6,099 | 29% | 20,800 | 26% | 23,200 | 19% | 31,680 |
| Fulton St local | Kingston-Throop Avs | Utica Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,906 | 69% | 2,750 | 26% | 7,250 | 19% | 10,125 |
| 4 Av local | 45 St | 53 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,424 | 32% | 10,850 | 26% | 13,050 | 19% | 17,685 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | Weekday | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,017 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Jerome Av local | 183 St | Fordham Rd | Weekday | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,584 | 57% | 4,500 | 26% | 9,900 | 20% | 13,050 |
| Concourse express | Fordham Rd | Tremont Av | Weekday | 7:00 AM to 8:00 AM | 6.4 ![D](/src/mta_od_data/bullets/D.svg) | 6.4 | 2,337 | 32% | 7,254 | 26% | 8,984 | 20% | 11,628 |
| Queens Blvd local | 65 St | Northern Blvd | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) 0.2 ![M](/src/mta_od_data/bullets/M.svg) | 6.2 | 2,328 | 69% | 3,398 | 26% | 8,959 | 19% | 12,141 |
| Sea Beach | New Utrecht Av | 18 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,271 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Concourse local | 167 St | 170 St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,816 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Pelham local | E 143 St-St Mary's St | E 149 St | Weekday | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,995 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | Weekday | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 6,552 | 27% | 23,900 | 26% | 25,300 | 20% | 33,350 |
| Flushing express | Mets-Willets Point | Junction Blvd | Weekday | 7:45 AM to 8:45 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 4,069 | 27% | 15,290 | 26% | 15,730 | 20% | 20,735 |
| Fulton St local | Liberty Av | Broadway Junction | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,500 | 68% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Astoria | Broadway | 30 Av | Saturday | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,810 | 50% | 3,600 | 26% | 7,000 | 20% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,742 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Flushing local | Mets-Willets Point | 111 St | Weekday | 6:30 AM to 7:30 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 1,870 | 31% | 5,940 | 26% | 7,260 | 20% | 9,570 |
| 8 Av local | 103 St | 110 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,866 | 68% | 2,750 | 26% | 7,250 | 18% | 10,125 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | Weekday | 4:15 PM to 5:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,358 | 31% | 10,850 | 26% | 13,050 | 18% | 18,225 |
| Jamaica local | Kosciuszko St | Gates Av | Weekday | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,381 | 32% | 7,360 | 26% | 9,280 | 19% | 12,576 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | Weekday | 4:30 PM to 5:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,867 | 31% | 9,280 | 26% | 11,200 | 20% | 14,496 |
| White Plains Rd local | Freeman St | Simpson St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,125 | 56% | 2,000 | 26% | 4,400 | 19% | 5,800 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | Weekday | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,781 | 29% | 16,400 | 26% | 18,700 | 19% | 24,650 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,075 | 32% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 4,212 | 30% | 14,100 | 26% | 16,500 | 19% | 21,750 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 4:15 PM to 5:15 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,590 | 32% | 8,050 | 26% | 10,150 | 19% | 13,755 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:30 PM to 6:30 PM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,134 | 32% | 6,645 | 25% | 8,379 | 19% | 11,355 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,674 | 67% | 5,500 | 25% | 14,500 | 19% | 19,650 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) 0.2 ![M](/src/mta_od_data/bullets/M.svg) | 6.2 | 2,270 | 67% | 3,398 | 25% | 8,959 | 19% | 12,141 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,935 | 32% | 9,200 | 25% | 11,600 | 18% | 16,200 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | Saturday | 4:30 PM to 5:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,834 | 67% | 2,750 | 25% | 7,250 | 19% | 9,825 |
| Culver express | 7 Av | Church Av | Weekday | 5:30 PM to 6:30 PM | 1.2 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.2 | 437 | 32% | 1,373 | 25% | 1,732 | 19% | 2,347 |
| 8 Av local | 14 St | W 4 St-Wash Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,479 | 66% | 5,239 | 25% | 13,813 | 18% | 18,877 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,932 | 30% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| Nassau St | Canal St | Chambers St | Weekday | 8:45 AM to 9:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,619 | 30% | 8,680 | 25% | 10,440 | 19% | 14,148 |
| Fulton St local | Van Siclen Av | Liberty Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,451 | 66% | 2,200 | 25% | 5,800 | 18% | 8,100 |
| Jamaica local | Chauncey St | Halsey St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,600 | 30% | 8,680 | 25% | 10,440 | 18% | 14,148 |
| Dyre Av | Pelham Pkwy | Morris Park | Weekday | 6:45 AM to 7:45 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,643 | 30% | 5,400 | 25% | 6,600 | 19% | 8,700 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | Weekday | 5:30 AM to 6:30 AM | 6.6 ![A](/src/mta_od_data/bullets/A.svg) | 6.6 | 2,369 | 65% | 3,620 | 25% | 9,545 | 18% | 13,330 |
| Jerome Av local | 183 St | Burnside Av | Weekday | 8:15 AM to 9:15 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 2,727 | 27% | 10,000 | 25% | 11,000 | 19% | 14,500 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 862 | 65% | 1,320 | 25% | 3,480 | 18% | 4,716 |
| Culver local | Carroll St | Smith-9 Sts | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,206 | 28% | 18,375 | 25% | 21,025 | 18% | 28,702 |
| 8 Av local | W 4 St-Wash Sq | Spring St | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,222 | 65% | 4,950 | 25% | 13,050 | 18% | 17,985 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,441 | 28% | 8,800 | 25% | 9,900 | 19% | 13,050 |
| Sea Beach | 20 Av | 18 Av | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,411 | 30% | 8,000 | 25% | 9,800 | 19% | 12,684 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 4,325 | 28% | 15,200 | 25% | 17,600 | 19% | 23,200 |
| Brighton local | Newkirk Plaza | Avenue H | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,408 | 30% | 8,000 | 25% | 9,800 | 19% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,206 | 30% | 10,850 | 25% | 13,050 | 18% | 17,685 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | Saturday | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,969 | 54% | 5,500 | 25% | 12,100 | 19% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,880 | 29% | 6,500 | 24% | 7,700 | 19% | 10,150 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,262 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Pelham local | Morrison Av-Soundview | Elder Av | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,412 | 54% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 6:00 AM to 7:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,128 | 64% | 1,760 | 24% | 4,640 | 18% | 6,288 |
| White Plains Rd local | 174 St | Freeman St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,066 | 53% | 2,000 | 24% | 4,400 | 18% | 5,800 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 5,569 | 26% | 21,300 | 24% | 23,100 | 18% | 30,450 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,037 | 28% | 10,840 | 24% | 12,600 | 19% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,182 | 25% | 12,600 | 24% | 13,200 | 18% | 17,400 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,120 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,969 | 28% | 14,100 | 24% | 16,500 | 18% | 21,750 |
| 4 Av local | 59 St | 53 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,472 | 29% | 11,970 | 24% | 14,450 | 18% | 19,497 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | Weekday | 5:15 AM to 6:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,377 | 53% | 4,500 | 24% | 9,900 | 18% | 13,050 |
| Culver local | Smith-9 Sts | 4 Av-9 St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,219 | 28% | 18,950 | 24% | 21,750 | 18% | 29,715 |
| Myrtle Av | Knickerbocker Av | Central Av | Weekday | 7:15 AM to 8:15 AM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,005 | 30% | 6,645 | 24% | 8,379 | 18% | 11,355 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | Saturday | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 2,893 | 53% | 5,500 | 24% | 12,100 | 18% | 15,950 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | Weekday | 4:15 PM to 5:15 PM | 7.8 ![J](/src/mta_od_data/bullets/J.svg) | 7.8 | 2,149 | 30% | 7,155 | 24% | 9,021 | 18% | 12,225 |
| 8 Av local | 96 St | 86 St | Saturday | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,561 | 63% | 2,489 | 24% | 6,563 | 17% | 9,052 |
| Jamaica local | Broadway Junction | Chauncey St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,481 | 29% | 8,680 | 24% | 10,440 | 18% | 14,148 |
| 8 Av local | 110 St | 116 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,723 | 63% | 2,750 | 24% | 7,250 | 17% | 10,125 |
| 8 Av local | Spring St | Canal St | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,092 | 62% | 4,950 | 24% | 13,050 | 17% | 17,985 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 0.2 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.2 | 1,973 | 30% | 6,645 | 24% | 8,379 | 17% | 11,355 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | Weekday | 4:15 PM to 5:15 PM | 12.8 ![L](/src/mta_od_data/bullets/L.svg) | 12.8 | 3,492 | 25% | 14,196 | 23% | 14,889 | 17% | 20,177 |
| Broadway-7 Av local | Canal St | Houston St | Saturday | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,575 | 52% | 5,000 | 23% | 11,000 | 18% | 14,500 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | Weekday | 5:15 AM to 6:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 2,573 | 51% | 5,000 | 23% | 11,000 | 18% | 14,500 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 4:00 PM to 5:00 PM | 9 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 17.0 | 4,790 | 23% | 20,570 | 23% | 20,570 | 18% | 27,115 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | Saturday | 4:45 PM to 5:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,374 | 61% | 5,500 | 23% | 14,500 | 17% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | Weekday | 4:15 PM to 5:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,033 | 28% | 10,850 | 23% | 13,050 | 17% | 18,225 |
| Jamaica local | Gates Av | Halsey St | Weekday | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,155 | 29% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| Concourse local | 170 St | 174-175 Sts | Saturday | 5:00 PM to 6:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,620 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Brighton local | Avenue H | Avenue J | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,266 | 28% | 8,000 | 23% | 9,800 | 18% | 12,684 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 484 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | Weekday | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,005 | 61% | 3,300 | 23% | 8,700 | 17% | 12,150 |
| Pelham local | E 149 St | Longwood Av | Weekday | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,773 | 27% | 6,500 | 23% | 7,700 | 17% | 10,150 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,868 | 29% | 6,440 | 23% | 8,120 | 17% | 11,004 |
| Concourse local | 170 St | 167 St | Saturday | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,609 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,329 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| White Plains Rd local | Bronx Park East | E 180 St | Weekday | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,271 | 26% | 8,800 | 23% | 9,900 | 17% | 13,050 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:15 AM to 9:15 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 18.0 | 4,983 | 23% | 21,780 | 23% | 21,780 | 17% | 28,710 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,294 | 60% | 5,500 | 23% | 14,500 | 17% | 19,650 |
| Sea Beach | 18 Av | 20 Av | Weekday | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,226 | 28% | 8,000 | 23% | 9,800 | 18% | 12,684 |
| 8 Av local | 116 St | 125 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,643 | 60% | 2,750 | 23% | 7,250 | 16% | 10,125 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,738 | 27% | 6,500 | 23% | 7,700 | 17% | 10,150 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 991 | 50% | 2,000 | 23% | 4,400 | 17% | 5,800 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 784 | 59% | 1,320 | 23% | 3,480 | 17% | 4,716 |
| Brighton local | Avenue H | Newkirk Plaza | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,504 | 27% | 9,280 | 22% | 11,200 | 17% | 14,496 |
| Canarsie | Wilson Av | Halsey St | Weekday | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,620 | 23% | 15,920 | 22% | 16,240 | 16% | 22,008 |
| 8 Av local | Spring St | W 4 St-Wash Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,079 | 59% | 5,239 | 22% | 13,813 | 16% | 18,877 |
| Myrtle Av | Forest Av | Seneca Av | Weekday | 7:15 AM to 8:15 AM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 1,867 | 28% | 6,645 | 22% | 8,379 | 16% | 11,355 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 2,637 | 22% | 11,880 | 22% | 11,880 | 17% | 15,660 |
| 4 Av local | 53 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,883 | 27% | 10,850 | 22% | 13,050 | 16% | 17,685 |
| Pelham local | Longwood Av | Hunts Point Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,944 | 26% | 7,600 | 22% | 8,800 | 17% | 11,600 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,534 | 28% | 5,520 | 22% | 6,960 | 16% | 9,432 |
| Nostrand Av | Winthrop St | Church Av | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,212 | 48% | 2,500 | 22% | 5,500 | 17% | 7,250 |
| Myrtle Av | Central Av | Knickerbocker Av | Weekday | 5:30 PM to 6:30 PM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 1,846 | 28% | 6,645 | 22% | 8,379 | 16% | 11,355 |
| Fulton St local | Utica Av | Ralph Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,594 | 58% | 2,750 | 22% | 7,250 | 16% | 10,125 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,689 | 26% | 6,500 | 22% | 7,700 | 17% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | Weekday | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,449 | 26% | 9,280 | 22% | 11,200 | 17% | 14,496 |
| Franklin Av Shuttle | Franklin Av | Park Pl | Weekday | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 459 | 27% | 1,680 | 22% | 2,100 | 17% | 2,718 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,514 | 27% | 5,520 | 22% | 6,960 | 16% | 9,432 |
| Broadway local | Canal St | Prince St | Saturday | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,575 | 57% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Concourse local | 174-175 Sts | Tremont Av | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,518 | 42% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,760 | 27% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Jerome Av local | Fordham Rd | 183 St | Weekday | 8:15 AM to 9:15 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 2,367 | 24% | 10,000 | 22% | 11,000 | 16% | 14,500 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | Weekday | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,806 | 26% | 10,850 | 22% | 13,050 | 15% | 18,225 |
| Canarsie | 8 Av | 6 Av | Weekday | 5:00 PM to 6:00 PM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 4,086 | 21% | 19,044 | 21% | 19,044 | 16% | 25,808 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | Weekday | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,122 | 24% | 8,800 | 21% | 9,900 | 16% | 13,050 |
| 8 Av local | 103 St | 96 St | Sunday | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,400 | 56% | 2,489 | 21% | 6,563 | 15% | 9,052 |
| Brighton local | Avenue J | Avenue M | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,087 | 26% | 8,000 | 21% | 9,800 | 16% | 12,684 |
| Sea Beach | Bay Pkwy | 20 Av | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,086 | 26% | 8,000 | 21% | 9,800 | 16% | 12,684 |
| Queens Blvd local | Sutphin Blvd | Briarwood | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,233 | 56% | 2,200 | 21% | 5,800 | 16% | 7,860 |
| 8 Av local | 135 St | 145 St | Weekday | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 1,849 | 27% | 6,900 | 21% | 8,700 | 15% | 12,150 |
| 8 Av local | 125 St | 135 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,537 | 56% | 2,750 | 21% | 7,250 | 15% | 10,125 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | Weekday | 6:00 PM to 7:00 PM | 7.6 ![A](/src/mta_od_data/bullets/A.svg) | 7.6 | 2,327 | 27% | 8,720 | 21% | 10,995 | 15% | 15,355 |
| Culver local | 15 St-Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,598 | 24% | 18,950 | 21% | 21,750 | 15% | 29,715 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | Weekday | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,715 | 27% | 6,440 | 21% | 8,120 | 16% | 11,004 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | Saturday | 2:15 PM to 3:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,530 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 2,087 | 24% | 8,800 | 21% | 9,900 | 16% | 13,050 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 0.2 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.2 | 1,763 | 27% | 6,645 | 21% | 8,379 | 16% | 11,355 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,773 | 22% | 12,600 | 21% | 13,200 | 16% | 17,400 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,733 | 25% | 10,850 | 21% | 13,050 | 15% | 17,685 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | Weekday | 5:30 PM to 6:30 PM | 6.2 ![M](/src/mta_od_data/bullets/M.svg) | 6.2 | 1,510 | 26% | 5,725 | 21% | 7,219 | 15% | 9,783 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 908 | 26% | 3,450 | 21% | 4,350 | 15% | 5,895 |
| Nostrand Av | Beverly Rd | Church Av | Weekday | 7:00 AM to 8:00 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 3,443 | 24% | 14,100 | 21% | 16,500 | 16% | 21,750 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 918 | 46% | 2,000 | 21% | 4,400 | 16% | 5,800 |
| Lexington Av local | Bleecker St | Spring St | Saturday | 1:45 PM to 2:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,294 | 46% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Brighton local | Avenue J | Avenue H | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,334 | 25% | 9,280 | 21% | 11,200 | 16% | 14,496 |
| Broadway-7 Av local | Franklin St | Canal St | Saturday | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,290 | 46% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Jamaica local | Halsey St | Chauncey St | Weekday | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,686 | 26% | 6,440 | 21% | 8,120 | 15% | 11,004 |
| Concourse local | 174-175 Sts | 170 St | Saturday | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,453 | 40% | 3,600 | 21% | 7,000 | 16% | 9,060 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | Weekday | 6:45 AM to 7:45 AM | 4.4 ![A](/src/mta_od_data/bullets/A.svg) | 4.4 | 1,327 | 26% | 5,080 | 21% | 6,405 | 15% | 8,945 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 721 | 55% | 1,320 | 21% | 3,480 | 15% | 4,716 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,697 | 25% | 10,850 | 21% | 13,050 | 15% | 17,685 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,438 | 26% | 5,520 | 21% | 6,960 | 15% | 9,432 |
| Concourse express | Tremont Av | Fordham Rd | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,024 | 25% | 8,000 | 21% | 9,800 | 16% | 12,684 |
| Culver local | 4 Av-9 St | 7 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 4,181 | 24% | 17,100 | 21% | 20,300 | 15% | 27,750 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,804 | 45% | 4,000 | 20% | 8,800 | 16% | 11,600 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 429 | 26% | 1,680 | 20% | 2,100 | 16% | 2,718 |
| Jamaica local | Chauncey St | Broadway Junction | Weekday | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,659 | 26% | 6,440 | 20% | 8,120 | 15% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,999 | 25% | 8,000 | 20% | 9,800 | 16% | 12,684 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,955 | 54% | 5,500 | 20% | 14,500 | 15% | 19,650 |
| Fulton St local | Ralph Av | Rockaway Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,476 | 54% | 2,750 | 20% | 7,250 | 15% | 10,125 |
| 8 Av local | 135 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5.6 ![C](/src/mta_od_data/bullets/C.svg) | 12.6 | 3,554 | 26% | 13,862 | 20% | 17,478 | 15% | 24,282 |
| Pelham local | Hunts Point Av | Whitlock Av | Weekday | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,564 | 24% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | Weekday | 7:15 AM to 8:15 AM | 16.4 ![L](/src/mta_od_data/bullets/L.svg) | 16.4 | 3,865 | 20% | 19,044 | 20% | 19,044 | 15% | 25,808 |
| Dyre Av | E 180 St | Morris Park | Weekday | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,562 | 24% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| 8 Av local | 135 St | 145 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,459 | 53% | 2,750 | 20% | 7,250 | 14% | 10,125 |
| Fulton St local | Shepherd Av | Van Siclen Av | Weekday | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,165 | 53% | 2,200 | 20% | 5,800 | 14% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,206 | 22% | 10,000 | 20% | 11,000 | 15% | 14,500 |
| Nassau St | Chambers St | Canal St | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 1,627 | 25% | 6,440 | 20% | 8,120 | 15% | 11,004 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:15 PM to 6:15 PM | 9.6 ![R](/src/mta_od_data/bullets/R.svg) | 9.6 | 2,780 | 24% | 11,811 | 20% | 13,895 | 15% | 18,830 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Saturday | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,754 | 44% | 4,000 | 20% | 8,800 | 15% | 11,600 |
| Broadway local | Prince St | Canal St | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,444 | 53% | 2,750 | 20% | 7,250 | 15% | 9,825 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | Weekday | 4:15 PM to 5:15 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,020 | 25% | 8,050 | 20% | 10,150 | 15% | 13,755 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | Weekday | 4:15 PM to 5:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,306 | 24% | 5,400 | 20% | 6,600 | 15% | 8,700 |
| 8 Av local | Canal St | Spring St | Sunday | 2:00 PM to 3:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,733 | 52% | 5,239 | 20% | 13,813 | 14% | 18,877 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 1,955 | 43% | 4,500 | 20% | 9,900 | 15% | 13,050 |
| Broadway-7 Av local | Houston St | Canal St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,602 | 43% | 6,000 | 20% | 13,200 | 15% | 17,400 |
| Queens Blvd local | Briarwood | Sutphin Blvd | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,138 | 22% | 14,350 | 20% | 15,950 | 15% | 21,615 |
| Canarsie | Halsey St | Wilson Av | Weekday | 4:15 PM to 5:15 PM | 13.8 ![L](/src/mta_od_data/bullets/L.svg) | 13.8 | 3,155 | 20% | 15,676 | 20% | 16,049 | 15% | 21,749 |
| White Plains Rd local | Allerton Av | Burke Av | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,502 | 23% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,611 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | Weekday | 6:45 AM to 7:45 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,284 | 24% | 5,400 | 19% | 6,600 | 15% | 8,700 |
| 8 Av local | 110 St | 103 St | Sunday | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,270 | 51% | 2,489 | 19% | 6,563 | 14% | 9,052 |
| Brighton local | Avenue M | Kings Hwy | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,894 | 24% | 8,000 | 19% | 9,800 | 15% | 12,684 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,120 | 51% | 2,200 | 19% | 5,800 | 14% | 8,100 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,338 | 24% | 5,520 | 19% | 6,960 | 14% | 9,432 |
| Broadway-7 Av local | Chambers St | Franklin St | Saturday | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,112 | 42% | 5,000 | 19% | 11,000 | 15% | 14,500 |
| Sea Beach | 20 Av | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,417 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Myrtle Av | Seneca Av | Forest Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,556 | 24% | 6,440 | 19% | 8,120 | 14% | 11,004 |
| Brighton local | Kings Hwy | Avenue U | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,873 | 23% | 8,000 | 19% | 9,800 | 15% | 12,684 |
| Broadway local | City Hall | Canal St | Saturday | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,385 | 50% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Concourse local | Tremont Av | 174-175 Sts | Saturday | 8:15 AM to 9:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,329 | 37% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Lexington Av local | Canal St | Spring St | Saturday | 4:15 PM to 5:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,088 | 42% | 5,000 | 19% | 11,000 | 14% | 14,500 |
| Fulton St local | Rockaway Av | Broadway Junction | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,374 | 50% | 2,750 | 19% | 7,250 | 14% | 10,125 |
| Pelham local | Whitlock Av | Elder Av | Weekday | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,456 | 22% | 6,500 | 19% | 7,700 | 14% | 10,150 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,093 | 50% | 2,200 | 19% | 5,800 | 14% | 7,860 |
| Fulton St local | Euclid Av | Shepherd Av | Weekday | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,091 | 50% | 2,200 | 19% | 5,800 | 13% | 8,100 |
| Broadway local | Canal St | City Hall | Saturday | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,361 | 49% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,439 | 22% | 6,500 | 19% | 7,700 | 14% | 10,150 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | Weekday | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 270 | 23% | 1,150 | 19% | 1,450 | 14% | 1,965 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 2,422 | 49% | 4,950 | 19% | 13,050 | 14% | 17,685 |
| Brighton local | Avenue M | Avenue J | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,059 | 22% | 9,280 | 18% | 11,200 | 14% | 14,496 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | Weekday | 4:15 PM to 5:15 PM | 12.8 ![L](/src/mta_od_data/bullets/L.svg) | 12.8 | 2,728 | 19% | 14,196 | 18% | 14,889 | 14% | 20,177 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | Weekday | 4:45 PM to 5:45 PM | 7.6 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.6 | 1,524 | 21% | 7,141 | 18% | 8,341 | 14% | 10,995 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | Weekday | 4:15 PM to 5:15 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,058 | 23% | 4,600 | 18% | 5,800 | 13% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 4:00 PM to 5:00 PM | 4.4 ![A](/src/mta_od_data/bullets/A.svg) | 4.4 | 1,169 | 23% | 5,080 | 18% | 6,405 | 13% | 8,945 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | Weekday | 4:00 PM to 5:00 PM | 4.4 ![A](/src/mta_od_data/bullets/A.svg) | 4.4 | 1,169 | 23% | 5,080 | 18% | 6,405 | 13% | 8,945 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,400 | 19% | 12,600 | 18% | 13,200 | 14% | 17,400 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 5:45 AM to 6:45 AM | 3.4 ![A](/src/mta_od_data/bullets/A.svg) | 3.4 | 897 | 48% | 1,880 | 18% | 4,955 | 13% | 6,920 |
| Dyre Av | Morris Park | Pelham Pkwy | Weekday | 5:00 PM to 6:00 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,195 | 22% | 5,400 | 18% | 6,600 | 14% | 8,700 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,046 | 48% | 2,200 | 18% | 5,800 | 13% | 8,100 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | Weekday | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,785 | 21% | 8,500 | 18% | 9,900 | 14% | 13,050 |
| White Plains Rd local | Burke Av | Gun Hill Rd | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,386 | 21% | 6,500 | 18% | 7,700 | 14% | 10,150 |
| Brighton local | Avenue U | Kings Hwy | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,014 | 22% | 9,280 | 18% | 11,200 | 14% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | Weekday | 7:45 AM to 8:45 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,384 | 21% | 6,500 | 18% | 7,700 | 14% | 10,150 |
| Broadway local | City Hall | Cortlandt St | Saturday | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,290 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,348 | 19% | 12,600 | 18% | 13,200 | 13% | 17,400 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,828 | 20% | 14,350 | 18% | 15,950 | 13% | 21,615 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 372 | 22% | 1,680 | 18% | 2,100 | 14% | 2,718 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 3,849 | 20% | 18,950 | 18% | 21,750 | 13% | 29,715 |
| Broadway local | Cortlandt St | City Hall | Saturday | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,283 | 47% | 2,750 | 18% | 7,250 | 13% | 9,825 |
| Concourse local | Tremont Av | 182-183 Sts | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,237 | 34% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Canarsie | Atlantic Av | Broadway Junction | Weekday | 8:00 AM to 9:00 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,665 | 18% | 14,440 | 18% | 15,080 | 13% | 20,436 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | Weekday | 4:15 PM to 5:15 PM | 12.8 ![L](/src/mta_od_data/bullets/L.svg) | 12.8 | 2,623 | 18% | 14,196 | 18% | 14,889 | 13% | 20,177 |
| Nassau St | Chambers St | Fulton St | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,040 | 20% | 10,000 | 18% | 11,600 | 13% | 15,720 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,550 | 46% | 5,500 | 18% | 14,500 | 13% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | Weekday | 6:45 AM to 7:45 AM | 4.4 ![A](/src/mta_od_data/bullets/A.svg) | 4.4 | 1,122 | 22% | 5,080 | 18% | 6,405 | 13% | 8,945 |
| Astoria | Astoria Blvd | 30 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,664 | 17% | 21,000 | 17% | 21,000 | 13% | 27,180 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | Weekday | 7:00 AM to 8:00 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 2,874 | 20% | 14,100 | 17% | 16,500 | 13% | 21,750 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | Weekday | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,009 | 22% | 4,600 | 17% | 5,800 | 12% | 8,100 |
| Canarsie | Sutter Av | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 2,806 | 18% | 15,920 | 17% | 16,240 | 13% | 22,008 |
| Brighton express | Sheepshead Bay | Kings Hwy | Weekday | 7:45 AM to 8:45 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 2,220 | 20% | 10,850 | 17% | 13,050 | 12% | 18,225 |
| Canarsie | 6 Av | 8 Av | Saturday | 2:45 PM to 3:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,960 | 45% | 6,600 | 17% | 17,400 | 13% | 23,580 |
| Astoria | 30 Av | Astoria Blvd | Saturday | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,190 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Brighton local | Kings Hwy | Avenue M | Weekday | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,188 | 33% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | Weekday | 4:45 PM to 5:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 1,120 | 21% | 5,400 | 17% | 6,600 | 13% | 8,700 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | Weekday | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,888 | 20% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | Weekday | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 1,664 | 19% | 8,800 | 17% | 9,900 | 13% | 13,050 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,949 | 21% | 9,200 | 17% | 11,600 | 12% | 16,200 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 352 | 21% | 1,680 | 17% | 2,100 | 13% | 2,718 |
| 8 Av local | 145 St | 155 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,215 | 44% | 2,750 | 17% | 7,250 | 12% | 10,125 |
| Culver local | 7 Av | 15 St-Prospect Park | Weekday | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 16.0 | 3,038 | 20% | 14,875 | 17% | 18,125 | 12% | 24,772 |
| 8 Av local | 116 St | 110 St | Sunday | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,098 | 44% | 2,489 | 17% | 6,563 | 12% | 9,052 |
| Nassau St | Fulton St | Chambers St | Weekday | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 1,546 | 21% | 7,360 | 17% | 9,280 | 12% | 12,576 |
| Culver local | Ditmas Av | Church Av | Weekday | 7:30 AM to 8:30 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 10.0 | 2,409 | 19% | 12,500 | 17% | 14,500 | 12% | 19,650 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 5:30 AM to 6:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 573 | 43% | 1,320 | 16% | 3,480 | 12% | 4,716 |
| Franklin Av Shuttle | Park Pl | Franklin Av | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 346 | 21% | 1,680 | 16% | 2,100 | 13% | 2,718 |
| Pelham local | Parkchester | St Lawrence Av | Weekday | 5:00 AM to 6:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,447 | 36% | 4,000 | 16% | 8,800 | 12% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,261 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 5:15 AM to 6:15 AM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 1,648 | 43% | 3,850 | 16% | 10,150 | 12% | 13,755 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,423 | 19% | 7,600 | 16% | 8,800 | 12% | 11,600 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 2,666 | 16% | 16,500 | 16% | 16,500 | 12% | 21,750 |
| Nostrand Av | Church Av | Beverly Rd | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 888 | 36% | 2,500 | 16% | 5,500 | 12% | 7,250 |
| Broadway-7 Av local | Canal St | Franklin St | Weekday | 9:15 AM to 10:15 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,297 | 35% | 6,500 | 16% | 14,300 | 12% | 18,850 |
| Broadway local | Cortlandt St | Rector St | Saturday | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,159 | 42% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 924 | 42% | 2,200 | 16% | 5,800 | 11% | 8,100 |
| Canarsie | Livonia Av | Sutter Av | Weekday | 8:00 AM to 9:00 AM | 13.4 ![L](/src/mta_od_data/bullets/L.svg) | 13.4 | 2,458 | 16% | 15,058 | 16% | 15,564 | 12% | 21,092 |
| 8 Av local | 125 St | 116 St | Sunday | 10:00 AM to 11:00 AM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,034 | 42% | 2,489 | 16% | 6,563 | 11% | 9,052 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 899 | 41% | 2,200 | 15% | 5,800 | 11% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | Weekday | 8:15 AM to 9:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 1,300 | 19% | 6,720 | 15% | 8,400 | 12% | 10,872 |
| Broadway local | Rector St | Cortlandt St | Saturday | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,122 | 41% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| White Plains Rd local | Burke Av | Allerton Av | Weekday | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,526 | 18% | 8,500 | 15% | 9,900 | 12% | 13,050 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | Weekday | 4:15 PM to 5:15 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 894 | 19% | 4,600 | 15% | 5,800 | 11% | 8,100 |
| Concourse local | 182-183 Sts | Fordham Rd | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,077 | 30% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Concourse local | 182-183 Sts | Tremont Av | Saturday | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,075 | 30% | 3,600 | 15% | 7,000 | 12% | 9,060 |
| Myrtle Av | Fresh Pond Rd | Forest Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,424 | 19% | 7,360 | 15% | 9,280 | 11% | 12,576 |
| Brighton local | Avenue U | Neck Rd | Weekday | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,496 | 30% | 5,040 | 15% | 9,800 | 12% | 12,684 |
| Fulton St local | Broadway Junction | Liberty Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,106 | 40% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | Saturday | 2:00 PM to 3:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,105 | 40% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Sea Beach | Kings Hwy | Bay Pkwy | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,708 | 18% | 9,280 | 15% | 11,200 | 12% | 14,496 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,675 | 34% | 5,000 | 15% | 11,000 | 12% | 14,500 |
| Queens Blvd local | 169 St | Parsons Blvd | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 881 | 40% | 2,200 | 15% | 5,800 | 11% | 7,860 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | Weekday | 4:15 PM to 5:15 PM | 7.4 ![R](/src/mta_od_data/bullets/R.svg) | 7.4 | 1,616 | 19% | 8,530 | 15% | 10,755 | 11% | 14,575 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 653 | 19% | 3,450 | 15% | 4,350 | 11% | 5,895 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | Weekday | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,141 | 15% | 13,900 | 15% | 14,300 | 11% | 18,850 |
| Broadway local | Rector St | Whitehall St-South Ferry | Saturday | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,083 | 39% | 2,750 | 15% | 7,250 | 11% | 9,825 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | Weekday | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 0.2 ![M](/src/mta_od_data/bullets/M.svg) | 5.2 | 1,118 | 39% | 2,848 | 15% | 7,509 | 11% | 10,176 |
| Canarsie | Broadway Junction | Atlantic Av | Weekday | 4:15 PM to 5:15 PM | 13.4 ![L](/src/mta_od_data/bullets/L.svg) | 13.4 | 2,315 | 15% | 15,058 | 15% | 15,564 | 11% | 21,092 |
| Culver local | 18 Av | Ditmas Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,366 | 16% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| Brighton express | Kings Hwy | Sheepshead Bay | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 1,504 | 19% | 8,050 | 15% | 10,150 | 11% | 14,175 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 1,933 | 18% | 10,850 | 15% | 13,050 | 11% | 17,685 |
| Lexington Av local | Spring St | Canal St | Saturday | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,629 | 33% | 5,000 | 15% | 11,000 | 11% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | Weekday | 7:45 AM to 8:45 AM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 969 | 18% | 5,400 | 15% | 6,600 | 11% | 8,700 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,290 | 32% | 4,000 | 15% | 8,800 | 11% | 11,600 |
| Fulton St local | Liberty Av | Van Siclen Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,059 | 39% | 2,750 | 15% | 7,250 | 10% | 10,125 |
| Culver local | Church Av | Fort Hamilton Pkwy | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,376 | 16% | 20,800 | 15% | 23,200 | 11% | 31,680 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,914 | 15% | 12,600 | 14% | 13,200 | 11% | 17,400 |
| Queens Blvd local | Parsons Blvd | 169 St | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,310 | 16% | 14,350 | 14% | 15,950 | 11% | 21,615 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | Saturday | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,046 | 38% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | Weekday | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 0.2 ![M](/src/mta_od_data/bullets/M.svg) | 5.2 | 1,083 | 38% | 2,848 | 14% | 7,509 | 11% | 10,176 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | Weekday | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 836 | 18% | 4,600 | 14% | 5,800 | 10% | 8,100 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | Weekday | 7:00 AM to 8:00 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 1,671 | 17% | 10,000 | 14% | 11,600 | 11% | 15,720 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | Weekday | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 2,714 | 18% | 15,450 | 14% | 18,850 | 11% | 25,785 |
| Canarsie | Atlantic Av | Sutter Av | Weekday | 4:15 PM to 5:15 PM | 12.8 ![L](/src/mta_od_data/bullets/L.svg) | 12.8 | 2,139 | 15% | 14,196 | 14% | 14,889 | 11% | 20,177 |
| White Plains Rd local | Gun Hill Rd | Burke Av | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,420 | 16% | 8,800 | 14% | 9,900 | 11% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 4,508 | 14% | 31,460 | 14% | 31,460 | 11% | 41,470 |
| Fulton St local | Van Siclen Av | Shepherd Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,037 | 38% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | Weekday | 5:00 PM to 6:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 207 | 18% | 1,150 | 14% | 1,450 | 11% | 1,965 |
| Sea Beach | Bay Pkwy | Kings Hwy | Weekday | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,598 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | Weekday | 5:00 PM to 6:00 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 937 | 17% | 5,400 | 14% | 6,600 | 11% | 8,700 |
| Broadway-7 Av local | Franklin St | Chambers St | Sunday | 9:45 AM to 10:45 AM | 7 ![1](/src/mta_od_data/bullets/1.svg) | 7.0 | 1,091 | 31% | 3,500 | 14% | 7,700 | 11% | 10,150 |
| Pelham local | Elder Av | Morrison Av-Soundview | Saturday | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,556 | 31% | 5,000 | 14% | 11,000 | 11% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | Weekday | 4:45 PM to 5:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 933 | 17% | 5,400 | 14% | 6,600 | 11% | 8,700 |
| Broadway local | Whitehall St-South Ferry | Rector St | Saturday | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,022 | 37% | 2,750 | 14% | 7,250 | 10% | 9,825 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,238 | 16% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | Weekday | 6:00 PM to 7:00 PM | 8.6 ![A](/src/mta_od_data/bullets/A.svg) | 8.6 | 1,726 | 17% | 10,161 | 14% | 12,445 | 10% | 17,380 |
| SAS Phase 1 | 96 St | 86 St | Weekday | 7:30 AM to 8:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,734 | 16% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| 8 Av local | 155 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,072 | 17% | 6,246 | 14% | 7,876 | 10% | 10,863 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,040 | 16% | 6,500 | 14% | 7,700 | 10% | 10,150 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,356 | 15% | 15,400 | 13% | 17,600 | 10% | 23,200 |
| Culver local | Avenue I | 18 Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,133 | 15% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Canarsie | Sutter Av | Livonia Av | Weekday | 4:15 PM to 5:15 PM | 12.8 ![L](/src/mta_od_data/bullets/L.svg) | 12.8 | 1,988 | 14% | 14,196 | 13% | 14,889 | 10% | 20,177 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | Weekday | 4:45 PM to 5:45 PM | 4.6 ![A](/src/mta_od_data/bullets/A.svg) | 4.6 | 886 | 17% | 5,270 | 13% | 6,645 | 10% | 9,280 |
| Concourse local | Fordham Rd | 182-183 Sts | Saturday | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 920 | 26% | 3,600 | 13% | 7,000 | 10% | 9,060 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | Weekday | 8:45 AM to 9:45 AM | 11 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 22.0 | 3,496 | 13% | 26,620 | 13% | 26,620 | 10% | 35,090 |
| Fulton St local | Shepherd Av | Euclid Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 952 | 35% | 2,750 | 13% | 7,250 | 9% | 10,125 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | Weekday | 7:15 AM to 8:15 AM | 8.6 ![A](/src/mta_od_data/bullets/A.svg) | 8.6 | 1,631 | 16% | 10,161 | 13% | 12,445 | 9% | 17,380 |
| Brighton local | Neck Rd | Avenue U | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,465 | 16% | 9,280 | 13% | 11,200 | 10% | 14,496 |
| Brighton local | Neck Rd | Sheepshead Bay | Weekday | 3:15 PM to 4:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,278 | 25% | 5,040 | 13% | 9,800 | 10% | 12,684 |
| Culver local | Bay Pkwy | Avenue I | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,079 | 14% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | Weekday | 5:30 AM to 6:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 563 | 34% | 1,650 | 13% | 4,350 | 9% | 6,075 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,135 | 15% | 7,600 | 13% | 8,800 | 10% | 11,600 |
| Myrtle Av | Forest Av | Fresh Pond Rd | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,045 | 16% | 6,440 | 13% | 8,120 | 9% | 11,004 |
| Canarsie | New Lots Av | Livonia Av | Weekday | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,388 | 13% | 18,560 | 13% | 18,560 | 9% | 25,152 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | Saturday | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 932 | 34% | 2,750 | 13% | 7,250 | 9% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 743 | 34% | 2,200 | 13% | 5,800 | 9% | 8,100 |
| 8 Av local | 145 St | 135 St | Sunday | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 741 | 34% | 2,200 | 13% | 5,800 | 9% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,246 | 16% | 8,000 | 13% | 9,800 | 10% | 12,684 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 1,828 | 15% | 12,500 | 13% | 14,500 | 9% | 19,650 |
| Culver local | Church Av | Ditmas Av | Weekday | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,594 | 15% | 10,850 | 12% | 13,050 | 9% | 17,685 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | Weekday | 7:00 AM to 8:00 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 2,013 | 14% | 14,100 | 12% | 16,500 | 9% | 21,750 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | Saturday | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,342 | 27% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Culver local | Fort Hamilton Pkwy | Church Av | Weekday | 4:30 PM to 5:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 2,527 | 14% | 18,375 | 12% | 21,025 | 9% | 28,702 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | Saturday | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,057 | 26% | 4,000 | 12% | 8,800 | 9% | 11,600 |
| SAS Phase 1 | 86 St | 96 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,514 | 15% | 10,400 | 12% | 12,600 | 9% | 16,308 |
| Culver local | Avenue N | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,065 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 1,954 | 12% | 16,500 | 12% | 16,500 | 9% | 21,750 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,042 | 14% | 7,600 | 12% | 8,800 | 9% | 11,600 |
| Dyre Av | Baychester Av | Gun Hill Rd | Weekday | 6:30 AM to 7:30 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 781 | 14% | 5,400 | 12% | 6,600 | 9% | 8,700 |
| Queens Blvd local | Jamaica-179 St | 169 St | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 686 | 31% | 2,200 | 12% | 5,800 | 9% | 7,860 |
| Concourse local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,142 | 14% | 14,900 | 12% | 18,500 | 9% | 24,834 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | Saturday | 3:45 PM to 4:45 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,259 | 25% | 5,000 | 11% | 11,000 | 9% | 14,500 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,127 | 13% | 8,800 | 11% | 9,900 | 9% | 13,050 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 659 | 14% | 4,600 | 11% | 5,800 | 8% | 8,100 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 1,485 | 12% | 12,600 | 11% | 13,200 | 9% | 17,400 |
| Canarsie | East 105 St | New Lots Av | Weekday | 8:00 AM to 9:00 AM | 13.4 ![L](/src/mta_od_data/bullets/L.svg) | 13.4 | 1,748 | 12% | 15,058 | 11% | 15,564 | 8% | 21,092 |
| Culver local | Ditmas Av | 18 Av | Weekday | 4:15 PM to 5:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,456 | 13% | 10,850 | 11% | 13,050 | 8% | 17,685 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 856 | 13% | 6,500 | 11% | 7,700 | 8% | 10,150 |
| Canarsie | Livonia Av | New Lots Av | Weekday | 4:15 PM to 5:15 PM | 12.4 ![L](/src/mta_od_data/bullets/L.svg) | 12.4 | 1,585 | 12% | 13,578 | 11% | 14,404 | 8% | 19,520 |
| Pelham local | St Lawrence Av | Parkchester | Weekday | 6:30 AM to 7:30 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 843 | 13% | 6,500 | 11% | 7,700 | 8% | 10,150 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | Sunday | 6:00 AM to 7:00 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 474 | 29% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Queens Blvd local | 169 St | Jamaica-179 St | Weekday | 4:30 PM to 5:30 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,879 | 12% | 16,200 | 11% | 17,400 | 8% | 23,580 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 624 | 28% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | Weekday | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 710 | 24% | 3,000 | 11% | 6,600 | 8% | 8,700 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 1,182 | 12% | 10,000 | 11% | 11,000 | 8% | 14,500 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | Weekday | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,245 | 14% | 9,200 | 11% | 11,600 | 8% | 16,200 |
| Culver local | Avenue P | Avenue N | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,708 | 12% | 14,350 | 11% | 15,950 | 8% | 21,615 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 934 | 12% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | Weekday | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 614 | 13% | 4,600 | 11% | 5,800 | 8% | 8,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | Weekday | 7:30 AM to 8:30 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 813 | 13% | 6,500 | 11% | 7,700 | 8% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,018 | 13% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Concourse local | Fordham Rd | Kingsbridge Rd | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 727 | 20% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | Saturday | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 785 | 22% | 3,500 | 10% | 7,700 | 8% | 10,150 |
| Sea Beach | Avenue U | Kings Hwy | Weekday | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 987 | 12% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,264 | 12% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | Weekday | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 1,959 | 10% | 19,280 | 10% | 19,600 | 8% | 25,368 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | Saturday | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 694 | 19% | 3,600 | 10% | 7,000 | 8% | 9,060 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 840 | 12% | 6,900 | 10% | 8,700 | 7% | 11,790 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | Saturday | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 848 | 21% | 4,000 | 10% | 8,800 | 7% | 11,600 |
| Culver local | 18 Av | Avenue I | Weekday | 4:15 PM to 5:15 PM | 9.6 ![F](/src/mta_od_data/bullets/F.svg) | 9.6 | 1,339 | 11% | 11,811 | 10% | 13,895 | 7% | 18,830 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | Weekday | 4:15 PM to 5:15 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 1,475 | 11% | 13,000 | 10% | 15,400 | 7% | 20,300 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | Weekday | 6:15 AM to 7:15 AM | 4.4 ![A](/src/mta_od_data/bullets/A.svg) | 4.4 | 608 | 25% | 2,430 | 9% | 6,405 | 7% | 8,945 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | Weekday | 4:45 PM to 5:45 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 625 | 12% | 5,400 | 9% | 6,600 | 7% | 8,700 |
| Sea Beach | Kings Hwy | Avenue U | Saturday | 4:45 PM to 5:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 659 | 18% | 3,600 | 9% | 7,000 | 7% | 9,060 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 930 | 11% | 8,800 | 9% | 9,900 | 7% | 13,050 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 821 | 11% | 7,600 | 9% | 8,800 | 7% | 11,600 |
| Canarsie | New Lots Av | East 105 St | Weekday | 4:15 PM to 5:15 PM | 12.8 ![L](/src/mta_od_data/bullets/L.svg) | 12.8 | 1,374 | 10% | 14,196 | 9% | 14,889 | 7% | 20,177 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | Sunday | 5:45 AM to 6:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 400 | 24% | 1,650 | 9% | 4,350 | 7% | 6,075 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | Weekday | 5:00 PM to 6:00 PM | 4.4 ![A](/src/mta_od_data/bullets/A.svg) | 4.4 | 575 | 11% | 5,080 | 9% | 6,405 | 6% | 8,945 |
| Brighton local | Sheepshead Bay | Neck Rd | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,129 | 10% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | Weekday | 8:00 AM to 9:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 878 | 11% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 981 | 10% | 10,000 | 9% | 11,000 | 7% | 14,500 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 872 | 11% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Culver local | Avenue I | Bay Pkwy | Weekday | 4:00 PM to 5:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 1,032 | 11% | 9,200 | 9% | 11,600 | 7% | 15,720 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | Saturday | 11:00 AM to 12:00 PM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 743 | 17% | 4,320 | 9% | 8,400 | 7% | 10,872 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 609 | 11% | 5,520 | 9% | 6,960 | 6% | 9,432 |
| Culver local | Bay Pkwy | Avenue N | Weekday | 4:30 PM to 5:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 1,245 | 10% | 12,500 | 9% | 14,500 | 6% | 19,650 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 494 | 11% | 4,600 | 9% | 5,800 | 6% | 8,100 |
| Dyre Av | Gun Hill Rd | Baychester Av | Weekday | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 652 | 10% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| Culver local | Kings Hwy | Avenue P | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,346 | 9% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,060 | 10% | 10,840 | 8% | 12,600 | 7% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | Weekday | 6:15 AM to 7:15 AM | 4.4 ![A](/src/mta_od_data/bullets/A.svg) | 4.4 | 537 | 22% | 2,430 | 8% | 6,405 | 6% | 8,945 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 728 | 11% | 6,900 | 8% | 8,700 | 6% | 11,790 |
| Nassau St | Fulton St | Broad St | Weekday | 8:45 AM to 9:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 871 | 10% | 8,680 | 8% | 10,440 | 6% | 14,148 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,086 | 9% | 12,600 | 8% | 13,200 | 6% | 17,400 |
| Nassau St | Broad St | Fulton St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 949 | 9% | 10,000 | 8% | 11,600 | 6% | 15,720 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | Weekday | 7:45 AM to 8:45 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 1,926 | 10% | 20,130 | 8% | 24,250 | 6% | 32,721 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | Weekday | 7:00 AM to 8:00 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 915 | 10% | 9,200 | 8% | 11,600 | 6% | 16,200 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | Weekday | 4:15 PM to 5:15 PM | 12.4 ![L](/src/mta_od_data/bullets/L.svg) | 12.4 | 1,131 | 8% | 13,578 | 8% | 14,404 | 6% | 19,520 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | Weekday | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 682 | 10% | 6,900 | 8% | 8,700 | 6% | 11,790 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:15 PM to 6:15 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 1,474 | 8% | 18,050 | 8% | 18,850 | 6% | 25,545 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 641 | 10% | 6,720 | 8% | 8,400 | 6% | 10,872 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 436 | 9% | 4,600 | 8% | 5,800 | 5% | 8,100 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 6.6 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 12.6 | 1,346 | 9% | 14,366 | 8% | 17,916 | 6% | 24,078 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | Weekday | 6:30 AM to 7:30 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 486 | 9% | 5,400 | 7% | 6,600 | 6% | 8,700 |
| Culver local | Avenue N | Avenue P | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.8 | 1,250 | 8% | 15,787 | 7% | 17,076 | 5% | 23,141 |
| Sea Beach | Avenue U | 86 St | Saturday | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 508 | 14% | 3,600 | 7% | 7,000 | 6% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | Weekday | 7:30 AM to 8:30 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 557 | 9% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 708 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | Weekday | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 635 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | Weekday | 6:45 AM to 7:45 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 713 | 8% | 8,800 | 7% | 9,900 | 5% | 13,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 157 | 19% | 825 | 7% | 2,175 | 5% | 2,948 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 704 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:15 AM to 9:15 AM | 14.4 ![E](/src/mta_od_data/bullets/E.svg) | 14.4 | 1,470 | 7% | 20,672 | 7% | 20,905 | 5% | 28,330 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 491 | 14% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Sunday | 11:45 AM to 12:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 152 | 18% | 825 | 7% | 2,175 | 5% | 2,948 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 784 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | Weekday | 4:30 PM to 5:30 PM | 5.6 ![F](/src/mta_od_data/bullets/F.svg) | 5.6 | 549 | 9% | 6,420 | 7% | 8,095 | 5% | 10,970 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | Weekday | 8:15 AM to 9:15 AM | 6 ![6X](/src/mta_od_data/bullets/6X.svg) | 6.0 | 435 | 8% | 5,400 | 7% | 6,600 | 5% | 8,700 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | Weekday | 6:45 AM to 7:45 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 713 | 7% | 10,000 | 6% | 11,000 | 5% | 14,500 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | Weekday | 7:00 AM to 8:00 AM | 9.4 ![3](/src/mta_od_data/bullets/3.svg) | 9.4 | 660 | 7% | 9,301 | 6% | 10,359 | 5% | 13,655 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | Weekday | 6:15 AM to 7:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 455 | 17% | 2,750 | 6% | 7,250 | 4% | 10,125 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | Weekday | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 818 | 8% | 10,850 | 6% | 13,050 | 4% | 18,225 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | Saturday | 3:45 PM to 4:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 433 | 12% | 3,600 | 6% | 7,000 | 5% | 9,060 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 542 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 540 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| Sea Beach | 86 St | Avenue U | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 681 | 7% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | Weekday | 4:45 PM to 5:45 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 597 | 7% | 8,800 | 6% | 9,900 | 5% | 13,050 |
| Culver local | Avenue P | Kings Hwy | Weekday | 4:30 PM to 5:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 868 | 7% | 12,500 | 6% | 14,500 | 4% | 19,650 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | Saturday | 4:15 PM to 5:15 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 343 | 16% | 2,200 | 6% | 5,800 | 4% | 7,860 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | Weekday | 4:45 PM to 5:45 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 445 | 7% | 6,500 | 6% | 7,700 | 4% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 329 | 7% | 4,600 | 6% | 5,800 | 4% | 8,100 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | Weekday | 7:15 AM to 8:15 AM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 474 | 7% | 6,645 | 6% | 8,379 | 4% | 11,355 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:45 PM to 5:45 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 549 | 7% | 8,000 | 6% | 9,800 | 4% | 12,684 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 401 | 15% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 486 | 6% | 7,600 | 6% | 8,800 | 4% | 11,600 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | Weekday | 5:15 PM to 6:15 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 349 | 6% | 5,400 | 5% | 6,600 | 4% | 8,700 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | Saturday | 3:45 PM to 4:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 371 | 10% | 3,600 | 5% | 7,000 | 4% | 9,060 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | Weekday | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 689 | 6% | 10,850 | 5% | 13,050 | 4% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 430 | 6% | 6,720 | 5% | 8,400 | 4% | 10,872 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | Weekday | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 356 | 6% | 5,750 | 5% | 7,250 | 4% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | Weekday | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 586 | 5% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 377 | 6% | 6,440 | 5% | 8,120 | 3% | 11,004 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | Weekday | 5:00 AM to 6:00 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 251 | 10% | 2,500 | 5% | 5,500 | 3% | 7,250 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | Weekday | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 197 | 6% | 3,450 | 5% | 4,350 | 3% | 5,895 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | Weekday | 7:30 AM to 8:30 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 343 | 5% | 6,500 | 4% | 7,700 | 3% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | Weekday | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 499 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 93 | 11% | 825 | 4% | 2,175 | 3% | 2,948 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | Weekday | 7:00 AM to 8:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 355 | 5% | 6,720 | 4% | 8,400 | 3% | 10,872 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | Weekday | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 354 | 5% | 6,900 | 4% | 8,700 | 3% | 11,790 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | Weekday | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 446 | 4% | 10,000 | 4% | 11,000 | 3% | 14,500 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Saturday | 3:00 PM to 4:00 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 233 | 11% | 2,200 | 4% | 5,800 | 3% | 7,860 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | Sunday | 11:45 AM to 12:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 86 | 10% | 825 | 4% | 2,175 | 3% | 2,948 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 295 | 5% | 6,500 | 4% | 7,700 | 3% | 10,150 |
| White Plains Rd express | E 180 St | Gun Hill Rd | Weekday | 9:30 AM to 10:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 42 | 8% | 500 | 4% | 1,100 | 3% | 1,450 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 346 | 4% | 8,000 | 4% | 9,800 | 3% | 12,684 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | Weekday | 6:45 AM to 7:45 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 243 | 4% | 5,600 | 3% | 7,000 | 3% | 9,060 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 8:00 PM to 9:00 PM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 37 | 7% | 500 | 3% | 1,100 | 3% | 1,450 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | Weekday | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 137 | 4% | 3,450 | 3% | 4,350 | 2% | 5,895 |
| Jerome Av express | 167 St | Burnside Av | Weekday | 10:30 AM to 11:30 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 99 | 7% | 1,500 | 3% | 3,300 | 2% | 4,350 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | Sunday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 62 | 7% | 825 | 3% | 2,175 | 2% | 2,948 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 244 | 3% | 7,600 | 3% | 8,800 | 2% | 11,600 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 239 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | Sunday | 11:15 AM to 12:15 PM | 2 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 2.0 | 38 | 7% | 550 | 3% | 1,450 | 2% | 1,965 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | Sunday | 11:45 AM to 12:45 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 55 | 7% | 825 | 3% | 2,175 | 2% | 2,948 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | Weekday | 5:15 PM to 6:15 PM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 38 | 2% | 1,725 | 2% | 2,175 | 1% | 2,948 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | Weekday | 6:45 AM to 7:45 AM | 2 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 2.0 | 24 | 2% | 1,150 | 2% | 1,450 | 1% | 1,965 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | Weekday | 6:30 AM to 7:30 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 32 | 2% | 1,725 | 1% | 2,175 | 1% | 2,948 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | Saturday | 4:30 PM to 5:30 PM | ![F](/src/mta_od_data/bullets/F.svg) | 52% | 35% | 137% | 91% | 38% | 26% | 50% | 32% |
| ![L](/src/mta_od_data/bullets/L.svg) | Weekday | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 50% | 36% | 51% | 37% | 37% | 27% | 43% | 23% |
| ![G](/src/mta_od_data/bullets/G.svg) | Weekday | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 47% | 37% | 60% | 46% | 34% | 26% | 49% | 37% |
| ![E](/src/mta_od_data/bullets/E.svg) | Weekday | 7:45 AM to 8:45 AM | ![E](/src/mta_od_data/bullets/E.svg) | 47% | 34% | 47% | 34% | 34% | 25% | 39% | 24% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | Weekday | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 45% | 33% | 52% | 39% | 35% | 26% | 40% | 27% |
| ![C](/src/mta_od_data/bullets/C.svg) | Saturday | 4:45 PM to 5:45 PM | ![C](/src/mta_od_data/bullets/C.svg) | 40% | 27% | 106% | 70% | 29% | 19% | 36% | 24% |
| ![2](/src/mta_od_data/bullets/2.svg) | Weekday | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) | 40% | 24% | 43% | 26% | 30% | 18% | 36% | 23% |
| ![3](/src/mta_od_data/bullets/3.svg) | Weekday | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) | 40% | 19% | 43% | 21% | 30% | 15% | 38% | 22% |
| ![7](/src/mta_od_data/bullets/7.svg) | Weekday | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 40% | 33% | 40% | 33% | 30% | 25% | 33% | 24% |
| ![4](/src/mta_od_data/bullets/4.svg) | Weekday | 7:30 AM to 8:30 AM | ![4](/src/mta_od_data/bullets/4.svg) | 40% | 29% | 40% | 29% | 30% | 22% | 39% | 29% |
| ![N](/src/mta_od_data/bullets/N.svg) | Weekday | 5:15 PM to 6:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 39% | 29% | 46% | 34% | 30% | 23% | 34% | 24% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Weekday | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 39% | 33% | 39% | 33% | 30% | 25% | 33% | 23% |
| ![5](/src/mta_od_data/bullets/5.svg) | Weekday | 7:30 AM to 8:30 AM | ![5](/src/mta_od_data/bullets/5.svg) | 39% | 27% | 40% | 28% | 30% | 21% | 40% | 28% |
| ![W](/src/mta_od_data/bullets/W.svg) | Weekday | 8:15 AM to 9:15 AM | ![W](/src/mta_od_data/bullets/W.svg) | 38% | 24% | 39% | 25% | 30% | 19% | 33% | 17% |
| ![1](/src/mta_od_data/bullets/1.svg) | Weekday | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 37% | 29% | 37% | 29% | 28% | 22% | 33% | 24% |
| ![B](/src/mta_od_data/bullets/B.svg) | Weekday | 7:45 AM to 8:45 AM | ![B](/src/mta_od_data/bullets/B.svg) | 35% | 23% | 42% | 27% | 25% | 16% | 31% | 20% |
| ![6](/src/mta_od_data/bullets/6.svg) | Weekday | 7:45 AM to 8:45 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 34% | 26% | 35% | 27% | 26% | 20% | 31% | 22% |
| ![A](/src/mta_od_data/bullets/A.svg) | Weekday | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) | 32% | 24% | 33% | 25% | 23% | 17% | 32% | 24% |
| ![D](/src/mta_od_data/bullets/D.svg) | Saturday | 3:30 PM to 4:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 32% | 23% | 62% | 45% | 25% | 18% | 30% | 22% |
| ![M](/src/mta_od_data/bullets/M.svg) | Weekday | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 32% | 20% | 39% | 25% | 23% | 15% | 31% | 18% |
| ![J](/src/mta_od_data/bullets/J.svg) | Weekday | 8:45 AM to 9:45 AM | ![J](/src/mta_od_data/bullets/J.svg) | 31% | 24% | 39% | 30% | 23% | 17% | 25% | 14% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Weekday | 7:45 AM to 8:45 AM | ![Z](/src/mta_od_data/bullets/Z.svg) | 30% | 26% | 34% | 30% | 22% | 19% | 30% | 26% |
| ![R](/src/mta_od_data/bullets/R.svg) | Saturday | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) | 29% | 23% | 76% | 60% | 21% | 17% | 27% | 22% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Weekday | 5:15 PM to 6:15 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 21% | 20% | 26% | 25% | 16% | 15% | 19% | 17% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Sunday | 5:15 PM to 6:15 PM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 17% | 4% | 46% | 12% | 13% | 3% | 13% | 3% |
| **All, each in its peak hour** | | | | 39% | 27% | 49% | 34% | 29% | 20% | 36% | 24% |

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
| 6 Av local | Saturday | 4:00 PM to 5:00 PM | ![F](/src/mta_od_data/bullets/F.svg) | 72% | 71% | 190% | 187% | 53% | 52% | 71% | 70% |
| Flushing local | Weekday | 3:45 PM to 4:45 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 63% | 53% | 70% | 59% | 48% | 40% | 47% | 32% |
| 63 St | Weekday | 8:15 AM to 9:15 AM | ![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![M](/src/mta_od_data/bullets/M.svg) | 59% | 52% | 67% | 60% | 44% | 39% | 51% | 35% |
| 53 St | Sunday | 5:15 PM to 6:15 PM | ![E](/src/mta_od_data/bullets/E.svg) | 57% | 55% | 149% | 146% | 42% | 41% | 47% | 41% |
| Broadway-7 Av express | Weekday | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 55% | 49% | 58% | 52% | 41% | 37% | 49% | 43% |
| Queens Blvd, other tracks | Saturday | 9:00 AM to 10:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) | 54% | 41% | 143% | 109% | 40% | 31% | 45% | 27% |
| 6 Av, other tracks | Saturday | 4:15 PM to 5:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) | 54% | 50% | 135% | 123% | 40% | 37% | 54% | 50% |
| Crosstown | Weekday | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 53% | 51% | 67% | 65% | 38% | 37% | 55% | 53% |
| 6 Av express | Saturday | 4:15 PM to 5:15 PM | ![D](/src/mta_od_data/bullets/D.svg) | 52% | 50% | 102% | 97% | 40% | 39% | 48% | 45% |
| Flushing express | Weekday | 5:15 PM to 6:15 PM | ![7X](/src/mta_od_data/bullets/7X.svg) | 50% | 45% | 52% | 47% | 38% | 34% | 50% | 45% |
| Canarsie | Weekday | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 50% | 36% | 51% | 37% | 37% | 27% | 43% | 23% |
| Broadway express | Weekday | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 50% | 47% | 59% | 55% | 39% | 37% | 45% | 41% |
| Queens Blvd express | Weekday | 7:15 AM to 8:15 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 48% | 40% | 49% | 41% | 35% | 30% | 43% | 30% |
| Lexington Av express | Weekday | 7:45 AM to 8:45 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 47% | 43% | 48% | 44% | 36% | 33% | 48% | 42% |
| Manhattan Bridge | Weekday | 5:15 PM to 6:15 PM | ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 47% | 42% | 56% | 50% | 36% | 32% | 41% | 31% |
| 4 Av express | Weekday | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 45% | 42% | 51% | 48% | 35% | 33% | 40% | 32% |
| 8 Av express | Weekday | 8:00 AM to 9:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 45% | 41% | 53% | 49% | 33% | 30% | 35% | 26% |
| Culver express | Weekday | 7:00 AM to 8:00 AM | ![FX](/src/mta_od_data/bullets/FX.svg) | 44% | 42% | 56% | 54% | 33% | 31% | 44% | 42% |
| 8 Av, other tracks | Weekday | 8:15 AM to 9:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 44% | 23% | 47% | 25% | 32% | 17% | 36% | 19% |
| Fulton St express | Weekday | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) | 43% | 37% | 43% | 37% | 31% | 26% | 39% | 30% |
| SAS Phase 1 | Weekday | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 43% | 33% | 49% | 38% | 33% | 25% | 39% | 28% |
| Pelham express | Weekday | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) | 42% | 39% | 45% | 42% | 32% | 30% | 42% | 39% |
| Broadway-7 Av local | Weekday | 5:00 PM to 6:00 PM | ![1](/src/mta_od_data/bullets/1.svg) | 41% | 36% | 41% | 36% | 31% | 27% | 37% | 31% |
| Broadway, other tracks | Weekday | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 40% | 25% | 43% | 28% | 31% | 19% | 34% | 20% |
| Brighton, other tracks | Weekday | 7:30 AM to 8:30 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 40% | 29% | 46% | 34% | 30% | 22% | 34% | 21% |
| 42 St Shuttle | Weekday | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 39% | 33% | 39% | 33% | 30% | 25% | 33% | 23% |
| Eastern Pkwy express | Weekday | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 38% | 31% | 41% | 34% | 29% | 24% | 34% | 19% |
| Lexington Av local | Weekday | 8:15 AM to 9:15 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 38% | 29% | 38% | 29% | 29% | 22% | 34% | 24% |
| Broadway local | Saturday | 5:30 PM to 6:30 PM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) | 38% | 33% | 86% | 76% | 29% | 25% | 35% | 30% |
| Astoria | Weekday | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 37% | 29% | 38% | 29% | 29% | 22% | 33% | 17% |
| Lenox Av | Weekday | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 37% | 26% | 40% | 28% | 28% | 20% | 32% | 21% |
| Lexington Av, other tracks | Weekday | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 37% | 31% | 40% | 33% | 28% | 23% | 33% | 25% |
| Jerome Av local | Weekday | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 36% | 29% | 37% | 29% | 28% | 22% | 34% | 27% |
| Eastern Pkwy, other tracks | Weekday | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 36% | 29% | 41% | 33% | 27% | 22% | 30% | 17% |
| Pelham, other tracks | Weekday | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) ![6](/src/mta_od_data/bullets/6.svg) | 36% | 26% | 37% | 26% | 27% | 20% | 32% | 20% |
| Flushing, other tracks | Weekday | 8:00 AM to 9:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 36% | 30% | 36% | 30% | 27% | 23% | 31% | 20% |
| 8 Av local | Saturday | 4:15 PM to 5:15 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 35% | 27% | 94% | 71% | 26% | 20% | 39% | 27% |
| Concourse express | Weekday | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 35% | 34% | 44% | 42% | 27% | 26% | 35% | 34% |
| 4 Av local | Weekday | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 35% | 32% | 41% | 37% | 26% | 24% | 30% | 24% |
| Jamaica express | Weekday | 7:30 AM to 8:30 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 35% | 32% | 39% | 36% | 26% | 24% | 35% | 32% |
| Eastern Pkwy local | Weekday | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 34% | 28% | 40% | 33% | 26% | 22% | 29% | 16% |
| White Plains Rd express | Weekday | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 34% | 30% | 34% | 30% | 26% | 23% | 34% | 30% |
| Brighton express | Weekday | 7:30 AM to 8:30 AM | ![B](/src/mta_od_data/bullets/B.svg) | 34% | 30% | 40% | 36% | 24% | 21% | 30% | 22% |
| White Plains Rd, other tracks | Weekday | 7:15 AM to 8:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 33% | 20% | 34% | 21% | 25% | 15% | 31% | 19% |
| 4 Av, other tracks | Weekday | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 33% | 23% | 38% | 27% | 24% | 17% | 28% | 16% |
| Jamaica local | Weekday | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 33% | 30% | 40% | 37% | 24% | 22% | 27% | 16% |
| Pelham local | Weekday | 5:15 AM to 6:15 AM | ![6](/src/mta_od_data/bullets/6.svg) | 32% | 30% | 71% | 66% | 25% | 23% | 29% | 23% |
| Fulton St, other tracks | Weekday | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 32% | 23% | 34% | 25% | 23% | 17% | 29% | 18% |
| West End | Weekday | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 32% | 24% | 37% | 28% | 25% | 19% | 28% | 17% |
| Jamaica, other tracks | Weekday | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 31% | 26% | 37% | 31% | 23% | 19% | 27% | 19% |
| White Plains Rd local | Weekday | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 30% | 28% | 35% | 33% | 23% | 21% | 24% | 18% |
| Broadway-7 Av, other tracks | Weekday | 7:30 AM to 8:30 AM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 30% | 23% | 30% | 24% | 23% | 18% | 29% | 22% |
| Culver local | Weekday | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 29% | 21% | 33% | 24% | 22% | 15% | 24% | 13% |
| Queens Blvd local | Saturday | 10:15 PM to 11:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) | 28% | 23% | 74% | 60% | 21% | 17% | 24% | 16% |
| Fulton St local | Saturday | 11:00 PM to 12:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 28% | 22% | 73% | 58% | 20% | 16% | 23% | 16% |
| Sea Beach | Weekday | 7:30 AM to 8:30 AM | ![N](/src/mta_od_data/bullets/N.svg) | 27% | 19% | 30% | 21% | 21% | 14% | 23% | 15% |
| Brighton local | Weekday | 7:15 AM to 8:15 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 26% | 21% | 30% | 24% | 20% | 16% | 22% | 17% |
| Concourse local | Saturday | 4:30 PM to 5:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 25% | 21% | 49% | 42% | 19% | 17% | 22% | 18% |
| Nostrand Av | Weekday | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 25% | 19% | 28% | 22% | 19% | 15% | 21% | 13% |
| Dyre Av | Weekday | 7:15 AM to 8:15 AM | ![5](/src/mta_od_data/bullets/5.svg) | 23% | 18% | 27% | 21% | 18% | 13% | 20% | 14% |
| Myrtle Av | Weekday | 7:30 AM to 8:30 AM | ![M](/src/mta_od_data/bullets/M.svg) | 22% | 18% | 28% | 22% | 17% | 13% | 20% | 12% |
| Nassau St | Saturday | 5:45 PM to 6:45 PM | ![J](/src/mta_od_data/bullets/J.svg) | 22% | 17% | 57% | 46% | 16% | 13% | 19% | 15% |
| Franklin Av Shuttle | Weekday | 5:15 PM to 6:15 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 21% | 20% | 26% | 25% | 16% | 15% | 19% | 17% |
| Culver, other tracks | Weekday | 7:30 AM to 8:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 17% | 10% | 22% | 13% | 12% | 8% | 17% | 9% |
| Rockaway | Sunday | 4:30 PM to 5:30 PM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 14% | 7% | 36% | 18% | 10% | 5% | 11% | 6% |
| Concourse, other tracks | Weekday | 7:00 AM to 8:00 AM | ![D](/src/mta_od_data/bullets/D.svg) | 8% | 8% | 10% | 9% | 6% | 6% | 7% | 5% |
| Jerome Av express | Weekday | 10:00 AM to 11:00 AM | ![4](/src/mta_od_data/bullets/4.svg) | 3% | 3% | 7% | 6% | 2% | 2% | 3% | 3% |
| **All, each in its peak hour** | | | | 41% | 31% | 51% | 38% | 31% | 24% | 37% | 24% |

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
| ![L](/src/mta_od_data/bullets/L.svg) | 8:15 AM to 9:15 AM | 16,295 | 70% | 5:15 PM to 6:15 PM | 8,691 | 50% | 4:45 PM to 5:45 PM | 6,854 | 39% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:45 AM to 8:45 AM | 14,481 | 67% | 7:15 PM to 8:15 PM | 4,467 | 51% | 5:00 PM to 6:00 PM | 4,395 | 61% |
| ![7](/src/mta_od_data/bullets/7.svg) | 7:30 AM to 8:30 AM | 14,182 | 40% | 4:45 PM to 5:45 PM | 6,798 | 37% | 5:00 PM to 6:00 PM | 5,225 | 36% |
| ![A](/src/mta_od_data/bullets/A.svg) | 7:30 AM to 8:30 AM | 10,888 | 47% | 4:00 PM to 5:00 PM | 3,809 | 44% | 4:15 PM to 5:15 PM | 3,144 | 36% |
| ![F](/src/mta_od_data/bullets/F.svg) | 5:15 PM to 6:15 PM | 9,790 | 62% | 4:15 PM to 5:15 PM | 5,499 | 76% | 4:45 PM to 5:45 PM | 5,212 | 60% |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:15 AM to 9:15 AM | 9,789 | 47% | 4:00 PM to 5:00 PM | 4,813 | 44% | 3:00 PM to 4:00 PM | 4,228 | 38% |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:00 PM to 6:00 PM | 8,853 | 54% | 4:15 PM to 5:15 PM | 5,767 | 52% | 4:45 PM to 5:45 PM | 5,230 | 48% |
| ![4](/src/mta_od_data/bullets/4.svg) | 5:15 PM to 6:15 PM | 8,656 | 72% | 3:45 PM to 4:45 PM | 4,974 | 57% | 4:30 PM to 5:30 PM | 3,346 | 38% |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:15 AM to 9:15 AM | 8,008 | 61% | 4:45 PM to 5:45 PM | 4,634 | 53% | 5:00 PM to 6:00 PM | 3,788 | 43% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 8:00 AM to 9:00 AM | 7,941 | 57% | 5:15 PM to 6:15 PM | 5,781 | 52% | 4:45 PM to 5:45 PM | 5,532 | 49% |
| ![5](/src/mta_od_data/bullets/5.svg) | 5:00 PM to 6:00 PM | 7,877 | 55% | 6:15 PM to 7:15 PM | 2,750 | 31% | 3:30 PM to 4:30 PM | 2,133 | 32% |
| ![3](/src/mta_od_data/bullets/3.svg) | 8:00 AM to 9:00 AM | 6,781 | 56% | 3:45 PM to 4:45 PM | 3,103 | 47% | 5:15 PM to 6:15 PM | 2,577 | 39% |
| ![B](/src/mta_od_data/bullets/B.svg) | 7:45 AM to 8:45 AM | 6,722 | 46% | | | | | | |
| ![D](/src/mta_od_data/bullets/D.svg) | 7:15 AM to 8:15 AM | 6,267 | 45% | 4:15 PM to 5:15 PM | 4,310 | 62% | 4:15 PM to 5:15 PM | 3,234 | 46% |
| ![R](/src/mta_od_data/bullets/R.svg) | 8:15 AM to 9:15 AM | 6,207 | 43% | 4:45 PM to 5:45 PM | 3,862 | 53% | 4:45 PM to 5:45 PM | 2,576 | 36% |
| ![N](/src/mta_od_data/bullets/N.svg) | 8:15 AM to 9:15 AM | 6,095 | 48% | 4:15 PM to 5:15 PM | 4,325 | 51% | 5:15 PM to 6:15 PM | 3,256 | 39% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | 5,827 | 52% | | | | | | |
| ![C](/src/mta_od_data/bullets/C.svg) | 8:15 AM to 9:15 AM | 3,943 | 46% | 5:15 PM to 6:15 PM | 4,498 | 69% | 5:00 PM to 6:00 PM | 3,280 | 50% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:15 PM to 6:15 PM | 4,163 | 33% | 12:00 PM to 1:00 PM | 1,719 | 22% | 1:45 PM to 2:45 PM | 1,801 | 23% |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:15 AM to 9:15 AM | 4,145 | 40% | 3:30 PM to 4:30 PM | 730 | 8% | 5:30 PM to 6:30 PM | 795 | 10% |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:30 PM to 6:30 PM | 3,525 | 61% | 5:00 PM to 6:00 PM | 1,821 | 31% | 1:00 PM to 2:00 PM | 1,595 | 28% |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:45 AM to 9:45 AM | 3,441 | 37% | 5:45 PM to 6:45 PM | 2,313 | 25% | 5:15 PM to 6:15 PM | 2,011 | 22% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:45 AM to 8:45 AM | 2,391 | 34% | | | | | | |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 3:45 PM to 4:45 PM | 484 | 23% | 3:45 PM to 4:45 PM | 346 | 16% | 3:45 PM to 4:45 PM | 325 | 15% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5:30 AM to 6:30 AM | 136 | 5% | 5:00 PM to 6:00 PM | 159 | 5% | 5:15 PM to 6:15 PM | 157 | 7% |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Each Route's Peak Load by Day](peak_loads-by-day.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Route | Weekday: Peak Hour | Weekday: Riders per Hour | Weekday: % of AW2 | Saturday: Peak Hour | Saturday: Riders per Hour | Saturday: % of AW2 | Sunday: Peak Hour | Sunday: Riders per Hour | Sunday: % of AW2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![7](/src/mta_od_data/bullets/7.svg) | 3:30 PM to 4:30 PM | 7,785 | 92% | 10:00 PM to 11:00 PM | 5,464 | 56% | 10:30 PM to 11:30 PM | 3,841 | 53% |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:15 PM to 6:15 PM | 15,003 | 79% | 11:00 PM to 12:00 AM | 4,281 | 50% | 4:45 PM to 5:45 PM | 6,854 | 39% |
| ![4](/src/mta_od_data/bullets/4.svg) | 5:30 PM to 6:30 PM | 7,655 | 77% | 4:15 PM to 5:15 PM | 4,524 | 59% | 6:30 AM to 7:30 AM | 2,108 | 48% |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:45 AM to 9:45 AM | 8,053 | 65% | 4:15 PM to 5:15 PM | 5,499 | 76% | 4:15 PM to 5:15 PM | 4,698 | 65% |
| ![5](/src/mta_od_data/bullets/5.svg) | 5:45 PM to 6:45 PM | 5,574 | 72% | 4:45 PM to 5:45 PM | 2,558 | 39% | 3:30 PM to 4:30 PM | 2,133 | 32% |
| ![C](/src/mta_od_data/bullets/C.svg) | 8:15 AM to 9:15 AM | 3,943 | 46% | 5:15 PM to 6:15 PM | 4,498 | 69% | 5:00 PM to 6:00 PM | 3,280 | 50% |
| ![E](/src/mta_od_data/bullets/E.svg) | 8:15 AM to 9:15 AM | 11,662 | 67% | 4:45 PM to 5:45 PM | 4,289 | 59% | 5:00 PM to 6:00 PM | 4,395 | 61% |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:15 PM to 6:15 PM | 3,214 | 63% | 6:45 PM to 7:45 PM | 1,469 | 34% | 1:00 PM to 2:00 PM | 1,595 | 28% |
| ![2](/src/mta_od_data/bullets/2.svg) | 5:00 PM to 6:00 PM | 6,911 | 63% | 4:45 PM to 5:45 PM | 4,634 | 53% | 4:15 PM to 5:15 PM | 3,365 | 44% |
| ![D](/src/mta_od_data/bullets/D.svg) | 7:30 AM to 8:30 AM | 3,953 | 47% | 4:15 PM to 5:15 PM | 4,310 | 62% | 4:15 PM to 5:15 PM | 3,234 | 46% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 8:15 AM to 9:15 AM | 6,661 | 59% | 5:15 PM to 6:15 PM | 5,781 | 52% | 5:00 PM to 6:00 PM | 5,127 | 52% |
| ![N](/src/mta_od_data/bullets/N.svg) | 8:30 AM to 9:30 AM | 5,173 | 53% | 4:00 PM to 5:00 PM | 3,278 | 59% | 4:00 PM to 5:00 PM | 2,358 | 42% |
| ![3](/src/mta_od_data/bullets/3.svg) | 4:15 PM to 5:15 PM | 5,764 | 58% | 3:45 PM to 4:45 PM | 3,103 | 47% | 5:15 PM to 6:15 PM | 2,577 | 39% |
| ![1](/src/mta_od_data/bullets/1.svg) | 6:45 AM to 7:45 AM | 4,998 | 57% | 4:15 PM to 5:15 PM | 5,767 | 52% | 5:30 PM to 6:30 PM | 4,349 | 49% |
| ![A](/src/mta_od_data/bullets/A.svg) | 7:15 AM to 8:15 AM | 6,153 | 56% | 4:00 PM to 5:00 PM | 3,809 | 44% | 4:15 PM to 5:15 PM | 3,144 | 36% |
| ![R](/src/mta_od_data/bullets/R.svg) | 8:15 AM to 9:15 AM | 6,207 | 43% | 4:45 PM to 5:45 PM | 3,862 | 53% | 4:45 PM to 5:45 PM | 2,576 | 36% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | 5,827 | 52% | | | | | | |
| ![B](/src/mta_od_data/bullets/B.svg) | 8:15 AM to 9:15 AM | 5,763 | 50% | | | | | | |
| ![6](/src/mta_od_data/bullets/6.svg) | 6:30 AM to 7:30 AM | 4,851 | 49% | 4:00 PM to 5:00 PM | 4,813 | 44% | 3:00 PM to 4:00 PM | 4,228 | 38% |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:15 AM to 9:15 AM | 3,605 | 44% | 9:00 PM to 10:00 PM | 680 | 12% | 5:15 PM to 6:15 PM | 744 | 11% |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:45 AM to 9:45 AM | 3,276 | 40% | 11:15 PM to 12:15 AM | 1,649 | 36% | 9:30 AM to 10:30 AM | 1,412 | 24% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:30 AM to 8:30 AM | 1,689 | 36% | | | | | | |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:00 PM to 6:00 PM | 4,142 | 35% | 12:00 PM to 1:00 PM | 1,719 | 22% | 1:45 PM to 2:45 PM | 1,801 | 23% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 3:45 PM to 4:45 PM | 484 | 23% | 3:45 PM to 4:45 PM | 346 | 16% | 3:45 PM to 4:45 PM | 325 | 15% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6:00 AM to 7:00 AM | 111 | 5% | 5:00 PM to 6:00 PM | 159 | 5% | 5:15 PM to 6:15 PM | 157 | 7% |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.3 | 19,164 | 63% | 30,183 | 58% | 33,266 | 43% | 45,081 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:00 AM to 9:00 AM | 20.4 ![L](/src/mta_od_data/bullets/L.svg) | 20.4 | 15,506 | 65% | 23,684 | 65% | 23,684 | 48% | 32,096 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,637 | 55% | 24,800 | 49% | 28,000 | 38% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,633 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 11,737 | 39% | 30,400 | 38% | 30,800 | 29% | 40,600 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 10,571 | 61% | 17,402 | 55% | 19,224 | 41% | 26,052 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 9,338 | 38% | 24,900 | 33% | 28,500 | 24% | 38,370 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10.4 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.4 | 9,017 | 42% | 21,359 | 42% | 21,359 | 32% | 28,155 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,357 | 41% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 7,537 | 33% | 22,600 | 31% | 24,200 | 24% | 31,900 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,881 | 42% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,113 | 41% | 12,600 | 39% | 13,200 | 29% | 17,400 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,556 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,329 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Weekday | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,083 | 38% | 8,050 | 30% | 10,150 | 22% | 14,175 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,789 | 16% | 17,600 | 16% | 17,600 | 12% | 23,200 |
| **All, in its busiest hour** | | | Weekday | 8:00 AM to 9:00 AM | | 334.8 | 167,929 | 40% | 416,784 | 40% | 423,607 | 30% | 566,314 |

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
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 10:00 AM to 11:00 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,226 | 190% | 2,750 | 72% | 7,250 | 53% | 9,825 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 15,442 | 67% | 23,009 | 67% | 23,009 | 50% | 31,181 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2.9 ![F](/src/mta_od_data/bullets/F.svg) | 22.9 | 18,920 | 68% | 27,819 | 61% | 31,168 | 45% | 42,238 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,391 | 62% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Saturday | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,764 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,263 | 99% | 3,300 | 45% | 7,260 | 34% | 9,570 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Sunday | 6:30 AM to 7:30 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,868 | 93% | 2,000 | 42% | 4,400 | 32% | 5,800 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 10.4 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.4 | 9,017 | 42% | 21,359 | 42% | 21,359 | 32% | 28,155 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 4,710 | 42% | 11,300 | 39% | 12,100 | 30% | 15,950 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,963 | 46% | 17,360 | 38% | 20,880 | 28% | 28,296 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 8,858 | 44% | 20,130 | 37% | 24,250 | 27% | 32,721 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:00 AM to 8:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,060 | 46% | 6,720 | 36% | 8,400 | 28% | 10,872 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,523 | 70% | 3,600 | 36% | 7,000 | 28% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 6:30 AM to 7:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,175 | 40% | 13,000 | 34% | 15,400 | 25% | 20,300 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,329 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,206 | 22% | 10,000 | 20% | 11,000 | 15% | 14,500 |
| **All, in its busiest hour** | | | Weekday | 8:15 AM to 9:15 AM | | 311.8 | 162,716 | 42% | 386,253 | 41% | 394,561 | 31% | 527,644 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 23.6 | 17,385 | 57% | 30,347 | 53% | 32,590 | 39% | 44,165 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 14,137 | 72% | 19,720 | 72% | 19,720 | 53% | 26,724 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 20.8 | 12,601 | 46% | 27,353 | 43% | 29,329 | 31% | 40,814 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Weekday | 5:15 PM to 6:15 PM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 12.9 | 10,785 | 68% | 15,965 | 60% | 18,098 | 44% | 24,526 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,385 | 43% | 23,900 | 41% | 25,300 | 31% | 33,350 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,336 | 36% | 28,410 | 33% | 31,250 | 25% | 41,241 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,940 | 41% | 21,690 | 35% | 25,650 | 26% | 34,533 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,982 | 39% | 17,920 | 33% | 20,880 | 25% | 28,296 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,932 | 43% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,719 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,066 | 30% | 20,100 | 28% | 22,000 | 21% | 29,000 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Weekday | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,073 | 52% | 7,790 | 24% | 17,050 | 18% | 22,809 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,784 | 38% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,893 | 23% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| Concourse express | 145 St | Tremont Av | Weekday | 5:15 PM to 6:15 PM | 8.4 ![D](/src/mta_od_data/bullets/D.svg) | 8.4 | 2,751 | 28% | 9,931 | 23% | 11,784 | 18% | 15,252 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,363 | 16% | 15,200 | 15% | 15,400 | 12% | 20,300 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 315.7 | 153,127 | 39% | 392,023 | 38% | 399,016 | 29% | 533,062 |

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
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 14,137 | 72% | 19,720 | 72% | 19,720 | 53% | 26,724 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,149 | 187% | 2,750 | 71% | 7,250 | 52% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,395 | 160% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,372 | 114% | 3,850 | 52% | 8,470 | 39% | 11,165 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,317 | 121% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,929 | 50% | 20,000 | 45% | 22,000 | 34% | 29,000 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:45 PM to 6:45 PM | 12.6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.6 | 11,291 | 48% | 23,524 | 43% | 26,120 | 31% | 36,342 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 3,614 | 48% | 7,600 | 41% | 8,800 | 31% | 11,600 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,719 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,408 | 85% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,621 | 43% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,647 | 94% | 1,760 | 36% | 4,640 | 26% | 6,288 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,204 | 61% | 3,600 | 31% | 7,000 | 24% | 9,060 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,931 | 33% | 17,800 | 30% | 19,800 | 23% | 26,100 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:00 PM to 5:00 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,214 | 33% | 6,720 | 26% | 8,400 | 20% | 10,872 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:15 PM to 6:15 PM | 9.6 ![R](/src/mta_od_data/bullets/R.svg) | 9.6 | 2,780 | 24% | 11,811 | 20% | 13,895 | 15% | 18,830 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,348 | 19% | 12,600 | 18% | 13,200 | 13% | 17,400 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 315.7 | 153,127 | 39% | 392,023 | 38% | 399,016 | 29% | 533,062 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.3 | 19,164 | 63% | 30,183 | 58% | 33,266 | 43% | 45,081 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:00 AM to 9:00 AM | 20.4 ![L](/src/mta_od_data/bullets/L.svg) | 20.4 | 15,506 | 65% | 23,684 | 65% | 23,684 | 48% | 32,096 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 13,836 | 46% | 30,400 | 45% | 30,800 | 34% | 40,600 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,637 | 55% | 24,800 | 49% | 28,000 | 38% | 36,240 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,633 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,823 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,410 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 9,338 | 38% | 24,900 | 33% | 28,500 | 24% | 38,370 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,357 | 41% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Weekday | 8:15 AM to 9:15 AM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 1.6 ![M](/src/mta_od_data/bullets/M.svg) | 12.4 | 8,238 | 53% | 15,555 | 47% | 17,580 | 35% | 23,824 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 7,537 | 33% | 22,600 | 31% | 24,200 | 24% | 31,900 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,259 | 54% | 13,520 | 47% | 15,400 | 36% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,881 | 42% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,484 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Weekday | 4:30 PM to 5:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 15.6 | 5,337 | 30% | 17,703 | 25% | 21,690 | 18% | 30,142 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,329 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| **All, in its busiest hour** | | | Weekday | 8:00 AM to 9:00 AM | | 376.6 | 198,773 | 42% | 474,307 | 42% | 476,922 | 31% | 637,701 |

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
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 19.8 ![L](/src/mta_od_data/bullets/L.svg) | 19.8 | 15,442 | 67% | 23,009 | 67% | 23,009 | 50% | 31,181 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2.9 ![F](/src/mta_od_data/bullets/F.svg) | 22.9 | 18,920 | 68% | 27,819 | 61% | 31,168 | 45% | 42,238 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,839 | 154% | 2,489 | 58% | 6,563 | 42% | 9,052 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,151 | 151% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 12,391 | 62% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Saturday | 2:00 PM to 3:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,764 | 137% | 2,750 | 52% | 7,250 | 38% | 9,825 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 7.6 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.6 | 10,740 | 64% | 16,720 | 52% | 20,795 | 38% | 28,039 |
| Lexington Av express | 86 St | 59 St | Weekday | 6:30 AM to 7:30 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 10,679 | 53% | 20,100 | 49% | 22,000 | 37% | 29,000 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,658 | 54% | 12,400 | 48% | 14,000 | 37% | 18,120 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 3:00 PM to 4:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,021 | 100% | 6,000 | 46% | 13,200 | 35% | 17,400 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,410 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,263 | 99% | 3,300 | 45% | 7,260 | 34% | 9,570 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,963 | 46% | 17,360 | 38% | 20,880 | 28% | 28,296 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 8,858 | 44% | 20,130 | 37% | 24,250 | 27% | 32,721 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 6:30 AM to 7:30 AM | 8 ![4](/src/mta_od_data/bullets/4.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,175 | 40% | 13,000 | 34% | 15,400 | 25% | 20,300 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,329 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| **All, in its busiest hour** | | | Weekday | 8:15 AM to 9:15 AM | | 364.7 | 198,190 | 43% | 458,127 | 43% | 461,252 | 32% | 616,870 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 23.6 | 17,385 | 57% | 30,347 | 53% | 32,590 | 39% | 44,165 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 14,137 | 72% | 19,720 | 72% | 19,720 | 53% | 26,724 |
| Lexington Av express | 59 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 13,408 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 20.8 | 12,601 | 46% | 27,353 | 43% | 29,329 | 31% | 40,814 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,241 | 56% | 20,100 | 51% | 22,000 | 39% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,336 | 36% | 28,410 | 33% | 31,250 | 25% | 41,241 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 4:45 PM to 5:45 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.4 | 9,622 | 43% | 22,552 | 37% | 26,305 | 27% | 35,591 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,940 | 41% | 21,690 | 35% | 25,650 | 26% | 34,533 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,851 | 48% | 16,500 | 48% | 16,500 | 36% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 13.4 | 7,823 | 45% | 17,197 | 41% | 18,965 | 30% | 25,701 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,283 | 39% | 18,700 | 39% | 18,700 | 30% | 24,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,982 | 39% | 17,920 | 33% | 20,880 | 25% | 28,296 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,932 | 43% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,395 | 47% | 13,520 | 42% | 15,400 | 32% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,066 | 30% | 20,100 | 28% | 22,000 | 21% | 29,000 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Weekday | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,381 | 38% | 14,296 | 30% | 18,026 | 21% | 25,038 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,893 | 23% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 354.0 | 183,642 | 41% | 446,446 | 41% | 448,909 | 31% | 600,113 |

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
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 14,137 | 72% | 19,720 | 72% | 19,720 | 53% | 26,724 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,395 | 160% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,296 | 156% | 2,750 | 59% | 7,250 | 44% | 9,825 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 10,853 | 62% | 17,600 | 55% | 19,800 | 42% | 26,100 |
| Lexington Av express | 59 St | 86 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 11,796 | 59% | 20,000 | 54% | 22,000 | 41% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,372 | 114% | 3,850 | 52% | 8,470 | 39% | 11,165 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,599 | 52% | 12,600 | 50% | 13,200 | 38% | 17,400 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,851 | 55% | 8,800 | 49% | 9,900 | 37% | 13,050 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,849 | 56% | 10,400 | 46% | 12,600 | 36% | 16,308 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,317 | 121% | 2,750 | 46% | 7,250 | 34% | 9,825 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,840 | 114% | 2,489 | 43% | 6,563 | 31% | 9,052 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:45 PM to 6:45 PM | 12.6 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.6 | 11,291 | 48% | 23,524 | 43% | 26,120 | 31% | 36,342 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 8.6 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.6 | 9,483 | 49% | 19,441 | 40% | 23,645 | 30% | 31,876 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,408 | 85% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 8,621 | 43% | 20,040 | 36% | 24,200 | 27% | 32,508 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,647 | 94% | 1,760 | 36% | 4,640 | 26% | 6,288 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,931 | 33% | 17,800 | 30% | 19,800 | 23% | 26,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:15 PM to 6:15 PM | 9.6 ![R](/src/mta_od_data/bullets/R.svg) | 9.6 | 2,780 | 24% | 11,811 | 20% | 13,895 | 15% | 18,830 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 354.0 | 183,642 | 41% | 446,446 | 41% | 448,909 | 31% | 600,113 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.3 | 19,164 | 63% | 30,183 | 58% | 33,266 | 43% | 45,081 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 16,210 | 58% | 27,800 | 57% | 28,600 | 43% | 37,700 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 13,836 | 46% | 30,400 | 45% | 30,800 | 34% | 40,600 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,684 | 63% | 20,100 | 58% | 22,000 | 44% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,633 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,823 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,258 | 45% | 24,800 | 40% | 28,000 | 31% | 36,240 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 9.4 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 18.4 | 10,911 | 49% | 22,341 | 42% | 26,234 | 31% | 35,289 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,410 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Weekday | 8:15 AM to 9:15 AM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 1.6 ![M](/src/mta_od_data/bullets/M.svg) | 12.4 | 8,238 | 53% | 15,555 | 47% | 17,580 | 35% | 23,824 |
| 6 Av local | 23 St | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 11.2 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.2 | 8,050 | 34% | 23,443 | 30% | 26,714 | 22% | 36,202 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,292 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,259 | 54% | 13,520 | 47% | 15,400 | 36% | 19,932 |
| 8 Av local | 23 St | 34 St-Penn Station | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6.2 ![C](/src/mta_od_data/bullets/C.svg) | 19.2 | 7,175 | 29% | 24,468 | 27% | 26,942 | 20% | 36,706 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,484 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,185 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Lexington Av local | 28 St | 33 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,091 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 4:30 PM to 5:30 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) | 10.4 | 5,543 | 42% | 13,272 | 37% | 15,105 | 26% | 21,095 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Weekday | 4:30 PM to 5:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 15.6 | 5,337 | 30% | 17,703 | 25% | 21,690 | 18% | 30,142 |
| **All, in its busiest hour** | | | Weekday | 8:15 AM to 9:15 AM | | 392.9 | 185,463 | 37% | 497,488 | 37% | 498,272 | 28% | 664,935 |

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
| 6 Av local | 23 St | 34 St-Herald Sq | Saturday | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,160 | 188% | 2,750 | 71% | 7,250 | 53% | 9,825 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 7:45 AM to 8:45 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 14,499 | 68% | 21,400 | 63% | 23,100 | 48% | 30,450 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 2.9 ![F](/src/mta_od_data/bullets/F.svg) | 22.9 | 18,920 | 68% | 27,819 | 61% | 31,168 | 45% | 42,238 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 11,038 | 67% | 16,400 | 59% | 18,700 | 45% | 24,650 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,839 | 154% | 2,489 | 58% | 6,563 | 42% | 9,052 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:30 PM to 2:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,151 | 151% | 2,750 | 57% | 7,250 | 42% | 9,825 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 7.6 ![A](/src/mta_od_data/bullets/A.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.6 | 10,740 | 64% | 16,720 | 52% | 20,795 | 38% | 28,039 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,292 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| Lexington Av express | 86 St | 59 St | Weekday | 6:30 AM to 7:30 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 10,679 | 53% | 20,100 | 49% | 22,000 | 37% | 29,000 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,658 | 54% | 12,400 | 48% | 14,000 | 37% | 18,120 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 3:00 PM to 4:00 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,021 | 100% | 6,000 | 46% | 13,200 | 35% | 17,400 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,410 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,263 | 99% | 3,300 | 45% | 7,260 | 34% | 9,570 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 9,755 | 53% | 18,480 | 43% | 22,800 | 32% | 30,696 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 10,464 | 48% | 21,680 | 42% | 25,200 | 32% | 32,616 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 8.4 ![A](/src/mta_od_data/bullets/A.svg) | 8.4 | 4,982 | 50% | 9,889 | 41% | 12,205 | 29% | 17,045 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Saturday | 5:00 PM to 6:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,267 | 85% | 5,000 | 39% | 11,000 | 29% | 14,500 |
| 8 Av local | 23 St | 34 St-Penn Station | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,987 | 95% | 5,239 | 36% | 13,813 | 26% | 18,877 |
| Lexington Av local | 28 St | 33 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,946 | 79% | 5,000 | 36% | 11,000 | 27% | 14,500 |
| **All, in its busiest hour** | | | Saturday | 3:15 PM to 4:15 PM | | 196.0 | 95,184 | 88% | 108,259 | 39% | 244,166 | 29% | 324,492 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 23.6 | 17,385 | 57% | 30,347 | 53% | 32,590 | 39% | 44,165 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 15,189 | 52% | 29,100 | 51% | 29,700 | 39% | 39,150 |
| Lexington Av express | 59 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 13,408 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,769 | 59% | 21,680 | 51% | 25,200 | 39% | 32,616 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 12,657 | 56% | 22,600 | 52% | 24,200 | 40% | 31,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8.6 ![B](/src/mta_od_data/bullets/B.svg) | 17.6 | 11,422 | 54% | 21,001 | 46% | 25,045 | 34% | 33,688 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,241 | 56% | 20,100 | 51% | 22,000 | 39% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,336 | 36% | 28,410 | 33% | 31,250 | 25% | 41,241 |
| 6 Av local | 34 St-Herald Sq | 23 St | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,084 | 45% | 22,640 | 40% | 25,520 | 29% | 34,584 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 4:45 PM to 5:45 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.4 | 9,622 | 43% | 22,552 | 37% | 26,305 | 27% | 35,591 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,851 | 48% | 16,500 | 48% | 16,500 | 36% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 13.4 | 7,823 | 45% | 17,197 | 41% | 18,965 | 30% | 25,701 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,688 | 35% | 21,750 | 35% | 21,750 | 25% | 30,375 |
| Lexington Av local | 33 St | 28 St | Weekday | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,425 | 34% | 22,000 | 34% | 22,000 | 26% | 29,000 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,283 | 39% | 18,700 | 39% | 18,700 | 30% | 24,650 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,439 | 101% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,395 | 47% | 13,520 | 42% | 15,400 | 32% | 19,932 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,919 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| 8 Av local | 34 St-Penn Station | 23 St | Weekday | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 20.6 | 5,906 | 22% | 26,753 | 20% | 28,940 | 15% | 39,427 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Weekday | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,381 | 38% | 14,296 | 30% | 18,026 | 21% | 25,038 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 368.6 | 188,996 | 41% | 466,562 | 40% | 468,108 | 30% | 624,569 |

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
| 6 Av local | 34 St-Herald Sq | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,350 | 195% | 2,750 | 74% | 7,250 | 54% | 9,825 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 12,986 | 85% | 15,300 | 74% | 17,600 | 56% | 23,200 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Sunday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,395 | 160% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,296 | 156% | 2,750 | 59% | 7,250 | 44% | 9,825 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 10,853 | 62% | 17,600 | 55% | 19,800 | 42% | 26,100 |
| Lexington Av express | 59 St | 86 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 11,796 | 59% | 20,000 | 54% | 22,000 | 41% | 29,000 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Sunday | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 5,127 | 102% | 5,040 | 52% | 9,800 | 40% | 12,684 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 12,657 | 56% | 22,600 | 52% | 24,200 | 40% | 31,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,372 | 114% | 3,850 | 52% | 8,470 | 39% | 11,165 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 4:15 PM to 5:15 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 6,599 | 52% | 12,600 | 50% | 13,200 | 38% | 17,400 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 4,851 | 55% | 8,800 | 49% | 9,900 | 37% | 13,050 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Saturday | 4:00 PM to 5:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,383 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,849 | 56% | 10,400 | 46% | 12,600 | 36% | 16,308 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,439 | 101% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,138 | 56% | 9,200 | 44% | 11,600 | 32% | 16,200 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,840 | 114% | 2,489 | 43% | 6,563 | 31% | 9,052 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 8.6 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.6 | 9,483 | 49% | 19,441 | 40% | 23,645 | 30% | 31,876 |
| Lexington Av local | 33 St | 28 St | Saturday | 2:45 PM to 3:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,382 | 88% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,408 | 85% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,819 | 80% | 6,000 | 37% | 13,200 | 28% | 17,400 |
| 8 Av local | 34 St-Penn Station | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,438 | 85% | 5,239 | 32% | 13,813 | 24% | 18,877 |
| **All, in its busiest hour** | | | Saturday | 4:15 PM to 5:15 PM | | 197.0 | 99,098 | 91% | 108,809 | 40% | 245,376 | 30% | 326,087 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
