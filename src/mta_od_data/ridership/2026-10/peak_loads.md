# Peak Loads

**Highest** | [Weekday](weekday/peak_loads.md) | [Monday](monday/peak_loads.md) | [Tuesday](tuesday/peak_loads.md) | [Wednesday](wednesday/peak_loads.md) | [Thursday](thursday/peak_loads.md) | [Friday](friday/peak_loads.md) | [Weekend](weekend/peak_loads.md) | [Saturday](saturday/peak_loads.md) | [Sunday](sunday/peak_loads.md)

Riders, including fare evaders, are averaged over 22 weekdays, 5 Saturdays, and 4 Sundays from 2026-10-15 to 2026-10-21, as `raptor assign-range` routes them. For each load, the highest of its weekday, Saturday, and Sunday averages is shown.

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

(0.0%) 0 of the 206,607 daily train runs between two stops are on no track in `lines.json5`, for example because of reroutes. The track, interstation, and line numbers leave them out.

Produced by `mta-od-data peak-loads --month 2026-10 --each-day --markdown-out src/mta_od_data/ridership/2026-10/peak_loads.md`.

<details>
<summary><h2>By Route</h2></summary>

<details>
<summary>Table by Ridership</summary>

| Route | From | To | Day | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 18,996 | 78% | 24,360 | 78% | 24,360 | 58% | 33,012 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,867 | 86% | 20,880 | 86% | 20,880 | 63% | 28,296 |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 18,084 | 83% | 21,750 | 83% | 21,750 | 61% | 29,475 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,738 | 59% | 21,750 | 59% | 21,750 | 43% | 29,475 |
| ![7](/src/mta_od_data/bullets/7.svg) | Queensboro Plaza | 33 St-Rawson St | Weekday | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,127 | 50% | 30,250 | 50% | 30,250 | 38% | 39,875 |
| ![7](/src/mta_od_data/bullets/7.svg) | 40 St-Lowery St | 33 St-Rawson St | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 13,759 | 42% | 32,670 | 42% | 32,670 | 32% | 43,065 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 14,919 | 69% | 21,750 | 69% | 21,750 | 51% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 12,255 | 56% | 21,750 | 56% | 21,750 | 42% | 29,475 |
| ![A](/src/mta_od_data/bullets/A.svg) | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 12,387 | 53% | 23,200 | 53% | 23,200 | 38% | 32,400 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 12,380 | 57% | 21,750 | 57% | 21,750 | 41% | 30,375 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,257 | 54% | 20,900 | 54% | 20,900 | 41% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,204 | 44% | 20,900 | 44% | 20,900 | 33% | 27,550 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 9,978 | 72% | 13,900 | 70% | 14,300 | 53% | 18,850 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 9,432 | 75% | 12,600 | 71% | 13,200 | 54% | 17,400 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 9,199 | 73% | 12,600 | 70% | 13,200 | 53% | 17,400 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 8,656 | 87% | 10,000 | 79% | 11,000 | 60% | 14,500 |
| ![2](/src/mta_od_data/bullets/2.svg) | 96 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 9,089 | 72% | 12,600 | 69% | 13,200 | 52% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 7,786 | 78% | 10,000 | 71% | 11,000 | 54% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,074 | 49% | 18,700 | 49% | 18,700 | 37% | 24,650 |
| ![1](/src/mta_od_data/bullets/1.svg) | 96 St | 103 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,903 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 72 St | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 8,935 | 72% | 12,400 | 64% | 14,000 | 49% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 8,369 | 67% | 12,400 | 60% | 14,000 | 46% | 18,120 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 7,908 | 70% | 11,300 | 65% | 12,100 | 50% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 72 St | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 6,431 | 64% | 10,000 | 58% | 11,000 | 44% | 14,500 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,797 | 62% | 12,500 | 54% | 14,500 | 39% | 20,250 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 7,795 | 72% | 10,850 | 60% | 13,050 | 43% | 18,225 |
| ![N](/src/mta_od_data/bullets/N.svg) | 36 St | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,523 | 69% | 10,840 | 60% | 12,600 | 46% | 16,308 |
| ![N](/src/mta_od_data/bullets/N.svg) | Canal St | Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,445 | 59% | 10,840 | 51% | 12,600 | 40% | 16,308 |
| ![D](/src/mta_od_data/bullets/D.svg) | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,735 | 54% | 12,400 | 48% | 14,000 | 37% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,438 | 52% | 12,400 | 46% | 14,000 | 36% | 18,120 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,692 | 54% | 12,500 | 46% | 14,500 | 34% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | Union St | Weekday | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,440 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 5,820 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | Weekday | 5:30 PM to 6:30 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 5,469 | 68% | 8,000 | 56% | 9,800 | 43% | 12,684 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,507 | 63% | 8,680 | 53% | 10,440 | 39% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | Roosevelt Island | Lexington Av/63 St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,175 | 60% | 8,680 | 50% | 10,440 | 37% | 14,148 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,787 | 192% | 2,489 | 73% | 6,563 | 53% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 9:15 AM to 10:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,258 | 122% | 3,485 | 46% | 9,188 | 34% | 12,673 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,723 | 38% | 12,540 | 38% | 12,540 | 29% | 16,530 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | Weekday | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,067 | 24% | 12,540 | 24% | 12,540 | 19% | 16,530 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,204 | 91% | 4,600 | 72% | 5,800 | 52% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Clinton-Washington Avs | Classon Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,901 | 85% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| ![J](/src/mta_od_data/bullets/J.svg) | Myrtle Av | Marcy Av | Weekday | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,394 | 46% | 7,360 | 37% | 9,280 | 27% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | Weekday | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,382 | 46% | 7,360 | 36% | 9,280 | 27% | 12,576 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | Weekday | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,513 | 46% | 5,520 | 36% | 6,960 | 27% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Broadway Junction | Alabama Av | Weekday | 5:15 PM to 6:15 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,062 | 37% | 5,520 | 30% | 6,960 | 22% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 537 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 499 | 30% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | Weekday | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 154 | 7% | 2,300 | 5% | 2,900 | 4% | 4,050 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | Weekday | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 150 | 14% | 1,100 | 5% | 2,900 | 4% | 4,050 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | 2 Av | Broadway-Lafayette St | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,847 | 249% | 2,750 | 94% | 7,250 | 70% | 9,825 |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 15,923 | 98% | 16,200 | 92% | 17,400 | 68% | 23,580 |
| ![L](/src/mta_od_data/bullets/L.svg) | 14 St-Union Sq | 3 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,141 | 87% | 19,720 | 87% | 19,720 | 64% | 26,724 |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 18,996 | 78% | 24,360 | 78% | 24,360 | 58% | 33,012 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 6,256 | 96% | 6,500 | 81% | 7,700 | 62% | 10,150 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 8,740 | 77% | 11,300 | 72% | 12,100 | 55% | 15,950 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 7,905 | 90% | 8,800 | 80% | 9,900 | 61% | 13,050 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 8,212 | 82% | 10,000 | 75% | 11,000 | 57% | 14,500 |
| ![7](/src/mta_od_data/bullets/7.svg) | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,690 | 92% | 8,360 | 79% | 9,680 | 60% | 12,760 |
| ![7](/src/mta_od_data/bullets/7.svg) | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,260 | 142% | 4,400 | 65% | 9,680 | 49% | 12,760 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 4:30 AM to 5:30 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 1,152 | 209% | 550 | 79% | 1,450 | 59% | 1,965 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:15 AM to 8:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 14,034 | 71% | 19,900 | 69% | 20,300 | 51% | 27,510 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,855 | 96% | 4,025 | 76% | 5,075 | 54% | 7,088 |
| ![G](/src/mta_od_data/bullets/G.svg) | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,574 | 89% | 4,025 | 70% | 5,075 | 50% | 7,088 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 7,506 | 85% | 8,800 | 76% | 9,900 | 58% | 13,050 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 9,053 | 80% | 11,300 | 75% | 12,100 | 57% | 15,950 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 42 St-PABT | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,787 | 192% | 2,489 | 73% | 6,563 | 53% | 9,052 |
| ![C](/src/mta_od_data/bullets/C.svg) | 50 St | 59 St-Columbus Circle | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,609 | 145% | 2,489 | 55% | 6,563 | 40% | 9,052 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 8,617 | 79% | 10,840 | 68% | 12,600 | 53% | 16,308 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 6,894 | 74% | 9,280 | 62% | 11,200 | 48% | 14,496 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 7,198 | 72% | 10,000 | 65% | 11,000 | 50% | 14,500 |
| ![3](/src/mta_od_data/bullets/3.svg) | Times Sq-42 St | 34 St-Penn Station | Saturday | 6:15 PM to 7:15 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) | 6.0 | 4,088 | 136% | 3,000 | 62% | 6,600 | 47% | 8,700 |
| ![1](/src/mta_od_data/bullets/1.svg) | Times Sq-42 St | 50 St | Weekday | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 6,418 | 73% | 8,800 | 65% | 9,900 | 49% | 13,050 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,706 | 134% | 5,000 | 61% | 11,000 | 46% | 14,500 |
| ![D](/src/mta_od_data/bullets/D.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,476 | 124% | 3,600 | 64% | 7,000 | 49% | 9,060 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | Weekday | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 5,372 | 67% | 8,000 | 55% | 9,800 | 42% | 12,684 |
| ![A](/src/mta_od_data/bullets/A.svg) | 125 St | 59 St-Columbus Circle | Weekday | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 6,464 | 80% | 8,050 | 64% | 10,150 | 46% | 14,175 |
| ![A](/src/mta_od_data/bullets/A.svg) | 59 St-Columbus Circle | 125 St | Weekday | 5:45 PM to 6:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 5,893 | 73% | 8,050 | 58% | 10,150 | 42% | 14,175 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | 28 St | Saturday | 4:00 PM to 5:00 PM | 4 ![N](/src/mta_od_data/bullets/N.svg) | 4.0 | 3,505 | 122% | 2,880 | 63% | 5,600 | 48% | 7,248 |
| ![N](/src/mta_od_data/bullets/N.svg) | Lexington Av/59 St | Queensboro Plaza | Weekday | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) | 6.0 | 5,076 | 76% | 6,720 | 60% | 8,400 | 47% | 10,872 |
| ![B](/src/mta_od_data/bullets/B.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:30 PM to 6:30 PM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 6,965 | 76% | 9,200 | 60% | 11,600 | 43% | 16,200 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 7,696 | 71% | 10,850 | 59% | 13,050 | 42% | 18,225 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | Weekday | 5:45 PM to 6:45 PM | 6 ![W](/src/mta_od_data/bullets/W.svg) | 6.0 | 4,993 | 74% | 6,720 | 59% | 8,400 | 46% | 10,872 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 5,820 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| ![R](/src/mta_od_data/bullets/R.svg) | 34 St-Herald Sq | Times Sq-42 St | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 4,248 | 154% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| ![R](/src/mta_od_data/bullets/R.svg) | Times Sq-42 St | 34 St-Herald Sq | Saturday | 4:00 PM to 5:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 3,149 | 115% | 2,750 | 43% | 7,250 | 32% | 9,825 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | 59 St | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,568 | 63% | 8,800 | 56% | 9,900 | 43% | 13,050 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,257 | 54% | 20,900 | 54% | 20,900 | 41% | 27,550 |
| ![M](/src/mta_od_data/bullets/M.svg) | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,487 | 70% | 6,440 | 55% | 8,120 | 41% | 11,004 |
| ![M](/src/mta_od_data/bullets/M.svg) | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,962 | 67% | 7,360 | 53% | 9,280 | 39% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| ![J](/src/mta_od_data/bullets/J.svg) | Gates Av | Kosciuszko St | Weekday | 8:00 AM to 9:00 AM | 2 ![J](/src/mta_od_data/bullets/J.svg) | 2.0 | 1,030 | 56% | 1,840 | 44% | 2,320 | 33% | 3,144 |
| ![J](/src/mta_od_data/bullets/J.svg) | Van Siclen Av | Alabama Av | Weekday | 7:00 AM to 8:00 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,900 | 52% | 3,680 | 41% | 4,640 | 30% | 6,288 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Van Siclen Av | Alabama Av | Weekday | 6:45 AM to 7:45 AM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 521 | 57% | 920 | 45% | 1,160 | 33% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | Weekday | 7:15 AM to 8:15 AM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,335 | 48% | 2,760 | 38% | 3,480 | 28% | 4,716 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Alabama Av | Van Siclen Av | Weekday | 4:30 PM to 5:30 PM | 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 1.0 | 429 | 47% | 920 | 37% | 1,160 | 27% | 1,572 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | Weekday | 5:30 PM to 6:30 PM | 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 3.0 | 1,179 | 43% | 2,760 | 34% | 3,480 | 25% | 4,716 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,677 | 39% | 11,880 | 39% | 11,880 | 30% | 15,660 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | Weekday | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 3,006 | 25% | 11,880 | 25% | 11,880 | 19% | 15,660 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 537 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 499 | 30% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | Weekday | 6:00 AM to 7:00 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3.0 | 121 | 15% | 825 | 6% | 2,175 | 4% | 3,038 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | Weekday | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 154 | 7% | 2,300 | 5% | 2,900 | 4% | 4,050 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 31,558 | 76% | 41,650 | 75% | 42,050 | 55% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 24,871 | 60% | 41,650 | 59% | 42,050 | 44% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 30,432 | 70% | 43,500 | 70% | 43,500 | 52% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 22,547 | 54% | 41,650 | 54% | 42,050 | 40% | 56,985 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 18,996 | 78% | 24,360 | 78% | 24,360 | 58% | 33,012 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,867 | 86% | 20,880 | 86% | 20,880 | 63% | 28,296 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 17,877 | 71% | 25,200 | 68% | 26,400 | 51% | 34,800 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 16,816 | 63% | 26,500 | 61% | 27,500 | 46% | 36,250 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 16,260 | 53% | 30,487 | 50% | 32,388 | 36% | 45,073 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,875 | 57% | 27,996 | 54% | 29,626 | 38% | 41,238 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 15,803 | 52% | 30,487 | 49% | 32,388 | 35% | 45,073 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,114 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 15,701 | 63% | 24,800 | 56% | 28,000 | 43% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,836 | 64% | 21,680 | 55% | 25,200 | 42% | 32,616 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,160 | 71% | 21,300 | 66% | 23,100 | 50% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 14,870 | 74% | 20,100 | 68% | 22,000 | 51% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | Weekday | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,127 | 50% | 30,250 | 50% | 30,250 | 38% | 39,875 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 13,759 | 42% | 32,670 | 42% | 32,670 | 32% | 43,065 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,516 | 58% | 25,200 | 55% | 26,400 | 42% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,178 | 48% | 25,200 | 46% | 26,400 | 35% | 34,800 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,212 | 66% | 21,690 | 55% | 25,650 | 41% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,155 | 56% | 23,340 | 49% | 27,100 | 36% | 36,558 |
| Broadway express | 14 St-Union Sq | Canal St | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,104 | 65% | 21,680 | 56% | 25,200 | 43% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 13,688 | 59% | 23,240 | 51% | 26,600 | 40% | 34,428 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 13,666 | 59% | 23,240 | 51% | 26,600 | 40% | 34,428 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,491 | 57% | 20,120 | 48% | 23,800 | 37% | 30,804 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 13,593 | 58% | 23,250 | 50% | 27,050 | 37% | 36,345 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,568 | 63% | 21,690 | 53% | 25,650 | 39% | 34,533 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,567 | 68% | 19,900 | 67% | 20,300 | 49% | 27,510 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 10,405 | 48% | 21,750 | 48% | 21,750 | 35% | 29,475 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 13,547 | 57% | 23,560 | 51% | 26,680 | 37% | 36,156 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Weekday | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 11,653 | 40% | 29,110 | 38% | 31,030 | 28% | 42,051 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 13,468 | 57% | 23,630 | 50% | 27,150 | 37% | 36,771 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,292 | 52% | 21,780 | 44% | 25,700 | 32% | 34,746 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,435 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 10,715 | 43% | 25,200 | 41% | 26,400 | 31% | 34,800 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 12,387 | 53% | 23,200 | 53% | 23,200 | 38% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,860 | 50% | 21,750 | 50% | 21,750 | 36% | 30,375 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,535 | 53% | 21,690 | 45% | 25,650 | 33% | 34,533 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,060 | 50% | 20,130 | 41% | 24,250 | 31% | 32,721 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,257 | 54% | 20,900 | 54% | 20,900 | 41% | 27,550 |
| Lexington Av local | Grand Central-42 St | 51 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,204 | 44% | 20,900 | 44% | 20,900 | 33% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 11,128 | 69% | 16,200 | 64% | 17,400 | 47% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,657 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,884 | 50% | 21,690 | 42% | 25,650 | 32% | 34,533 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,756 | 50% | 21,690 | 42% | 25,650 | 31% | 34,533 |
| Flushing local | 69 St | 61 St-Woodside | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,796 | 34% | 31,460 | 34% | 31,460 | 26% | 41,470 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Saturday | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 8,085 | 98% | 8,250 | 45% | 18,150 | 34% | 23,925 |
| Eastern Pkwy express | Atlantic Av | Nevins St | Weekday | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 10,718 | 43% | 25,200 | 41% | 26,400 | 31% | 34,800 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,036 | 36% | 25,200 | 34% | 26,400 | 26% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 10,649 | 42% | 25,200 | 40% | 26,400 | 31% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | Weekday | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,014 | 45% | 20,000 | 41% | 22,000 | 31% | 29,000 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,142 | 34% | 30,130 | 31% | 32,650 | 24% | 43,053 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,872 | 31% | 31,850 | 29% | 34,050 | 22% | 44,865 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,657 | 48% | 20,160 | 42% | 23,200 | 31% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,816 | 44% | 17,920 | 37% | 20,880 | 28% | 28,296 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 9,584 | 46% | 21,000 | 46% | 21,000 | 35% | 27,180 |
| Astoria | 39 Av-Dutch Kills | 36 Av | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,787 | 37% | 21,000 | 37% | 21,000 | 29% | 27,180 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,469 | 70% | 13,520 | 61% | 15,400 | 48% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,493 | 63% | 11,960 | 54% | 14,000 | 41% | 18,120 |
| Culver local | Carroll St | Bergen St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 9,403 | 48% | 19,775 | 42% | 22,475 | 31% | 30,728 |
| Culver local | Bergen St | Carroll St | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 7,136 | 42% | 17,100 | 35% | 20,300 | 26% | 27,750 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,401 | 43% | 22,000 | 43% | 22,000 | 32% | 29,000 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,576 | 37% | 17,600 | 37% | 17,600 | 28% | 23,200 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Weekday | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 9,272 | 41% | 22,500 | 36% | 26,100 | 26% | 35,370 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | Weekday | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 7,196 | 43% | 16,560 | 34% | 20,880 | 25% | 28,296 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,074 | 49% | 18,700 | 49% | 18,700 | 37% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,903 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,871 | 51% | 17,330 | 42% | 21,350 | 31% | 28,671 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | Weekday | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,834 | 47% | 18,890 | 39% | 22,750 | 29% | 30,483 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 8,830 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,430 | 45% | 18,900 | 40% | 20,900 | 31% | 27,550 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | Weekday | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,799 | 53% | 16,500 | 53% | 16,500 | 40% | 21,750 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,281 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| 8 Av local | 42 St-PABT | 50 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,612 | 31% | 27,996 | 29% | 29,626 | 21% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,859 | 28% | 27,996 | 27% | 29,626 | 19% | 40,338 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,496 | 61% | 13,900 | 59% | 14,300 | 45% | 18,850 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 6,775 | 60% | 11,300 | 56% | 12,100 | 42% | 15,950 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,480 | 63% | 13,520 | 55% | 15,400 | 43% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,434 | 55% | 13,520 | 48% | 15,400 | 37% | 19,932 |
| Flushing express | 61 St-Woodside | Junction Blvd | Weekday | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 8,086 | 58% | 13,860 | 56% | 14,520 | 42% | 19,140 |
| Flushing express | Junction Blvd | 74 St-Broadway | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 7,562 | 42% | 18,150 | 42% | 18,150 | 32% | 23,925 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,926 | 37% | 21,300 | 34% | 23,100 | 26% | 30,450 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,431 | 32% | 20,000 | 29% | 22,000 | 22% | 29,000 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 7,487 | 40% | 18,800 | 36% | 20,900 | 27% | 27,550 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,687 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Brighton express | Church Av | Prospect Park | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,147 | 57% | 12,500 | 49% | 14,500 | 35% | 20,250 |
| Brighton express | Prospect Park | Church Av | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,453 | 50% | 10,850 | 42% | 13,050 | 30% | 18,225 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,969 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 5,682 | 28% | 20,000 | 26% | 22,000 | 20% | 29,000 |
| Nostrand Av | Sterling St | President St | Weekday | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,905 | 37% | 18,800 | 33% | 20,900 | 25% | 27,550 |
| Nostrand Av | President St | Sterling St | Weekday | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 5,979 | 28% | 21,300 | 26% | 23,100 | 20% | 30,450 |
| Eastern Pkwy local | Hoyt St | Borough Hall | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,902 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,143 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,692 | 54% | 12,500 | 46% | 14,500 | 34% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,341 | 43% | 12,500 | 37% | 14,500 | 27% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,288 | 27% | 23,200 | 27% | 23,200 | 19% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,826 | 24% | 19,900 | 24% | 20,300 | 17% | 28,350 |
| 4 Av local | Union St | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,266 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| 4 Av local | Atlantic Av | Union St | Weekday | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,440 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| White Plains Rd local | Jackson Av | Prospect Av | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,231 | 44% | 14,100 | 38% | 16,500 | 29% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,953 | 62% | 8,000 | 28% | 17,600 | 21% | 23,200 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,196 | 26% | 24,200 | 26% | 24,200 | 19% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,941 | 25% | 24,200 | 25% | 24,200 | 19% | 31,900 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,938 | 48% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,166 | 41% | 12,500 | 36% | 14,500 | 26% | 19,650 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,839 | 36% | 16,200 | 34% | 17,400 | 25% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,121 | 28% | 18,050 | 27% | 18,850 | 20% | 25,545 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,802 | 51% | 11,300 | 48% | 12,100 | 36% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,136 | 37% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,771 | 53% | 10,840 | 46% | 12,600 | 35% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,870 | 45% | 10,840 | 39% | 12,600 | 30% | 16,308 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,555 | 45% | 12,400 | 40% | 14,000 | 31% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,093 | 71% | 7,200 | 36% | 14,000 | 28% | 18,120 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,507 | 34% | 16,200 | 32% | 17,400 | 23% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,692 | 26% | 18,050 | 25% | 18,850 | 18% | 25,545 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,507 | 63% | 8,680 | 53% | 10,440 | 39% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,812 | 55% | 8,680 | 46% | 10,440 | 34% | 14,148 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,340 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,880 | 34% | 11,300 | 32% | 12,100 | 24% | 15,950 |
| Sea Beach | 8 Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 5,228 | 37% | 14,120 | 34% | 15,400 | 26% | 19,932 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,373 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 5,192 | 52% | 10,000 | 45% | 11,600 | 33% | 15,720 |
| Jamaica local | Myrtle Av | Kosciuszko St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,525 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,079 | 45% | 11,300 | 42% | 12,100 | 32% | 15,950 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,085 | 41% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,988 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,265 | 22% | 19,800 | 22% | 19,800 | 16% | 26,100 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,941 | 40% | 12,500 | 34% | 14,500 | 24% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,748 | 38% | 12,500 | 33% | 14,500 | 23% | 20,250 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,930 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,817 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,914 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Saturday | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,889 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,723 | 38% | 12,540 | 38% | 12,540 | 29% | 16,530 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,067 | 24% | 12,540 | 24% | 12,540 | 19% | 16,530 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,576 | 40% | 11,480 | 36% | 12,760 | 26% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,772 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,518 | 39% | 11,480 | 35% | 12,760 | 26% | 17,292 |
| Nassau St | Bowery | Delancey St-Essex St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,468 | 27% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,414 | 38% | 11,480 | 35% | 12,760 | 26% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,706 | 37% | 10,000 | 32% | 11,600 | 24% | 15,720 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,265 | 34% | 12,500 | 29% | 14,500 | 22% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,809 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,204 | 91% | 4,600 | 72% | 5,800 | 52% | 8,100 |
| Crosstown | Clinton-Washington Avs | Classon Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,901 | 85% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,113 | 56% | 7,287 | 45% | 9,188 | 32% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Weekday | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,728 | 51% | 7,287 | 41% | 9,188 | 29% | 12,673 |
| Concourse local | 145 St | 155 St | Weekday | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,879 | 61% | 6,350 | 27% | 14,250 | 20% | 19,185 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Weekday | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,356 | 39% | 8,680 | 18% | 18,400 | 14% | 24,408 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,770 | 41% | 9,280 | 34% | 11,200 | 26% | 14,496 |
| Concourse express | 145 St | Tremont Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,017 | 28% | 10,840 | 24% | 12,600 | 19% | 16,308 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,695 | 36% | 10,300 | 31% | 12,100 | 23% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,657 | 30% | 8,800 | 27% | 9,900 | 20% | 13,050 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,460 | 86% | 4,000 | 39% | 8,800 | 30% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,389 | 31% | 7,600 | 27% | 8,800 | 21% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,015 | 41% | 7,360 | 32% | 9,280 | 24% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,483 | 63% | 3,960 | 24% | 10,440 | 18% | 14,148 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 2,937 | 23% | 12,600 | 22% | 13,200 | 17% | 17,400 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,121 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,576 | 56% | 4,600 | 44% | 5,800 | 32% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,180 | 47% | 4,600 | 38% | 5,800 | 27% | 8,100 |
| Dyre Av | Morris Park | E 180 St | Weekday | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,485 | 38% | 6,500 | 32% | 7,700 | 24% | 10,150 |
| Dyre Av | E 180 St | Morris Park | Weekday | 4:15 PM to 5:15 PM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,863 | 21% | 8,800 | 19% | 9,900 | 14% | 13,050 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,413 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,257 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,272 | 10% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,880 | 9% | 21,600 | 7% | 25,600 | 5% | 34,320 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,164 | 29% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,159 | 25% | 8,680 | 21% | 10,440 | 15% | 14,148 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,103 | 17% | 12,500 | 15% | 14,500 | 10% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,690 | 14% | 12,500 | 12% | 14,500 | 8% | 20,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,914 | 11% | 17,800 | 10% | 19,800 | 7% | 26,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,516 | 13% | 11,800 | 11% | 13,200 | 9% | 17,400 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,665 | 8% | 19,900 | 8% | 20,300 | 6% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,541 | 7% | 21,750 | 7% | 21,750 | 5% | 29,475 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,568 | 68% | 2,300 | 54% | 2,900 | 40% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,008 | 44% | 2,300 | 35% | 2,900 | 26% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,254 | 8% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 956 | 12% | 8,050 | 9% | 10,150 | 7% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 894 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 763 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:30 AM to 8:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 715 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 630 | 6% | 10,840 | 5% | 12,600 | 4% | 16,308 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 537 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 499 | 30% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 493 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 257 | 3% | 8,050 | 3% | 10,150 | 2% | 13,755 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Weekday | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 260 | 5% | 5,175 | 4% | 6,525 | 3% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Weekday | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 247 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |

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
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,847 | 249% | 2,750 | 94% | 7,250 | 70% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,606 | 240% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,571 | 239% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,544 | 238% | 2,750 | 90% | 7,250 | 67% | 9,825 |
| Canarsie | 14 St-Union Sq | 3 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,141 | 87% | 19,720 | 87% | 19,720 | 64% | 26,724 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 18,996 | 78% | 24,360 | 78% | 24,360 | 58% | 33,012 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 14,912 | 90% | 16,500 | 80% | 18,700 | 60% | 24,650 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 14,719 | 78% | 18,800 | 70% | 20,900 | 53% | 27,550 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,690 | 92% | 8,360 | 79% | 9,680 | 60% | 12,760 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,260 | 142% | 4,400 | 65% | 9,680 | 49% | 12,760 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 29,462 | 82% | 36,100 | 78% | 37,700 | 58% | 51,090 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,855 | 96% | 4,025 | 76% | 5,075 | 54% | 7,088 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,574 | 89% | 4,025 | 70% | 5,075 | 50% | 7,088 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 28,059 | 78% | 36,100 | 74% | 37,700 | 55% | 51,090 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 4:00 PM to 5:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 18,467 | 64% | 28,700 | 58% | 31,900 | 43% | 43,230 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 12,203 | 75% | 16,200 | 70% | 17,400 | 52% | 23,580 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 6:00 PM to 7:00 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,953 | 55% | 16,200 | 51% | 17,400 | 38% | 23,580 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 14,510 | 77% | 18,800 | 69% | 20,900 | 53% | 27,550 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 14,665 | 73% | 20,100 | 67% | 22,000 | 51% | 29,000 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,930 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,817 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,914 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Saturday | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,889 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | Saturday | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,281 | 143% | 4,400 | 65% | 9,680 | 49% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,785 | 124% | 3,850 | 56% | 8,470 | 43% | 11,165 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | Weekday | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 6,418 | 73% | 8,800 | 65% | 9,900 | 49% | 13,050 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,706 | 134% | 5,000 | 61% | 11,000 | 46% | 14,500 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| 8 Av local | 50 St | 59 St-Columbus Circle | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,609 | 145% | 2,489 | 55% | 6,563 | 40% | 9,052 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,476 | 124% | 3,600 | 64% | 7,000 | 49% | 9,060 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 12,607 | 63% | 20,130 | 52% | 24,250 | 39% | 32,721 |
| Flushing express | 61 St-Woodside | Junction Blvd | Weekday | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,500 | 68% | 11,000 | 62% | 12,100 | 47% | 15,950 |
| Flushing express | Junction Blvd | 74 St-Broadway | Weekday | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 6,953 | 45% | 15,290 | 44% | 15,730 | 34% | 20,735 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,469 | 70% | 13,520 | 61% | 15,400 | 48% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,493 | 63% | 11,960 | 54% | 14,000 | 41% | 18,120 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 6,058 | 69% | 8,800 | 61% | 9,900 | 46% | 13,050 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,496 | 61% | 13,900 | 59% | 14,300 | 45% | 18,850 |
| 8 Av express | 145 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,895 | 75% | 9,200 | 59% | 11,600 | 43% | 16,200 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | Weekday | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,312 | 69% | 9,200 | 54% | 11,600 | 39% | 16,200 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 7,401 | 68% | 10,840 | 59% | 12,600 | 45% | 16,308 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 12,282 | 61% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 13,043 | 70% | 18,560 | 58% | 22,400 | 45% | 28,992 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,750 | 68% | 20,120 | 58% | 23,800 | 45% | 30,804 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,725 | 73% | 9,200 | 58% | 11,600 | 42% | 16,200 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,231 | 66% | 12,500 | 57% | 14,500 | 41% | 20,250 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,091 | 68% | 11,960 | 58% | 14,000 | 45% | 18,120 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,590 | 61% | 9,120 | 50% | 11,200 | 39% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,352 | 127% | 5,000 | 58% | 11,000 | 44% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,514 | 52% | 16,500 | 52% | 16,500 | 39% | 21,750 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 13,864 | 69% | 20,130 | 57% | 24,250 | 42% | 32,721 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,768 | 62% | 17,330 | 50% | 21,350 | 38% | 28,671 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 11,880 | 69% | 17,280 | 57% | 21,000 | 44% | 27,180 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,491 | 57% | 20,120 | 48% | 23,800 | 37% | 30,804 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 818 | 71% | 1,150 | 56% | 1,450 | 42% | 1,965 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 564 | 49% | 1,150 | 39% | 1,450 | 29% | 1,965 |
| Lexington Av local | 51 St | 59 St | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,568 | 63% | 8,800 | 56% | 9,900 | 43% | 13,050 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,257 | 54% | 20,900 | 54% | 20,900 | 41% | 27,550 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,487 | 70% | 6,440 | 55% | 8,120 | 41% | 11,004 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,507 | 63% | 8,680 | 53% | 10,440 | 39% | 14,148 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,516 | 58% | 25,200 | 55% | 26,400 | 42% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,699 | 61% | 17,600 | 54% | 19,800 | 41% | 26,100 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 13,003 | 63% | 20,596 | 55% | 23,826 | 39% | 33,138 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,875 | 57% | 27,996 | 54% | 29,626 | 38% | 41,238 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,314 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 6,241 | 68% | 9,200 | 54% | 11,600 | 39% | 16,200 |
| Brighton express | Prospect Park | Church Av | Weekday | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,908 | 61% | 8,050 | 48% | 10,150 | 35% | 14,175 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,725 | 62% | 7,600 | 54% | 8,800 | 41% | 11,600 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 2,091 | 105% | 2,000 | 48% | 4,400 | 36% | 5,800 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,711 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Saturday | 6:30 PM to 7:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,406 | 95% | 3,600 | 49% | 7,000 | 38% | 9,060 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 582 | 116% | 500 | 53% | 1,100 | 40% | 1,450 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 3,806 | 59% | 6,500 | 49% | 7,700 | 37% | 10,150 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 4,050 | 53% | 7,600 | 46% | 8,800 | 35% | 11,600 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,501 | 57% | 27,187 | 53% | 29,488 | 38% | 41,023 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,641 | 132% | 2,750 | 50% | 7,250 | 36% | 10,125 |
| Culver local | Bergen St | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,281 | 58% | 14,350 | 52% | 15,950 | 38% | 21,615 |
| Culver local | Jay St-MetroTech | Bergen St | Saturday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,000 | 109% | 2,750 | 41% | 7,250 | 31% | 9,825 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 3:45 PM to 4:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,004 | 57% | 17,600 | 51% | 19,800 | 38% | 26,100 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,435 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 526 | 105% | 500 | 48% | 1,100 | 36% | 1,450 |
| Eastern Pkwy express | Nevins St | Borough Hall | Weekday | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,553 | 44% | 23,900 | 42% | 25,300 | 32% | 33,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,531 | 40% | 18,800 | 36% | 20,900 | 27% | 27,550 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 9,334 | 54% | 17,360 | 45% | 20,880 | 33% | 28,296 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Weekday | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 660 | 92% | 720 | 47% | 1,400 | 36% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Weekday | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 608 | 84% | 720 | 43% | 1,400 | 34% | 1,812 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Weekday | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,594 | 74% | 2,160 | 38% | 4,200 | 29% | 5,436 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,257 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,888 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| Jamaica local | Marcy Av | Hewes St | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,976 | 112% | 1,760 | 43% | 4,640 | 31% | 6,288 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 9,304 | 58% | 16,050 | 47% | 19,950 | 35% | 26,859 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,890 | 50% | 17,740 | 42% | 21,300 | 31% | 28,458 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,692 | 54% | 12,500 | 46% | 14,500 | 34% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,341 | 43% | 12,500 | 37% | 14,500 | 27% | 19,650 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,771 | 53% | 10,840 | 46% | 12,600 | 35% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,631 | 50% | 9,280 | 41% | 11,200 | 32% | 14,496 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,311 | 120% | 2,750 | 46% | 7,250 | 33% | 10,125 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,113 | 56% | 7,287 | 45% | 9,188 | 32% | 12,673 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 9,584 | 46% | 21,000 | 46% | 21,000 | 35% | 27,180 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 3,046 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| 4 Av local | Union St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,826 | 54% | 10,850 | 45% | 13,050 | 33% | 17,685 |
| 4 Av local | Atlantic Av | Union St | Weekday | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,745 | 52% | 9,200 | 41% | 11,600 | 30% | 15,720 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | Weekday | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 4,896 | 50% | 9,700 | 45% | 11,000 | 34% | 14,500 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,849 | 92% | 2,000 | 42% | 4,400 | 32% | 5,800 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,576 | 56% | 4,600 | 44% | 5,800 | 32% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,084 | 52% | 4,025 | 41% | 5,075 | 29% | 7,088 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,423 | 54% | 17,330 | 44% | 21,350 | 33% | 28,671 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,578 | 53% | 20,130 | 44% | 24,250 | 32% | 32,721 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,899 | 53% | 9,280 | 44% | 11,200 | 34% | 14,496 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,809 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Sunday | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,909 | 95% | 2,000 | 43% | 4,400 | 33% | 5,800 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Saturday | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,273 | 91% | 2,500 | 41% | 5,500 | 31% | 7,250 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| Queens Blvd local | 36 St | Steinway St | Saturday | 10:45 PM to 11:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 5,613 | 113% | 4,950 | 43% | 13,050 | 32% | 17,685 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Saturday | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,952 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,401 | 43% | 22,000 | 43% | 22,000 | 32% | 29,000 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,576 | 37% | 17,600 | 37% | 17,600 | 28% | 23,200 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,559 | 51% | 10,850 | 43% | 13,050 | 31% | 17,685 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,166 | 41% | 12,500 | 36% | 14,500 | 26% | 19,650 |
| Sea Beach | 8 Av | 59 St | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 4,173 | 52% | 8,000 | 43% | 9,800 | 33% | 12,684 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,683 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Saturday | 11:45 PM to 12:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,405 | 94% | 1,500 | 43% | 3,300 | 32% | 4,350 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 8,830 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,425 | 51% | 6,720 | 41% | 8,400 | 32% | 10,872 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,487 | 31% | 8,000 | 25% | 9,800 | 20% | 12,684 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | Weekday | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,282 | 51% | 6,440 | 40% | 8,120 | 30% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | Weekday | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,231 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 436 | 48% | 900 | 40% | 1,100 | 30% | 1,450 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,340 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,891 | 42% | 4,500 | 34% | 5,500 | 26% | 7,250 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,677 | 39% | 11,880 | 39% | 11,880 | 30% | 15,660 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 3,006 | 25% | 11,880 | 25% | 11,880 | 19% | 15,660 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,460 | 86% | 4,000 | 39% | 8,800 | 30% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 3:15 PM to 4:15 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,105 | 60% | 3,500 | 27% | 7,700 | 21% | 10,150 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,340 | 45% | 16,400 | 39% | 18,700 | 30% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,687 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,536 | 49% | 9,200 | 39% | 11,600 | 28% | 16,200 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,506 | 44% | 8,050 | 35% | 10,150 | 25% | 14,175 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,359 | 49% | 2,760 | 39% | 3,480 | 29% | 4,716 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,517 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,604 | 97% | 1,650 | 37% | 4,350 | 27% | 5,895 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 4:15 PM to 5:15 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 4,677 | 33% | 14,350 | 29% | 15,950 | 22% | 21,615 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,229 | 42% | 10,000 | 36% | 11,600 | 27% | 15,720 |
| Nassau St | Bowery | Delancey St-Essex St | Saturday | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,523 | 87% | 1,760 | 33% | 4,640 | 24% | 6,288 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,707 | 41% | 16,400 | 36% | 18,700 | 27% | 24,650 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,952 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,948 | 78% | 2,500 | 35% | 5,500 | 27% | 7,250 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,969 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,580 | 40% | 16,400 | 35% | 18,700 | 27% | 24,650 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,608 | 40% | 6,500 | 34% | 7,700 | 26% | 10,150 |
| Concourse local | 145 St | 155 St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,454 | 68% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| Concourse local | 155 St | 145 St | Saturday | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,306 | 64% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Dyre Av | Morris Park | E 180 St | Weekday | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,300 | 43% | 5,400 | 35% | 6,600 | 26% | 8,700 |
| Dyre Av | E 180 St | Morris Park | Weekday | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,695 | 31% | 5,400 | 26% | 6,600 | 19% | 8,700 |
| Nostrand Av | Sterling St | President St | Weekday | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 6,334 | 39% | 16,400 | 34% | 18,700 | 26% | 24,650 |
| Nostrand Av | President St | Sterling St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,837 | 73% | 2,500 | 33% | 5,500 | 25% | 7,250 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,376 | 86% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,013 | 32% | 12,500 | 28% | 14,500 | 20% | 19,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,870 | 38% | 7,600 | 33% | 8,800 | 25% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,204 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,015 | 41% | 7,360 | 32% | 9,280 | 24% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,462 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,121 | 38% | 10,850 | 32% | 13,050 | 23% | 17,685 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,051 | 33% | 9,200 | 26% | 11,600 | 19% | 15,720 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,177 | 83% | 3,850 | 31% | 10,150 | 22% | 14,175 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,542 | 38% | 9,200 | 31% | 11,600 | 22% | 16,200 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,988 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,265 | 22% | 19,800 | 22% | 19,800 | 16% | 26,100 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,907 | 35% | 5,520 | 27% | 6,960 | 20% | 9,432 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,705 | 31% | 5,520 | 24% | 6,960 | 18% | 9,432 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 2,007 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,121 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:15 AM to 9:15 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 18.0 | 5,609 | 26% | 21,780 | 26% | 21,780 | 20% | 28,710 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 5:45 PM to 6:45 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 6 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 5,827 | 25% | 22,990 | 25% | 22,990 | 19% | 30,305 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 537 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 499 | 30% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,266 | 58% | 2,200 | 22% | 5,800 | 16% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,396 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,309 | 17% | 7,600 | 15% | 8,800 | 11% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,208 | 14% | 8,800 | 12% | 9,900 | 9% | 13,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 932 | 14% | 6,900 | 11% | 8,700 | 8% | 11,790 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 908 | 13% | 6,900 | 10% | 8,700 | 8% | 11,790 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,334 | 12% | 10,840 | 11% | 12,600 | 8% | 16,308 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 988 | 12% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,572 | 10% | 16,200 | 9% | 17,400 | 7% | 23,580 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,541 | 7% | 21,750 | 7% | 21,750 | 5% | 29,475 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 681 | 10% | 6,720 | 8% | 8,400 | 6% | 10,872 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 599 | 7% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 811 | 9% | 9,280 | 7% | 11,200 | 6% | 14,496 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 7:00 AM to 8:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 596 | 9% | 6,720 | 7% | 8,400 | 5% | 10,872 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Weekday | 6:00 AM to 7:00 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 189 | 14% | 1,375 | 5% | 3,625 | 4% | 5,062 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Weekday | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 141 | 6% | 2,300 | 5% | 2,900 | 3% | 4,050 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Saturday | 3:00 PM to 4:00 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 263 | 12% | 2,200 | 5% | 5,800 | 3% | 7,860 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 227 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 31,558 | 76% | 41,650 | 75% | 42,050 | 55% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 30,432 | 70% | 43,500 | 70% | 43,500 | 52% | 58,950 |
| 53 St | Queens Plaza | Court Sq-23 St | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 29,735 | 71% | 41,650 | 71% | 42,050 | 52% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 24,871 | 60% | 41,650 | 59% | 42,050 | 44% | 56,985 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | Weekday | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 13 ![E](/src/mta_od_data/bullets/E.svg) | 27.0 | 24,166 | 64% | 37,950 | 62% | 39,150 | 46% | 53,055 |
| 53 St | Court Sq-23 St | Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 22,781 | 52% | 43,500 | 52% | 43,500 | 39% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 22,547 | 54% | 41,650 | 54% | 42,050 | 40% | 56,985 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 20,449 | 49% | 41,650 | 49% | 42,050 | 36% | 56,985 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 18,996 | 78% | 24,360 | 78% | 24,360 | 58% | 33,012 |
| Canarsie | 3 Av | 14 St-Union Sq | Weekday | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 18,167 | 75% | 24,360 | 75% | 24,360 | 55% | 33,012 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 17,877 | 71% | 25,200 | 68% | 26,400 | 51% | 34,800 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,867 | 86% | 20,880 | 86% | 20,880 | 63% | 28,296 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 17,788 | 73% | 24,360 | 73% | 24,360 | 54% | 33,012 |
| Canarsie | 14 St-Union Sq | 3 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,141 | 87% | 19,720 | 87% | 19,720 | 64% | 26,724 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 16,816 | 63% | 26,500 | 61% | 27,500 | 46% | 36,250 |
| Lexington Av express | 125 St | 86 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,283 | 61% | 26,500 | 59% | 27,500 | 45% | 36,250 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 16,260 | 53% | 30,487 | 50% | 32,388 | 36% | 45,073 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 15,966 | 76% | 20,880 | 76% | 20,880 | 56% | 28,296 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,875 | 57% | 27,996 | 54% | 29,626 | 38% | 41,238 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | Weekday | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 15,805 | 36% | 43,500 | 36% | 43,500 | 27% | 58,950 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 15,803 | 52% | 30,487 | 49% | 32,388 | 35% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 15,701 | 63% | 24,800 | 56% | 28,000 | 43% | 36,240 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,325 | 55% | 27,996 | 52% | 29,626 | 37% | 41,238 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 15,258 | 58% | 26,500 | 55% | 27,500 | 42% | 36,250 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,160 | 71% | 21,300 | 66% | 23,100 | 50% | 30,450 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | Weekday | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,127 | 50% | 30,250 | 50% | 30,250 | 38% | 39,875 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,114 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 14,870 | 74% | 20,100 | 68% | 22,000 | 51% | 29,000 |
| Lexington Av express | Grand Central-42 St | 59 St | Weekday | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,825 | 59% | 25,200 | 56% | 26,400 | 43% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,657 | 47% | 31,460 | 47% | 31,460 | 35% | 41,470 |
| Canarsie | Lorimer St | Bedford Av | Weekday | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 14,578 | 60% | 24,360 | 60% | 24,360 | 44% | 33,012 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 14,553 | 73% | 20,000 | 66% | 22,000 | 50% | 29,000 |
| Lexington Av express | 59 St | Grand Central-42 St | Weekday | 7:30 AM to 8:30 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 14,551 | 55% | 26,500 | 53% | 27,500 | 40% | 36,250 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,516 | 58% | 25,200 | 55% | 26,400 | 42% | 34,800 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | Weekday | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 14,378 | 50% | 29,040 | 50% | 29,040 | 38% | 38,280 |
| Lexington Av express | 59 St | 86 St | Weekday | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,233 | 56% | 25,200 | 54% | 26,400 | 41% | 34,800 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,212 | 66% | 21,690 | 55% | 25,650 | 41% | 34,533 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 14,161 | 66% | 21,400 | 61% | 23,100 | 47% | 30,450 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | Weekday | 8:00 AM to 9:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 14,111 | 59% | 23,900 | 56% | 25,300 | 42% | 33,350 |
| Broadway express | 14 St-Union Sq | Canal St | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,104 | 65% | 21,680 | 56% | 25,200 | 43% | 32,616 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | Weekday | 4:45 PM to 5:45 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 28.0 | 14,072 | 35% | 39,800 | 35% | 40,600 | 26% | 55,020 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 14,013 | 66% | 21,300 | 61% | 23,100 | 46% | 30,450 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,980 | 64% | 21,680 | 55% | 25,200 | 43% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 13,976 | 50% | 27,996 | 47% | 29,626 | 34% | 41,238 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,919 | 70% | 20,000 | 63% | 22,000 | 48% | 29,000 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,836 | 64% | 21,680 | 55% | 25,200 | 42% | 32,616 |
| Broadway-7 Av express | 96 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 13,819 | 65% | 21,400 | 60% | 23,100 | 45% | 30,450 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 13,759 | 42% | 32,670 | 42% | 32,670 | 32% | 43,065 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 13,688 | 59% | 23,240 | 51% | 26,600 | 40% | 34,428 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 13,666 | 59% | 23,240 | 51% | 26,600 | 40% | 34,428 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,660 | 43% | 31,460 | 43% | 31,460 | 33% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 13,647 | 39% | 35,090 | 39% | 35,090 | 30% | 46,255 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 13,593 | 58% | 23,250 | 50% | 27,050 | 37% | 36,345 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,568 | 63% | 21,690 | 53% | 25,650 | 39% | 34,533 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,567 | 68% | 19,900 | 67% | 20,300 | 49% | 27,510 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 13,547 | 57% | 23,560 | 51% | 26,680 | 37% | 36,156 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 13,468 | 57% | 23,630 | 50% | 27,150 | 37% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | Weekday | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,466 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | Weekday | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,466 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,435 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | Weekday | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,398 | 54% | 24,900 | 47% | 28,500 | 35% | 38,370 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,313 | 61% | 21,690 | 52% | 25,650 | 39% | 34,533 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 13,283 | 64% | 20,790 | 55% | 24,070 | 41% | 32,619 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,155 | 56% | 23,340 | 49% | 27,100 | 36% | 36,558 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,140 | 42% | 31,460 | 42% | 31,460 | 32% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,125 | 42% | 31,460 | 42% | 31,460 | 32% | 41,470 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,033 | 52% | 25,200 | 49% | 26,400 | 37% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | Weekday | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 12,995 | 40% | 32,670 | 40% | 32,670 | 30% | 43,065 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| Canarsie | Graham Av | Lorimer St | Weekday | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,783 | 52% | 24,360 | 52% | 24,360 | 39% | 33,012 |
| Canarsie | Bedford Av | Lorimer St | Weekday | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 12,769 | 61% | 20,880 | 61% | 20,880 | 45% | 28,296 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | Weekday | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 12,743 | 39% | 32,670 | 39% | 32,670 | 30% | 43,065 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,726 | 51% | 24,800 | 45% | 28,000 | 35% | 36,240 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 12,673 | 63% | 20,040 | 52% | 24,200 | 39% | 32,508 |
| Broadway-7 Av express | Chambers St | 14 St | Weekday | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,430 | 62% | 20,000 | 57% | 22,000 | 43% | 29,000 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 12,387 | 53% | 23,200 | 53% | 23,200 | 38% | 32,400 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | Weekday | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 12,309 | 61% | 20,040 | 51% | 24,200 | 38% | 32,508 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 12,300 | 41% | 30,250 | 41% | 30,250 | 31% | 39,875 |
| 6 Av local | 23 St | 14 St | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 12,190 | 54% | 22,640 | 48% | 25,520 | 35% | 34,584 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 12,178 | 48% | 25,200 | 46% | 26,400 | 35% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,152 | 37% | 32,670 | 37% | 32,670 | 28% | 43,065 |
| Lexington Av express | 86 St | 125 St | Weekday | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 12,053 | 50% | 23,900 | 48% | 25,300 | 36% | 33,350 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,046 | 56% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av local | 34 St-Herald Sq | 23 St | Weekday | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 11,964 | 55% | 21,710 | 47% | 25,230 | 35% | 34,191 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Weekday | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 11,922 | 42% | 28,580 | 39% | 30,740 | 29% | 41,658 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 11,832 | 41% | 29,037 | 38% | 30,938 | 27% | 43,048 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | Weekday | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,784 | 50% | 23,340 | 43% | 27,100 | 32% | 36,558 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Weekday | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 11,653 | 40% | 29,110 | 38% | 31,030 | 28% | 42,051 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,648 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,577 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| 6 Av local | 14 St | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 11,537 | 51% | 22,640 | 45% | 25,520 | 33% | 34,584 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,535 | 53% | 21,690 | 45% | 25,650 | 33% | 34,533 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,491 | 57% | 20,120 | 48% | 23,800 | 37% | 30,804 |
| Canarsie | Grand St | Graham Av | Weekday | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 11,421 | 47% | 24,360 | 47% | 24,360 | 35% | 33,012 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,406 | 53% | 21,690 | 44% | 25,650 | 33% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 11,353 | 38% | 30,250 | 38% | 30,250 | 28% | 39,875 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,292 | 52% | 21,780 | 44% | 25,700 | 32% | 34,746 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,257 | 54% | 20,900 | 54% | 20,900 | 41% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 11,128 | 69% | 16,200 | 64% | 17,400 | 47% | 23,580 |
| Lexington Av local | 77 St | 68 St-Hunter College | Weekday | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 11,101 | 50% | 22,000 | 50% | 22,000 | 38% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,045 | 35% | 31,460 | 35% | 31,460 | 27% | 41,470 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,039 | 51% | 21,690 | 43% | 25,650 | 32% | 34,533 |
| Broadway-7 Av express | 72 St | 96 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,012 | 55% | 20,000 | 50% | 22,000 | 38% | 29,000 |
| Canarsie | Lorimer St | Graham Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 11,011 | 56% | 19,720 | 56% | 19,720 | 41% | 26,724 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 10,966 | 39% | 27,996 | 37% | 29,626 | 27% | 41,238 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 10,929 | 32% | 33,880 | 32% | 33,880 | 24% | 44,660 |
| Canarsie | Montrose Av | Grand St | Weekday | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 10,921 | 45% | 24,360 | 45% | 24,360 | 33% | 33,012 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,884 | 50% | 21,690 | 42% | 25,650 | 32% | 34,533 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,860 | 50% | 21,750 | 50% | 21,750 | 36% | 30,375 |
| Broadway-7 Av express | 14 St | Chambers St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 10,837 | 54% | 20,100 | 49% | 22,000 | 37% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | Weekday | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 10,816 | 32% | 33,880 | 32% | 33,880 | 24% | 44,660 |
| Flushing local | 69 St | 61 St-Woodside | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 10,796 | 34% | 31,460 | 34% | 31,460 | 26% | 41,470 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,756 | 50% | 21,690 | 42% | 25,650 | 31% | 34,533 |
| Eastern Pkwy express | Atlantic Av | Nevins St | Weekday | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 10,718 | 43% | 25,200 | 41% | 26,400 | 31% | 34,800 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 10,715 | 43% | 25,200 | 41% | 26,400 | 31% | 34,800 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | Weekday | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 10,673 | 43% | 24,880 | 38% | 27,840 | 28% | 37,728 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 10,652 | 35% | 30,250 | 35% | 30,250 | 27% | 39,875 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 10,649 | 42% | 25,200 | 40% | 26,400 | 31% | 34,800 |
| Lexington Av local | 59 St | 51 St | Weekday | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 10,641 | 48% | 22,000 | 48% | 22,000 | 37% | 29,000 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,556 | 51% | 20,900 | 51% | 20,900 | 38% | 27,550 |
| Canarsie | Morgan Av | Montrose Av | Weekday | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 10,555 | 43% | 24,360 | 43% | 24,360 | 32% | 33,012 |
| Eastern Pkwy express | Nevins St | Borough Hall | Weekday | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,553 | 44% | 23,900 | 42% | 25,300 | 32% | 33,350 |
| Canarsie | Graham Av | Grand St | Weekday | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 10,458 | 50% | 20,880 | 50% | 20,880 | 37% | 28,296 |
| Flushing local | 74 St-Broadway | 69 St | Weekday | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 10,447 | 32% | 32,670 | 32% | 32,670 | 24% | 43,065 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 10,405 | 48% | 21,750 | 48% | 21,750 | 35% | 29,475 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 10,341 | 43% | 23,900 | 41% | 25,300 | 31% | 33,350 |
| 53 St | 5 Av/53 St | 7 Av | Weekday | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 10,205 | 47% | 21,750 | 47% | 21,750 | 35% | 29,475 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 10,202 | 43% | 23,900 | 40% | 25,300 | 31% | 33,350 |
| Fulton St express | Utica Av | Nostrand Av | Weekday | 7:30 AM to 8:30 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,174 | 47% | 21,750 | 47% | 21,750 | 33% | 30,375 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,148 | 50% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | Weekday | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,142 | 34% | 30,130 | 31% | 32,650 | 24% | 43,053 |
| 53 St | 7 Av | 5 Av/53 St | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 10,131 | 47% | 21,750 | 47% | 21,750 | 34% | 29,475 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,060 | 50% | 20,130 | 41% | 24,250 | 31% | 32,721 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 10,001 | 62% | 16,200 | 57% | 17,400 | 42% | 23,580 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,872 | 31% | 31,850 | 29% | 34,050 | 22% | 44,865 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) | 14.0 | 9,811 | 59% | 16,720 | 58% | 16,940 | 44% | 22,330 |
| Canarsie | Jefferson St | Morgan Av | Weekday | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 9,805 | 40% | 24,360 | 40% | 24,360 | 30% | 33,012 |
| Lexington Av local | Grand Central-42 St | 33 St | Weekday | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,717 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 9,702 | 38% | 25,200 | 37% | 26,400 | 28% | 34,800 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,657 | 60% | 16,200 | 56% | 17,400 | 41% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,657 | 48% | 20,160 | 42% | 23,200 | 31% | 31,440 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 9,584 | 46% | 21,000 | 46% | 21,000 | 35% | 27,180 |
| Lexington Av local | 86 St | 77 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,575 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Canarsie | Grand St | Montrose Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,472 | 48% | 19,720 | 48% | 19,720 | 35% | 26,724 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,469 | 70% | 13,520 | 61% | 15,400 | 48% | 19,932 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,436 | 40% | 23,340 | 35% | 27,100 | 26% | 36,558 |
| Culver local | Carroll St | Bergen St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 9,403 | 48% | 19,775 | 42% | 22,475 | 31% | 30,728 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,401 | 43% | 22,000 | 43% | 22,000 | 32% | 29,000 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | Weekday | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,339 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | Weekday | 4:45 PM to 5:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 9,278 | 28% | 33,250 | 26% | 35,450 | 20% | 46,677 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Weekday | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 9,272 | 41% | 22,500 | 36% | 26,100 | 26% | 35,370 |
| Canarsie | DeKalb Av | Jefferson St | Weekday | 7:30 AM to 8:30 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 9,250 | 40% | 23,200 | 40% | 23,200 | 29% | 31,440 |
| Lexington Av local | Grand Central-42 St | 51 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,204 | 44% | 20,900 | 44% | 20,900 | 33% | 27,550 |
| 6 Av local | 23 St | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 9,183 | 40% | 23,030 | 35% | 26,390 | 26% | 35,763 |
| Astoria | 36 Av | 39 Av-Dutch Kills | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 9,171 | 44% | 21,000 | 44% | 21,000 | 34% | 27,180 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 9,168 | 40% | 23,030 | 35% | 26,390 | 26% | 35,763 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,074 | 49% | 18,700 | 49% | 18,700 | 37% | 24,650 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,036 | 36% | 25,200 | 34% | 26,400 | 26% | 34,800 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 9,022 | 27% | 33,500 | 25% | 35,500 | 19% | 46,830 |
| Lexington Av local | 33 St | 28 St | Weekday | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,015 | 41% | 22,000 | 41% | 22,000 | 31% | 29,000 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | Weekday | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,014 | 45% | 20,000 | 41% | 22,000 | 31% | 29,000 |
| Fulton St express | Nostrand Av | Utica Av | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,999 | 41% | 21,750 | 41% | 21,750 | 30% | 30,375 |
| Canarsie | 6 Av | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 8,964 | 43% | 20,880 | 43% | 20,880 | 32% | 28,296 |
| 6 Av local | 14 St | 23 St | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,958 | 41% | 21,710 | 36% | 25,230 | 26% | 34,191 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 8,933 | 25% | 35,090 | 25% | 35,090 | 19% | 46,255 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,903 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| Canarsie | Montrose Av | Morgan Av | Weekday | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,876 | 45% | 19,720 | 45% | 19,720 | 33% | 26,724 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,871 | 51% | 17,330 | 42% | 21,350 | 31% | 28,671 |
| Lexington Av local | 51 St | 59 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,852 | 42% | 20,900 | 42% | 20,900 | 32% | 27,550 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | Weekday | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 8,841 | 58% | 15,290 | 56% | 15,730 | 43% | 20,735 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | Weekday | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,834 | 47% | 18,890 | 39% | 22,750 | 29% | 30,483 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 8,830 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| Fulton St express | Broadway Junction | Utica Av | Weekday | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,805 | 40% | 21,750 | 40% | 21,750 | 29% | 30,375 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | Weekday | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,799 | 53% | 16,500 | 53% | 16,500 | 40% | 21,750 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,782 | 47% | 18,700 | 47% | 18,700 | 36% | 24,650 |
| 6 Av local | W 4 St-Wash Sq | 14 St | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,759 | 40% | 21,710 | 35% | 25,230 | 26% | 34,191 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | Weekday | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,615 | 52% | 16,500 | 52% | 16,500 | 40% | 21,750 |
| 8 Av local | 42 St-PABT | 50 St | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,612 | 31% | 27,996 | 29% | 29,626 | 21% | 40,338 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,594 | 53% | 16,200 | 49% | 17,400 | 36% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,592 | 53% | 16,200 | 49% | 17,400 | 36% | 23,580 |
| Lexington Av local | 33 St | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,577 | 41% | 20,900 | 41% | 20,900 | 31% | 27,550 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Weekday | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,513 | 45% | 18,890 | 37% | 22,750 | 28% | 30,483 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,496 | 61% | 13,900 | 59% | 14,300 | 45% | 18,850 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,480 | 63% | 13,520 | 55% | 15,400 | 43% | 19,932 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,444 | 48% | 17,740 | 40% | 21,300 | 30% | 28,458 |
| Canarsie | 14 St-Union Sq | 6 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 8,440 | 35% | 24,360 | 35% | 24,360 | 26% | 33,012 |
| 8 Av express | Chambers St | Canal St | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 8,435 | 36% | 23,200 | 36% | 23,200 | 26% | 32,400 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Weekday | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,430 | 45% | 18,900 | 40% | 20,900 | 31% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,420 | 52% | 16,200 | 48% | 17,400 | 36% | 23,580 |
| Astoria | Broadway | 36 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 8,365 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,311 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| Culver local | Bergen St | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,281 | 58% | 14,350 | 52% | 15,950 | 38% | 21,615 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,281 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,256 | 61% | 13,520 | 54% | 15,400 | 41% | 19,932 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | Weekday | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,202 | 29% | 27,996 | 28% | 29,626 | 20% | 40,338 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | Weekday | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 8,186 | 29% | 28,480 | 26% | 31,200 | 20% | 41,088 |
| Canarsie | Morgan Av | Jefferson St | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,185 | 42% | 19,720 | 42% | 19,720 | 31% | 26,724 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,117 | 57% | 14,350 | 51% | 15,950 | 38% | 21,615 |
| Flushing express | 61 St-Woodside | Junction Blvd | Weekday | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 8,086 | 58% | 13,860 | 56% | 14,520 | 42% | 19,140 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Saturday | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 8,085 | 98% | 8,250 | 45% | 18,150 | 34% | 23,925 |
| Fulton St express | Utica Av | Broadway Junction | Weekday | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 8,080 | 35% | 23,200 | 35% | 23,200 | 25% | 32,400 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | Weekday | 7:00 AM to 8:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 8,067 | 37% | 21,750 | 37% | 21,750 | 27% | 29,475 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | Weekday | 5:15 PM to 6:15 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 8,046 | 34% | 23,900 | 32% | 25,300 | 24% | 33,350 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,025 | 37% | 21,750 | 37% | 21,750 | 26% | 30,375 |
| 8 Av express | Canal St | Chambers St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,007 | 37% | 21,750 | 37% | 21,750 | 26% | 30,375 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,926 | 37% | 21,300 | 34% | 23,100 | 26% | 30,450 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,880 | 45% | 17,600 | 40% | 19,800 | 30% | 26,100 |
| Culver local | Smith-9 Sts | Carroll St | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 7,868 | 39% | 20,225 | 35% | 22,475 | 26% | 30,668 |
| Eastern Pkwy express | Nevins St | Atlantic Av | Weekday | 5:30 PM to 6:30 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 7,863 | 33% | 23,900 | 31% | 25,300 | 24% | 33,350 |
| 8 Av local | 50 St | 42 St-PABT | Weekday | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,859 | 28% | 27,996 | 27% | 29,626 | 19% | 40,338 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | Weekday | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,818 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,816 | 44% | 17,920 | 37% | 20,880 | 28% | 28,296 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | Weekday | 4:45 PM to 5:45 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,811 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| Astoria | 39 Av-Dutch Kills | 36 Av | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,787 | 37% | 21,000 | 37% | 21,000 | 29% | 27,180 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,783 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| Broadway local | 57 St-7 Av | 49 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 7,756 | 24% | 31,850 | 23% | 34,050 | 17% | 44,865 |
| Lexington Av local | 28 St | 23 St-Baruch College | Weekday | 4:45 PM to 5:45 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,749 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| Broadway local | Times Sq-42 St | 49 St | Weekday | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,730 | 26% | 30,200 | 24% | 32,600 | 18% | 42,900 |
| 53 St | 7 Av | 50 St | Weekday | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 7,702 | 35% | 21,750 | 35% | 21,750 | 26% | 29,475 |
| Broadway local | 49 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,695 | 26% | 30,060 | 24% | 32,700 | 18% | 43,206 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | Weekday | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 7,687 | 32% | 24,360 | 32% | 24,360 | 23% | 33,012 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,684 | 44% | 17,600 | 39% | 19,800 | 29% | 26,100 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Weekday | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 7,647 | 44% | 17,560 | 42% | 18,200 | 32% | 23,556 |
| 8 Av express | Canal St | W 4 St-Wash Sq | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,647 | 33% | 23,200 | 33% | 23,200 | 24% | 32,400 |
| Lexington Av local | 68 St-Hunter College | 77 St | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,636 | 37% | 20,900 | 37% | 20,900 | 28% | 27,550 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | Saturday | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 7,632 | 93% | 8,250 | 42% | 18,150 | 32% | 23,925 |
| Culver local | 4 Av-9 St | Smith-9 Sts | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 7,630 | 40% | 18,950 | 35% | 21,750 | 26% | 29,715 |
| Broadway local | 23 St | 14 St-Union Sq | Saturday | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,625 | 108% | 7,070 | 49% | 15,650 | 37% | 20,697 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,605 | 38% | 19,800 | 38% | 19,800 | 29% | 26,100 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,598 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Broadway local | 23 St | 28 St | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,583 | 119% | 6,350 | 53% | 14,250 | 40% | 18,885 |
| 8 Av express | 145 St | 125 St | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,577 | 61% | 12,500 | 52% | 14,500 | 37% | 20,250 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | Weekday | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 7,575 | 27% | 28,480 | 24% | 31,200 | 18% | 41,088 |
| Flushing express | Junction Blvd | 74 St-Broadway | Weekday | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 7,562 | 42% | 18,150 | 42% | 18,150 | 32% | 23,925 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | Weekday | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,562 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 7,527 | 30% | 25,200 | 29% | 26,400 | 22% | 34,800 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,507 | 106% | 7,070 | 48% | 15,650 | 36% | 20,697 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,493 | 63% | 11,960 | 54% | 14,000 | 41% | 18,120 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 7,487 | 40% | 18,800 | 36% | 20,900 | 27% | 27,550 |
| 8 Av express | 14 St | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,479 | 34% | 21,750 | 34% | 21,750 | 25% | 30,375 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 7,464 | 28% | 26,500 | 27% | 27,500 | 21% | 36,250 |
| Canarsie | Jefferson St | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,453 | 38% | 19,720 | 38% | 19,720 | 28% | 26,724 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,446 | 42% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Eastern Pkwy express | Borough Hall | Nevins St | Weekday | 5:15 PM to 6:15 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 7,444 | 28% | 26,500 | 27% | 27,500 | 21% | 36,250 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,437 | 27% | 27,996 | 25% | 29,626 | 18% | 40,338 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | Weekday | 6:00 PM to 7:00 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 7,435 | 41% | 18,050 | 39% | 18,850 | 29% | 25,545 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | Weekday | 8:15 AM to 9:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,434 | 59% | 12,500 | 51% | 14,500 | 37% | 20,250 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,434 | 55% | 13,520 | 48% | 15,400 | 37% | 19,932 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,424 | 60% | 12,400 | 53% | 14,000 | 41% | 18,120 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,399 | 53% | 13,900 | 52% | 14,300 | 39% | 18,850 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,398 | 37% | 19,800 | 37% | 19,800 | 28% | 26,100 |
| Lexington Av local | 28 St | 33 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,374 | 35% | 20,900 | 35% | 20,900 | 27% | 27,550 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,361 | 53% | 13,900 | 51% | 14,300 | 39% | 18,850 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | Weekday | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,324 | 34% | 21,300 | 32% | 23,100 | 24% | 30,450 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | Weekday | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,319 | 37% | 19,800 | 37% | 19,800 | 28% | 26,100 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,298 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,275 | 44% | 16,500 | 44% | 16,500 | 33% | 21,750 |
| Lexington Av local | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,258 | 35% | 20,900 | 35% | 20,900 | 26% | 27,550 |
| 53 St | 50 St | 7 Av | Weekday | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 7,247 | 36% | 19,900 | 36% | 20,300 | 26% | 27,510 |
| 4 Av express | 59 St | 36 St | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,224 | 58% | 12,400 | 52% | 14,000 | 40% | 18,120 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,207 | 36% | 19,800 | 36% | 19,800 | 28% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,204 | 44% | 16,500 | 44% | 16,500 | 33% | 21,750 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | Weekday | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 7,196 | 43% | 16,560 | 34% | 20,880 | 25% | 28,296 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | Weekday | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,164 | 43% | 16,500 | 43% | 16,500 | 33% | 21,750 |
| Brighton express | Church Av | Prospect Park | Weekday | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,147 | 57% | 12,500 | 49% | 14,500 | 35% | 20,250 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | Weekday | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,139 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| Culver local | Bergen St | Carroll St | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 7,136 | 42% | 17,100 | 35% | 20,300 | 26% | 27,750 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,125 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| 8 Av local | 23 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,124 | 26% | 27,187 | 24% | 29,488 | 18% | 40,183 |
| Broadway-7 Av local | 72 St | 79 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,122 | 43% | 16,500 | 43% | 16,500 | 33% | 21,750 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,122 | 85% | 8,360 | 74% | 9,680 | 56% | 12,760 |
| Broadway local | 49 St | 57 St-7 Av | Weekday | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 7,095 | 25% | 28,480 | 23% | 31,200 | 17% | 41,088 |
| Broadway-7 Av local | 79 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,080 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | Weekday | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,064 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| 8 Av local | 14 St | 23 St | Weekday | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 7,063 | 27% | 26,146 | 25% | 28,176 | 18% | 38,373 |
| Culver local | 7 Av | 4 Av-9 St | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,059 | 34% | 20,800 | 30% | 23,200 | 22% | 31,680 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | Weekday | 5:30 AM to 6:30 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,053 | 99% | 7,150 | 45% | 15,730 | 34% | 20,735 |
| Lexington Av local | 103 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,043 | 32% | 22,000 | 32% | 22,000 | 24% | 29,000 |
| Broadway local | 28 St | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,036 | 111% | 6,350 | 49% | 14,250 | 37% | 18,885 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,995 | 35% | 19,800 | 35% | 19,800 | 27% | 26,100 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 6,987 | 33% | 21,180 | 28% | 24,940 | 21% | 33,798 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | Weekday | 4:45 PM to 5:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,981 | 32% | 21,750 | 32% | 21,750 | 23% | 30,375 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,969 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| Broadway local | 14 St-Union Sq | 23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,945 | 109% | 6,350 | 49% | 14,250 | 37% | 18,885 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | Weekday | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,929 | 32% | 21,400 | 30% | 23,100 | 23% | 30,450 |
| Lexington Av local | 23 St-Baruch College | 28 St | Weekday | 8:15 AM to 9:15 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,919 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | Saturday | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,918 | 84% | 8,250 | 38% | 18,150 | 29% | 23,925 |
| Nostrand Av | Sterling St | President St | Weekday | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,905 | 37% | 18,800 | 33% | 20,900 | 25% | 27,550 |
| 8 Av express | W 4 St-Wash Sq | Canal St | Weekday | 5:15 PM to 6:15 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 6,904 | 35% | 19,900 | 34% | 20,300 | 24% | 28,350 |
| Eastern Pkwy local | Hoyt St | Borough Hall | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,902 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| 8 Av express | 168 St | 145 St | Weekday | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,901 | 55% | 12,500 | 48% | 14,500 | 34% | 20,250 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,885 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,861 | 35% | 19,800 | 35% | 19,800 | 26% | 26,100 |
| Astoria | 36 Av | Broadway | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,830 | 35% | 19,280 | 35% | 19,600 | 27% | 25,368 |
| Eastern Pkwy local | Atlantic Av | Nevins St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,790 | 39% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,779 | 62% | 10,850 | 52% | 13,050 | 37% | 18,225 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 6,775 | 60% | 11,300 | 56% | 12,100 | 42% | 15,950 |
| Broadway-7 Av local | 79 St | 86 St | Weekday | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,765 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | Weekday | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,758 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| 8 Av local | 34 St-Penn Station | 23 St | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,755 | 24% | 27,996 | 23% | 29,626 | 17% | 40,338 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,751 | 41% | 16,500 | 36% | 18,700 | 27% | 24,650 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | Saturday | 3:45 PM to 4:45 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,710 | 95% | 7,070 | 43% | 15,650 | 32% | 20,697 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,692 | 54% | 12,500 | 46% | 14,500 | 34% | 19,650 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,687 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,660 | 40% | 16,500 | 40% | 16,500 | 31% | 21,750 |
| Queens Blvd local | Steinway St | 36 St | Weekday | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 6,633 | 29% | 22,500 | 25% | 26,100 | 19% | 35,370 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,616 | 55% | 11,960 | 47% | 14,000 | 37% | 18,120 |
| SAS Phase 1 | 86 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,577 | 49% | 13,520 | 43% | 15,400 | 33% | 19,932 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,576 | 37% | 17,600 | 37% | 17,600 | 28% | 23,200 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,520 | 60% | 10,850 | 50% | 13,050 | 36% | 18,225 |
| 8 Av express | 125 St | 145 St | Weekday | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,498 | 52% | 12,500 | 45% | 14,500 | 32% | 20,250 |
| Fulton St express | Euclid Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,475 | 30% | 21,750 | 30% | 21,750 | 21% | 30,375 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 6,448 | 33% | 19,720 | 33% | 19,720 | 24% | 26,724 |
| Lexington Av local | 110 St | 103 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,439 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| Culver local | Jay St-MetroTech | Bergen St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,434 | 45% | 14,350 | 40% | 15,950 | 30% | 21,615 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,431 | 32% | 20,000 | 29% | 22,000 | 22% | 29,000 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | Weekday | 7:45 AM to 8:45 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 6,430 | 30% | 21,750 | 30% | 21,750 | 22% | 29,475 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,420 | 36% | 17,600 | 32% | 19,800 | 25% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,418 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Astoria | 30 Av | Broadway | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,415 | 31% | 21,000 | 31% | 21,000 | 24% | 27,180 |
| Jerome Av local | 170 St | 167 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,375 | 46% | 13,900 | 45% | 14,300 | 34% | 18,850 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,359 | 32% | 20,100 | 29% | 22,000 | 22% | 29,000 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 6,313 | 63% | 10,000 | 57% | 11,000 | 44% | 14,500 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | Weekday | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,312 | 69% | 9,200 | 54% | 11,600 | 39% | 16,200 |
| Lexington Av local | 77 St | 86 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,307 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Broadway-7 Av local | 86 St | 79 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,304 | 32% | 19,800 | 32% | 19,800 | 24% | 26,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,288 | 27% | 23,200 | 27% | 23,200 | 19% | 32,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,275 | 41% | 15,200 | 41% | 15,400 | 31% | 20,300 |
| 8 Av express | W 4 St-Wash Sq | 14 St | Weekday | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,267 | 27% | 23,200 | 27% | 23,200 | 19% | 32,400 |
| 4 Av local | Union St | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,266 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| Brighton express | Newkirk Plaza | Church Av | Weekday | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,243 | 50% | 12,500 | 43% | 14,500 | 31% | 20,250 |
| White Plains Rd local | Jackson Av | Prospect Av | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,231 | 44% | 14,100 | 38% | 16,500 | 29% | 21,750 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,196 | 26% | 24,200 | 26% | 24,200 | 19% | 31,900 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,189 | 40% | 15,337 | 32% | 19,338 | 23% | 26,848 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | Weekday | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,184 | 28% | 21,750 | 28% | 21,750 | 21% | 29,475 |
| Queens Blvd local | 36 St | Steinway St | Saturday | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 6,170 | 102% | 6,050 | 39% | 15,950 | 29% | 21,615 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,168 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Broadway-7 Av local | 28 St | 23 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,164 | 31% | 19,800 | 31% | 19,800 | 24% | 26,100 |
| Nostrand Av | Winthrop St | Sterling St | Weekday | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,159 | 33% | 18,800 | 29% | 20,900 | 22% | 27,550 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,145 | 51% | 12,100 | 43% | 14,300 | 33% | 18,850 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,143 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Weekday | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,128 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,126 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Culver local | Smith-9 Sts | 4 Av-9 St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,120 | 32% | 18,950 | 28% | 21,750 | 21% | 29,715 |
| Eastern Pkwy local | Borough Hall | Hoyt St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,115 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Culver local | Carroll St | Smith-9 Sts | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,102 | 33% | 18,375 | 29% | 21,025 | 21% | 28,702 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,102 | 35% | 17,600 | 35% | 17,600 | 26% | 23,200 |
| Lexington Av local | 116 St | 110 St | Weekday | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,091 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| Flushing local | 61 St-Woodside | 69 St | Saturday | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,087 | 74% | 8,250 | 34% | 18,150 | 25% | 23,925 |
| Flushing local | 69 St | 74 St-Broadway | Saturday | 5:00 PM to 6:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 6,087 | 74% | 8,250 | 34% | 18,150 | 25% | 23,925 |
| Lexington Av local | 86 St | 96 St | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,071 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | Weekday | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,066 | 40% | 15,290 | 39% | 15,730 | 29% | 20,735 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | Weekday | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 6,050 | 30% | 19,900 | 30% | 20,300 | 22% | 27,510 |
| 8 Av local | 23 St | 14 St | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,027 | 22% | 27,996 | 20% | 29,626 | 15% | 40,338 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | Weekday | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 6,023 | 31% | 19,530 | 26% | 23,490 | 19% | 31,833 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,020 | 30% | 20,000 | 27% | 22,000 | 21% | 29,000 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,010 | 48% | 12,400 | 43% | 14,000 | 33% | 18,120 |
| Nostrand Av | President St | Sterling St | Weekday | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 5,979 | 28% | 21,300 | 26% | 23,100 | 20% | 30,450 |
| Queens Blvd local | Steinway St | 46 St | Saturday | 10:00 PM to 11:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,978 | 99% | 6,050 | 37% | 15,950 | 28% | 21,615 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,941 | 25% | 24,200 | 25% | 24,200 | 19% | 31,900 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,938 | 48% | 12,500 | 41% | 14,500 | 30% | 19,650 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | Saturday | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,923 | 118% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| Queens Blvd local | 46 St | Steinway St | Weekday | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 5,920 | 28% | 20,850 | 24% | 24,650 | 18% | 33,405 |
| Eastern Pkwy local | Bergen St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,910 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| White Plains Rd local | Prospect Av | Intervale Av | Weekday | 3:15 PM to 4:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,879 | 73% | 8,000 | 33% | 17,600 | 25% | 23,200 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,870 | 42% | 13,900 | 41% | 14,300 | 31% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | Weekday | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,857 | 33% | 17,600 | 33% | 17,600 | 25% | 23,200 |
| Lexington Av local | 125 St | 116 St | Weekday | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,849 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,839 | 36% | 16,200 | 34% | 17,400 | 25% | 23,580 |
| Jerome Av local | Mt Eden Av | 170 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,836 | 42% | 13,900 | 41% | 14,300 | 31% | 18,850 |
| Queens Blvd local | 46 St | Northern Blvd | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,830 | 106% | 5,500 | 40% | 14,500 | 30% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,814 | 35% | 16,500 | 35% | 16,500 | 27% | 21,750 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,802 | 51% | 11,300 | 48% | 12,100 | 36% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,771 | 53% | 10,840 | 46% | 12,600 | 35% | 16,308 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Weekday | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,723 | 40% | 14,296 | 32% | 18,026 | 23% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Broadway local | Prince St | 8 St-NYU | Saturday | 5:30 PM to 6:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 5,718 | 81% | 7,070 | 37% | 15,650 | 28% | 20,697 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 5,716 | 32% | 18,050 | 30% | 18,850 | 22% | 25,545 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,707 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| Queens Blvd local | Northern Blvd | 65 St | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,707 | 104% | 5,500 | 39% | 14,500 | 29% | 19,650 |
| 8 Av local | 81 St | 72 St | Weekday | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,705 | 37% | 15,337 | 29% | 19,338 | 21% | 26,848 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | Weekday | 3:30 PM to 4:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,684 | 50% | 11,300 | 47% | 12,100 | 36% | 15,950 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 5,682 | 28% | 20,000 | 26% | 22,000 | 20% | 29,000 |
| Fulton St express | Broadway Junction | Euclid Av | Weekday | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,656 | 24% | 23,200 | 24% | 23,200 | 17% | 32,400 |
| Lexington Av local | 96 St | 103 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,653 | 27% | 20,900 | 27% | 20,900 | 21% | 27,550 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,647 | 89% | 6,350 | 40% | 14,250 | 30% | 18,885 |
| Flushing express | Junction Blvd | Mets-Willets Point | Weekday | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 5,640 | 37% | 15,290 | 36% | 15,730 | 27% | 20,735 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,635 | 32% | 17,600 | 28% | 19,800 | 22% | 26,100 |
| 8 Av local | W 4 St-Wash Sq | 14 St | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 5,621 | 23% | 24,296 | 21% | 26,726 | 15% | 36,408 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,611 | 102% | 5,500 | 39% | 14,500 | 29% | 19,650 |
| 8 Av local | Spring St | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 5,563 | 21% | 26,146 | 20% | 28,176 | 14% | 38,373 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,555 | 45% | 12,400 | 40% | 14,000 | 31% | 18,120 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | Weekday | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,535 | 24% | 23,200 | 24% | 23,200 | 17% | 32,400 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,507 | 34% | 16,200 | 32% | 17,400 | 23% | 23,580 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,507 | 63% | 8,680 | 53% | 10,440 | 39% | 14,148 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | Weekday | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,498 | 29% | 18,700 | 29% | 18,700 | 22% | 24,650 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | Weekday | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,494 | 28% | 19,900 | 27% | 20,300 | 20% | 27,510 |
| 8 Av express | 145 St | 168 St | Weekday | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,489 | 51% | 10,850 | 42% | 13,050 | 30% | 18,225 |
| Jerome Av local | 176 St | Mt Eden Av | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,478 | 39% | 13,900 | 38% | 14,300 | 29% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,477 | 31% | 17,600 | 31% | 17,600 | 24% | 23,200 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | Weekday | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 5,462 | 28% | 19,720 | 28% | 19,720 | 20% | 26,724 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | Weekday | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,459 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Broadway-7 Av local | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,455 | 28% | 19,800 | 28% | 19,800 | 21% | 26,100 |
| Brighton express | Prospect Park | Church Av | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,453 | 50% | 10,850 | 42% | 13,050 | 30% | 18,225 |
| 4 Av local | Atlantic Av | Union St | Weekday | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,440 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| White Plains Rd local | Intervale Av | Simpson St | Weekday | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,415 | 42% | 13,000 | 35% | 15,400 | 27% | 20,300 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,415 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 8 Av local | W 4 St-Wash Sq | Spring St | Weekday | 8:15 AM to 9:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,411 | 19% | 27,996 | 18% | 29,626 | 13% | 40,338 |
| 4 Av express | 36 St | 59 St | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,405 | 58% | 9,280 | 48% | 11,200 | 37% | 14,496 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,399 | 44% | 12,400 | 39% | 14,000 | 30% | 18,120 |
| Broadway-7 Av local | 23 St | 18 St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,397 | 27% | 19,800 | 27% | 19,800 | 21% | 26,100 |
| Lexington Av local | 103 St | 110 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,381 | 26% | 20,900 | 26% | 20,900 | 20% | 27,550 |
| 4 Av local | 4 Av-9 St | Union St | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,377 | 43% | 12,500 | 37% | 14,500 | 27% | 19,650 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 5,371 | 17% | 31,460 | 17% | 31,460 | 13% | 41,470 |
| Broadway-7 Av local | 23 St | 28 St | Weekday | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,370 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Lexington Av local | Bleecker St | Astor Pl | Saturday | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,359 | 107% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Broadway-7 Av local | 86 St | 96 St | Weekday | 3:45 PM to 4:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,345 | 42% | 12,600 | 40% | 13,200 | 31% | 17,400 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,341 | 43% | 12,500 | 37% | 14,500 | 27% | 19,650 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,340 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| Flushing express | Mets-Willets Point | Junction Blvd | Weekday | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 5,337 | 32% | 16,720 | 32% | 16,940 | 24% | 22,330 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | Weekday | 7:30 AM to 8:30 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,337 | 43% | 12,400 | 38% | 14,000 | 29% | 18,120 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,334 | 43% | 12,400 | 38% | 14,000 | 29% | 18,120 |
| Culver local | 15 St-Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,311 | 28% | 18,950 | 24% | 21,750 | 18% | 29,715 |
| Nostrand Av | Church Av | Winthrop St | Weekday | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 5,286 | 30% | 17,600 | 27% | 19,800 | 20% | 26,100 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,272 | 192% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| 4 Av local | Prospect Av | 4 Av-9 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 5,262 | 44% | 11,970 | 36% | 14,450 | 27% | 19,497 |
| Astoria | Broadway | 30 Av | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 5,240 | 27% | 19,280 | 27% | 19,600 | 21% | 25,368 |
| Sea Beach | 8 Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 5,228 | 37% | 14,120 | 34% | 15,400 | 26% | 19,932 |
| 8 Av local | 86 St | 81 St | Weekday | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,227 | 37% | 14,296 | 29% | 18,026 | 21% | 25,038 |
| Jerome Av local | 167 St | 170 St | Weekday | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,212 | 46% | 11,300 | 43% | 12,100 | 33% | 15,950 |
| Brighton local | Church Av | Parkside Av | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,212 | 42% | 12,400 | 37% | 14,000 | 29% | 18,120 |
| Eastern Pkwy local | Nevins St | Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,207 | 30% | 17,600 | 26% | 19,800 | 20% | 26,100 |
| Queens Blvd local | Northern Blvd | 46 St | Weekday | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 5,205 | 25% | 20,850 | 21% | 24,650 | 16% | 33,405 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 5,192 | 52% | 10,000 | 45% | 11,600 | 33% | 15,720 |
| 4 Av local | 45 St | 36 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,186 | 41% | 12,500 | 36% | 14,500 | 26% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,166 | 41% | 12,500 | 36% | 14,500 | 26% | 19,650 |
| Flushing local | 103 St-Corona Plaza | 111 St | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,136 | 61% | 8,360 | 53% | 9,680 | 40% | 12,760 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,121 | 28% | 18,050 | 27% | 18,850 | 20% | 25,545 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,117 | 34% | 15,200 | 33% | 15,400 | 25% | 20,300 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,093 | 71% | 7,200 | 36% | 14,000 | 28% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,086 | 31% | 16,500 | 31% | 16,500 | 23% | 21,750 |
| SAS Phase 1 | 72 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,084 | 43% | 11,960 | 36% | 14,000 | 28% | 18,120 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,079 | 45% | 11,300 | 42% | 12,100 | 32% | 15,950 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,073 | 25% | 20,000 | 23% | 22,000 | 17% | 29,000 |
| White Plains Rd local | Freeman St | 174 St | Weekday | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,065 | 36% | 14,100 | 31% | 16,500 | 23% | 21,750 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | Weekday | 8:15 AM to 9:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 5,061 | 15% | 32,670 | 15% | 32,670 | 12% | 43,065 |
| Nostrand Av | Sterling St | Winthrop St | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 5,058 | 25% | 20,000 | 23% | 22,000 | 17% | 29,000 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | Weekday | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,058 | 33% | 15,200 | 33% | 15,400 | 25% | 20,300 |
| Culver local | 4 Av-9 St | 7 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,048 | 30% | 17,100 | 25% | 20,300 | 18% | 27,750 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,031 | 41% | 12,400 | 36% | 14,000 | 28% | 18,120 |
| White Plains Rd local | Simpson St | Freeman St | Weekday | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,022 | 39% | 13,000 | 33% | 15,400 | 25% | 20,300 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,988 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Brighton express | Kings Hwy | Newkirk Plaza | Weekday | 7:15 AM to 8:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,969 | 46% | 10,850 | 38% | 13,050 | 27% | 18,225 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Weekday | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,953 | 62% | 8,000 | 28% | 17,600 | 21% | 23,200 |
| Broadway local | 8 St-NYU | Prince St | Saturday | 3:30 PM to 4:30 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 4,949 | 70% | 7,070 | 32% | 15,650 | 24% | 20,697 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,941 | 40% | 12,500 | 34% | 14,500 | 24% | 20,250 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,930 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,914 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| Broadway-7 Av local | 18 St | 14 St | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,914 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | Weekday | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 4,900 | 22% | 22,500 | 19% | 26,100 | 14% | 35,370 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,891 | 28% | 17,600 | 25% | 19,800 | 19% | 26,100 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Saturday | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,889 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Jamaica local | Kosciuszko St | Myrtle Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,873 | 38% | 12,960 | 35% | 13,920 | 26% | 18,864 |
| Lexington Av local | Astor Pl | Bleecker St | Weekday | 5:00 PM to 6:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 4,871 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,870 | 45% | 10,840 | 39% | 12,600 | 30% | 16,308 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,867 | 39% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| 8 Av local | 14 St | W 4 St-Wash Sq | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,833 | 17% | 27,996 | 16% | 29,626 | 12% | 40,338 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,826 | 24% | 19,900 | 24% | 20,300 | 17% | 28,350 |
| Lexington Av local | 110 St | 116 St | Weekday | 5:00 PM to 6:00 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 4,818 | 23% | 20,900 | 23% | 20,900 | 17% | 27,550 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,817 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | Weekday | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,816 | 44% | 10,840 | 38% | 12,600 | 30% | 16,308 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,812 | 55% | 8,680 | 46% | 10,440 | 34% | 14,148 |
| Jerome Av local | Burnside Av | 176 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,811 | 35% | 13,900 | 34% | 14,300 | 26% | 18,850 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | Weekday | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 4,793 | 24% | 19,900 | 24% | 20,300 | 17% | 27,510 |
| Brighton express | Church Av | Newkirk Plaza | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,792 | 44% | 10,850 | 37% | 13,050 | 26% | 18,225 |
| Queens Blvd local | 65 St | Northern Blvd | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,769 | 23% | 21,180 | 19% | 24,940 | 14% | 33,798 |
| 4 Av local | Union St | 4 Av-9 St | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,767 | 44% | 10,850 | 37% | 13,050 | 27% | 17,685 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,748 | 38% | 12,500 | 33% | 14,500 | 23% | 20,250 |
| Eastern Pkwy local | Atlantic Av | Bergen St | Weekday | 5:30 PM to 6:30 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 4,742 | 25% | 18,900 | 23% | 20,900 | 17% | 27,550 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,725 | 62% | 7,600 | 54% | 8,800 | 41% | 11,600 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,723 | 38% | 12,540 | 38% | 12,540 | 29% | 16,530 |
| Broadway-7 Av local | 18 St | 23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,713 | 29% | 16,500 | 29% | 16,500 | 22% | 21,750 |
| Broadway-7 Av local | Houston St | Canal St | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,709 | 24% | 19,800 | 24% | 19,800 | 18% | 26,100 |
| Jamaica local | Lorimer St | Hewes St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,692 | 54% | 8,680 | 45% | 10,440 | 33% | 14,148 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,692 | 27% | 17,600 | 27% | 17,600 | 20% | 23,200 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,692 | 26% | 18,050 | 25% | 18,850 | 18% | 25,545 |
| 4 Av local | 25 St | Prospect Av | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,672 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 4,652 | 33% | 14,100 | 28% | 16,500 | 21% | 21,750 |
| 8 Av local | 72 St | 81 St | Weekday | 5:30 PM to 6:30 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,639 | 35% | 13,146 | 28% | 16,576 | 20% | 23,013 |
| Jamaica local | Myrtle Av | Flushing Av | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,639 | 53% | 8,680 | 44% | 10,440 | 33% | 14,148 |
| Canarsie | 8 Av | 6 Av | Weekday | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,611 | 23% | 19,720 | 23% | 19,720 | 17% | 26,724 |
| Canarsie | Wilson Av | Halsey St | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,598 | 25% | 18,560 | 25% | 18,560 | 18% | 25,152 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | Weekday | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,595 | 23% | 19,900 | 23% | 20,300 | 16% | 28,350 |
| Jerome Av local | 170 St | Mt Eden Av | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,590 | 41% | 11,300 | 38% | 12,100 | 29% | 15,950 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,576 | 40% | 11,480 | 36% | 12,760 | 26% | 17,292 |
| Jamaica local | Flushing Av | Lorimer St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,555 | 52% | 8,680 | 44% | 10,440 | 32% | 14,148 |
| Lexington Av local | 116 St | 125 St | Weekday | 4:30 PM to 5:30 PM | 9 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 17.0 | 4,544 | 24% | 18,700 | 24% | 18,700 | 18% | 24,650 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,532 | 25% | 18,050 | 24% | 18,850 | 18% | 25,545 |
| 8 Av local | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,530 | 32% | 14,296 | 25% | 18,026 | 18% | 25,038 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,518 | 39% | 11,480 | 35% | 12,760 | 26% | 17,292 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | Weekday | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,518 | 21% | 21,180 | 18% | 24,940 | 13% | 33,798 |
| 4 Av local | 36 St | 45 St | Weekday | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,502 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,491 | 23% | 19,720 | 23% | 19,720 | 17% | 26,724 |
| Brighton local | Parkside Av | Church Av | Weekday | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,459 | 62% | 7,200 | 32% | 14,000 | 25% | 18,120 |
| 4 Av local | 4 Av-9 St | Prospect Av | Weekday | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,457 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,445 | 23% | 18,950 | 20% | 21,750 | 15% | 29,715 |
| Canarsie | 6 Av | 8 Av | Weekday | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 4,434 | 18% | 24,360 | 18% | 24,360 | 13% | 33,012 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 7:15 AM to 8:15 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,426 | 34% | 13,100 | 31% | 14,300 | 23% | 18,850 |
| 4 Av local | 36 St | 25 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,419 | 37% | 11,970 | 31% | 14,450 | 23% | 19,497 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,414 | 38% | 11,480 | 35% | 12,760 | 26% | 17,292 |
| White Plains Rd local | Simpson St | Intervale Av | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,413 | 29% | 15,300 | 25% | 17,600 | 19% | 23,200 |
| White Plains Rd local | Prospect Av | Jackson Av | Weekday | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,413 | 36% | 12,400 | 31% | 14,300 | 23% | 18,850 |
| Broadway-7 Av local | 14 St | 18 St | Weekday | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,410 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,400 | 25% | 17,600 | 22% | 19,800 | 17% | 26,100 |
| Jerome Av local | Mt Eden Av | 176 St | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,394 | 44% | 10,000 | 40% | 11,000 | 30% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,390 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,373 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | Weekday | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,372 | 29% | 15,200 | 28% | 15,400 | 22% | 20,300 |
| 8 Av local | Canal St | Spring St | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,361 | 18% | 24,296 | 16% | 26,726 | 12% | 36,408 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,355 | 31% | 13,900 | 30% | 14,300 | 23% | 18,850 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | Weekday | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,353 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | Weekday | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,345 | 40% | 10,840 | 34% | 12,600 | 27% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,338 | 35% | 12,400 | 31% | 14,000 | 24% | 18,120 |
| Nassau St | Bowery | Canal St | Weekday | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,336 | 33% | 12,960 | 31% | 13,920 | 23% | 18,864 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,303 | 43% | 10,000 | 37% | 11,600 | 27% | 15,720 |
| Pelham express | Parkchester | Hunts Point Av | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,298 | 38% | 11,300 | 36% | 12,100 | 27% | 15,950 |
| Nostrand Av | Winthrop St | Church Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 4,291 | 21% | 20,000 | 20% | 22,000 | 15% | 29,000 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | Weekday | 7:00 AM to 8:00 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,278 | 20% | 21,750 | 20% | 21,750 | 14% | 30,375 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,274 | 39% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,265 | 22% | 19,800 | 22% | 19,800 | 16% | 26,100 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,265 | 34% | 12,500 | 29% | 14,500 | 22% | 19,650 |
| Jamaica local | Gates Av | Kosciuszko St | Weekday | 7:45 AM to 8:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,262 | 33% | 12,960 | 31% | 13,920 | 23% | 18,864 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,256 | 34% | 12,400 | 30% | 14,000 | 23% | 18,120 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,246 | 37% | 11,480 | 33% | 12,760 | 25% | 17,292 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,233 | 39% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| 4 Av local | Prospect Av | 25 St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,224 | 34% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,223 | 21% | 19,720 | 21% | 19,720 | 16% | 26,724 |
| Astoria | Astoria Blvd | 30 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,217 | 20% | 21,000 | 20% | 21,000 | 16% | 27,180 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,204 | 91% | 4,600 | 72% | 5,800 | 52% | 8,100 |
| 4 Av local | 53 St | 45 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,199 | 35% | 11,970 | 29% | 14,450 | 22% | 19,497 |
| Brighton express | Newkirk Plaza | Kings Hwy | Weekday | 5:45 PM to 6:45 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 4,182 | 33% | 12,500 | 29% | 14,500 | 21% | 20,250 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,179 | 33% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,177 | 19% | 21,750 | 19% | 21,750 | 14% | 30,375 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,173 | 24% | 17,600 | 21% | 19,800 | 16% | 26,100 |
| 8 Av express | 145 St | 125 St | Weekday | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,165 | 38% | 10,840 | 33% | 12,600 | 26% | 16,308 |
| Jerome Av local | 183 St | Burnside Av | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,156 | 30% | 13,900 | 29% | 14,300 | 22% | 18,850 |
| 8 Av local | 81 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,144 | 32% | 13,146 | 25% | 16,576 | 18% | 23,013 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,136 | 37% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| Nostrand Av | Beverly Rd | Church Av | Weekday | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 4,134 | 22% | 18,800 | 20% | 20,900 | 15% | 27,550 |
| Flushing local | 111 St | 103 St-Corona Plaza | Saturday | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,133 | 94% | 4,400 | 43% | 9,680 | 32% | 12,760 |
| 8 Av local | 103 St | 96 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,127 | 29% | 14,296 | 23% | 18,026 | 16% | 25,038 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,113 | 56% | 7,287 | 45% | 9,188 | 32% | 12,673 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,103 | 23% | 17,600 | 23% | 17,600 | 18% | 23,200 |
| White Plains Rd local | Intervale Av | Prospect Av | Weekday | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,102 | 33% | 12,400 | 29% | 14,300 | 22% | 18,850 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | Weekday | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 4,096 | 21% | 19,530 | 17% | 23,490 | 13% | 31,833 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,085 | 41% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,073 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| Brighton local | Beverley Rd | Church Av | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,061 | 37% | 10,840 | 32% | 12,600 | 25% | 16,308 |
| Broadway-7 Av local | Canal St | Franklin St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,059 | 20% | 19,800 | 20% | 19,800 | 16% | 26,100 |
| Flushing local | 111 St | Mets-Willets Point | Saturday | 5:30 PM to 6:30 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 4,036 | 49% | 8,250 | 22% | 18,150 | 17% | 23,925 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | Weekday | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,025 | 31% | 13,000 | 26% | 15,400 | 20% | 20,300 |
| Jerome Av local | 176 St | Burnside Av | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,021 | 40% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,009 | 35% | 11,480 | 31% | 12,760 | 23% | 17,292 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,006 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| 4 Av local | 25 St | 36 St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,004 | 32% | 12,500 | 28% | 14,500 | 20% | 19,650 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,994 | 55% | 7,287 | 43% | 9,188 | 32% | 12,673 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | Weekday | 5:45 PM to 6:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,969 | 37% | 10,840 | 32% | 12,600 | 24% | 16,308 |
| Queens Blvd local | Sutphin Blvd | Briarwood | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,959 | 22% | 18,050 | 21% | 18,850 | 15% | 25,545 |
| Culver local | 7 Av | 15 St-Prospect Park | Weekday | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,949 | 21% | 18,375 | 19% | 21,025 | 14% | 28,702 |
| Queens Blvd local | Briarwood | Sutphin Blvd | Weekday | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,945 | 22% | 18,050 | 21% | 18,850 | 15% | 25,545 |
| Culver local | Church Av | Fort Hamilton Pkwy | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,919 | 19% | 20,800 | 17% | 23,200 | 12% | 31,680 |
| Crosstown | Greenpoint Av | Nassau Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,907 | 85% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,902 | 28% | 13,900 | 27% | 14,300 | 21% | 18,850 |
| Crosstown | Clinton-Washington Avs | Classon Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,901 | 85% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| White Plains Rd local | Bronx Park East | E 180 St | Weekday | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,891 | 22% | 18,000 | 20% | 19,800 | 15% | 26,100 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,880 | 34% | 11,300 | 32% | 12,100 | 24% | 15,950 |
| Concourse local | 145 St | 155 St | Weekday | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,879 | 61% | 6,350 | 27% | 14,250 | 20% | 19,185 |
| Broadway-7 Av local | Canal St | Houston St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,877 | 23% | 16,500 | 23% | 16,500 | 18% | 21,750 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | Weekday | 6:15 PM to 7:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,852 | 43% | 9,000 | 19% | 19,800 | 15% | 26,100 |
| Brighton local | Cortelyou Rd | Beverley Rd | Weekday | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,850 | 31% | 12,400 | 28% | 14,000 | 21% | 18,120 |
| Crosstown | Greenpoint Av | 21 St | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,841 | 83% | 4,600 | 66% | 5,800 | 47% | 8,100 |
| Crosstown | Fulton St | Clinton-Washington Avs | Weekday | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,832 | 83% | 4,600 | 66% | 5,800 | 47% | 8,100 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | Weekday | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,831 | 35% | 10,850 | 29% | 13,050 | 21% | 18,225 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Weekday | 6:45 PM to 7:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 2 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 3,813 | 56% | 6,860 | 27% | 14,100 | 21% | 18,546 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,809 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| 8 Av local | 110 St | 103 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,802 | 27% | 14,296 | 21% | 18,026 | 15% | 25,038 |
| 8 Av local | Spring St | Canal St | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,799 | 69% | 5,500 | 26% | 14,500 | 19% | 19,950 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | Weekday | 5:45 PM to 6:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,792 | 17% | 21,750 | 17% | 21,750 | 12% | 30,375 |
| Crosstown | Nassau Av | Metropolitan Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,787 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| Crosstown | Clinton-Washington Avs | Fulton St | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,784 | 70% | 5,425 | 58% | 6,525 | 42% | 9,112 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,774 | 33% | 11,480 | 30% | 12,760 | 22% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,772 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,770 | 41% | 9,280 | 34% | 11,200 | 26% | 14,496 |
| Crosstown | Court Sq | 21 St | Weekday | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,751 | 82% | 4,600 | 65% | 5,800 | 46% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | Weekday | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,741 | 30% | 12,400 | 27% | 14,000 | 21% | 18,120 |
| Brighton local | Church Av | Beverley Rd | Weekday | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,733 | 52% | 7,200 | 27% | 14,000 | 21% | 18,120 |
| Crosstown | 21 St | Court Sq | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,732 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Weekday | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,728 | 51% | 7,287 | 41% | 9,188 | 29% | 12,673 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,723 | 21% | 17,800 | 19% | 19,800 | 14% | 26,100 |
| White Plains Rd local | Freeman St | Simpson St | Weekday | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,713 | 26% | 14,100 | 23% | 16,500 | 17% | 21,750 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,706 | 37% | 10,000 | 32% | 11,600 | 24% | 15,720 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | Weekday | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,703 | 34% | 10,840 | 29% | 12,600 | 23% | 16,308 |
| 8 Av local | 86 St | 96 St | Weekday | 5:15 PM to 6:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,697 | 26% | 14,187 | 21% | 17,888 | 15% | 24,823 |
| Flushing local | Mets-Willets Point | 111 St | Saturday | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,697 | 84% | 4,400 | 38% | 9,680 | 29% | 12,760 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,695 | 36% | 10,300 | 31% | 12,100 | 23% | 15,950 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,671 | 80% | 4,600 | 63% | 5,800 | 45% | 8,100 |
| Crosstown | Metropolitan Av | Nassau Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,668 | 80% | 4,600 | 63% | 5,800 | 45% | 8,100 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,666 | 34% | 10,840 | 29% | 12,600 | 22% | 16,308 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | Saturday | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![3](/src/mta_od_data/bullets/3.svg) | 14.0 | 3,663 | 52% | 7,000 | 24% | 15,400 | 18% | 20,300 |
| Canarsie | Halsey St | Wilson Av | Weekday | 4:30 PM to 5:30 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,660 | 20% | 18,560 | 20% | 18,560 | 15% | 25,152 |
| 4 Av local | 45 St | 53 St | Weekday | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,659 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| Sea Beach | 18 Av | New Utrecht Av | Weekday | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,653 | 29% | 12,400 | 26% | 14,000 | 20% | 18,120 |
| Lexington Av local | Spring St | Bleecker St | Saturday | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,635 | 73% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| Canarsie | Atlantic Av | Broadway Junction | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,633 | 18% | 19,720 | 18% | 19,720 | 14% | 26,724 |
| Crosstown | Broadway | Metropolitan Av | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,629 | 79% | 4,600 | 63% | 5,800 | 45% | 8,100 |
| 4 Av local | 59 St | 53 St | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,614 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| 8 Av local | 50 St | 59 St-Columbus Circle | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,609 | 145% | 2,489 | 55% | 6,563 | 40% | 9,052 |
| Pelham express | Hunts Point Av | Parkchester | Weekday | 4:45 PM to 5:45 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 3,597 | 41% | 8,800 | 36% | 9,900 | 28% | 13,050 |
| Jerome Av local | Fordham Rd | 183 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,594 | 26% | 13,900 | 25% | 14,300 | 19% | 18,850 |
| Crosstown | Classon Av | Clinton-Washington Avs | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,593 | 66% | 5,425 | 55% | 6,525 | 39% | 9,112 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,592 | 20% | 18,050 | 19% | 18,850 | 14% | 25,545 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | Weekday | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,570 | 26% | 13,900 | 25% | 14,300 | 19% | 18,850 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | Weekday | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,564 | 20% | 18,050 | 19% | 18,850 | 14% | 25,545 |
| 8 Av express | 125 St | 145 St | Weekday | 3:30 PM to 4:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,562 | 38% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,543 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Jamaica local | Halsey St | Gates Av | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,536 | 31% | 11,480 | 28% | 12,760 | 20% | 17,292 |
| Crosstown | Nassau Av | Greenpoint Av | Weekday | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,535 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Jamaica local | Myrtle Av | Kosciuszko St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,525 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| White Plains Rd local | 174 St | Freeman St | Weekday | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,521 | 25% | 14,100 | 21% | 16,500 | 16% | 21,750 |
| Crosstown | Metropolitan Av | Broadway | Weekday | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,508 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Jamaica local | Marcy Av | Hewes St | Weekday | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,504 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,501 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | Weekday | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 3,501 | 40% | 8,800 | 15% | 23,200 | 11% | 31,440 |
| Jerome Av local | Burnside Av | 183 St | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,497 | 35% | 10,000 | 32% | 11,000 | 24% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,491 | 20% | 17,600 | 20% | 17,600 | 15% | 23,200 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,484 | 30% | 11,480 | 27% | 12,760 | 20% | 17,292 |
| Crosstown | Broadway | Flushing Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,473 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Nassau St | Bowery | Delancey St-Essex St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,468 | 27% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,462 | 86% | 4,025 | 68% | 5,075 | 49% | 7,088 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,460 | 86% | 4,000 | 39% | 8,800 | 30% | 11,600 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,435 | 75% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Astoria | 30 Av | Astoria Blvd | Weekday | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 3,420 | 18% | 19,280 | 17% | 19,600 | 13% | 25,368 |
| Nassau St | Canal St | Bowery | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,414 | 26% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Brighton local | Beverley Rd | Cortelyou Rd | Weekday | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,410 | 27% | 12,400 | 24% | 14,000 | 19% | 18,120 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | Weekday | 5:00 PM to 6:00 PM | 13 ![A](/src/mta_od_data/bullets/A.svg) | 13.0 | 3,405 | 19% | 18,050 | 18% | 18,850 | 13% | 26,325 |
| Queens Blvd local | Queens Plaza | 36 St | Weekday | 10:15 PM to 11:15 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 3,400 | 88% | 3,850 | 33% | 10,150 | 25% | 13,755 |
| Concourse local | 161 St-Yankee Stadium | 167 St | Weekday | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 3,395 | 47% | 7,240 | 22% | 15,600 | 16% | 20,784 |
| Sea Beach | New Utrecht Av | 18 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,392 | 31% | 10,840 | 27% | 12,600 | 21% | 16,308 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,387 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Crosstown | Flushing Av | Broadway | Weekday | 8:30 AM to 9:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,384 | 62% | 5,425 | 52% | 6,525 | 37% | 9,112 |
| Queens Blvd local | 36 St | Queens Plaza | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,384 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| 8 Av local | 59 St-Columbus Circle | 50 St | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,375 | 136% | 2,489 | 51% | 6,563 | 37% | 9,052 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | Weekday | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,360 | 17% | 19,720 | 17% | 19,720 | 13% | 26,724 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,360 | 29% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Weekday | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,356 | 39% | 8,680 | 18% | 18,400 | 14% | 24,408 |
| 8 Av local | 116 St | 110 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,354 | 23% | 14,296 | 19% | 18,026 | 13% | 25,038 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | Weekday | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,347 | 46% | 7,287 | 36% | 9,188 | 26% | 12,673 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,340 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Broadway-7 Av local | Franklin St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,334 | 17% | 19,800 | 17% | 19,800 | 13% | 26,100 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,319 | 72% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | Weekday | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,314 | 18% | 18,375 | 16% | 21,025 | 12% | 28,702 |
| Canarsie | Sutter Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,310 | 18% | 18,560 | 18% | 18,560 | 13% | 25,152 |
| 4 Av local | 53 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,309 | 26% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Jamaica local | Hewes St | Lorimer St | Weekday | 6:00 PM to 7:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,306 | 45% | 7,360 | 36% | 9,280 | 26% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,295 | 25% | 12,960 | 24% | 13,920 | 17% | 18,864 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | Weekday | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,292 | 23% | 14,100 | 20% | 16,500 | 15% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,279 | 19% | 17,600 | 19% | 17,600 | 14% | 23,200 |
| Pelham local | Cypress Av | Brook Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,278 | 82% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Concourse local | 167 St | 170 St | Weekday | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,272 | 41% | 7,960 | 19% | 17,000 | 14% | 22,596 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,269 | 81% | 4,025 | 64% | 5,075 | 46% | 7,088 |
| Culver local | Ditmas Av | Church Av | Weekday | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 3,262 | 20% | 16,200 | 19% | 17,400 | 14% | 23,580 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,259 | 28% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | Weekday | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,256 | 21% | 15,300 | 18% | 17,600 | 14% | 23,200 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | Weekday | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 3,251 | 17% | 18,800 | 16% | 20,900 | 12% | 27,550 |
| Jamaica local | Lorimer St | Flushing Av | Weekday | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,243 | 82% | 3,960 | 31% | 10,440 | 23% | 14,148 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | Weekday | 5:00 PM to 6:00 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 3,238 | 23% | 14,350 | 20% | 15,950 | 15% | 22,275 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | Weekday | 7:45 AM to 8:45 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,229 | 60% | 5,425 | 49% | 6,525 | 35% | 9,112 |
| Jamaica local | Chauncey St | Halsey St | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,228 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Broadway-7 Av local | Franklin St | Canal St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,228 | 20% | 16,500 | 20% | 16,500 | 15% | 21,750 |
| Canarsie | Livonia Av | Sutter Av | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,224 | 16% | 19,720 | 16% | 19,720 | 12% | 26,724 |
| 8 Av local | 96 St | 103 St | Weekday | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 3,223 | 21% | 15,337 | 17% | 19,338 | 12% | 26,848 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,218 | 80% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,217 | 26% | 12,500 | 22% | 14,500 | 16% | 19,650 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | Weekday | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,213 | 17% | 18,560 | 17% | 18,560 | 13% | 25,152 |
| Concourse local | 155 St | 145 St | Weekday | 4:00 PM to 5:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 3,211 | 17% | 18,890 | 14% | 22,750 | 11% | 30,483 |
| Pelham local | Longwood Av | E 149 St | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,210 | 80% | 4,000 | 36% | 8,800 | 28% | 11,600 |
| Nostrand Av | Church Av | Beverly Rd | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 3,208 | 17% | 18,800 | 15% | 20,900 | 12% | 27,550 |
| Jamaica local | Flushing Av | Myrtle Av | Weekday | 8:15 PM to 9:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) | 13.0 | 3,188 | 56% | 5,720 | 21% | 15,080 | 16% | 20,436 |
| 8 Av local | 125 St | 135 St | Weekday | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,183 | 22% | 14,296 | 18% | 18,026 | 13% | 25,038 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,166 | 18% | 17,800 | 16% | 19,800 | 12% | 26,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,160 | 25% | 12,500 | 22% | 14,500 | 16% | 19,650 |
| 8 Av local | 135 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,137 | 24% | 13,255 | 19% | 16,713 | 14% | 23,227 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | Saturday | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 3,135 | 52% | 6,050 | 20% | 15,950 | 15% | 21,615 |
| Sea Beach | 20 Av | 18 Av | Weekday | 7:00 AM to 8:00 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,128 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Pelham local | Hunts Point Av | Longwood Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,116 | 78% | 4,000 | 35% | 8,800 | 27% | 11,600 |
| Pelham local | E 149 St | E 143 St-St Mary's St | Weekday | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,116 | 78% | 4,000 | 35% | 8,800 | 27% | 11,600 |
| Nassau St | Canal St | Chambers St | Weekday | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,099 | 27% | 11,480 | 24% | 12,760 | 18% | 17,292 |
| Jerome Av local | 183 St | Fordham Rd | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,084 | 31% | 10,000 | 28% | 11,000 | 21% | 14,500 |
| Jamaica local | Broadway Junction | Chauncey St | Weekday | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,081 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | Weekday | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,078 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,077 | 67% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | Weekday | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 3,068 | 16% | 19,530 | 13% | 23,490 | 10% | 31,833 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,067 | 24% | 12,540 | 24% | 12,540 | 19% | 16,530 |
| 8 Av local | 125 St | 116 St | Weekday | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,051 | 21% | 14,296 | 17% | 18,026 | 12% | 25,038 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,026 | 29% | 10,300 | 25% | 12,100 | 19% | 15,950 |
| Concourse express | 145 St | Tremont Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,017 | 28% | 10,840 | 24% | 12,600 | 19% | 16,308 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,015 | 41% | 7,360 | 32% | 9,280 | 24% | 12,576 |
| Sea Beach | Bay Pkwy | 20 Av | Weekday | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,014 | 24% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,013 | 26% | 11,480 | 24% | 12,760 | 17% | 17,292 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,989 | 22% | 13,600 | 19% | 15,400 | 15% | 20,300 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,980 | 41% | 7,287 | 32% | 9,188 | 24% | 12,673 |
| Pelham local | Elder Av | Whitlock Av | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,975 | 66% | 4,500 | 30% | 9,900 | 23% | 13,050 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,966 | 23% | 12,960 | 21% | 13,920 | 16% | 18,864 |
| Queens Blvd local | Parsons Blvd | 169 St | Weekday | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 2,963 | 15% | 19,900 | 15% | 20,300 | 11% | 27,510 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,958 | 108% | 2,750 | 41% | 7,250 | 29% | 10,125 |
| White Plains Rd local | E 180 St | Bronx Park East | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,956 | 26% | 11,500 | 22% | 13,200 | 17% | 17,400 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | Saturday | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 2,952 | 49% | 6,050 | 19% | 15,950 | 14% | 21,615 |
| Jamaica local | Kosciuszko St | Gates Av | Weekday | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,946 | 29% | 10,000 | 25% | 11,600 | 19% | 15,720 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,941 | 27% | 10,840 | 23% | 12,600 | 18% | 16,308 |
| Sea Beach | 18 Av | 20 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,938 | 27% | 10,840 | 23% | 12,600 | 18% | 16,308 |
| 8 Av local | 103 St | 110 St | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,937 | 21% | 14,296 | 16% | 18,026 | 12% | 25,038 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 2,937 | 23% | 12,600 | 22% | 13,200 | 17% | 17,400 |
| Culver local | 18 Av | Ditmas Av | Weekday | 7:45 AM to 8:45 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,934 | 18% | 16,200 | 17% | 17,400 | 12% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,921 | 21% | 13,900 | 20% | 14,300 | 15% | 18,850 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 2,899 | 18% | 16,200 | 17% | 17,400 | 12% | 23,580 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,893 | 22% | 12,960 | 21% | 13,920 | 15% | 18,864 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | Weekday | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,882 | 23% | 12,400 | 21% | 14,000 | 16% | 18,120 |
| Queens Blvd local | 169 St | Parsons Blvd | Weekday | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 2,873 | 13% | 21,750 | 13% | 21,750 | 10% | 29,475 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | Weekday | 3:45 PM to 4:45 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,864 | 33% | 8,800 | 29% | 9,900 | 22% | 13,050 |
| Broadway local | Rector St | Whitehall St-South Ferry | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,843 | 15% | 19,220 | 12% | 22,900 | 9% | 30,522 |
| Broadway local | Rector St | Cortlandt St | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,842 | 15% | 19,220 | 12% | 22,900 | 9% | 30,522 |
| Broadway local | Whitehall St-South Ferry | Rector St | Weekday | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,839 | 14% | 20,500 | 12% | 24,300 | 9% | 32,334 |
| Fulton St local | Franklin Av | Nostrand Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,837 | 103% | 2,750 | 39% | 7,250 | 28% | 10,125 |
| Pelham local | Whitlock Av | Hunts Point Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,833 | 71% | 4,000 | 32% | 8,800 | 24% | 11,600 |
| Brighton local | Avenue H | Newkirk Plaza | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,824 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,815 | 20% | 13,900 | 20% | 14,300 | 15% | 18,850 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,814 | 17% | 16,600 | 16% | 17,600 | 12% | 23,200 |
| Broadway local | City Hall | Canal St | Weekday | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,802 | 14% | 20,130 | 12% | 24,250 | 9% | 32,181 |
| Brighton express | Sheepshead Bay | Kings Hwy | Weekday | 7:15 AM to 8:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,797 | 22% | 12,500 | 19% | 14,500 | 14% | 20,250 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,782 | 17% | 16,500 | 17% | 16,500 | 13% | 21,750 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,766 | 36% | 7,600 | 31% | 8,800 | 24% | 11,600 |
| Broadway local | Prince St | Canal St | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,760 | 14% | 19,220 | 12% | 22,900 | 9% | 30,522 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,759 | 20% | 13,900 | 19% | 14,300 | 15% | 18,850 |
| Broadway local | Cortlandt St | Rector St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,748 | 14% | 19,220 | 12% | 22,900 | 9% | 30,522 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,742 | 16% | 17,600 | 16% | 17,600 | 12% | 23,200 |
| Broadway-7 Av local | Chambers St | Franklin St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,741 | 17% | 16,500 | 17% | 16,500 | 13% | 21,750 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | Weekday | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,735 | 32% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| Brighton local | Newkirk Plaza | Avenue H | Weekday | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,726 | 22% | 12,400 | 19% | 14,000 | 15% | 18,120 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | Weekday | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,724 | 22% | 12,500 | 19% | 14,500 | 14% | 19,650 |
| Canarsie | Broadway Junction | Atlantic Av | Weekday | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,721 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Lexington Av local | Bleecker St | Spring St | Saturday | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,718 | 54% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| Broadway local | City Hall | Cortlandt St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,712 | 14% | 19,220 | 12% | 22,900 | 9% | 30,522 |
| Fulton St local | Nostrand Av | Franklin Av | Weekday | 7:15 AM to 8:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,711 | 37% | 7,287 | 30% | 9,188 | 21% | 12,673 |
| Concourse local | 167 St | 161 St-Yankee Stadium | Weekday | 9:15 AM to 10:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,710 | 34% | 7,960 | 16% | 17,000 | 12% | 22,596 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,707 | 24% | 11,480 | 21% | 12,760 | 16% | 17,292 |
| Culver local | Fort Hamilton Pkwy | Church Av | Weekday | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 2,690 | 14% | 18,950 | 12% | 21,750 | 9% | 29,715 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | Weekday | 7:45 AM to 8:45 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,690 | 31% | 8,800 | 27% | 9,900 | 21% | 13,050 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | Weekday | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,678 | 25% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,667 | 21% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Broadway local | Canal St | City Hall | Weekday | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,659 | 14% | 19,220 | 12% | 22,900 | 9% | 30,522 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,657 | 30% | 8,800 | 27% | 9,900 | 20% | 13,050 |
| Myrtle Av | Knickerbocker Av | Central Av | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,653 | 31% | 8,680 | 25% | 10,440 | 19% | 14,148 |
| Canarsie | New Lots Av | Livonia Av | Weekday | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,651 | 14% | 18,560 | 14% | 18,560 | 11% | 25,152 |
| Concourse express | Fordham Rd | Tremont Av | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,641 | 33% | 8,000 | 27% | 9,800 | 21% | 12,684 |
| Brighton local | Avenue J | Avenue H | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,631 | 21% | 12,400 | 19% | 14,000 | 15% | 18,120 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,625 | 14% | 18,800 | 13% | 20,900 | 10% | 27,550 |
| 8 Av local | Canal St | Chambers St | Weekday | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,607 | 36% | 7,287 | 28% | 9,188 | 21% | 12,673 |
| Jamaica local | Gates Av | Halsey St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,603 | 23% | 11,480 | 20% | 12,760 | 15% | 17,292 |
| Brighton local | Avenue U | Kings Hwy | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,582 | 21% | 12,400 | 18% | 14,000 | 14% | 18,120 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | Weekday | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,579 | 21% | 12,500 | 18% | 14,500 | 13% | 20,250 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,576 | 56% | 4,600 | 44% | 5,800 | 32% | 8,100 |
| Brighton local | Avenue H | Avenue J | Weekday | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,563 | 36% | 7,200 | 18% | 14,000 | 14% | 18,120 |
| Lexington Av local | Canal St | Spring St | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,557 | 51% | 5,000 | 23% | 11,000 | 18% | 14,500 |
| 8 Av local | 110 St | 116 St | Weekday | 5:45 PM to 6:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,557 | 18% | 14,296 | 14% | 18,026 | 10% | 25,038 |
| Canarsie | Atlantic Av | Sutter Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,556 | 13% | 19,720 | 13% | 19,720 | 10% | 26,724 |
| White Plains Rd local | Burke Av | Allerton Av | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,549 | 15% | 16,700 | 14% | 18,700 | 10% | 24,650 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 2,529 | 13% | 19,900 | 12% | 20,300 | 9% | 27,510 |
| Sea Beach | 20 Av | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,510 | 23% | 10,840 | 20% | 12,600 | 15% | 16,308 |
| Pelham local | Morrison Av-Soundview | Elder Av | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,503 | 56% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | Weekday | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,489 | 34% | 7,287 | 27% | 9,188 | 20% | 12,673 |
| Dyre Av | Morris Park | E 180 St | Weekday | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,485 | 38% | 6,500 | 32% | 7,700 | 24% | 10,150 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,483 | 63% | 3,960 | 24% | 10,440 | 18% | 14,148 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | Weekday | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,480 | 19% | 12,960 | 18% | 13,920 | 13% | 18,864 |
| Concourse local | 170 St | 174-175 Sts | Weekday | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,473 | 37% | 6,690 | 17% | 14,150 | 13% | 18,759 |
| SAS Phase 1 | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,473 | 18% | 13,520 | 16% | 15,400 | 12% | 19,932 |
| Broadway local | Canal St | Prince St | Weekday | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,467 | 13% | 18,480 | 11% | 22,800 | 8% | 30,216 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,453 | 24% | 10,300 | 20% | 12,100 | 15% | 15,950 |
| 8 Av local | 135 St | 145 St | Weekday | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,452 | 30% | 8,050 | 24% | 10,150 | 17% | 14,175 |
| Culver local | Avenue I | 18 Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,450 | 17% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | Weekday | 7:30 AM to 8:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 2,417 | 12% | 20,000 | 11% | 22,000 | 8% | 29,000 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | Weekday | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,416 | 28% | 8,500 | 24% | 9,900 | 19% | 13,050 |
| Canarsie | Sutter Av | Livonia Av | Weekday | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 2,414 | 12% | 20,880 | 12% | 20,880 | 9% | 28,296 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,413 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | Weekday | 5:00 PM to 6:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,406 | 21% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,400 | 87% | 2,750 | 33% | 7,250 | 24% | 10,125 |
| Culver local | Avenue N | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,391 | 15% | 16,200 | 14% | 17,400 | 10% | 23,580 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,389 | 31% | 7,600 | 27% | 8,800 | 21% | 11,600 |
| Concourse local | 170 St | 167 St | Weekday | 4:00 PM to 5:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 2,387 | 12% | 20,450 | 10% | 24,150 | 7% | 32,295 |
| Culver local | Bay Pkwy | Avenue I | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,385 | 17% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,379 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Concourse local | 174-175 Sts | Tremont Av | Weekday | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,378 | 34% | 7,070 | 15% | 15,650 | 11% | 20,997 |
| White Plains Rd local | Gun Hill Rd | Burke Av | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,377 | 13% | 17,800 | 12% | 19,800 | 9% | 26,100 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,376 | 86% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Broadway local | Cortlandt St | City Hall | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,373 | 12% | 20,500 | 10% | 24,300 | 7% | 32,334 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | Weekday | 7:45 AM to 8:45 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,368 | 11% | 21,000 | 11% | 21,000 | 9% | 27,180 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,366 | 27% | 8,800 | 24% | 9,900 | 18% | 13,050 |
| Concourse express | Tremont Av | Fordham Rd | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,358 | 22% | 10,840 | 19% | 12,600 | 14% | 16,308 |
| Concourse local | Kingsbridge Rd | Fordham Rd | Weekday | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 2,339 | 13% | 17,330 | 11% | 21,350 | 8% | 28,671 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 2,337 | 19% | 12,400 | 16% | 14,300 | 12% | 18,850 |
| Myrtle Av | Forest Av | Seneca Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,333 | 32% | 7,360 | 25% | 9,280 | 19% | 12,576 |
| 8 Av local | 145 St | 135 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,331 | 29% | 8,050 | 23% | 10,150 | 16% | 14,175 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | Weekday | 7:30 AM to 8:30 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 2,316 | 24% | 9,700 | 21% | 11,000 | 16% | 14,500 |
| Brighton local | Avenue M | Avenue J | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,315 | 21% | 10,840 | 18% | 12,600 | 14% | 16,308 |
| Culver local | Church Av | Ditmas Av | Weekday | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,309 | 14% | 16,200 | 13% | 17,400 | 10% | 23,580 |
| 8 Av local | 116 St | 125 St | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,301 | 16% | 14,296 | 13% | 18,026 | 9% | 25,038 |
| Nassau St | Chambers St | Canal St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,293 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | Weekday | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,291 | 14% | 16,500 | 14% | 16,500 | 11% | 21,750 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,283 | 21% | 10,840 | 18% | 12,600 | 14% | 16,308 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,283 | 35% | 6,440 | 28% | 8,120 | 21% | 11,004 |
| Brighton local | Avenue J | Avenue M | Weekday | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,275 | 32% | 7,200 | 16% | 14,000 | 13% | 18,120 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,273 | 20% | 11,300 | 19% | 12,100 | 14% | 15,950 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,272 | 10% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Jamaica local | Halsey St | Chauncey St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,267 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| 8 Av local | Chambers St | Canal St | Sunday | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,266 | 91% | 2,489 | 35% | 6,563 | 25% | 9,052 |
| Queens Blvd local | Jamaica-179 St | 169 St | Weekday | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,262 | 13% | 18,050 | 12% | 18,850 | 9% | 25,545 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,257 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Nassau St | Chambers St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,256 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | Weekday | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,244 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,239 | 11% | 19,800 | 11% | 19,800 | 9% | 26,100 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,213 | 30% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Fulton St local | Ralph Av | Utica Av | Weekday | 7:30 AM to 8:30 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,202 | 30% | 7,287 | 24% | 9,188 | 17% | 12,673 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,199 | 25% | 8,680 | 21% | 10,440 | 16% | 14,148 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | Weekday | 8:00 PM to 9:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 2,198 | 36% | 6,050 | 14% | 15,950 | 10% | 21,615 |
| Myrtle Av | Central Av | Knickerbocker Av | Weekday | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,196 | 30% | 7,360 | 24% | 9,280 | 17% | 12,576 |
| Fulton St local | Kingston-Throop Avs | Utica Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,190 | 80% | 2,750 | 30% | 7,250 | 22% | 10,125 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | Weekday | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,184 | 26% | 8,500 | 22% | 9,900 | 17% | 13,050 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,180 | 47% | 4,600 | 38% | 5,800 | 27% | 8,100 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,173 | 19% | 11,480 | 17% | 12,760 | 13% | 17,292 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,164 | 29% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| Jamaica local | Chauncey St | Broadway Junction | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,161 | 19% | 11,480 | 17% | 12,760 | 12% | 17,292 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,159 | 25% | 8,680 | 21% | 10,440 | 15% | 14,148 |
| Sea Beach | Kings Hwy | Bay Pkwy | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,158 | 17% | 12,400 | 15% | 14,000 | 12% | 18,120 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,157 | 20% | 10,850 | 17% | 13,050 | 12% | 17,685 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,153 | 17% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Brighton express | Kings Hwy | Sheepshead Bay | Weekday | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 2,152 | 20% | 10,850 | 16% | 13,050 | 12% | 18,225 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,143 | 15% | 13,900 | 15% | 14,300 | 11% | 18,850 |
| Concourse local | 174-175 Sts | 170 St | Weekday | 5:15 AM to 6:15 AM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,130 | 34% | 6,350 | 15% | 14,250 | 11% | 19,185 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,121 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | Weekday | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,114 | 19% | 10,850 | 16% | 13,050 | 12% | 18,225 |
| Pelham local | Brook Av | Cypress Av | Weekday | 7:30 AM to 8:30 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 2,110 | 14% | 15,200 | 14% | 15,400 | 10% | 20,300 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,103 | 17% | 12,500 | 15% | 14,500 | 10% | 20,250 |
| Queens Blvd local | 169 St | Jamaica-179 St | Weekday | 4:30 PM to 5:30 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,089 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Culver local | Ditmas Av | 18 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,081 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Canarsie | East 105 St | New Lots Av | Weekday | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,079 | 11% | 18,560 | 11% | 18,560 | 8% | 25,152 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | Weekday | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,068 | 17% | 12,500 | 14% | 14,500 | 10% | 20,250 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,057 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,050 | 11% | 19,280 | 10% | 19,600 | 8% | 25,368 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,038 | 12% | 16,500 | 12% | 16,500 | 9% | 21,750 |
| Concourse local | Tremont Av | 174-175 Sts | Weekday | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,027 | 25% | 8,130 | 12% | 16,950 | 9% | 22,383 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,025 | 45% | 4,500 | 20% | 9,900 | 16% | 13,050 |
| Fulton St local | Utica Av | Kingston-Throop Avs | Weekday | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,016 | 75% | 2,698 | 28% | 7,113 | 20% | 9,910 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | Weekday | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,015 | 31% | 6,440 | 25% | 8,120 | 18% | 11,004 |
| Dyre Av | Pelham Pkwy | Morris Park | Weekday | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,005 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Brighton local | Kings Hwy | Avenue M | Weekday | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,003 | 16% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| Culver local | Avenue P | Avenue N | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,002 | 14% | 14,350 | 13% | 15,950 | 9% | 21,615 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | Weekday | 7:30 AM to 8:30 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 1,992 | 13% | 15,200 | 13% | 15,400 | 10% | 20,300 |
| White Plains Rd local | Allerton Av | Burke Av | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 1,987 | 16% | 12,400 | 14% | 14,300 | 11% | 18,850 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,976 | 17% | 11,300 | 16% | 12,100 | 12% | 15,950 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | Weekday | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,973 | 16% | 12,500 | 14% | 14,500 | 10% | 20,250 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | Weekday | 7:30 AM to 8:30 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,965 | 18% | 10,840 | 16% | 12,600 | 12% | 16,308 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | Weekday | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,964 | 16% | 12,500 | 14% | 14,500 | 10% | 19,650 |
| Culver local | 18 Av | Avenue I | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,961 | 11% | 18,050 | 10% | 18,850 | 8% | 25,545 |
| Lexington Av local | Spring St | Canal St | Saturday | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,958 | 39% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Brighton local | Avenue M | Kings Hwy | Saturday | 6:15 PM to 7:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,957 | 34% | 5,760 | 17% | 11,200 | 13% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,941 | 19% | 10,300 | 16% | 12,100 | 12% | 15,950 |
| Concourse local | Tremont Av | 182-183 Sts | Weekday | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 1,927 | 27% | 7,070 | 12% | 15,650 | 9% | 20,997 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | Weekday | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,921 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| Fulton St local | Utica Av | Ralph Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,916 | 59% | 3,248 | 22% | 8,563 | 16% | 11,935 |
| Brighton local | Kings Hwy | Avenue U | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,916 | 21% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Nassau St | Fulton St | Chambers St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,916 | 17% | 11,480 | 15% | 12,760 | 11% | 17,292 |
| Myrtle Av | Seneca Av | Forest Av | Weekday | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,914 | 26% | 7,360 | 21% | 9,280 | 15% | 12,576 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,914 | 11% | 17,800 | 10% | 19,800 | 7% | 26,100 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | Weekday | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 1,912 | 10% | 18,800 | 9% | 20,900 | 7% | 27,550 |
| Pelham local | E 143 St-St Mary's St | E 149 St | Weekday | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,910 | 25% | 7,600 | 22% | 8,800 | 16% | 11,600 |
| SAS Phase 1 | 86 St | 96 St | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 1,906 | 14% | 13,520 | 12% | 15,400 | 10% | 19,932 |
| Culver local | Avenue I | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,903 | 11% | 18,050 | 10% | 18,850 | 7% | 25,545 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | Weekday | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,880 | 9% | 21,600 | 7% | 25,600 | 5% | 34,320 |
| Canarsie | Livonia Av | New Lots Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 1,878 | 10% | 19,720 | 10% | 19,720 | 7% | 26,724 |
| Dyre Av | E 180 St | Morris Park | Weekday | 4:15 PM to 5:15 PM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,863 | 21% | 8,800 | 19% | 9,900 | 14% | 13,050 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | Weekday | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 1,830 | 8% | 22,500 | 7% | 26,100 | 5% | 35,370 |
| Sea Beach | Bay Pkwy | Kings Hwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,828 | 17% | 10,840 | 15% | 12,600 | 11% | 16,308 |
| Culver local | Bay Pkwy | Avenue N | Weekday | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,821 | 10% | 18,050 | 10% | 18,850 | 7% | 25,545 |
| Brighton local | Neck Rd | Avenue U | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,814 | 15% | 12,400 | 13% | 14,000 | 10% | 18,120 |
| Concourse local | 182-183 Sts | Fordham Rd | Weekday | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,785 | 22% | 7,960 | 11% | 17,000 | 8% | 22,596 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | Weekday | 7:00 AM to 8:00 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 1,780 | 14% | 12,600 | 13% | 13,200 | 10% | 17,400 |
| Fulton St local | Rockaway Av | Ralph Av | Weekday | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,772 | 66% | 2,698 | 25% | 7,113 | 18% | 9,910 |
| White Plains Rd local | Burke Av | Gun Hill Rd | Weekday | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 1,772 | 14% | 12,400 | 12% | 14,300 | 9% | 18,850 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,768 | 32% | 5,500 | 12% | 14,500 | 9% | 19,650 |
| Fulton St local | Ralph Av | Rockaway Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,749 | 54% | 3,248 | 20% | 8,563 | 15% | 11,935 |
| Concourse local | Fordham Rd | Kingsbridge Rd | Weekday | 4:30 PM to 5:30 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 1,738 | 11% | 16,050 | 9% | 19,950 | 6% | 26,859 |
| 8 Av local | 135 St | 145 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,737 | 63% | 2,750 | 24% | 7,250 | 17% | 10,125 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | Weekday | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,729 | 15% | 11,300 | 14% | 12,100 | 11% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,706 | 16% | 10,840 | 14% | 12,600 | 10% | 16,308 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | Weekday | 7:15 AM to 8:15 AM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,699 | 13% | 12,960 | 12% | 13,920 | 9% | 18,864 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,690 | 14% | 12,500 | 12% | 14,500 | 8% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | Weekday | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,690 | 14% | 12,500 | 12% | 14,500 | 8% | 20,250 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,688 | 22% | 7,600 | 19% | 8,800 | 15% | 11,600 |
| Pelham local | Longwood Av | Hunts Point Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,684 | 22% | 7,600 | 19% | 8,800 | 15% | 11,600 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | Weekday | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,667 | 26% | 6,500 | 22% | 7,700 | 16% | 10,150 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,665 | 8% | 19,900 | 8% | 20,300 | 6% | 27,510 |
| Concourse local | 182-183 Sts | Tremont Av | Weekday | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,659 | 19% | 8,510 | 9% | 18,450 | 7% | 24,621 |
| Pelham local | E 149 St | Longwood Av | Weekday | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,654 | 22% | 7,600 | 19% | 8,800 | 14% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,634 | 9% | 17,600 | 9% | 17,600 | 7% | 23,200 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,627 | 14% | 11,300 | 13% | 12,100 | 10% | 15,950 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | Weekday | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,622 | 15% | 10,850 | 12% | 13,050 | 9% | 18,225 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,618 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Culver local | Kings Hwy | Avenue P | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,618 | 11% | 14,350 | 10% | 15,950 | 7% | 21,615 |
| Pelham local | Parkchester | St Lawrence Av | Weekday | 3:00 PM to 4:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 1,611 | 18% | 9,000 | 8% | 19,800 | 6% | 26,100 |
| Fulton St local | Rockaway Av | Broadway Junction | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,610 | 50% | 3,248 | 19% | 8,563 | 13% | 11,935 |
| Fulton St local | Broadway Junction | Rockaway Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,607 | 73% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Myrtle Av | Fresh Pond Rd | Forest Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,597 | 22% | 7,360 | 17% | 9,280 | 13% | 12,576 |
| Pelham local | Hunts Point Av | Whitlock Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,589 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Fulton St local | Liberty Av | Broadway Junction | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,588 | 72% | 2,200 | 27% | 5,800 | 20% | 8,100 |
| Brighton local | Avenue U | Neck Rd | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,583 | 15% | 10,840 | 13% | 12,600 | 10% | 16,308 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,568 | 68% | 2,300 | 54% | 2,900 | 40% | 3,930 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | Weekday | 6:45 AM to 7:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,553 | 12% | 12,500 | 11% | 14,500 | 8% | 20,250 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | Weekday | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,542 | 27% | 5,750 | 21% | 7,250 | 15% | 10,125 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,541 | 7% | 21,750 | 7% | 21,750 | 5% | 29,475 |
| Fulton St local | Van Siclen Av | Liberty Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,536 | 70% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | Weekday | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,534 | 9% | 16,500 | 8% | 18,700 | 6% | 24,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | Weekday | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,529 | 15% | 10,300 | 13% | 12,100 | 10% | 15,950 |
| Canarsie | New Lots Av | East 105 St | Weekday | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,524 | 8% | 18,560 | 8% | 18,560 | 6% | 25,152 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,516 | 13% | 11,800 | 11% | 13,200 | 9% | 17,400 |
| Dyre Av | Morris Park | Pelham Pkwy | Weekday | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,508 | 23% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,507 | 10% | 14,900 | 8% | 18,500 | 6% | 24,834 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,495 | 14% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| 8 Av local | 145 St | 155 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,491 | 54% | 2,750 | 21% | 7,250 | 15% | 10,125 |
| Fulton St local | Shepherd Av | Van Siclen Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,479 | 55% | 2,698 | 21% | 7,113 | 15% | 9,910 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,479 | 17% | 8,800 | 15% | 9,900 | 11% | 13,050 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,476 | 45% | 3,248 | 17% | 8,563 | 12% | 11,935 |
| Pelham local | Whitlock Av | Elder Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,463 | 19% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | Weekday | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 1,446 | 8% | 18,700 | 8% | 18,700 | 6% | 24,650 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | Weekday | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,445 | 12% | 12,400 | 10% | 14,000 | 8% | 18,120 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,438 | 19% | 7,600 | 16% | 8,800 | 12% | 11,600 |
| Culver local | Avenue N | Avenue P | Weekday | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,425 | 10% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | Weekday | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,408 | 17% | 8,050 | 14% | 10,150 | 10% | 14,175 |
| Concourse local | Fordham Rd | 182-183 Sts | Weekday | 3:15 PM to 4:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,398 | 16% | 8,510 | 8% | 18,450 | 6% | 24,621 |
| Myrtle Av | Forest Av | Fresh Pond Rd | Weekday | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,371 | 19% | 7,360 | 15% | 9,280 | 11% | 12,576 |
| Fulton St local | Euclid Av | Shepherd Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,359 | 50% | 2,698 | 19% | 7,113 | 14% | 9,910 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 1,354 | 10% | 13,900 | 9% | 14,300 | 7% | 18,850 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,348 | 41% | 3,248 | 16% | 8,563 | 11% | 11,935 |
| Pelham local | Elder Av | Morrison Av-Soundview | Saturday | 5:15 PM to 6:15 PM | 11 ![6](/src/mta_od_data/bullets/6.svg) | 11.0 | 1,339 | 24% | 5,500 | 11% | 12,100 | 8% | 15,950 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | Weekday | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,332 | 12% | 11,300 | 11% | 12,100 | 8% | 15,950 |
| Culver express | Church Av | 7 Av | Weekday | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,316 | 57% | 2,300 | 45% | 2,900 | 33% | 3,930 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | Weekday | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,306 | 8% | 17,330 | 6% | 21,350 | 5% | 28,671 |
| 8 Av local | 155 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,306 | 21% | 6,246 | 17% | 7,876 | 12% | 10,863 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,284 | 12% | 10,850 | 10% | 13,050 | 7% | 18,225 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | Weekday | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,284 | 22% | 5,750 | 18% | 7,250 | 13% | 10,125 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | Weekday | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,279 | 19% | 6,900 | 15% | 8,700 | 11% | 12,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | Weekday | 7:15 AM to 8:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,267 | 7% | 18,000 | 6% | 19,800 | 5% | 26,100 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | Weekday | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,265 | 11% | 11,300 | 10% | 12,100 | 8% | 15,950 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | Weekday | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,256 | 7% | 18,560 | 7% | 18,560 | 5% | 25,152 |
| Sea Beach | Avenue U | Kings Hwy | Weekday | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,254 | 12% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Pelham local | St Lawrence Av | Parkchester | Weekday | 8:00 AM to 9:00 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 1,254 | 8% | 16,500 | 8% | 16,500 | 6% | 21,750 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,254 | 8% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Fulton St local | Broadway Junction | Liberty Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,240 | 38% | 3,248 | 14% | 8,563 | 10% | 11,935 |
| Brighton local | Sheepshead Bay | Neck Rd | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,239 | 11% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,238 | 10% | 12,960 | 9% | 13,920 | 7% | 18,864 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | Weekday | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,233 | 12% | 10,600 | 10% | 12,100 | 8% | 15,950 |
| Sea Beach | Kings Hwy | Avenue U | Weekday | 4:45 PM to 5:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,217 | 11% | 10,840 | 10% | 12,600 | 7% | 16,308 |
| Culver local | Avenue P | Kings Hwy | Weekday | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,204 | 8% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Dyre Av | Baychester Av | Gun Hill Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,181 | 18% | 6,500 | 15% | 7,700 | 12% | 10,150 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | Weekday | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,179 | 18% | 6,500 | 15% | 7,700 | 12% | 10,150 |
| Brighton local | Neck Rd | Sheepshead Bay | Saturday | 6:00 PM to 7:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,177 | 20% | 5,760 | 11% | 11,200 | 8% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | Weekday | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,175 | 13% | 8,800 | 12% | 9,900 | 9% | 13,050 |
| Fulton St local | Liberty Av | Van Siclen Av | Weekday | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,171 | 30% | 3,850 | 12% | 10,150 | 8% | 14,175 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,168 | 9% | 12,400 | 8% | 14,000 | 6% | 18,120 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | Weekday | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,168 | 15% | 8,050 | 12% | 10,150 | 8% | 14,175 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,159 | 15% | 7,600 | 13% | 8,800 | 10% | 11,600 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | Weekday | 7:00 AM to 8:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,136 | 9% | 12,400 | 8% | 14,000 | 6% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | Weekday | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,131 | 11% | 10,300 | 9% | 12,100 | 7% | 15,950 |
| Nassau St | Fulton St | Broad St | Weekday | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,128 | 10% | 11,480 | 9% | 12,760 | 7% | 17,292 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | Weekday | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,120 | 10% | 10,850 | 9% | 13,050 | 6% | 18,225 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | Saturday | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,115 | 22% | 5,000 | 10% | 11,000 | 8% | 14,500 |
| 8 Av local | 145 St | 135 St | Weekday | 4:30 PM to 5:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,095 | 11% | 9,696 | 9% | 12,226 | 6% | 16,938 |
| Fulton St local | Van Siclen Av | Shepherd Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,071 | 39% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,068 | 19% | 5,520 | 15% | 6,960 | 11% | 9,432 |
| Nassau St | Broad St | Fulton St | Weekday | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,066 | 9% | 11,480 | 8% | 12,760 | 6% | 17,292 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,064 | 31% | 3,450 | 24% | 4,350 | 18% | 5,895 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | Weekday | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,064 | 11% | 9,280 | 9% | 11,200 | 7% | 14,496 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | Weekday | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,060 | 17% | 6,246 | 13% | 7,876 | 10% | 10,863 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | Weekday | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,058 | 15% | 6,900 | 12% | 8,700 | 9% | 12,150 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | Saturday | 1:00 PM to 2:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,045 | 21% | 5,000 | 10% | 11,000 | 7% | 14,500 |
| Fulton St local | Shepherd Av | Euclid Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,041 | 32% | 3,248 | 12% | 8,563 | 9% | 11,935 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | Weekday | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,033 | 6% | 16,200 | 6% | 17,400 | 4% | 23,580 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | Weekday | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,010 | 8% | 12,500 | 7% | 14,500 | 5% | 20,250 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,008 | 44% | 2,300 | 35% | 2,900 | 26% | 3,930 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | Weekday | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 987 | 9% | 10,840 | 8% | 12,600 | 6% | 16,308 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | Saturday | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 970 | 28% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 956 | 12% | 8,050 | 9% | 10,150 | 7% | 13,755 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 948 | 12% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 934 | 11% | 8,800 | 9% | 9,900 | 7% | 13,050 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | Weekday | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 932 | 16% | 5,750 | 13% | 7,250 | 9% | 10,125 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 928 | 10% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 913 | 13% | 6,900 | 10% | 8,700 | 8% | 12,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | Weekday | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 895 | 5% | 16,700 | 5% | 18,700 | 4% | 24,650 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 894 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | Weekday | 7:00 AM to 8:00 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 888 | 9% | 10,000 | 8% | 11,000 | 6% | 14,500 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | Weekday | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 879 | 8% | 11,300 | 7% | 12,100 | 6% | 15,950 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 863 | 13% | 6,900 | 10% | 8,700 | 7% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | Weekday | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 843 | 10% | 8,050 | 8% | 10,150 | 6% | 14,175 |
| Dyre Av | Gun Hill Rd | Baychester Av | Weekday | 5:30 PM to 6:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 830 | 13% | 6,500 | 11% | 7,700 | 8% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | Weekday | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 824 | 10% | 8,500 | 8% | 9,900 | 6% | 13,050 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | Weekday | 7:30 AM to 8:30 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 820 | 8% | 10,000 | 7% | 11,000 | 6% | 14,500 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | Weekday | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 817 | 7% | 12,500 | 6% | 14,500 | 4% | 19,650 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | Weekday | 6:30 AM to 7:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 782 | 11% | 6,900 | 9% | 8,700 | 6% | 12,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | Weekday | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 777 | 11% | 6,900 | 9% | 8,700 | 6% | 12,150 |
| Culver express | 7 Av | Church Av | Weekday | 5:15 PM to 6:15 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 777 | 34% | 2,300 | 27% | 2,900 | 20% | 3,930 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 777 | 23% | 3,450 | 18% | 4,350 | 13% | 5,895 |
| Sea Beach | Avenue U | 86 St | Weekday | 4:15 PM to 5:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 768 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 763 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 758 | 9% | 8,050 | 7% | 10,150 | 6% | 13,755 |
| Sea Beach | 86 St | Avenue U | Weekday | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 755 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | Weekday | 7:00 AM to 8:00 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 9.0 | 753 | 7% | 10,850 | 6% | 13,050 | 4% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 745 | 6% | 12,600 | 6% | 13,200 | 4% | 17,400 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | Weekday | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 735 | 7% | 10,300 | 6% | 12,100 | 5% | 15,950 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 724 | 6% | 11,300 | 6% | 12,100 | 5% | 15,950 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | Weekday | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 722 | 10% | 6,900 | 8% | 8,700 | 6% | 12,150 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:30 AM to 8:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 715 | 9% | 8,000 | 7% | 9,800 | 6% | 12,684 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | Weekday | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 705 | 9% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | Weekday | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 704 | 11% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | Saturday | 10:30 PM to 11:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 681 | 25% | 2,750 | 9% | 7,250 | 7% | 10,125 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 674 | 5% | 12,500 | 5% | 14,500 | 3% | 19,650 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | Weekday | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 668 | 6% | 11,300 | 6% | 12,100 | 4% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 632 | 8% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 630 | 6% | 10,840 | 5% | 12,600 | 4% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 627 | 5% | 13,600 | 4% | 15,400 | 3% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | Weekday | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 624 | 7% | 9,280 | 6% | 11,200 | 4% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | Weekday | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 619 | 11% | 5,750 | 9% | 7,250 | 6% | 10,125 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 617 | 6% | 10,000 | 6% | 11,000 | 4% | 14,500 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | Weekday | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 615 | 7% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 607 | 8% | 7,360 | 7% | 9,280 | 5% | 12,576 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | Weekday | 4:00 PM to 5:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 575 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | Weekday | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 571 | 25% | 2,300 | 20% | 2,900 | 15% | 3,930 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | Weekday | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 556 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 552 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 537 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | Weekday | 5:30 PM to 6:30 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 533 | 5% | 11,300 | 4% | 12,100 | 3% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | Weekday | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 528 | 6% | 9,400 | 5% | 11,000 | 4% | 14,500 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | Weekday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 528 | 7% | 8,050 | 5% | 10,150 | 4% | 13,755 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | Weekday | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 523 | 5% | 10,000 | 5% | 11,000 | 4% | 14,500 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | Weekday | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 515 | 7% | 6,900 | 6% | 8,700 | 4% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | Weekday | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 514 | 6% | 8,050 | 5% | 10,150 | 4% | 14,175 |
| Franklin Av Shuttle | Franklin Av | Park Pl | Weekday | 5:45 PM to 6:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 511 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | Weekday | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 501 | 7% | 7,360 | 5% | 9,280 | 4% | 12,576 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 499 | 30% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 493 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Franklin Av Shuttle | Park Pl | Franklin Av | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 487 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | Weekday | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 485 | 7% | 6,500 | 6% | 7,700 | 5% | 10,150 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 461 | 27% | 1,680 | 22% | 2,100 | 17% | 2,718 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 446 | 6% | 8,050 | 4% | 10,150 | 3% | 13,755 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 443 | 6% | 7,600 | 5% | 8,800 | 4% | 11,600 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 432 | 26% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | Weekday | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 429 | 19% | 2,300 | 15% | 2,900 | 11% | 3,930 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | Weekday | 5:30 PM to 6:30 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 388 | 7% | 5,750 | 5% | 7,250 | 4% | 10,125 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | Weekday | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 366 | 3% | 10,840 | 3% | 12,600 | 2% | 16,308 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | Weekday | 5:45 PM to 6:45 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 349 | 3% | 11,300 | 3% | 12,100 | 2% | 15,950 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 313 | 3% | 10,000 | 3% | 11,000 | 2% | 14,500 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Weekday | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 260 | 5% | 5,175 | 4% | 6,525 | 3% | 9,112 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 257 | 3% | 8,050 | 3% | 10,150 | 2% | 13,755 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Weekday | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 247 | 4% | 5,750 | 3% | 7,250 | 2% | 10,125 |
| White Plains Rd express | E 180 St | Gun Hill Rd | Weekday | 5:30 PM to 6:30 PM | 2 ![5](/src/mta_od_data/bullets/5.svg) | 2.0 | 245 | 14% | 1,800 | 11% | 2,200 | 8% | 2,900 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | Weekday | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 165 | 3% | 5,175 | 3% | 6,525 | 2% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | Weekday | 7:00 AM to 8:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 137 | 2% | 6,325 | 2% | 7,975 | 1% | 11,138 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | Weekday | 4:45 PM to 5:45 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 2 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 129 | 3% | 4,600 | 2% | 5,800 | 2% | 8,100 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | Weekday | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 94 | 2% | 5,750 | 1% | 7,250 | 1% | 10,125 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | Weekday | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 86 | 2% | 5,175 | 1% | 6,525 | 1% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | Weekday | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 61 | 1% | 5,175 | 1% | 6,525 | 1% | 9,112 |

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
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,847 | 249% | 2,750 | 94% | 7,250 | 70% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,606 | 240% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,571 | 239% | 2,750 | 91% | 7,250 | 67% | 9,825 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,544 | 238% | 2,750 | 90% | 7,250 | 67% | 9,825 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,452 | 235% | 2,750 | 89% | 7,250 | 66% | 9,825 |
| 6 Av local | 34 St-Herald Sq | 23 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,437 | 234% | 2,750 | 89% | 7,250 | 66% | 9,825 |
| Canarsie | 14 St-Union Sq | 3 Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 17,141 | 87% | 19,720 | 87% | 19,720 | 64% | 26,724 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,219 | 226% | 2,750 | 86% | 7,250 | 63% | 9,825 |
| Canarsie | 3 Av | 1 Av | Weekday | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,867 | 86% | 20,880 | 86% | 20,880 | 63% | 28,296 |
| 6 Av local | W 4 St-Wash Sq | 14 St | Saturday | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,186 | 225% | 2,750 | 85% | 7,250 | 63% | 9,825 |
| 6 Av local | 23 St | 34 St-Herald Sq | Saturday | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,125 | 223% | 2,750 | 84% | 7,250 | 62% | 9,825 |
| 6 Av local | 23 St | 14 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,014 | 219% | 2,750 | 83% | 7,250 | 61% | 9,825 |
| 6 Av local | 14 St | W 4 St-Wash Sq | Saturday | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,795 | 211% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 14,912 | 90% | 16,500 | 80% | 18,700 | 60% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | Saturday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,767 | 210% | 2,750 | 80% | 7,250 | 59% | 9,825 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,690 | 92% | 8,360 | 79% | 9,680 | 60% | 12,760 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 6 Av local | 14 St | 23 St | Saturday | 4:00 PM to 5:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,743 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,414 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 29,462 | 82% | 36,100 | 78% | 37,700 | 58% | 51,090 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,658 | 206% | 2,750 | 78% | 7,250 | 58% | 9,825 |
| Canarsie | 1 Av | 3 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 18,996 | 78% | 24,360 | 78% | 24,360 | 58% | 33,012 |
| Canarsie | 3 Av | 14 St-Union Sq | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 17,957 | 77% | 23,200 | 77% | 23,200 | 57% | 31,440 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,527 | 201% | 2,750 | 76% | 7,250 | 56% | 9,825 |
| Crosstown | 21 St | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,855 | 96% | 4,025 | 76% | 5,075 | 54% | 7,088 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | Weekday | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 6,421 | 90% | 7,150 | 76% | 8,470 | 58% | 11,165 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,415 | 197% | 2,750 | 75% | 7,250 | 55% | 9,825 |
| 53 St | Queens Plaza | Court Sq-23 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 28,096 | 78% | 36,100 | 75% | 37,700 | 55% | 51,090 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 28,059 | 78% | 36,100 | 74% | 37,700 | 55% | 51,090 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | Saturday | 4:45 PM to 5:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,385 | 196% | 2,750 | 74% | 7,250 | 55% | 9,825 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,122 | 85% | 8,360 | 74% | 9,680 | 56% | 12,760 |
| Crosstown | Court Sq | 21 St | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,728 | 93% | 4,025 | 73% | 5,075 | 53% | 7,088 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 17,788 | 73% | 24,360 | 73% | 24,360 | 54% | 33,012 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,272 | 192% | 2,750 | 73% | 7,250 | 54% | 9,825 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 14,719 | 78% | 18,800 | 70% | 20,900 | 53% | 27,550 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,574 | 89% | 4,025 | 70% | 5,075 | 50% | 7,088 |
| Crosstown | Fulton St | Clinton-Washington Avs | Weekday | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,563 | 89% | 4,025 | 70% | 5,075 | 50% | 7,088 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | Weekday | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 12,203 | 75% | 16,200 | 70% | 17,400 | 52% | 23,580 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 14,510 | 77% | 18,800 | 69% | 20,900 | 53% | 27,550 |
| Crosstown | Clinton-Washington Avs | Classon Av | Weekday | 5:00 PM to 6:00 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,498 | 87% | 4,025 | 69% | 5,075 | 49% | 7,088 |
| Crosstown | Broadway | Metropolitan Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,491 | 87% | 4,025 | 69% | 5,075 | 49% | 7,088 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,462 | 86% | 4,025 | 68% | 5,075 | 49% | 7,088 |
| Crosstown | Metropolitan Av | Nassau Av | Weekday | 5:15 PM to 6:15 PM | 6 ![G](/src/mta_od_data/bullets/G.svg) | 6.0 | 2,966 | 86% | 3,450 | 68% | 4,350 | 49% | 6,075 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,930 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,914 | 179% | 2,750 | 68% | 7,250 | 50% | 9,825 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 14,870 | 74% | 20,100 | 68% | 22,000 | 51% | 29,000 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | Saturday | 3:30 PM to 4:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,889 | 178% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Crosstown | Greenpoint Av | Nassau Av | Weekday | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,907 | 85% | 4,600 | 67% | 5,800 | 48% | 8,100 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,866 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Crosstown | Greenpoint Av | 21 St | Weekday | 8:00 AM to 9:00 AM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,405 | 85% | 4,025 | 67% | 5,075 | 48% | 7,088 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 14,665 | 73% | 20,100 | 67% | 22,000 | 51% | 29,000 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,817 | 175% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Crosstown | Flushing Av | Broadway | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,361 | 84% | 4,025 | 66% | 5,075 | 47% | 7,088 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Crosstown | Nassau Av | Metropolitan Av | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,323 | 83% | 4,025 | 65% | 5,075 | 47% | 7,088 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | Saturday | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,281 | 143% | 4,400 | 65% | 9,680 | 49% | 12,760 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | Weekday | 7:15 AM to 8:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 6,418 | 73% | 8,800 | 65% | 9,900 | 49% | 13,050 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | Weekday | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,260 | 142% | 4,400 | 65% | 9,680 | 49% | 12,760 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,269 | 81% | 4,025 | 64% | 5,075 | 46% | 7,088 |
| Crosstown | 21 St | Court Sq | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,732 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Crosstown | Nassau Av | Greenpoint Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,246 | 81% | 4,025 | 64% | 5,075 | 46% | 7,088 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 4,476 | 124% | 3,600 | 64% | 7,000 | 49% | 9,060 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | Weekday | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,241 | 81% | 4,025 | 64% | 5,075 | 46% | 7,088 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,919 | 70% | 20,000 | 63% | 22,000 | 48% | 29,000 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,114 | 73% | 8,360 | 63% | 9,680 | 48% | 12,760 |
| Canarsie | Bedford Av | Lorimer St | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 12,403 | 63% | 19,720 | 63% | 19,720 | 46% | 26,724 |
| Crosstown | Metropolitan Av | Broadway | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,184 | 79% | 4,025 | 63% | 5,075 | 45% | 7,088 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | Weekday | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 11,303 | 62% | 18,150 | 62% | 18,150 | 47% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | Weekday | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) 8 ![7X](/src/mta_od_data/bullets/7X.svg) | 16.0 | 12,044 | 62% | 19,360 | 62% | 19,360 | 47% | 25,520 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | Weekday | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 22,527 | 66% | 34,250 | 62% | 36,250 | 46% | 49,125 |
| Flushing express | 61 St-Woodside | Junction Blvd | Weekday | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 7,500 | 68% | 11,000 | 62% | 12,100 | 47% | 15,950 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | Weekday | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,975 | 136% | 4,400 | 62% | 9,680 | 47% | 12,760 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,474 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | Sunday | 5:00 PM to 6:00 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,465 | 162% | 2,750 | 62% | 7,250 | 45% | 9,825 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,469 | 70% | 13,520 | 61% | 15,400 | 48% | 19,932 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | Weekday | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 14,161 | 66% | 21,400 | 61% | 23,100 | 47% | 30,450 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | Weekday | 4:15 PM to 5:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 6,058 | 69% | 8,800 | 61% | 9,900 | 46% | 13,050 |
| 53 St | Court Sq-23 St | Queens Plaza | Saturday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,422 | 161% | 2,750 | 61% | 7,250 | 45% | 9,825 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,415 | 67% | 20,100 | 61% | 22,000 | 46% | 29,000 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,706 | 134% | 5,000 | 61% | 11,000 | 46% | 14,500 |
| Canarsie | Lorimer St | Bedford Av | Weekday | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 14,079 | 61% | 23,200 | 61% | 23,200 | 45% | 31,440 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,501 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,106 | 133% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,086 | 132% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| Lexington Av express | Grand Central-42 St | 59 St | Weekday | 5:15 PM to 6:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 14,519 | 64% | 22,600 | 60% | 24,200 | 46% | 31,900 |
| 53 St | 7 Av | 5 Av/53 St | Sunday | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,347 | 158% | 2,750 | 60% | 7,250 | 44% | 9,825 |
| Crosstown | Broadway | Flushing Av | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,473 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Broadway-7 Av express | 96 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 13,819 | 65% | 21,400 | 60% | 23,100 | 45% | 30,450 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | Weekday | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 10,829 | 60% | 18,150 | 60% | 18,150 | 45% | 23,925 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | Weekday | 3:30 PM to 4:30 PM | 8 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 10,829 | 60% | 18,150 | 60% | 18,150 | 45% | 23,925 |
| 8 Av express | 145 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,895 | 75% | 9,200 | 59% | 11,600 | 43% | 16,200 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,496 | 61% | 13,900 | 59% | 14,300 | 45% | 18,850 |
| Lexington Av express | 125 St | 86 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,283 | 61% | 26,500 | 59% | 27,500 | 45% | 36,250 |
| Broadway-7 Av express | Chambers St | 14 St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 12,362 | 66% | 18,800 | 59% | 20,900 | 45% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | Saturday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,262 | 155% | 2,750 | 59% | 7,250 | 43% | 9,825 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 7,401 | 68% | 10,840 | 59% | 12,600 | 45% | 16,308 |
| Lexington Av express | 59 St | 86 St | Weekday | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,604 | 66% | 17,600 | 59% | 19,800 | 44% | 26,100 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,419 | 128% | 5,000 | 58% | 11,000 | 44% | 14,500 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 13,043 | 70% | 18,560 | 58% | 22,400 | 45% | 28,992 |
| Crosstown | Clinton-Washington Avs | Fulton St | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,784 | 70% | 5,425 | 58% | 6,525 | 42% | 9,112 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | Weekday | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,725 | 73% | 9,200 | 58% | 11,600 | 42% | 16,200 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | Weekday | 4:00 PM to 5:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 18,467 | 64% | 28,700 | 58% | 31,900 | 43% | 43,230 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,091 | 68% | 11,960 | 58% | 14,000 | 45% | 18,120 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,750 | 68% | 20,120 | 58% | 23,800 | 45% | 30,804 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | Weekday | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,352 | 127% | 5,000 | 58% | 11,000 | 44% | 14,500 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,692 | 68% | 20,120 | 58% | 23,800 | 44% | 30,804 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 6,313 | 63% | 10,000 | 57% | 11,000 | 44% | 14,500 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | Saturday | 10:30 PM to 11:30 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,853 | 126% | 3,850 | 57% | 8,470 | 43% | 11,165 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,319 | 72% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 13,864 | 69% | 20,130 | 57% | 24,250 | 42% | 32,721 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 11,383 | 71% | 15,920 | 57% | 20,000 | 42% | 27,072 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | Weekday | 8:45 AM to 9:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,231 | 66% | 12,500 | 57% | 14,500 | 41% | 20,250 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,960 | 59% | 25,200 | 57% | 26,400 | 43% | 34,800 |
| 4 Av express | 36 St | Atlantic Av | Weekday | 8:30 AM to 9:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 15.0 | 11,880 | 69% | 17,280 | 57% | 21,000 | 44% | 27,180 |
| Broadway express | 14 St-Union Sq | Canal St | Weekday | 5:00 PM to 6:00 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 12,656 | 68% | 18,560 | 57% | 22,400 | 44% | 28,992 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,785 | 124% | 3,850 | 56% | 8,470 | 43% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | Saturday | 10:15 PM to 11:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,465 | 124% | 4,400 | 56% | 9,680 | 43% | 12,760 |
| Culver express | 7 Av | Jay St-MetroTech | Weekday | 7:45 AM to 8:45 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 818 | 71% | 1,150 | 56% | 1,450 | 42% | 1,965 |
| Lexington Av local | 51 St | 59 St | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,568 | 63% | 8,800 | 56% | 9,900 | 43% | 13,050 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | Saturday | 10:00 PM to 11:00 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,752 | 123% | 3,850 | 56% | 8,470 | 43% | 11,165 |
| Flushing local | 61 St-Woodside | 69 St | Weekday | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,429 | 65% | 8,360 | 56% | 9,680 | 43% | 12,760 |
| Flushing local | 69 St | 74 St-Broadway | Weekday | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,429 | 65% | 8,360 | 56% | 9,680 | 43% | 12,760 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | Weekday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,165 | 123% | 5,000 | 56% | 11,000 | 43% | 14,500 |
| Canarsie | Lorimer St | Graham Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 11,011 | 56% | 19,720 | 56% | 19,720 | 41% | 26,724 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | Weekday | 6:00 PM to 7:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 9,826 | 64% | 15,300 | 56% | 17,600 | 42% | 23,200 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | Weekday | 8:00 AM to 9:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 14,111 | 59% | 23,900 | 56% | 25,300 | 42% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,704 | 122% | 3,850 | 56% | 8,470 | 42% | 11,165 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | Weekday | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,368 | 122% | 4,400 | 55% | 9,680 | 42% | 12,760 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 4,487 | 70% | 6,440 | 55% | 8,120 | 41% | 11,004 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,467 | 62% | 8,800 | 55% | 9,900 | 42% | 13,050 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | Weekday | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,201 | 66% | 10,850 | 55% | 13,050 | 40% | 18,225 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | Saturday | 4:00 PM to 5:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,060 | 121% | 5,000 | 55% | 11,000 | 42% | 14,500 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | Weekday | 3:00 PM to 4:00 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,665 | 121% | 5,500 | 55% | 12,100 | 42% | 15,950 |
| Crosstown | Classon Av | Clinton-Washington Avs | Weekday | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,593 | 66% | 5,425 | 55% | 6,525 | 39% | 9,112 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,516 | 58% | 25,200 | 55% | 26,400 | 42% | 34,800 |
| 8 Av local | 50 St | 59 St-Columbus Circle | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,609 | 145% | 2,489 | 55% | 6,563 | 40% | 9,052 |
| Lexington Av express | 86 St | 125 St | Weekday | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 11,485 | 61% | 18,900 | 55% | 20,900 | 42% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | Saturday | 12:00 PM to 1:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,978 | 145% | 2,750 | 55% | 7,250 | 40% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | Saturday | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,299 | 120% | 4,400 | 55% | 9,680 | 42% | 12,760 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | Weekday | 8:45 AM to 9:45 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 13,003 | 63% | 20,596 | 55% | 23,826 | 39% | 33,138 |
| Lexington Av express | 59 St | Grand Central-42 St | Weekday | 5:30 PM to 6:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,787 | 61% | 17,600 | 54% | 19,800 | 41% | 26,100 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,611 | 120% | 3,850 | 54% | 8,470 | 41% | 11,165 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | Weekday | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,312 | 69% | 9,200 | 54% | 11,600 | 39% | 16,200 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 12,389 | 66% | 18,850 | 54% | 22,850 | 40% | 30,909 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,699 | 61% | 17,600 | 54% | 19,800 | 41% | 26,100 |
| Fulton St express | Nostrand Av | Utica Av | Weekday | 3:30 PM to 4:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,268 | 68% | 9,200 | 54% | 11,600 | 39% | 16,200 |
| Lexington Av local | 51 St | Grand Central-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,257 | 54% | 20,900 | 54% | 20,900 | 41% | 27,550 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | Saturday | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,923 | 118% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| Brighton express | Church Av | Prospect Park | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 6,241 | 68% | 9,200 | 54% | 11,600 | 39% | 16,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | Weekday | 3:15 PM to 4:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,913 | 118% | 5,000 | 54% | 11,000 | 41% | 14,500 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | Weekday | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,725 | 62% | 7,600 | 54% | 8,800 | 41% | 11,600 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | Weekday | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,196 | 118% | 4,400 | 54% | 9,680 | 41% | 12,760 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | Weekday | 5:00 AM to 6:00 AM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,191 | 118% | 4,400 | 54% | 9,680 | 41% | 12,760 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,256 | 61% | 13,520 | 54% | 15,400 | 41% | 19,932 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,875 | 57% | 27,996 | 54% | 29,626 | 38% | 41,238 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,493 | 63% | 11,960 | 54% | 14,000 | 41% | 18,120 |
| Canarsie | Graham Av | Lorimer St | Weekday | 7:30 AM to 8:30 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 11,750 | 53% | 22,040 | 53% | 22,040 | 39% | 29,868 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,865 | 141% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| 8 Av express | Canal St | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,182 | 67% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| Broadway local | 23 St | 28 St | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,583 | 119% | 6,350 | 53% | 14,250 | 40% | 18,885 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,571 | 119% | 6,350 | 53% | 14,250 | 40% | 18,885 |
| Flushing local | 103 St-Corona Plaza | 111 St | Weekday | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,136 | 61% | 8,360 | 53% | 9,680 | 40% | 12,760 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | Weekday | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,077 | 67% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,711 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 5:30 AM to 6:30 AM | 1 ![6X](/src/mta_od_data/bullets/6X.svg) | 1.0 | 582 | 116% | 500 | 53% | 1,100 | 40% | 1,450 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,694 | 103% | 3,600 | 53% | 7,000 | 41% | 9,060 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | Weekday | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,507 | 63% | 8,680 | 53% | 10,440 | 39% | 14,148 |
| 8 Av local | 42 St-PABT | 50 St | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 7,263 | 139% | 5,239 | 53% | 13,813 | 38% | 18,877 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,501 | 57% | 27,187 | 53% | 29,488 | 38% | 41,023 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,097 | 66% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 12,673 | 63% | 20,040 | 52% | 24,200 | 39% | 32,508 |
| 53 St | 50 St | 7 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 3,790 | 138% | 2,750 | 52% | 7,250 | 39% | 9,825 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | Weekday | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,061 | 66% | 9,200 | 52% | 11,600 | 37% | 16,200 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | Weekday | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,029 | 66% | 4,600 | 52% | 5,800 | 37% | 8,100 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 12,607 | 63% | 20,130 | 52% | 24,250 | 39% | 32,721 |
| Culver local | Bergen St | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,281 | 58% | 14,350 | 52% | 15,950 | 38% | 21,615 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,393 | 114% | 3,850 | 52% | 8,470 | 39% | 11,165 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 6,843 | 54% | 12,600 | 52% | 13,200 | 39% | 17,400 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,399 | 53% | 13,900 | 52% | 14,300 | 39% | 18,850 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | Weekday | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,325 | 55% | 27,996 | 52% | 29,626 | 37% | 41,238 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | Weekday | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 11,043 | 64% | 17,330 | 52% | 21,350 | 39% | 28,671 |
| Fulton St express | Utica Av | Nostrand Av | Weekday | 7:00 AM to 8:00 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) | 12.0 | 8,997 | 56% | 16,200 | 52% | 17,400 | 37% | 24,300 |
| Broadway express | Canal St | 14 St-Union Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 17.0 | 12,282 | 61% | 20,120 | 52% | 23,800 | 40% | 30,804 |
| 4 Av express | 59 St | 36 St | Weekday | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,224 | 58% | 12,400 | 52% | 14,000 | 40% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,514 | 52% | 16,500 | 52% | 16,500 | 39% | 21,750 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | Weekday | 6:00 PM to 7:00 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,953 | 55% | 16,200 | 51% | 17,400 | 38% | 23,580 |
| 8 Av local | 59 St-Columbus Circle | 50 St | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,375 | 136% | 2,489 | 51% | 6,563 | 37% | 9,052 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,314 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| Flushing local | 69 St | 61 St-Woodside | Weekday | 5:00 AM to 6:00 AM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 4,331 | 112% | 3,850 | 51% | 8,470 | 39% | 11,165 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,928 | 64% | 9,200 | 51% | 11,600 | 37% | 16,200 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,619 | 112% | 5,000 | 51% | 11,000 | 39% | 14,500 |
| Broadway-7 Av local | 72 St | 79 St | Weekday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,612 | 112% | 5,000 | 51% | 11,000 | 39% | 14,500 |
| Broadway-7 Av express | 72 St | 96 St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 10,633 | 57% | 18,800 | 51% | 20,900 | 39% | 27,550 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | Weekday | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 12,309 | 61% | 20,040 | 51% | 24,200 | 38% | 32,508 |
| Flushing local | 74 St-Broadway | 69 St | Weekday | 4:45 AM to 5:45 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,686 | 112% | 3,300 | 51% | 7,260 | 39% | 9,570 |
| 8 Av local | 81 St | 72 St | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,331 | 134% | 2,489 | 51% | 6,563 | 37% | 9,052 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 3:45 PM to 4:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,004 | 57% | 17,600 | 51% | 19,800 | 38% | 26,100 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,556 | 51% | 20,900 | 51% | 20,900 | 38% | 27,550 |
| Lexington Av local | 77 St | 68 St-Hunter College | Weekday | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 11,101 | 50% | 22,000 | 50% | 22,000 | 38% | 29,000 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,768 | 62% | 17,330 | 50% | 21,350 | 38% | 28,671 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,657 | 111% | 3,300 | 50% | 7,260 | 38% | 9,570 |
| Canarsie | Grand St | Graham Av | Weekday | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 8,759 | 50% | 17,400 | 50% | 17,400 | 37% | 23,580 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,641 | 132% | 2,750 | 50% | 7,250 | 36% | 10,125 |
| Lexington Av local | Grand Central-42 St | 33 St | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,523 | 110% | 5,000 | 50% | 11,000 | 38% | 14,500 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | Weekday | 3:00 PM to 4:00 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 4,413 | 110% | 4,000 | 50% | 8,800 | 38% | 11,600 |
| Canarsie | Graham Av | Grand St | Weekday | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 10,458 | 50% | 20,880 | 50% | 20,880 | 37% | 28,296 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,590 | 61% | 9,120 | 50% | 11,200 | 39% | 14,496 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,784 | 63% | 9,200 | 50% | 11,600 | 36% | 16,200 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 12,587 | 56% | 22,446 | 50% | 25,276 | 36% | 35,163 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | Weekday | 3:15 PM to 4:15 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 6,019 | 109% | 5,500 | 50% | 12,100 | 38% | 15,950 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,606 | 109% | 3,300 | 50% | 7,260 | 38% | 9,570 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 10,578 | 61% | 17,330 | 50% | 21,350 | 37% | 28,671 |
| Lexington Av local | 33 St | 28 St | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,445 | 109% | 5,000 | 49% | 11,000 | 38% | 14,500 |
| 8 Av express | 168 St | 145 St | Weekday | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,453 | 59% | 10,850 | 49% | 13,050 | 35% | 18,225 |
| Pelham express | Hunts Point Av | 3 Av-138 St | Weekday | 8:30 AM to 9:30 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 3,806 | 59% | 6,500 | 49% | 7,700 | 37% | 10,150 |
| Broadway local | 28 St | 23 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,036 | 111% | 6,350 | 49% | 14,250 | 37% | 18,885 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,429 | 109% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Broadway-7 Av express | 14 St | Chambers St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 10,837 | 54% | 20,100 | 49% | 22,000 | 37% | 29,000 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,566 | 130% | 2,750 | 49% | 7,250 | 36% | 9,825 |
| Canarsie | Montrose Av | Grand St | Weekday | 7:00 AM to 8:00 AM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 8,557 | 49% | 17,400 | 49% | 17,400 | 36% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,561 | 108% | 3,300 | 49% | 7,260 | 37% | 9,570 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 4,784 | 60% | 8,000 | 49% | 9,800 | 38% | 12,684 |
| Broadway local | 14 St-Union Sq | 23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,945 | 109% | 6,350 | 49% | 14,250 | 37% | 18,885 |
| 8 Av express | 125 St | 145 St | Weekday | 5:45 PM to 6:45 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,945 | 61% | 8,050 | 49% | 10,150 | 35% | 14,175 |
| Broadway local | 23 St | 14 St-Union Sq | Saturday | 4:15 PM to 5:15 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,625 | 108% | 7,070 | 49% | 15,650 | 37% | 20,697 |
| Lexington Av local | Bleecker St | Astor Pl | Saturday | 4:00 PM to 5:00 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,359 | 107% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| Lexington Av local | 28 St | 23 St-Baruch College | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,356 | 107% | 5,000 | 49% | 11,000 | 37% | 14,500 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | Saturday | 6:30 PM to 7:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,406 | 95% | 3,600 | 49% | 7,000 | 38% | 9,060 |
| Lexington Av local | 59 St | 51 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 9,621 | 49% | 19,800 | 49% | 19,800 | 37% | 26,100 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,855 | 106% | 5,500 | 48% | 12,100 | 37% | 15,950 |
| Fulton St express | Utica Av | Broadway Junction | Weekday | 4:00 PM to 5:00 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,313 | 58% | 10,850 | 48% | 13,050 | 35% | 18,225 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,385 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| Brighton express | Prospect Park | Church Av | Weekday | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,908 | 61% | 8,050 | 48% | 10,150 | 35% | 14,175 |
| 8 Av express | Chambers St | Canal St | Weekday | 5:30 PM to 6:30 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 4,904 | 61% | 8,050 | 48% | 10,150 | 35% | 14,175 |
| 4 Av express | Atlantic Av | 36 St | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,491 | 57% | 20,120 | 48% | 23,800 | 37% | 30,804 |
| 4 Av express | 36 St | 59 St | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,405 | 58% | 9,280 | 48% | 11,200 | 37% | 14,496 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,166 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,371 | 94% | 3,600 | 48% | 7,000 | 37% | 9,060 |
| 8 Av express | 14 St | W 4 St-Wash Sq | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,488 | 127% | 2,750 | 48% | 7,250 | 34% | 10,125 |
| Canarsie | Grand St | Montrose Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,472 | 48% | 19,720 | 48% | 19,720 | 35% | 26,724 |
| Culver express | Church Av | 7 Av | Weekday | 7:30 AM to 8:30 AM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 695 | 60% | 1,150 | 48% | 1,450 | 35% | 1,965 |
| Broadway-7 Av local | 79 St | 86 St | Weekday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,267 | 105% | 5,000 | 48% | 11,000 | 36% | 14,500 |
| 53 St | 5 Av/53 St | 7 Av | Weekday | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 9,718 | 49% | 19,900 | 48% | 20,300 | 35% | 27,510 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | Weekday | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 12,723 | 54% | 23,487 | 48% | 26,588 | 34% | 36,973 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 5:30 AM to 6:30 AM | 1 ![4](/src/mta_od_data/bullets/4.svg) | 1.0 | 526 | 105% | 500 | 48% | 1,100 | 36% | 1,450 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 2,091 | 105% | 2,000 | 48% | 4,400 | 36% | 5,800 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | Weekday | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 7,313 | 48% | 15,200 | 47% | 15,400 | 36% | 20,300 |
| Brighton express | Newkirk Plaza | Church Av | Weekday | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 5,504 | 60% | 9,200 | 47% | 11,600 | 34% | 16,200 |
| 8 Av express | Canal St | Chambers St | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,432 | 125% | 2,750 | 47% | 7,250 | 34% | 10,125 |
| Lexington Av local | Grand Central-42 St | 51 St | Saturday | 2:15 PM to 3:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,203 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | Saturday | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,739 | 106% | 6,350 | 47% | 14,250 | 36% | 18,885 |
| Lexington Av local | 33 St | Grand Central-42 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,201 | 104% | 5,000 | 47% | 11,000 | 36% | 14,500 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | Sunday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,309 | 92% | 3,600 | 47% | 7,000 | 37% | 9,060 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,616 | 55% | 11,960 | 47% | 14,000 | 37% | 18,120 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Weekday | 5:45 AM to 6:45 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 660 | 92% | 720 | 47% | 1,400 | 36% | 1,812 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,435 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Jamaica local | Hewes St | Marcy Av | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,888 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| 8 Av express | W 4 St-Wash Sq | 14 St | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,107 | 56% | 10,850 | 47% | 13,050 | 34% | 18,225 |
| Canarsie | Morgan Av | Montrose Av | Weekday | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 8,666 | 47% | 18,560 | 47% | 18,560 | 34% | 25,152 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | Weekday | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 9,282 | 57% | 16,180 | 47% | 19,900 | 35% | 26,646 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 9,304 | 58% | 16,050 | 47% | 19,950 | 35% | 26,859 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | Weekday | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,692 | 54% | 12,500 | 46% | 14,500 | 34% | 19,650 |
| Fulton St express | Broadway Junction | Utica Av | Weekday | 6:30 AM to 7:30 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 7,356 | 51% | 14,350 | 46% | 15,950 | 33% | 22,275 |
| Lexington Av local | 28 St | 33 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,073 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Pelham express | 3 Av-138 St | Hunts Point Av | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 4,050 | 53% | 7,600 | 46% | 8,800 | 35% | 11,600 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | Saturday | 5:45 PM to 6:45 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 6,339 | 121% | 5,239 | 46% | 13,813 | 34% | 18,877 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 4:30 AM to 5:30 AM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 504 | 101% | 500 | 46% | 1,100 | 35% | 1,450 |
| Lexington Av local | 86 St | 77 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,575 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | Weekday | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,771 | 53% | 10,840 | 46% | 12,600 | 35% | 16,308 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,311 | 120% | 2,750 | 46% | 7,250 | 33% | 10,125 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 9,584 | 46% | 21,000 | 46% | 21,000 | 35% | 27,180 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,020 | 100% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | Weekday | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,984 | 120% | 1,650 | 46% | 4,350 | 34% | 5,895 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,515 | 51% | 8,800 | 46% | 9,900 | 35% | 13,050 |
| Jerome Av local | 167 St | 170 St | Weekday | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 4,512 | 100% | 4,500 | 46% | 9,900 | 35% | 13,050 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,843 | 54% | 20,120 | 46% | 23,800 | 35% | 30,804 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,362 | 56% | 18,480 | 45% | 22,800 | 34% | 30,696 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | Weekday | 4:00 PM to 5:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 7,996 | 52% | 15,300 | 45% | 17,600 | 34% | 23,200 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | Saturday | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,988 | 100% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 3,284 | 119% | 2,750 | 45% | 7,250 | 32% | 10,125 |
| Lexington Av local | 68 St-Hunter College | 77 St | Weekday | 6:00 AM to 7:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 2,985 | 100% | 3,000 | 45% | 6,600 | 34% | 8,700 |
| Broadway local | 49 St | Times Sq-42 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,426 | 101% | 6,350 | 45% | 14,250 | 34% | 18,885 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,952 | 47% | 12,600 | 45% | 13,200 | 34% | 17,400 |
| Canarsie | Montrose Av | Morgan Av | Weekday | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,876 | 45% | 19,720 | 45% | 19,720 | 33% | 26,724 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | Weekday | 8:30 AM to 9:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 3,958 | 52% | 7,600 | 45% | 8,800 | 34% | 11,600 |
| Jamaica local | Lorimer St | Hewes St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,692 | 54% | 8,680 | 45% | 10,440 | 33% | 14,148 |
| Canarsie | Jefferson St | Morgan Av | Weekday | 6:45 AM to 7:45 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 7,290 | 46% | 15,920 | 45% | 16,240 | 33% | 22,008 |
| Lexington Av local | 23 St-Baruch College | 28 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,936 | 99% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,113 | 56% | 7,287 | 45% | 9,188 | 32% | 12,673 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 9,334 | 54% | 17,360 | 45% | 20,880 | 33% | 28,296 |
| Broadway-7 Av local | 86 St | 96 St | Weekday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,916 | 98% | 5,000 | 45% | 11,000 | 34% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | Weekday | 7:15 AM to 8:15 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,879 | 45% | 15,200 | 45% | 15,400 | 34% | 20,300 |
| 4 Av local | Union St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,826 | 54% | 10,850 | 45% | 13,050 | 33% | 17,685 |
| Jerome Av local | 170 St | 167 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,375 | 46% | 13,900 | 45% | 14,300 | 34% | 18,850 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | Weekday | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 4,896 | 50% | 9,700 | 45% | 11,000 | 34% | 14,500 |
| Jamaica local | Myrtle Av | Flushing Av | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,639 | 53% | 8,680 | 44% | 10,440 | 33% | 14,148 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | Weekday | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,576 | 56% | 4,600 | 44% | 5,800 | 32% | 8,100 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | Saturday | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,288 | 97% | 4,400 | 44% | 9,680 | 34% | 12,760 |
| 8 Av express | 145 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,719 | 55% | 6,720 | 44% | 8,400 | 34% | 10,872 |
| Flushing express | Junction Blvd | 74 St-Broadway | Weekday | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 6,953 | 45% | 15,290 | 44% | 15,730 | 34% | 20,735 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | Weekday | 8:45 AM to 9:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,423 | 54% | 17,330 | 44% | 21,350 | 33% | 28,671 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | Weekday | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,275 | 44% | 16,500 | 44% | 16,500 | 33% | 21,750 |
| Broadway-7 Av local | 23 St | 28 St | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,841 | 97% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Brighton local | Parkside Av | Prospect Park | Weekday | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,899 | 53% | 9,280 | 44% | 11,200 | 34% | 14,496 |
| Astoria | 36 Av | 39 Av-Dutch Kills | Weekday | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 9,171 | 44% | 21,000 | 44% | 21,000 | 34% | 27,180 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,799 | 96% | 5,000 | 44% | 11,000 | 33% | 14,500 |
| Jamaica local | Flushing Av | Lorimer St | Weekday | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,555 | 52% | 8,680 | 44% | 10,440 | 32% | 14,148 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | Weekday | 3:30 PM to 4:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,279 | 47% | 11,300 | 44% | 12,100 | 33% | 15,950 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,578 | 53% | 20,130 | 44% | 24,250 | 32% | 32,721 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 3,046 | 85% | 3,600 | 44% | 7,000 | 34% | 9,060 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,198 | 98% | 6,350 | 43% | 14,250 | 33% | 18,885 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | Saturday | 3:00 PM to 4:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 3,043 | 85% | 3,600 | 43% | 7,000 | 34% | 9,060 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | Weekday | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,994 | 55% | 7,287 | 43% | 9,188 | 32% | 12,673 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Weekday | 11:00 PM to 12:00 AM | 1 ![Q](/src/mta_od_data/bullets/Q.svg) | 1.0 | 608 | 84% | 720 | 43% | 1,400 | 34% | 1,812 |
| Pelham express | Parkchester | Hunts Point Av | Weekday | 5:30 AM to 6:30 AM | 2 ![6X](/src/mta_od_data/bullets/6X.svg) | 2.0 | 955 | 95% | 1,000 | 43% | 2,200 | 33% | 2,900 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Sunday | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,909 | 95% | 2,000 | 43% | 4,400 | 33% | 5,800 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| 8 Av express | W 4 St-Wash Sq | Canal St | Saturday | 4:15 PM to 5:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 3,750 | 114% | 3,300 | 43% | 8,700 | 31% | 12,150 |
| Brighton express | Church Av | Newkirk Plaza | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 4,370 | 54% | 8,050 | 43% | 10,150 | 31% | 14,175 |
| Canarsie | 6 Av | 14 St-Union Sq | Weekday | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,482 | 43% | 19,720 | 43% | 19,720 | 32% | 26,724 |
| Queens Blvd local | 36 St | Steinway St | Saturday | 10:45 PM to 11:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 5,613 | 113% | 4,950 | 43% | 13,050 | 32% | 17,685 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,671 | 95% | 6,000 | 43% | 13,200 | 33% | 17,400 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,401 | 43% | 22,000 | 43% | 22,000 | 32% | 29,000 |
| SAS Phase 1 | 86 St | 72 St | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,577 | 49% | 13,520 | 43% | 15,400 | 33% | 19,932 |
| Flushing local | 111 St | 103 St-Corona Plaza | Saturday | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,133 | 94% | 4,400 | 43% | 9,680 | 32% | 12,760 |
| Canarsie | DeKalb Av | Jefferson St | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,409 | 43% | 19,720 | 43% | 19,720 | 31% | 26,724 |
| 8 Av local | 50 St | 42 St-PABT | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,889 | 112% | 5,239 | 43% | 13,813 | 31% | 18,877 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,559 | 51% | 10,850 | 43% | 13,050 | 31% | 17,685 |
| 8 Av express | 145 St | 168 St | Weekday | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,940 | 54% | 9,200 | 43% | 11,600 | 30% | 16,200 |
| Jamaica local | Marcy Av | Hewes St | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,976 | 112% | 1,760 | 43% | 4,640 | 31% | 6,288 |
| Sea Beach | 8 Av | 59 St | Weekday | 8:15 AM to 9:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 4,173 | 52% | 8,000 | 43% | 9,800 | 33% | 12,684 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | Saturday | 11:45 PM to 12:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,405 | 94% | 1,500 | 43% | 3,300 | 32% | 4,350 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| Canarsie | Morgan Av | Jefferson St | Weekday | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 6,876 | 43% | 15,920 | 42% | 16,240 | 31% | 22,008 |
| Culver local | Carroll St | Bergen St | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 9,209 | 49% | 18,950 | 42% | 21,750 | 31% | 29,715 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | Weekday | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 8,830 | 47% | 18,800 | 42% | 20,900 | 32% | 27,550 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | Weekday | 6:45 AM to 7:45 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,636 | 46% | 10,000 | 42% | 11,000 | 32% | 14,500 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,849 | 92% | 2,000 | 42% | 4,400 | 32% | 5,800 |
| Pelham express | Parkchester | Hunts Point Av | Weekday | 5:45 AM to 6:45 AM | 3 ![6X](/src/mta_od_data/bullets/6X.svg) | 3.0 | 1,386 | 92% | 1,500 | 42% | 3,300 | 32% | 4,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | Weekday | 7:00 AM to 8:00 AM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,436 | 42% | 15,200 | 42% | 15,400 | 32% | 20,300 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,890 | 50% | 17,740 | 42% | 21,300 | 31% | 28,458 |
| Flushing express | Junction Blvd | Mets-Willets Point | Weekday | 4:45 PM to 5:45 PM | 10 ![7X](/src/mta_od_data/bullets/7X.svg) | 10.0 | 5,048 | 46% | 11,000 | 42% | 12,100 | 32% | 15,950 |
| Jerome Av local | 170 St | Mt Eden Av | Weekday | 3:15 PM to 4:15 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 4,130 | 92% | 4,500 | 42% | 9,900 | 32% | 13,050 |
| Eastern Pkwy express | Nevins St | Borough Hall | Weekday | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,553 | 44% | 23,900 | 42% | 25,300 | 32% | 33,350 |
| Culver local | Jay St-MetroTech | Bergen St | Saturday | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,000 | 109% | 2,750 | 41% | 7,250 | 31% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | Weekday | 5:45 PM to 6:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,631 | 50% | 9,280 | 41% | 11,200 | 32% | 14,496 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Saturday | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,273 | 91% | 2,500 | 41% | 5,500 | 31% | 7,250 |
| Jamaica local | Hewes St | Lorimer St | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,915 | 109% | 1,760 | 41% | 4,640 | 30% | 6,288 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | Weekday | 4:30 AM to 5:30 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) 1 ![F](/src/mta_od_data/bullets/F.svg) | 2.0 | 1,195 | 109% | 1,100 | 41% | 2,900 | 30% | 3,930 |
| Eastern Pkwy express | Atlantic Av | Nevins St | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 9,961 | 44% | 22,600 | 41% | 24,200 | 31% | 31,900 |
| Queens Blvd local | Steinway St | 46 St | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 5,362 | 108% | 4,950 | 41% | 13,050 | 30% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 4,025 | 50% | 8,000 | 41% | 9,800 | 32% | 12,684 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | Weekday | 7:00 AM to 8:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 5,420 | 43% | 12,600 | 41% | 13,200 | 31% | 17,400 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | Weekday | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,084 | 52% | 4,025 | 41% | 5,075 | 29% | 7,088 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | Weekday | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,170 | 48% | 10,840 | 41% | 12,600 | 32% | 16,308 |
| White Plains Rd local | Prospect Av | Jackson Av | Sunday | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,805 | 90% | 2,000 | 41% | 4,400 | 31% | 5,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | Saturday | 1:15 PM to 2:15 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 5,459 | 90% | 6,050 | 41% | 13,310 | 31% | 17,545 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,735 | 49% | 17,740 | 41% | 21,300 | 31% | 28,458 |
| 8 Av local | 23 St | 34 St-Penn Station | Saturday | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,659 | 108% | 5,239 | 41% | 13,813 | 30% | 18,877 |
| Broadway-7 Av local | 18 St | 23 St | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,506 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| 4 Av local | Atlantic Av | Union St | Weekday | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,745 | 52% | 9,200 | 41% | 11,600 | 30% | 15,720 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | Saturday | 12:30 PM to 1:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 4,499 | 90% | 5,000 | 41% | 11,000 | 31% | 14,500 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 10,341 | 43% | 23,900 | 41% | 25,300 | 31% | 33,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 4,045 | 46% | 8,800 | 41% | 9,900 | 31% | 13,050 |
| White Plains Rd local | Jackson Av | Prospect Av | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 4,044 | 48% | 8,500 | 41% | 9,900 | 31% | 13,050 |
| Jerome Av local | Mt Eden Av | 170 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,836 | 42% | 13,900 | 41% | 14,300 | 31% | 18,850 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,958 | 108% | 2,750 | 41% | 7,250 | 29% | 10,125 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,425 | 51% | 6,720 | 41% | 8,400 | 32% | 10,872 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | Saturday | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,952 | 107% | 2,750 | 41% | 7,250 | 30% | 9,825 |
| Broadway local | Times Sq-42 St | 49 St | Saturday | 6:45 PM to 7:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,794 | 91% | 6,350 | 41% | 14,250 | 31% | 18,885 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | Weekday | 6:45 AM to 7:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 3,282 | 51% | 6,440 | 40% | 8,120 | 30% | 11,004 |
| 8 Av local | 14 St | 23 St | Saturday | 7:00 PM to 8:00 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 6,110 | 106% | 5,737 | 40% | 15,126 | 30% | 20,688 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | Saturday | 5:15 PM to 6:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,579 | 106% | 5,239 | 40% | 13,813 | 30% | 18,877 |
| Astoria | 39 Av-Dutch Kills | 36 Av | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,827 | 79% | 3,600 | 40% | 7,000 | 31% | 9,060 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | Weekday | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 10,202 | 43% | 23,900 | 40% | 25,300 | 31% | 33,350 |
| Broadway-7 Av local | 79 St | 72 St | Weekday | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,433 | 89% | 5,000 | 40% | 11,000 | 31% | 14,500 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,430 | 89% | 5,000 | 40% | 11,000 | 31% | 14,500 |
| Queens Blvd local | 46 St | Northern Blvd | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,830 | 106% | 5,500 | 40% | 14,500 | 30% | 19,650 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | Weekday | 8:15 AM to 9:15 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 12 ![E](/src/mta_od_data/bullets/E.svg) | 25.0 | 14,566 | 43% | 34,250 | 40% | 36,250 | 30% | 49,125 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 3,258 | 51% | 6,440 | 40% | 8,120 | 30% | 11,004 |
| Jamaica local | Lorimer St | Flushing Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,856 | 105% | 1,760 | 40% | 4,640 | 30% | 6,288 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | Saturday | 11:45 PM to 12:45 AM | 3 ![2](/src/mta_od_data/bullets/2.svg) | 3.0 | 1,319 | 88% | 1,500 | 40% | 3,300 | 30% | 4,350 |
| Jerome Av local | Mt Eden Av | 176 St | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,394 | 44% | 10,000 | 40% | 11,000 | 30% | 14,500 |
| Astoria | Broadway | 36 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 8,365 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,880 | 45% | 17,600 | 40% | 19,800 | 30% | 26,100 |
| 8 Av local | 72 St | 81 St | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,884 | 105% | 2,750 | 40% | 7,250 | 28% | 10,125 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 3:30 PM to 4:30 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 436 | 48% | 900 | 40% | 1,100 | 30% | 1,450 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,647 | 89% | 6,350 | 40% | 14,250 | 30% | 18,885 |
| Broadway-7 Av local | 14 St | 18 St | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,356 | 87% | 5,000 | 40% | 11,000 | 30% | 14,500 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,677 | 39% | 11,880 | 39% | 11,880 | 30% | 15,660 |
| Queens Blvd local | Northern Blvd | 65 St | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,707 | 104% | 5,500 | 39% | 14,500 | 29% | 19,650 |
| Pelham local | Brook Av | 3 Av-138 St | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,460 | 86% | 4,000 | 39% | 8,800 | 30% | 11,600 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,340 | 45% | 16,400 | 39% | 18,700 | 30% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | Weekday | 3:30 PM to 4:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,747 | 42% | 11,300 | 39% | 12,100 | 30% | 15,950 |
| Brighton local | Church Av | Parkside Av | Weekday | 8:30 AM to 9:30 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 4,392 | 47% | 9,280 | 39% | 11,200 | 30% | 14,496 |
| Fulton St local | Franklin Av | Nostrand Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,837 | 103% | 2,750 | 39% | 7,250 | 28% | 10,125 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,536 | 49% | 9,200 | 39% | 11,600 | 28% | 16,200 |
| Canarsie | Jefferson St | DeKalb Av | Weekday | 4:15 PM to 5:15 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 6,799 | 39% | 17,400 | 39% | 17,400 | 29% | 23,580 |
| Jamaica express | Myrtle Av | Marcy Av | Weekday | 6:30 AM to 7:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 1,359 | 49% | 2,760 | 39% | 3,480 | 29% | 4,716 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | Weekday | 8:45 AM to 9:45 AM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 9,845 | 44% | 22,446 | 39% | 25,276 | 28% | 35,163 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | Weekday | 5:45 AM to 6:45 AM | 3 ![4](/src/mta_od_data/bullets/4.svg) | 3.0 | 1,285 | 86% | 1,500 | 39% | 3,300 | 30% | 4,350 |
| Culver express | Jay St-MetroTech | 7 Av | Weekday | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 564 | 49% | 1,150 | 39% | 1,450 | 29% | 1,965 |
| Brighton local | Prospect Park | Parkside Av | Weekday | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,809 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,816 | 102% | 2,750 | 39% | 7,250 | 29% | 9,825 |
| Flushing local | 111 St | Mets-Willets Point | Weekday | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,289 | 46% | 7,150 | 39% | 8,470 | 29% | 11,165 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | Weekday | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,806 | 48% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,684 | 44% | 17,600 | 39% | 19,800 | 29% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | Weekday | 8:30 AM to 9:30 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,793 | 47% | 8,000 | 39% | 9,800 | 30% | 12,684 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,611 | 102% | 5,500 | 39% | 14,500 | 29% | 19,650 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | Weekday | 7:00 AM to 8:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,329 | 47% | 9,280 | 39% | 11,200 | 30% | 14,496 |
| Brighton express | Kings Hwy | Newkirk Plaza | Weekday | 8:00 AM to 9:00 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) | 8.0 | 4,475 | 49% | 9,200 | 39% | 11,600 | 28% | 16,200 |
| 4 Av local | 45 St | 36 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,013 | 46% | 10,850 | 38% | 13,050 | 28% | 17,685 |
| White Plains Rd local | Intervale Av | Prospect Av | Sunday | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,689 | 84% | 2,000 | 38% | 4,400 | 29% | 5,800 |
| Jerome Av local | 176 St | Mt Eden Av | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,478 | 39% | 13,900 | 38% | 14,300 | 29% | 18,850 |
| Flushing local | Mets-Willets Point | 111 St | Saturday | 10:00 PM to 11:00 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 3,697 | 84% | 4,400 | 38% | 9,680 | 29% | 12,760 |
| Queens Blvd local | Queens Plaza | 36 St | Saturday | 10:15 PM to 11:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,767 | 101% | 2,750 | 38% | 7,250 | 28% | 9,825 |
| 4 Av local | 4 Av-9 St | Union St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,971 | 46% | 10,850 | 38% | 13,050 | 28% | 17,685 |
| Jamaica local | Kosciuszko St | Myrtle Av | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 3,532 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| Broadway: Canal St to Prince St | Prince St | Canal St | Weekday | 11:15 PM to 12:15 AM | 3 ![Q](/src/mta_od_data/bullets/Q.svg) | 3.0 | 1,594 | 74% | 2,160 | 38% | 4,200 | 29% | 5,436 |
| Broadway local | Prince St | 8 St-NYU | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,406 | 85% | 6,350 | 38% | 14,250 | 29% | 18,885 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | Weekday | 7:45 AM to 8:45 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 9,175 | 41% | 22,600 | 38% | 24,200 | 29% | 31,900 |
| Broadway-7 Av local | 28 St | 23 St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,993 | 83% | 6,000 | 38% | 13,200 | 29% | 17,400 |
| White Plains Rd local | Prospect Av | Intervale Av | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,574 | 44% | 10,300 | 38% | 12,100 | 29% | 15,950 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 4,233 | 46% | 9,280 | 38% | 11,200 | 29% | 14,496 |
| Jamaica local | Flushing Av | Myrtle Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,753 | 100% | 1,760 | 38% | 4,640 | 28% | 6,288 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | Weekday | 9:00 AM to 10:00 AM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 5,402 | 39% | 13,900 | 38% | 14,300 | 29% | 18,850 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | Weekday | 6:30 AM to 7:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 2,628 | 48% | 5,520 | 38% | 6,960 | 28% | 9,432 |
| 8 Av local | 81 St | 86 St | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,732 | 99% | 2,750 | 38% | 7,250 | 27% | 10,125 |
| 4 Av local | Prospect Av | 4 Av-9 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,914 | 45% | 10,850 | 38% | 13,050 | 28% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,725 | 42% | 8,800 | 38% | 9,900 | 29% | 13,050 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,446 | 42% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Sea Beach | 59 St | 8 Av | Weekday | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 3,683 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| 4 Av local | 4 Av-9 St | Prospect Av | Weekday | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 4,340 | 47% | 9,200 | 37% | 11,600 | 28% | 15,720 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,576 | 37% | 17,600 | 37% | 17,600 | 28% | 23,200 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | Saturday | 5:45 PM to 6:45 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 5,417 | 98% | 5,500 | 37% | 14,500 | 28% | 19,650 |
| White Plains Rd express | E 180 St | 3 Av-149 St | Weekday | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,340 | 38% | 13,900 | 37% | 14,300 | 28% | 18,850 |
| Pelham local | Cypress Av | Brook Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,278 | 82% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,422 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Brighton express | Newkirk Plaza | Kings Hwy | Weekday | 5:00 PM to 6:00 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,231 | 47% | 6,900 | 37% | 8,700 | 27% | 12,150 |
| Pelham express | Hunts Point Av | Parkchester | Weekday | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 3,267 | 43% | 7,600 | 37% | 8,800 | 28% | 11,600 |
| White Plains Rd local | Simpson St | Intervale Av | Sunday | 6:30 AM to 7:30 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,632 | 82% | 2,000 | 37% | 4,400 | 28% | 5,800 |
| Pelham local | E 149 St | E 143 St-St Mary's St | Weekday | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,850 | 81% | 3,500 | 37% | 7,700 | 28% | 10,150 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 7,326 | 42% | 17,600 | 37% | 19,800 | 28% | 26,100 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | Weekday | 5:30 AM to 6:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,604 | 97% | 1,650 | 37% | 4,350 | 27% | 5,895 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,341 | 43% | 12,500 | 37% | 14,500 | 27% | 19,650 |
| Broadway-7 Av local | 86 St | 79 St | Weekday | 2:15 PM to 3:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 4,050 | 81% | 5,000 | 37% | 11,000 | 28% | 14,500 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | Weekday | 6:45 AM to 7:45 AM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 5,543 | 38% | 14,440 | 37% | 15,080 | 27% | 20,436 |
| 53 St | 7 Av | 50 St | Saturday | 3:15 PM to 4:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,663 | 97% | 2,750 | 37% | 7,250 | 27% | 9,825 |
| Fulton St express | Broadway Junction | Euclid Av | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 4,251 | 46% | 9,200 | 37% | 11,600 | 26% | 16,200 |
| 8 Av local | 34 St-Penn Station | 23 St | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,777 | 97% | 4,950 | 37% | 13,050 | 27% | 17,985 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,218 | 80% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| Jerome Av local | 176 St | Burnside Av | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,021 | 40% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| 4 Av local | Union St | 4 Av-9 St | Weekday | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,767 | 44% | 10,850 | 37% | 13,050 | 27% | 17,685 |
| 8 Av local | Canal St | Chambers St | Saturday | 5:30 PM to 6:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,397 | 96% | 2,489 | 37% | 6,563 | 26% | 9,052 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | Weekday | 5:45 PM to 6:45 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,577 | 45% | 8,000 | 37% | 9,800 | 28% | 12,684 |
| Pelham local | Longwood Av | E 149 St | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,210 | 80% | 4,000 | 36% | 8,800 | 28% | 11,600 |
| Nassau St | Delancey St-Essex St | Bowery | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,229 | 42% | 10,000 | 36% | 11,600 | 27% | 15,720 |
| Broadway local | 57 St-7 Av | 49 St | Saturday | 4:30 PM to 5:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,185 | 82% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| White Plains Rd local | Intervale Av | Simpson St | Weekday | 4:00 PM to 5:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,802 | 42% | 11,500 | 36% | 13,200 | 28% | 17,400 |
| SAS Phase 1 | 72 St | 86 St | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,084 | 43% | 11,960 | 36% | 14,000 | 28% | 18,120 |
| Astoria | 36 Av | Broadway | Saturday | 5:15 PM to 6:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,541 | 71% | 3,600 | 36% | 7,000 | 28% | 9,060 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,751 | 41% | 16,500 | 36% | 18,700 | 27% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | Weekday | 8:30 AM to 9:30 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,568 | 41% | 8,800 | 36% | 9,900 | 27% | 13,050 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | Weekday | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,531 | 40% | 18,800 | 36% | 20,900 | 27% | 27,550 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | Weekday | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 2,090 | 95% | 2,200 | 36% | 5,800 | 26% | 8,100 |
| 4 Av local | 36 St | 45 St | Weekday | 4:30 PM to 5:30 PM | 7 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 3,650 | 45% | 8,050 | 36% | 10,150 | 27% | 13,755 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | Weekday | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,950 | 39% | 10,000 | 36% | 11,000 | 27% | 14,500 |
| Fulton St express | Euclid Av | Broadway Junction | Weekday | 5:30 AM to 6:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,603 | 95% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | Weekday | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,707 | 41% | 16,400 | 36% | 18,700 | 27% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | Weekday | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,335 | 38% | 11,300 | 36% | 12,100 | 27% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,505 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| 8 Av local | 86 St | 96 St | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,587 | 94% | 2,750 | 36% | 7,250 | 26% | 10,125 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,166 | 41% | 12,500 | 36% | 14,500 | 26% | 19,650 |
| Nassau St | Bowery | Canal St | Weekday | 8:30 AM to 9:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,713 | 43% | 8,680 | 36% | 10,440 | 26% | 14,148 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | Saturday | 5:00 PM to 6:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,067 | 80% | 6,350 | 36% | 14,250 | 27% | 18,885 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,948 | 78% | 2,500 | 35% | 5,500 | 27% | 7,250 |
| Pelham local | Hunts Point Av | Longwood Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,116 | 78% | 4,000 | 35% | 8,800 | 27% | 11,600 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,995 | 35% | 19,800 | 35% | 19,800 | 27% | 26,100 |
| Culver local | Smith-9 Sts | Carroll St | Weekday | 8:15 AM to 9:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 7,419 | 41% | 17,925 | 35% | 21,025 | 26% | 28,762 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | Weekday | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 6,969 | 40% | 17,600 | 35% | 19,800 | 27% | 26,100 |
| 8 Av express | 125 St | 145 St | Saturday | 5:15 PM to 6:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,463 | 68% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| Eastern Pkwy local | Nevins St | Hoyt St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,580 | 40% | 16,400 | 35% | 18,700 | 27% | 24,650 |
| Brighton local | Parkside Av | Church Av | Weekday | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 3,446 | 43% | 8,000 | 35% | 9,800 | 27% | 12,684 |
| Culver local | Bergen St | Carroll St | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 7,136 | 42% | 17,100 | 35% | 20,300 | 26% | 27,750 |
| 8 Av local | 23 St | 14 St | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,092 | 93% | 5,500 | 35% | 14,500 | 26% | 19,950 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,851 | 44% | 6,440 | 35% | 8,120 | 26% | 11,004 |
| Culver local | 4 Av-9 St | Smith-9 Sts | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 7,630 | 40% | 18,950 | 35% | 21,750 | 26% | 29,715 |
| Concourse local | 145 St | 155 St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,454 | 68% | 3,600 | 35% | 7,000 | 27% | 9,060 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | Weekday | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,908 | 42% | 9,280 | 35% | 11,200 | 27% | 14,496 |
| Lexington Av local | Astor Pl | Bleecker St | Saturday | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,835 | 77% | 5,000 | 35% | 11,000 | 26% | 14,500 |
| Eastern Pkwy local | Hoyt St | Borough Hall | Weekday | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,902 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| Dyre Av | Morris Park | E 180 St | Weekday | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 2,300 | 43% | 5,400 | 35% | 6,600 | 26% | 8,700 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | Weekday | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 5,654 | 36% | 15,920 | 35% | 16,240 | 26% | 22,008 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | Weekday | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,231 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | Weekday | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,228 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| Lexington Av local | 96 St | 86 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,258 | 35% | 20,900 | 35% | 20,900 | 26% | 27,550 |
| Canarsie | 14 St-Union Sq | 6 Av | Weekday | 8:45 AM to 9:45 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 7,640 | 35% | 22,040 | 35% | 22,040 | 26% | 29,868 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | Weekday | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,397 | 42% | 8,000 | 35% | 9,800 | 27% | 12,684 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,707 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | Weekday | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,353 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | Weekday | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,506 | 44% | 8,050 | 35% | 10,150 | 25% | 14,175 |
| 8 Av local | Chambers St | Canal St | Sunday | 12:00 PM to 1:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,266 | 91% | 2,489 | 35% | 6,563 | 25% | 9,052 |
| 4 Av local | Prospect Av | 25 St | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,502 | 91% | 2,750 | 35% | 7,250 | 25% | 9,825 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | Weekday | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,345 | 40% | 10,840 | 34% | 12,600 | 27% | 16,308 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | Weekday | 3:30 PM to 4:30 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,995 | 40% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,908 | 77% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,408 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| White Plains Rd express | 3 Av-149 St | E 180 St | Weekday | 4:00 PM to 5:00 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 1,891 | 42% | 4,500 | 34% | 5,500 | 26% | 7,250 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | Saturday | 2:30 PM to 3:30 PM | 11 ![7](/src/mta_od_data/bullets/7.svg) | 11.0 | 4,567 | 75% | 6,050 | 34% | 13,310 | 26% | 17,545 |
| Eastern Pkwy local | Atlantic Av | Nevins St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,790 | 39% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| 4 Av local | 25 St | Prospect Av | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,464 | 41% | 10,850 | 34% | 13,050 | 25% | 17,685 |
| Jamaica local | Gates Av | Kosciuszko St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,563 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Lexington Av local | 77 St | 86 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,998 | 34% | 17,600 | 34% | 17,600 | 26% | 23,200 |
| Lexington Av local | 86 St | 96 St | Weekday | 6:15 AM to 7:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,623 | 75% | 3,500 | 34% | 7,700 | 26% | 10,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | Weekday | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 3,367 | 38% | 8,800 | 34% | 9,900 | 26% | 13,050 |
| Nostrand Av | Sterling St | President St | Weekday | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 6,334 | 39% | 16,400 | 34% | 18,700 | 26% | 24,650 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,608 | 40% | 6,500 | 34% | 7,700 | 26% | 10,150 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | Saturday | 2:45 PM to 3:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,822 | 76% | 6,350 | 34% | 14,250 | 26% | 18,885 |
| 8 Av local | 96 St | 103 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,450 | 89% | 2,750 | 34% | 7,250 | 24% | 10,125 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,687 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Broadway-7 Av local | 96 St | 86 St | Weekday | 6:45 AM to 7:45 AM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 4,081 | 36% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| Jamaica express | Marcy Av | Myrtle Av | Weekday | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,517 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Broadway-7 Av local | 23 St | 18 St | Saturday | 6:15 PM to 7:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,701 | 74% | 5,000 | 34% | 11,000 | 26% | 14,500 |
| Jerome Av local | Burnside Av | 176 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,811 | 35% | 13,900 | 34% | 14,300 | 26% | 18,850 |
| White Plains Rd local | Simpson St | Freeman St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,434 | 40% | 11,200 | 34% | 13,200 | 25% | 17,400 |
| Flushing express | Mets-Willets Point | Junction Blvd | Weekday | 7:45 AM to 8:45 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 5,267 | 34% | 15,290 | 33% | 15,730 | 25% | 20,735 |
| 8 Av local | 86 St | 81 St | Saturday | 6:00 PM to 7:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,194 | 88% | 2,489 | 33% | 6,563 | 24% | 9,052 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | Weekday | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,815 | 36% | 16,200 | 33% | 17,400 | 25% | 23,580 |
| Nostrand Av | President St | Sterling St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,837 | 73% | 2,500 | 33% | 5,500 | 25% | 7,250 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,724 | 40% | 9,280 | 33% | 11,200 | 26% | 14,496 |
| Eastern Pkwy express | Nevins St | Atlantic Av | Weekday | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,939 | 37% | 18,800 | 33% | 20,900 | 25% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | Weekday | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,567 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,691 | 42% | 6,440 | 33% | 8,120 | 24% | 11,004 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | Saturday | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,401 | 87% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,400 | 87% | 2,750 | 33% | 7,250 | 24% | 10,125 |
| Lexington Av local | Spring St | Bleecker St | Saturday | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 3,635 | 73% | 5,000 | 33% | 11,000 | 25% | 14,500 |
| 4 Av local | 53 St | 45 St | Weekday | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,830 | 42% | 9,200 | 33% | 11,600 | 24% | 15,720 |
| Broadway local | 49 St | 57 St-7 Av | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,702 | 74% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Concourse local | 161 St-Yankee Stadium | 167 St | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,307 | 64% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Concourse local | 155 St | 145 St | Saturday | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,306 | 64% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Nassau St | Bowery | Delancey St-Essex St | Saturday | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,523 | 87% | 1,760 | 33% | 4,640 | 24% | 6,288 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,662 | 41% | 6,440 | 33% | 8,120 | 24% | 11,004 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,376 | 86% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,669 | 40% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| Nassau St | Canal St | Bowery | Saturday | 11:15 PM to 12:15 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 1,519 | 86% | 1,760 | 33% | 4,640 | 24% | 6,288 |
| Broadway local | 8 St-NYU | Prince St | Saturday | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,663 | 73% | 6,350 | 33% | 14,250 | 25% | 18,885 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | Weekday | 3:30 PM to 4:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,596 | 36% | 10,000 | 33% | 11,000 | 25% | 14,500 |
| 4 Av local | 25 St | 36 St | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,366 | 86% | 2,750 | 33% | 7,250 | 24% | 9,825 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | Weekday | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,870 | 38% | 7,600 | 33% | 8,800 | 25% | 11,600 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Saturday | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,276 | 63% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| 8 Av local | W 4 St-Wash Sq | 14 St | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,489 | 86% | 5,239 | 32% | 13,813 | 24% | 18,877 |
| Myrtle Av | Central Av | Myrtle Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,015 | 41% | 7,360 | 32% | 9,280 | 24% | 12,576 |
| Fulton St local | Utica Av | Kingston-Throop Avs | Weekday | 4:45 AM to 5:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 1,413 | 86% | 1,650 | 32% | 4,350 | 23% | 6,075 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,420 | 36% | 17,600 | 32% | 19,800 | 25% | 26,100 |
| White Plains Rd local | Freeman St | Simpson St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,425 | 71% | 2,000 | 32% | 4,400 | 25% | 5,800 |
| 4 Av local | 36 St | 25 St | Weekday | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,221 | 39% | 10,850 | 32% | 13,050 | 24% | 17,685 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,113 | 35% | 20,100 | 32% | 22,000 | 25% | 29,000 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,683 | 85% | 5,500 | 32% | 14,500 | 24% | 19,650 |
| Fulton St local | Nostrand Av | Franklin Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,873 | 85% | 2,200 | 32% | 5,800 | 23% | 8,100 |
| Broadway: Canal St to Prince St | Canal St | Prince St | Saturday | 1:45 PM to 2:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 2,257 | 63% | 3,600 | 32% | 7,000 | 25% | 9,060 |
| Brighton local | Beverley Rd | Church Av | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,061 | 37% | 10,840 | 32% | 12,600 | 25% | 16,308 |
| Pelham local | Whitlock Av | Hunts Point Av | Weekday | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,833 | 71% | 4,000 | 32% | 8,800 | 24% | 11,600 |
| Lexington Av local | 103 St | 96 St | Weekday | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,043 | 32% | 22,000 | 32% | 22,000 | 24% | 29,000 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | Saturday | 2:15 PM to 3:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,551 | 72% | 6,350 | 32% | 14,250 | 24% | 18,885 |
| 8 Av local | 103 St | 110 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,315 | 84% | 2,750 | 32% | 7,250 | 23% | 10,125 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | Saturday | 4:45 PM to 5:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,313 | 84% | 2,750 | 32% | 7,250 | 24% | 9,825 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,203 | 33% | 12,600 | 32% | 13,200 | 24% | 17,400 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | Weekday | 4:15 PM to 5:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,952 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Jerome Av local | Burnside Av | 183 St | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,497 | 35% | 10,000 | 32% | 11,000 | 24% | 14,500 |
| Jamaica local | Myrtle Av | Kosciuszko St | Weekday | 6:15 PM to 7:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,577 | 84% | 3,080 | 32% | 8,120 | 23% | 11,004 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | Weekday | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,511 | 34% | 16,200 | 32% | 17,400 | 23% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | Weekday | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,507 | 34% | 16,200 | 32% | 17,400 | 23% | 23,580 |
| Eastern Pkwy local | Bergen St | Atlantic Av | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,910 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,121 | 38% | 10,850 | 32% | 13,050 | 23% | 17,685 |
| Broadway-7 Av local | 18 St | 14 St | Saturday | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,469 | 69% | 5,000 | 32% | 11,000 | 24% | 14,500 |
| White Plains Rd local | Freeman St | 174 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 4,160 | 37% | 11,200 | 32% | 13,200 | 24% | 17,400 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,766 | 36% | 7,600 | 31% | 8,800 | 24% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | Weekday | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 3,177 | 83% | 3,850 | 31% | 10,150 | 22% | 14,175 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,837 | 35% | 16,500 | 31% | 18,700 | 24% | 24,650 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,534 | 39% | 6,440 | 31% | 8,120 | 23% | 11,004 |
| Eastern Pkwy local | Hoyt St | Nevins St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,143 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| 4 Av local | 45 St | 53 St | Weekday | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,588 | 39% | 9,200 | 31% | 11,600 | 23% | 15,720 |
| Eastern Pkwy local | Atlantic Av | Bergen St | Saturday | 7:15 PM to 8:15 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 3,401 | 68% | 5,000 | 31% | 11,000 | 23% | 14,500 |
| Eastern Pkwy local | Borough Hall | Hoyt St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,115 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,791 | 81% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Eastern Pkwy express | Borough Hall | Nevins St | Weekday | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,106 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Lexington Av local | 110 St | 103 St | Weekday | 7:45 AM to 8:45 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 6,103 | 31% | 19,800 | 31% | 19,800 | 23% | 26,100 |
| White Plains Rd local | E 180 St | Bronx Park East | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 2,709 | 36% | 7,600 | 31% | 8,800 | 23% | 11,600 |
| White Plains Rd local | 174 St | Freeman St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,346 | 67% | 2,000 | 31% | 4,400 | 23% | 5,800 |
| Fulton St local | Ralph Av | Utica Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,772 | 81% | 2,200 | 31% | 5,800 | 22% | 8,100 |
| Astoria | 30 Av | Broadway | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,415 | 31% | 21,000 | 31% | 21,000 | 24% | 27,180 |
| Jamaica local | Halsey St | Gates Av | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 3,189 | 37% | 8,680 | 31% | 10,440 | 23% | 14,148 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,542 | 38% | 9,200 | 31% | 11,600 | 22% | 16,200 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | Weekday | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,409 | 37% | 9,280 | 30% | 11,200 | 24% | 14,496 |
| Culver local | 7 Av | 4 Av-9 St | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,059 | 34% | 20,800 | 30% | 23,200 | 22% | 31,680 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,529 | 38% | 9,200 | 30% | 11,600 | 22% | 16,200 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | Weekday | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,470 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Queens Blvd local | 36 St | Queens Plaza | Weekday | 4:45 AM to 5:45 AM | 2 ![E](/src/mta_od_data/bullets/E.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 3.0 | 1,321 | 80% | 1,650 | 30% | 4,350 | 22% | 5,895 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,962 | 37% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| Sea Beach | 18 Av | New Utrecht Av | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,396 | 37% | 9,280 | 30% | 11,200 | 23% | 14,496 |
| Myrtle Av | Myrtle Av | Central Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,462 | 38% | 6,440 | 30% | 8,120 | 22% | 11,004 |
| Lexington Av local | 96 St | 103 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 4,990 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,988 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | Weekday | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,652 | 34% | 16,400 | 30% | 18,700 | 23% | 24,650 |
| 8 Av local | W 4 St-Wash Sq | Spring St | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,942 | 80% | 4,950 | 30% | 13,050 | 22% | 17,985 |
| Fulton St local | Kingston-Throop Avs | Utica Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,190 | 80% | 2,750 | 30% | 7,250 | 22% | 10,125 |
| Brighton local | Church Av | Beverley Rd | Weekday | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,957 | 37% | 8,000 | 30% | 9,800 | 23% | 12,684 |
| Nostrand Av | Winthrop St | Sterling St | Weekday | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 5,963 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | Weekday | 4:15 PM to 5:15 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 5,237 | 32% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Pelham local | Elder Av | Whitlock Av | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,975 | 66% | 4,500 | 30% | 9,900 | 23% | 13,050 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | Weekday | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,929 | 34% | 17,600 | 30% | 19,800 | 23% | 26,100 |
| Eastern Pkwy local | Nevins St | Atlantic Av | Saturday | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,622 | 66% | 5,500 | 30% | 12,100 | 23% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,931 | 37% | 8,000 | 30% | 9,800 | 23% | 12,684 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | Saturday | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 4 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,238 | 65% | 5,000 | 29% | 11,000 | 22% | 14,500 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | Weekday | 4:15 PM to 5:15 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 4,677 | 33% | 14,350 | 29% | 15,950 | 22% | 21,615 |
| Lexington Av local | 103 St | 110 St | Weekday | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 4,833 | 29% | 16,500 | 29% | 16,500 | 22% | 21,750 |
| Fulton St local | Rockaway Av | Ralph Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,697 | 77% | 2,200 | 29% | 5,800 | 21% | 8,100 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | Weekday | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,275 | 35% | 9,280 | 29% | 11,200 | 23% | 14,496 |
| Concourse local | 167 St | 161 St-Yankee Stadium | Saturday | 7:15 AM to 8:15 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,045 | 57% | 3,600 | 29% | 7,000 | 23% | 9,060 |
| Lexington Av local | 116 St | 110 St | Weekday | 5:15 AM to 6:15 AM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,245 | 64% | 3,500 | 29% | 7,700 | 22% | 10,150 |
| Queens Blvd local | Steinway St | 36 St | Saturday | 9:45 AM to 10:45 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 2,112 | 77% | 2,750 | 29% | 7,250 | 21% | 9,825 |
| Brighton local | Cortelyou Rd | Beverley Rd | Weekday | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,669 | 34% | 10,840 | 29% | 12,600 | 22% | 16,308 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,363 | 37% | 6,440 | 29% | 8,120 | 21% | 11,004 |
| Jerome Av local | 183 St | Burnside Av | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,156 | 30% | 13,900 | 29% | 14,300 | 22% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 3,196 | 32% | 10,000 | 29% | 11,000 | 22% | 14,500 |
| Nostrand Av | Sterling St | Winthrop St | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,597 | 64% | 2,500 | 29% | 5,500 | 22% | 7,250 |
| Culver local | Carroll St | Smith-9 Sts | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,102 | 33% | 18,375 | 29% | 21,025 | 21% | 28,702 |
| Lexington Av local | 125 St | 116 St | Weekday | 5:00 AM to 6:00 AM | 6 ![6](/src/mta_od_data/bullets/6.svg) | 6.0 | 1,914 | 64% | 3,000 | 29% | 6,600 | 22% | 8,700 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,351 | 37% | 6,440 | 29% | 8,120 | 21% | 11,004 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,359 | 32% | 20,100 | 29% | 22,000 | 22% | 29,000 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | Weekday | 8:15 AM to 9:15 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 4,679 | 29% | 15,920 | 29% | 16,240 | 21% | 22,008 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,800 | 34% | 11,200 | 29% | 13,200 | 22% | 17,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 3,782 | 30% | 12,600 | 29% | 13,200 | 22% | 17,400 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,353 | 33% | 16,400 | 29% | 18,700 | 22% | 24,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,204 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 2,195 | 34% | 6,500 | 29% | 7,700 | 22% | 10,150 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 2,190 | 34% | 6,500 | 28% | 7,700 | 22% | 10,150 |
| 8 Av local | 110 St | 116 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 2,060 | 75% | 2,750 | 28% | 7,250 | 20% | 10,125 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | Saturday | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,438 | 63% | 5,500 | 28% | 12,100 | 22% | 15,950 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | Weekday | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,248 | 62% | 2,000 | 28% | 4,400 | 22% | 5,800 |
| Sea Beach | New Utrecht Av | 18 Av | Weekday | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,780 | 35% | 8,000 | 28% | 9,800 | 22% | 12,684 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | Weekday | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 4,112 | 75% | 5,500 | 28% | 14,500 | 21% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | Weekday | 5:45 AM to 6:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,876 | 75% | 3,850 | 28% | 10,150 | 20% | 14,175 |
| 8 Av local | Spring St | Canal St | Saturday | 10:45 PM to 11:45 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 3,691 | 75% | 4,950 | 28% | 13,050 | 21% | 17,985 |
| 8 Av local | 96 St | 86 St | Saturday | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,855 | 75% | 2,489 | 28% | 6,563 | 20% | 9,052 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,687 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| Brighton local | Beverley Rd | Cortelyou Rd | Weekday | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,763 | 35% | 8,000 | 28% | 9,800 | 22% | 12,684 |
| Myrtle Av | Knickerbocker Av | Central Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,611 | 35% | 7,360 | 28% | 9,280 | 21% | 12,576 |
| Culver local | Smith-9 Sts | 4 Av-9 St | Weekday | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,120 | 32% | 18,950 | 28% | 21,750 | 21% | 29,715 |
| Concourse express | Fordham Rd | Tremont Av | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 2,362 | 35% | 6,720 | 28% | 8,400 | 22% | 10,872 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,283 | 35% | 6,440 | 28% | 8,120 | 21% | 11,004 |
| Culver express | 7 Av | Church Av | Weekday | 4:30 PM to 5:30 PM | 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 1.0 | 407 | 35% | 1,150 | 28% | 1,450 | 21% | 1,965 |
| Jerome Av local | 183 St | Fordham Rd | Weekday | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,084 | 31% | 10,000 | 28% | 11,000 | 21% | 14,500 |
| Concourse local | 167 St | 170 St | Saturday | 4:15 PM to 5:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,959 | 54% | 3,600 | 28% | 7,000 | 22% | 9,060 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,271 | 35% | 6,440 | 28% | 8,120 | 21% | 11,004 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,230 | 62% | 2,000 | 28% | 4,400 | 21% | 5,800 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 973 | 74% | 1,320 | 28% | 3,480 | 21% | 4,716 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,689 | 33% | 11,200 | 28% | 13,200 | 21% | 17,400 |
| 8 Av local | 14 St | W 4 St-Wash Sq | Saturday | 4:15 PM to 5:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,833 | 73% | 5,239 | 28% | 13,813 | 20% | 18,877 |
| Dyre Av | Pelham Pkwy | Morris Park | Weekday | 7:00 AM to 8:00 AM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,830 | 34% | 5,400 | 28% | 6,600 | 21% | 8,700 |
| Fulton St local | Broadway Junction | Rockaway Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,607 | 73% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Astoria | Broadway | 30 Av | Saturday | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,939 | 54% | 3,600 | 28% | 7,000 | 21% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | Weekday | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 4,013 | 32% | 12,500 | 28% | 14,500 | 20% | 19,650 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | Weekday | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,459 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | Saturday | 7:30 PM to 8:30 PM | 6 ![3](/src/mta_od_data/bullets/3.svg) 5 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 3,333 | 61% | 5,500 | 28% | 12,100 | 21% | 15,950 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | Weekday | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,206 | 60% | 2,000 | 27% | 4,400 | 21% | 5,800 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,907 | 35% | 5,520 | 27% | 6,960 | 20% | 9,432 |
| Lexington Av local | 110 St | 116 St | Weekday | 4:00 PM to 5:00 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 4,518 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| Fulton St local | Liberty Av | Broadway Junction | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,588 | 72% | 2,200 | 27% | 5,800 | 20% | 8,100 |
| Pelham local | 3 Av-138 St | Brook Av | Weekday | 3:15 PM to 4:15 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 2,105 | 60% | 3,500 | 27% | 7,700 | 21% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 3,160 | 34% | 9,200 | 27% | 11,600 | 20% | 16,200 |
| Queens Blvd local | 46 St | Steinway St | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 2,290 | 72% | 3,190 | 27% | 8,410 | 20% | 11,397 |
| Nostrand Av | Church Av | Winthrop St | Weekday | 7:00 AM to 8:00 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,052 | 31% | 16,400 | 27% | 18,700 | 20% | 24,650 |
| Sea Beach | 20 Av | 18 Av | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,013 | 32% | 9,280 | 27% | 11,200 | 21% | 14,496 |
| Broadway-7 Av local | Canal St | Houston St | Saturday | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,956 | 59% | 5,000 | 27% | 11,000 | 20% | 14,500 |
| Jamaica local | Kosciuszko St | Gates Av | Weekday | 6:15 PM to 7:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,487 | 71% | 3,520 | 27% | 9,280 | 20% | 12,576 |
| 8 Av local | 116 St | 125 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,942 | 71% | 2,750 | 27% | 7,250 | 19% | 10,125 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | Weekday | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,349 | 31% | 7,600 | 27% | 8,800 | 20% | 11,600 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | Weekday | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,306 | 70% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| Fulton St local | Van Siclen Av | Liberty Av | Weekday | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,536 | 70% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Lexington Av local | 116 St | 125 St | Weekday | 3:15 PM to 4:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 15.0 | 4,354 | 58% | 7,500 | 26% | 16,500 | 20% | 21,750 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,825 | 70% | 5,500 | 26% | 14,500 | 19% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | Weekday | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,051 | 33% | 9,200 | 26% | 11,600 | 19% | 15,720 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | Weekday | 4:45 AM to 5:45 AM | 4 ![4](/src/mta_od_data/bullets/4.svg) | 4.0 | 1,155 | 58% | 2,000 | 26% | 4,400 | 20% | 5,800 |
| 4 Av local | 53 St | 59 St | Weekday | 4:30 PM to 5:30 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 3,044 | 33% | 9,200 | 26% | 11,600 | 19% | 15,720 |
| Queens Blvd local | Northern Blvd | 46 St | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,583 | 69% | 3,740 | 26% | 9,860 | 19% | 13,362 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 912 | 69% | 1,320 | 26% | 3,480 | 19% | 4,716 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 2,007 | 31% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Jamaica local | Chauncey St | Halsey St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,717 | 31% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | Weekday | 5:15 AM to 6:15 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,574 | 57% | 4,500 | 26% | 9,900 | 20% | 13,050 |
| Myrtle Av | Central Av | Knickerbocker Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,107 | 33% | 6,440 | 26% | 8,120 | 19% | 11,004 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | Weekday | 4:15 PM to 5:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,405 | 33% | 7,360 | 26% | 9,280 | 19% | 12,576 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | Weekday | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,836 | 29% | 16,400 | 26% | 18,700 | 20% | 24,650 |
| Broadway local | Canal St | Prince St | Saturday | 4:30 PM to 5:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,875 | 68% | 2,750 | 26% | 7,250 | 19% | 9,825 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | Weekday | 6:00 PM to 7:00 PM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,623 | 33% | 8,050 | 26% | 10,150 | 19% | 14,175 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | Weekday | 8:15 AM to 9:15 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 18.0 | 5,609 | 26% | 21,780 | 26% | 21,780 | 20% | 28,710 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,981 | 30% | 6,500 | 26% | 7,700 | 20% | 10,150 |
| Dyre Av | E 180 St | Morris Park | Weekday | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,695 | 31% | 5,400 | 26% | 6,600 | 19% | 8,700 |
| Nassau St | Canal St | Chambers St | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,971 | 30% | 10,000 | 26% | 11,600 | 19% | 15,720 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 537 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | Sunday | 6:45 AM to 7:45 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,122 | 56% | 2,000 | 25% | 4,400 | 19% | 5,800 |
| 4 Av local | 59 St | 53 St | Weekday | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,324 | 31% | 10,850 | 25% | 13,050 | 19% | 17,685 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | Weekday | 5:15 AM to 6:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) 4 ![4](/src/mta_od_data/bullets/4.svg) 1 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 2,792 | 56% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,487 | 31% | 8,000 | 25% | 9,800 | 20% | 12,684 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,355 | 32% | 7,360 | 25% | 9,280 | 19% | 12,576 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 2,060 | 32% | 6,440 | 25% | 8,120 | 19% | 11,004 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | Weekday | 5:45 PM to 6:45 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 6 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 5,827 | 25% | 22,990 | 25% | 22,990 | 19% | 30,305 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | Weekday | 9:00 AM to 10:00 AM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 3,006 | 25% | 11,880 | 25% | 11,880 | 19% | 15,660 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | Weekday | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 367 | 67% | 550 | 25% | 1,450 | 19% | 1,965 |
| Concourse local | 170 St | 167 St | Saturday | 7:30 AM to 8:30 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,770 | 49% | 3,600 | 25% | 7,000 | 20% | 9,060 |
| Pelham local | Morrison Av-Soundview | Elder Av | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,503 | 56% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| 8 Av local | 103 St | 96 St | Saturday | 1:15 PM to 2:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,656 | 67% | 2,489 | 25% | 6,563 | 18% | 9,052 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | Weekday | 4:30 PM to 5:30 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 3,051 | 27% | 11,300 | 25% | 12,100 | 19% | 15,950 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | Weekday | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,408 | 49% | 2,880 | 25% | 5,600 | 19% | 7,248 |
| Myrtle Av | Forest Av | Seneca Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,333 | 32% | 7,360 | 25% | 9,280 | 19% | 12,576 |
| Jerome Av local | Fordham Rd | 183 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,594 | 26% | 13,900 | 25% | 14,300 | 19% | 18,850 |
| Queens Blvd local | 65 St | Northern Blvd | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,474 | 66% | 3,740 | 25% | 9,860 | 19% | 13,362 |
| 8 Av local | 125 St | 135 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,817 | 66% | 2,750 | 25% | 7,250 | 18% | 10,125 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | Saturday | 4:30 PM to 5:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 1,817 | 66% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Fulton St local | Utica Av | Ralph Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,809 | 66% | 2,750 | 25% | 7,250 | 18% | 10,125 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,979 | 28% | 14,350 | 25% | 15,950 | 18% | 21,615 |
| 8 Av local | 135 St | 145 St | Weekday | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,168 | 31% | 6,900 | 25% | 8,700 | 18% | 12,150 |
| Culver local | 4 Av-9 St | 7 Av | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,048 | 30% | 17,100 | 25% | 20,300 | 18% | 27,750 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | Weekday | 5:30 PM to 6:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,780 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| Canarsie | Wilson Av | Halsey St | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,598 | 25% | 18,560 | 25% | 18,560 | 18% | 25,152 |
| Broadway local | Prince St | Canal St | Saturday | 3:30 PM to 4:30 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,796 | 65% | 2,750 | 25% | 7,250 | 18% | 9,825 |
| Jamaica local | Broadway Junction | Chauncey St | Weekday | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 2,581 | 30% | 8,680 | 25% | 10,440 | 18% | 14,148 |
| Lexington Av local | Bleecker St | Spring St | Saturday | 2:30 PM to 3:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,718 | 54% | 5,000 | 25% | 11,000 | 19% | 14,500 |
| Concourse local | 170 St | 174-175 Sts | Saturday | 5:30 PM to 6:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,721 | 48% | 3,600 | 25% | 7,000 | 19% | 9,060 |
| Sea Beach | 18 Av | 20 Av | Weekday | 4:30 PM to 5:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 2,407 | 30% | 8,000 | 25% | 9,800 | 19% | 12,684 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | Weekday | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,705 | 31% | 5,520 | 24% | 6,960 | 18% | 9,432 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | Weekday | 4:30 AM to 5:30 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 7.0 | 2,414 | 65% | 3,740 | 24% | 9,860 | 18% | 13,362 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,064 | 31% | 3,450 | 24% | 4,350 | 18% | 5,895 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | Weekday | 3:45 PM to 4:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,837 | 31% | 9,200 | 24% | 11,600 | 18% | 16,200 |
| 8 Av local | Spring St | W 4 St-Wash Sq | Saturday | 3:30 PM to 4:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 3,377 | 64% | 5,239 | 24% | 13,813 | 18% | 18,877 |
| Culver local | 15 St-Prospect Park | 7 Av | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,311 | 28% | 18,950 | 24% | 21,750 | 18% | 29,715 |
| White Plains Rd local | Bronx Park East | E 180 St | Weekday | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,413 | 27% | 8,800 | 24% | 9,900 | 18% | 13,050 |
| Franklin Av Shuttle | Franklin Av | Park Pl | Weekday | 5:45 PM to 6:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 511 | 30% | 1,680 | 24% | 2,100 | 19% | 2,718 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | Weekday | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,386 | 30% | 8,000 | 24% | 9,800 | 19% | 12,684 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | Weekday | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,974 | 31% | 6,440 | 24% | 8,120 | 18% | 11,004 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | Weekday | 5:30 AM to 6:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,113 | 64% | 3,300 | 24% | 8,700 | 17% | 12,150 |
| Broadway-7 Av local | Houston St | Canal St | Weekday | 8:00 AM to 9:00 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 4,527 | 24% | 18,700 | 24% | 18,700 | 18% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,653 | 27% | 10,000 | 24% | 11,000 | 18% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,121 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | Weekday | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 3,629 | 25% | 14,440 | 24% | 15,080 | 18% | 20,436 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | Weekday | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,136 | 29% | 10,850 | 24% | 13,050 | 18% | 17,685 |
| 8 Av local | 135 St | 145 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,737 | 63% | 2,750 | 24% | 7,250 | 17% | 10,125 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | Weekday | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,665 | 30% | 5,520 | 24% | 6,960 | 18% | 9,432 |
| Pelham local | Brook Av | Cypress Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,105 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Broadway local | Canal St | City Hall | Saturday | 3:45 PM to 4:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,733 | 63% | 2,750 | 24% | 7,250 | 18% | 9,825 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | Weekday | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,213 | 30% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,096 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 499 | 30% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| Broadway local | City Hall | Canal St | Saturday | 3:00 PM to 4:00 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,717 | 62% | 2,750 | 24% | 7,250 | 17% | 9,825 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,642 | 30% | 5,520 | 24% | 6,960 | 17% | 9,432 |
| Broadway-7 Av local | Franklin St | Canal St | Saturday | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,591 | 52% | 5,000 | 24% | 11,000 | 18% | 14,500 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 3,410 | 62% | 5,500 | 24% | 14,500 | 17% | 19,650 |
| 8 Av local | 145 St | 135 St | Weekday | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 2,043 | 30% | 6,900 | 23% | 8,700 | 17% | 12,150 |
| Myrtle Av | Seneca Av | Forest Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,904 | 30% | 6,440 | 23% | 8,120 | 17% | 11,004 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | Weekday | 4:15 PM to 5:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,902 | 30% | 6,440 | 23% | 8,120 | 17% | 11,004 |
| Jamaica local | Gates Av | Halsey St | Weekday | 4:00 PM to 5:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,172 | 30% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,292 | 29% | 8,000 | 23% | 9,800 | 18% | 12,684 |
| Canarsie | 8 Av | 6 Av | Weekday | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,611 | 23% | 19,720 | 23% | 19,720 | 17% | 26,724 |
| Nostrand Av | Winthrop St | Church Av | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 1,285 | 51% | 2,500 | 23% | 5,500 | 18% | 7,250 |
| Pelham local | E 143 St-St Mary's St | E 149 St | Weekday | 3:30 PM to 4:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,794 | 28% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| Lexington Av local | Canal St | Spring St | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 2,557 | 51% | 5,000 | 23% | 11,000 | 18% | 14,500 |
| Concourse local | 174-175 Sts | Tremont Av | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,627 | 45% | 3,600 | 23% | 7,000 | 18% | 9,060 |
| Franklin Av Shuttle | Park Pl | Franklin Av | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 487 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | Weekday | 3:45 PM to 4:45 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,785 | 27% | 6,500 | 23% | 7,700 | 18% | 10,150 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,340 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Fulton St local | Ralph Av | Rockaway Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,665 | 61% | 2,750 | 23% | 7,250 | 16% | 10,125 |
| Brighton local | Avenue H | Newkirk Plaza | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,562 | 28% | 9,280 | 23% | 11,200 | 18% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,510 | 25% | 10,000 | 23% | 11,000 | 17% | 14,500 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | Weekday | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,491 | 23% | 19,720 | 23% | 19,720 | 17% | 26,724 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | Weekday | 8:30 AM to 9:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,246 | 26% | 8,800 | 23% | 9,900 | 17% | 13,050 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | Saturday | 9:00 AM to 10:00 AM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,644 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | Weekday | 6:30 AM to 7:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 8.0 | 2,102 | 29% | 7,360 | 23% | 9,280 | 17% | 12,576 |
| Queens Blvd local | Sutphin Blvd | Briarwood | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,313 | 60% | 2,200 | 23% | 5,800 | 17% | 7,860 |
| Broadway local | City Hall | Cortlandt St | Saturday | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,641 | 60% | 2,750 | 23% | 7,250 | 17% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,953 | 27% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | Weekday | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,246 | 26% | 12,500 | 22% | 14,500 | 16% | 20,250 |
| 8 Av local | 110 St | 103 St | Saturday | 1:00 PM to 2:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,468 | 59% | 2,489 | 22% | 6,563 | 16% | 9,052 |
| White Plains Rd local | Allerton Av | Burke Av | Weekday | 3:45 PM to 4:45 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 1,718 | 26% | 6,500 | 22% | 7,700 | 17% | 10,150 |
| Queens Blvd local | Briarwood | Sutphin Blvd | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,545 | 25% | 14,350 | 22% | 15,950 | 16% | 21,615 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,545 | 28% | 5,520 | 22% | 6,960 | 16% | 9,432 |
| Concourse local | 174-175 Sts | 170 St | Saturday | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,549 | 43% | 3,600 | 22% | 7,000 | 17% | 9,060 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | Weekday | 5:45 AM to 6:45 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 765 | 58% | 1,320 | 22% | 3,480 | 16% | 4,716 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | Weekday | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 461 | 27% | 1,680 | 22% | 2,100 | 17% | 2,718 |
| Sea Beach | Bay Pkwy | 20 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 2,453 | 26% | 9,280 | 22% | 11,200 | 17% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,266 | 58% | 2,200 | 22% | 5,800 | 16% | 8,100 |
| Fulton St local | Shepherd Av | Van Siclen Av | Weekday | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,265 | 57% | 2,200 | 22% | 5,800 | 16% | 8,100 |
| Brighton local | Avenue J | Avenue H | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,430 | 26% | 9,280 | 22% | 11,200 | 17% | 14,496 |
| Broadway local | Cortlandt St | City Hall | Saturday | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,572 | 57% | 2,750 | 22% | 7,250 | 16% | 9,825 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | Weekday | 4:30 PM to 5:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,145 | 24% | 8,800 | 22% | 9,900 | 16% | 13,050 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | Weekday | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,667 | 26% | 6,500 | 22% | 7,700 | 16% | 10,150 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | Weekday | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,006 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,265 | 22% | 19,800 | 22% | 19,800 | 16% | 26,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | Weekday | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,895 | 25% | 7,600 | 22% | 8,800 | 16% | 11,600 |
| Nassau St | Chambers St | Canal St | Weekday | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 1 ![Z](/src/mta_od_data/bullets/Z.svg) | 7.0 | 1,747 | 27% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Jamaica local | Halsey St | Chauncey St | Weekday | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,746 | 27% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,246 | 57% | 2,200 | 21% | 5,800 | 15% | 8,100 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | Weekday | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 311 | 27% | 1,150 | 21% | 1,450 | 16% | 1,965 |
| Broadway-7 Av local | Chambers St | Franklin St | Saturday | 5:15 PM to 6:15 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,360 | 47% | 5,000 | 21% | 11,000 | 16% | 14,500 |
| Fulton St local | Rockaway Av | Broadway Junction | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,549 | 56% | 2,750 | 21% | 7,250 | 15% | 10,125 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,817 | 22% | 12,600 | 21% | 13,200 | 16% | 17,400 |
| 8 Av local | Canal St | Spring St | Saturday | 3:00 PM to 4:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,945 | 56% | 5,239 | 21% | 13,813 | 16% | 18,877 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | Weekday | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,542 | 27% | 5,750 | 21% | 7,250 | 15% | 10,125 |
| Brighton local | Newkirk Plaza | Avenue H | Weekday | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 2,076 | 26% | 8,000 | 21% | 9,800 | 16% | 12,684 |
| Canarsie | Halsey St | Wilson Av | Weekday | 4:00 PM to 5:00 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 3,439 | 22% | 15,920 | 21% | 16,240 | 16% | 22,008 |
| Broadway local | Cortlandt St | Rector St | Saturday | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,535 | 56% | 2,750 | 21% | 7,250 | 16% | 9,825 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 2,763 | 56% | 4,950 | 21% | 13,050 | 16% | 17,685 |
| Jamaica local | Chauncey St | Broadway Junction | Weekday | 4:00 PM to 5:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,719 | 27% | 6,440 | 21% | 8,120 | 16% | 11,004 |
| Dyre Av | Morris Park | Pelham Pkwy | Weekday | 5:30 PM to 6:30 PM | 6 ![5](/src/mta_od_data/bullets/5.svg) | 6.0 | 1,386 | 26% | 5,400 | 21% | 6,600 | 16% | 8,700 |
| Broadway-7 Av local | Canal St | Franklin St | Weekday | 8:00 AM to 9:00 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 3,897 | 21% | 18,700 | 21% | 18,700 | 16% | 24,650 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | Weekday | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 432 | 26% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| 8 Av local | 145 St | 155 St | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,491 | 54% | 2,750 | 21% | 7,250 | 15% | 10,125 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,430 | 26% | 5,520 | 21% | 6,960 | 15% | 9,432 |
| Pelham local | E 149 St | Longwood Av | Weekday | 3:30 PM to 4:30 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,576 | 24% | 6,500 | 20% | 7,700 | 16% | 10,150 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | Weekday | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,025 | 45% | 4,500 | 20% | 9,900 | 16% | 13,050 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,445 | 23% | 18,950 | 20% | 21,750 | 15% | 29,715 |
| Fulton St local | Euclid Av | Shepherd Av | Weekday | 4:30 AM to 5:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,177 | 53% | 2,200 | 20% | 5,800 | 15% | 8,100 |
| Brighton express | Sheepshead Bay | Kings Hwy | Weekday | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,060 | 26% | 8,050 | 20% | 10,150 | 15% | 14,175 |
| Concourse local | Tremont Av | 174-175 Sts | Saturday | 8:00 AM to 9:00 AM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,417 | 39% | 3,600 | 20% | 7,000 | 16% | 9,060 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 2,346 | 26% | 9,200 | 20% | 11,600 | 14% | 16,200 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 1,173 | 53% | 2,200 | 20% | 5,800 | 15% | 7,860 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,172 | 53% | 2,200 | 20% | 5,800 | 14% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,666 | 21% | 12,600 | 20% | 13,200 | 15% | 17,400 |
| Concourse express | Tremont Av | Fordham Rd | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,974 | 25% | 8,000 | 20% | 9,800 | 16% | 12,684 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | Weekday | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,625 | 24% | 10,850 | 20% | 13,050 | 15% | 17,685 |
| Nostrand Av | Beverly Rd | Church Av | Weekday | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 3,983 | 23% | 17,600 | 20% | 19,800 | 15% | 26,100 |
| Astoria | Astoria Blvd | 30 Av | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,217 | 20% | 21,000 | 20% | 21,000 | 16% | 27,180 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,545 | 24% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Brighton local | Avenue H | Avenue J | Weekday | 4:15 PM to 5:15 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,962 | 25% | 8,000 | 20% | 9,800 | 15% | 12,684 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | Saturday | 10:30 PM to 11:30 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) 5 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 2,903 | 53% | 5,500 | 20% | 14,500 | 15% | 19,650 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 2,633 | 21% | 12,600 | 20% | 13,200 | 15% | 17,400 |
| Sea Beach | 20 Av | Bay Pkwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,510 | 23% | 10,840 | 20% | 12,600 | 15% | 16,308 |
| Culver local | 7 Av | 15 St-Prospect Park | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 3,895 | 24% | 16,525 | 20% | 19,575 | 15% | 26,738 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 3,156 | 22% | 14,350 | 20% | 15,950 | 15% | 21,615 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | Weekday | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,736 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Brighton local | Avenue U | Kings Hwy | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,204 | 24% | 9,280 | 20% | 11,200 | 15% | 14,496 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 5:30 AM to 6:30 AM | 3 ![J](/src/mta_od_data/bullets/J.svg) | 3.0 | 685 | 52% | 1,320 | 20% | 3,480 | 15% | 4,716 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | Weekday | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,736 | 21% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Broadway local | Rector St | Whitehall St-South Ferry | Saturday | 4:15 PM to 5:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,422 | 52% | 2,750 | 20% | 7,250 | 14% | 9,825 |
| White Plains Rd local | Burke Av | Gun Hill Rd | Weekday | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,721 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Brighton express | Kings Hwy | Sheepshead Bay | Weekday | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 1,982 | 25% | 8,050 | 20% | 10,150 | 14% | 14,175 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | Weekday | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,396 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | Weekday | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,396 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| Culver local | Ditmas Av | Church Av | Weekday | 7:45 AM to 8:45 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 3,066 | 21% | 14,350 | 19% | 15,950 | 14% | 21,615 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | Weekday | 4:45 PM to 5:45 PM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,480 | 23% | 6,500 | 19% | 7,700 | 15% | 10,150 |
| Broadway local | Rector St | Cortlandt St | Saturday | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,393 | 51% | 2,750 | 19% | 7,250 | 14% | 9,825 |
| Brighton local | Avenue M | Avenue J | Weekday | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,344 | 37% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,688 | 22% | 7,600 | 19% | 8,800 | 15% | 11,600 |
| Pelham local | Longwood Av | Hunts Point Av | Weekday | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,684 | 22% | 7,600 | 19% | 8,800 | 15% | 11,600 |
| Canarsie | Atlantic Av | Broadway Junction | Weekday | 7:30 AM to 8:30 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,549 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 1,866 | 23% | 8,000 | 19% | 9,800 | 15% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | Weekday | 8:15 AM to 9:15 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 1,884 | 21% | 8,800 | 19% | 9,900 | 14% | 13,050 |
| Concourse local | Tremont Av | 182-183 Sts | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,332 | 37% | 3,600 | 19% | 7,000 | 15% | 9,060 |
| Canarsie | 6 Av | 8 Av | Weekday | 8:45 AM to 9:45 AM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 3,966 | 19% | 20,880 | 19% | 20,880 | 14% | 28,296 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | Weekday | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,093 | 24% | 4,600 | 19% | 5,800 | 13% | 8,100 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | Weekday | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,623 | 20% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| 8 Av local | 135 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,137 | 24% | 13,255 | 19% | 16,713 | 14% | 23,227 |
| Nassau St | Chambers St | Fulton St | Weekday | 8:45 AM to 9:45 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 1,953 | 23% | 8,680 | 19% | 10,440 | 14% | 14,148 |
| Brighton local | Avenue J | Avenue M | Saturday | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,832 | 36% | 5,040 | 19% | 9,800 | 14% | 12,684 |
| 8 Av local | 116 St | 110 St | Weekday | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,354 | 23% | 14,296 | 19% | 18,026 | 13% | 25,038 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 5:15 AM to 6:15 AM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 1,885 | 49% | 3,850 | 19% | 10,150 | 14% | 13,755 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | Weekday | 6:15 AM to 7:15 AM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 268 | 49% | 550 | 18% | 1,450 | 14% | 1,965 |
| Astoria | 30 Av | Astoria Blvd | Saturday | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 1,293 | 36% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Pelham local | Hunts Point Av | Whitlock Av | Weekday | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,419 | 22% | 6,500 | 18% | 7,700 | 14% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | Weekday | 4:15 PM to 5:15 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,064 | 23% | 4,600 | 18% | 5,800 | 13% | 8,100 |
| Nassau St | Fulton St | Chambers St | Weekday | 6:00 PM to 7:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) | 7.0 | 1,480 | 23% | 6,440 | 18% | 8,120 | 13% | 11,004 |
| Brighton local | Kings Hwy | Avenue M | Weekday | 5:00 AM to 6:00 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,265 | 35% | 3,600 | 18% | 7,000 | 14% | 9,060 |
| Canarsie | Sutter Av | Atlantic Av | Weekday | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 2,907 | 18% | 15,920 | 18% | 16,240 | 13% | 22,008 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | Weekday | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 777 | 23% | 3,450 | 18% | 4,350 | 13% | 5,895 |
| Lexington Av local | Spring St | Canal St | Saturday | 3:45 PM to 4:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,958 | 39% | 5,000 | 18% | 11,000 | 14% | 14,500 |
| Broadway-7 Av local | Franklin St | Chambers St | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,931 | 18% | 16,500 | 18% | 16,500 | 13% | 21,750 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | Weekday | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,284 | 22% | 5,750 | 18% | 7,250 | 13% | 10,125 |
| Brighton local | Avenue M | Kings Hwy | Saturday | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,734 | 34% | 5,040 | 18% | 9,800 | 14% | 12,684 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,025 | 47% | 2,200 | 18% | 5,800 | 13% | 8,100 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | Saturday | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,278 | 46% | 2,750 | 18% | 7,250 | 13% | 10,125 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | Weekday | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,548 | 20% | 7,600 | 18% | 8,800 | 13% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | Weekday | 7:00 AM to 8:00 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 2,037 | 22% | 9,200 | 18% | 11,600 | 13% | 15,720 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,352 | 21% | 6,500 | 18% | 7,700 | 13% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,014 | 46% | 2,200 | 17% | 5,800 | 13% | 8,100 |
| White Plains Rd local | Burke Av | Allerton Av | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,726 | 20% | 8,800 | 17% | 9,900 | 13% | 13,050 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,301 | 20% | 11,800 | 17% | 13,200 | 13% | 17,400 |
| Broadway local | Whitehall St-South Ferry | Rector St | Saturday | 2:45 PM to 3:45 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,256 | 46% | 2,750 | 17% | 7,250 | 13% | 9,825 |
| Pelham local | Parkchester | St Lawrence Av | Weekday | 5:00 AM to 6:00 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,525 | 38% | 4,000 | 17% | 8,800 | 13% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | Weekday | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,932 | 21% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Myrtle Av | Fresh Pond Rd | Forest Av | Weekday | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,597 | 22% | 7,360 | 17% | 9,280 | 13% | 12,576 |
| 8 Av local | 125 St | 116 St | Weekday | 7:30 AM to 8:30 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 2,836 | 22% | 13,146 | 17% | 16,576 | 12% | 23,013 |
| Culver local | 18 Av | Ditmas Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,729 | 19% | 14,350 | 17% | 15,950 | 13% | 21,615 |
| Brighton local | Kings Hwy | Avenue U | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,916 | 21% | 9,280 | 17% | 11,200 | 13% | 14,496 |
| Pelham local | Whitlock Av | Elder Av | Weekday | 4:00 PM to 5:00 PM | 7 ![6](/src/mta_od_data/bullets/6.svg) | 7.0 | 1,317 | 20% | 6,500 | 17% | 7,700 | 13% | 10,150 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | Weekday | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 5,371 | 17% | 31,460 | 17% | 31,460 | 13% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | Weekday | 9:00 AM to 10:00 AM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 9 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 4,101 | 17% | 24,200 | 17% | 24,200 | 13% | 31,900 |
| Culver local | Church Av | Fort Hamilton Pkwy | Weekday | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,919 | 19% | 20,800 | 17% | 23,200 | 12% | 31,680 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | Weekday | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,782 | 17% | 16,500 | 17% | 16,500 | 13% | 21,750 |
| Nostrand Av | Church Av | Beverly Rd | Saturday | 7:45 PM to 8:45 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 927 | 37% | 2,500 | 17% | 5,500 | 13% | 7,250 |
| 8 Av local | 155 St | 145 St | Weekday | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,306 | 21% | 6,246 | 17% | 7,876 | 12% | 10,863 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | Weekday | 4:45 PM to 5:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 2,005 | 18% | 11,300 | 17% | 12,100 | 13% | 15,950 |
| Concourse local | 182-183 Sts | Tremont Av | Saturday | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,158 | 32% | 3,600 | 17% | 7,000 | 13% | 9,060 |
| Canarsie | Livonia Av | Sutter Av | Weekday | 8:00 AM to 9:00 AM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 2,679 | 17% | 15,920 | 16% | 16,240 | 12% | 22,008 |
| Concourse local | 182-183 Sts | Fordham Rd | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 1,149 | 32% | 3,600 | 16% | 7,000 | 13% | 9,060 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | Weekday | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,903 | 21% | 9,200 | 16% | 11,600 | 12% | 16,200 |
| Fulton St local | Broadway Junction | Liberty Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,189 | 43% | 2,750 | 16% | 7,250 | 12% | 10,125 |
| Queens Blvd local | 169 St | Parsons Blvd | Weekday | 4:45 AM to 5:45 AM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 950 | 43% | 2,200 | 16% | 5,800 | 12% | 7,860 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | Weekday | 6:15 PM to 7:15 PM | 5 ![5](/src/mta_od_data/bullets/5.svg) | 5.0 | 900 | 36% | 2,500 | 16% | 5,500 | 12% | 7,250 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | Weekday | 7:00 AM to 8:00 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 3,238 | 18% | 17,600 | 16% | 19,800 | 12% | 26,100 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,438 | 19% | 7,600 | 16% | 8,800 | 12% | 11,600 |
| Queens Blvd local | Parsons Blvd | 169 St | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,595 | 18% | 14,350 | 16% | 15,950 | 12% | 21,615 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | Weekday | 4:00 PM to 5:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 3,051 | 20% | 15,450 | 16% | 18,850 | 12% | 25,785 |
| SAS Phase 1 | 96 St | 86 St | Weekday | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,265 | 18% | 12,400 | 16% | 14,000 | 13% | 18,120 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | Saturday | 12:15 PM to 1:15 PM | 5 ![R](/src/mta_od_data/bullets/R.svg) | 5.0 | 1,166 | 42% | 2,750 | 16% | 7,250 | 12% | 9,825 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | Saturday | 11:45 PM to 12:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,166 | 42% | 2,750 | 16% | 7,250 | 12% | 10,125 |
| Sea Beach | Kings Hwy | Bay Pkwy | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,796 | 19% | 9,280 | 16% | 11,200 | 12% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,231 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | Weekday | 4:00 PM to 5:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 924 | 20% | 4,600 | 16% | 5,800 | 11% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | Weekday | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 1,847 | 20% | 9,200 | 16% | 11,600 | 12% | 15,720 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 917 | 20% | 4,600 | 16% | 5,800 | 11% | 8,100 |
| Canarsie | Broadway Junction | Atlantic Av | Weekday | 3:30 PM to 4:30 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 2,194 | 17% | 12,960 | 16% | 13,920 | 12% | 18,864 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | Weekday | 4:30 PM to 5:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 1,556 | 18% | 8,800 | 16% | 9,900 | 12% | 13,050 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | Weekday | 6:00 PM to 7:00 PM | 1 ![E](/src/mta_od_data/bullets/E.svg) | 1.0 | 227 | 20% | 1,150 | 16% | 1,450 | 12% | 1,965 |
| Fulton St local | Liberty Av | Van Siclen Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,128 | 41% | 2,750 | 16% | 7,250 | 11% | 10,125 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | Weekday | 7:15 AM to 8:15 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,803 | 20% | 9,200 | 16% | 11,600 | 11% | 16,200 |
| Myrtle Av | Forest Av | Fresh Pond Rd | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,249 | 19% | 6,440 | 15% | 8,120 | 11% | 11,004 |
| White Plains Rd local | Gun Hill Rd | Burke Av | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,522 | 17% | 8,800 | 15% | 9,900 | 12% | 13,050 |
| Culver local | Avenue I | 18 Av | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,450 | 17% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | Weekday | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,068 | 19% | 5,520 | 15% | 6,960 | 11% | 9,432 |
| Dyre Av | Baychester Av | Gun Hill Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,181 | 18% | 6,500 | 15% | 7,700 | 12% | 10,150 |
| Canarsie | Atlantic Av | Sutter Av | Weekday | 4:00 PM to 5:00 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 2,299 | 16% | 14,440 | 15% | 15,080 | 11% | 20,436 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,143 | 15% | 13,900 | 15% | 14,300 | 11% | 18,850 |
| Culver local | Bay Pkwy | Avenue I | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,385 | 17% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | Weekday | 4:00 PM to 5:00 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 1,309 | 17% | 7,600 | 15% | 8,800 | 11% | 11,600 |
| Fulton St local | Van Siclen Av | Shepherd Av | Saturday | 11:15 PM to 12:15 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,071 | 39% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | Weekday | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 847 | 18% | 4,600 | 15% | 5,800 | 10% | 8,100 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 1,121 | 17% | 6,500 | 15% | 7,700 | 11% | 10,150 |
| Sea Beach | Bay Pkwy | Kings Hwy | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,828 | 17% | 10,840 | 15% | 12,600 | 11% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 837 | 38% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | Weekday | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 1,615 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | Weekday | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,263 | 17% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| Canarsie | Sutter Av | Livonia Av | Weekday | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,997 | 15% | 12,960 | 14% | 13,920 | 11% | 18,864 |
| Brighton local | Neck Rd | Avenue U | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,601 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Canarsie | New Lots Av | Livonia Av | Weekday | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,651 | 14% | 18,560 | 14% | 18,560 | 11% | 25,152 |
| 8 Av local | 145 St | 135 St | Sunday | 6:00 AM to 7:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 822 | 37% | 2,200 | 14% | 5,800 | 10% | 8,100 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | Weekday | 5:45 AM to 6:45 AM | 6 ![L](/src/mta_od_data/bullets/L.svg) | 6.0 | 986 | 37% | 2,640 | 14% | 6,960 | 10% | 9,432 |
| Concourse local | Fordham Rd | 182-183 Sts | Saturday | 2:00 PM to 3:00 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 982 | 27% | 3,600 | 14% | 7,000 | 11% | 9,060 |
| Culver local | Avenue N | Bay Pkwy | Weekday | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,391 | 15% | 16,200 | 14% | 17,400 | 10% | 23,580 |
| Fulton St local | Shepherd Av | Euclid Av | Saturday | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 993 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Culver local | Church Av | Ditmas Av | Weekday | 4:00 PM to 5:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 1,586 | 17% | 9,200 | 14% | 11,600 | 10% | 15,720 |
| Culver local | Fort Hamilton Pkwy | Church Av | Weekday | 4:30 PM to 5:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 17.0 | 2,639 | 16% | 16,525 | 13% | 19,575 | 10% | 26,738 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | Weekday | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,060 | 17% | 6,246 | 13% | 7,876 | 10% | 10,863 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | Weekday | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,627 | 14% | 11,300 | 13% | 12,100 | 10% | 15,950 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | Saturday | 8:00 PM to 9:00 PM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 737 | 29% | 2,500 | 13% | 5,500 | 10% | 7,250 |
| SAS Phase 1 | 86 St | 96 St | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,676 | 16% | 10,400 | 13% | 12,600 | 10% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,159 | 15% | 7,600 | 13% | 8,800 | 10% | 11,600 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | Weekday | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 2,449 | 14% | 18,050 | 13% | 18,850 | 10% | 25,545 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | Weekday | 4:15 AM to 5:15 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) 2 ![F](/src/mta_od_data/bullets/F.svg) 1 ![M](/src/mta_od_data/bullets/M.svg) | 6.0 | 1,087 | 34% | 3,190 | 13% | 8,410 | 10% | 11,397 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | Weekday | 5:30 AM to 6:30 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 562 | 34% | 1,650 | 13% | 4,350 | 9% | 6,075 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | Saturday | 4:30 PM to 5:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,407 | 28% | 5,000 | 13% | 11,000 | 10% | 14,500 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | Saturday | 10:30 PM to 11:30 PM | 4 ![E](/src/mta_od_data/bullets/E.svg) 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 1,668 | 34% | 4,950 | 13% | 13,050 | 9% | 17,685 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | Saturday | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 1,119 | 28% | 4,000 | 13% | 8,800 | 10% | 11,600 |
| Brighton local | Avenue U | Neck Rd | Weekday | 5:00 PM to 6:00 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,240 | 16% | 8,000 | 13% | 9,800 | 10% | 12,684 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 973 | 15% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Queens Blvd local | Jamaica-179 St | 169 St | Weekday | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 2,011 | 14% | 14,350 | 13% | 15,950 | 9% | 21,615 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | Saturday | 12:45 AM to 1:45 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 3 ![4](/src/mta_od_data/bullets/4.svg) | 7.0 | 970 | 28% | 3,500 | 13% | 7,700 | 10% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | Weekday | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 969 | 15% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Culver local | Avenue P | Avenue N | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,002 | 14% | 14,350 | 13% | 15,950 | 9% | 21,615 |
| Culver local | Ditmas Av | 18 Av | Weekday | 4:15 PM to 5:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) | 9.0 | 1,635 | 15% | 10,850 | 13% | 13,050 | 9% | 17,685 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | Weekday | 6:00 PM to 7:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,452 | 16% | 9,200 | 13% | 11,600 | 9% | 16,200 |
| Concourse local | Kingsbridge Rd | Fordham Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,313 | 16% | 14,900 | 13% | 18,500 | 9% | 24,834 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,208 | 14% | 8,800 | 12% | 9,900 | 9% | 13,050 |
| Queens Blvd local | 169 St | Jamaica-179 St | Weekday | 4:15 PM to 5:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 1,939 | 14% | 14,350 | 12% | 15,950 | 9% | 21,615 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | Weekday | 6:15 AM to 7:15 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 700 | 32% | 2,200 | 12% | 5,800 | 9% | 8,100 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | Weekday | 8:15 AM to 9:15 AM | 7 ![6X](/src/mta_od_data/bullets/6X.svg) | 7.0 | 928 | 14% | 6,500 | 12% | 7,700 | 9% | 10,150 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | Weekday | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,344 | 12% | 19,280 | 12% | 19,600 | 9% | 25,368 |
| White Plains Rd express | E 180 St | Gun Hill Rd | Weekday | 6:00 PM to 7:00 PM | 1 ![5](/src/mta_od_data/bullets/5.svg) | 1.0 | 131 | 15% | 900 | 12% | 1,100 | 9% | 1,450 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | Weekday | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,345 | 13% | 17,600 | 12% | 19,800 | 9% | 26,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 683 | 15% | 4,600 | 12% | 5,800 | 8% | 8,100 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | Weekday | 5:00 AM to 6:00 AM | 4 ![6](/src/mta_od_data/bullets/6.svg) 2 ![4](/src/mta_od_data/bullets/4.svg) | 6.0 | 769 | 26% | 3,000 | 12% | 6,600 | 9% | 8,700 |
| Pelham local | Elder Av | Morrison Av-Soundview | Saturday | 4:45 PM to 5:45 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 1,280 | 26% | 5,000 | 12% | 11,000 | 9% | 14,500 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | Weekday | 3:15 PM to 4:15 PM | 8 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 1,015 | 25% | 4,000 | 12% | 8,800 | 9% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | Weekday | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 659 | 14% | 4,600 | 11% | 5,800 | 8% | 8,100 |
| Canarsie | East 105 St | New Lots Av | Weekday | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,079 | 11% | 18,560 | 11% | 18,560 | 8% | 25,152 |
| Concourse local | Fordham Rd | Kingsbridge Rd | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 778 | 22% | 3,600 | 11% | 7,000 | 9% | 9,060 |
| Sea Beach | Avenue U | Kings Hwy | Weekday | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,239 | 13% | 9,280 | 11% | 11,200 | 9% | 14,496 |
| Canarsie | Livonia Av | New Lots Av | Weekday | 3:45 PM to 4:45 PM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,533 | 12% | 12,960 | 11% | 13,920 | 8% | 18,864 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | Weekday | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 954 | 13% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 626 | 28% | 2,200 | 11% | 5,800 | 8% | 8,100 |
| Dyre Av | Gun Hill Rd | Baychester Av | Weekday | 5:30 PM to 6:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 830 | 13% | 6,500 | 11% | 7,700 | 8% | 10,150 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 948 | 12% | 7,600 | 11% | 8,800 | 8% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | Weekday | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 932 | 14% | 6,900 | 11% | 8,700 | 8% | 11,790 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | Sunday | 5:45 AM to 6:45 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) | 3.0 | 465 | 28% | 1,650 | 11% | 4,350 | 8% | 6,075 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | Saturday | 5:45 PM to 6:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 748 | 21% | 3,600 | 11% | 7,000 | 8% | 9,060 |
| Culver local | 18 Av | Avenue I | Weekday | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,851 | 11% | 16,200 | 11% | 17,400 | 8% | 23,580 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | Weekday | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,334 | 12% | 10,840 | 11% | 12,600 | 8% | 16,308 |
| Brighton local | Neck Rd | Sheepshead Bay | Saturday | 5:45 PM to 6:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 1,037 | 21% | 5,040 | 11% | 9,800 | 8% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 1,156 | 12% | 10,000 | 11% | 11,000 | 8% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | Weekday | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 923 | 12% | 7,600 | 10% | 8,800 | 8% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 908 | 13% | 6,900 | 10% | 8,700 | 8% | 11,790 |
| Culver local | Avenue I | Bay Pkwy | Weekday | 5:00 PM to 6:00 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,636 | 11% | 14,350 | 10% | 15,950 | 8% | 21,615 |
| Pelham local | St Lawrence Av | Parkchester | Weekday | 6:45 AM to 7:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 896 | 12% | 7,600 | 10% | 8,800 | 8% | 11,600 |
| Culver local | Kings Hwy | Avenue P | Weekday | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,618 | 11% | 14,350 | 10% | 15,950 | 7% | 21,615 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 1,001 | 11% | 8,800 | 10% | 9,900 | 8% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 988 | 12% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | Saturday | 9:30 AM to 10:30 AM | 8 ![1](/src/mta_od_data/bullets/1.svg) | 8.0 | 883 | 22% | 4,000 | 10% | 8,800 | 8% | 11,600 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 770 | 12% | 6,500 | 10% | 7,700 | 8% | 10,150 |
| Sea Beach | Kings Hwy | Avenue U | Weekday | 5:45 PM to 6:45 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 964 | 12% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Brighton local | Sheepshead Bay | Neck Rd | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,239 | 11% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Culver local | Bay Pkwy | Avenue N | Weekday | 4:30 PM to 5:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) | 10.0 | 1,425 | 11% | 12,500 | 10% | 14,500 | 7% | 19,650 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | Weekday | 8:15 AM to 9:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 962 | 12% | 8,000 | 10% | 9,800 | 8% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,285 | 10% | 12,600 | 10% | 13,200 | 7% | 17,400 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 559 | 25% | 2,200 | 10% | 5,800 | 7% | 8,100 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | Weekday | 3:45 PM to 4:45 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) | 14.0 | 1,458 | 11% | 13,000 | 9% | 15,400 | 7% | 20,300 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | Weekday | 4:45 PM to 5:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 546 | 12% | 4,600 | 9% | 5,800 | 7% | 8,100 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | Weekday | 7:00 AM to 8:00 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,083 | 12% | 9,200 | 9% | 11,600 | 7% | 16,200 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 538 | 12% | 4,600 | 9% | 5,800 | 7% | 8,100 |
| Nassau St | Fulton St | Broad St | Weekday | 8:30 AM to 9:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 1,069 | 11% | 10,000 | 9% | 11,600 | 7% | 15,720 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | Weekday | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 704 | 11% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Nassau St | Broad St | Fulton St | Weekday | 5:30 PM to 6:30 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 2 ![Z](/src/mta_od_data/bullets/Z.svg) | 9.0 | 954 | 11% | 8,680 | 9% | 10,440 | 7% | 14,148 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | Weekday | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 1,572 | 10% | 16,200 | 9% | 17,400 | 7% | 23,580 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | Weekday | 8:15 AM to 9:15 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,003 | 11% | 9,280 | 9% | 11,200 | 7% | 14,496 |
| Culver local | Avenue N | Avenue P | Weekday | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,425 | 10% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | Weekday | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 2,133 | 11% | 20,040 | 9% | 24,200 | 7% | 32,508 |
| Canarsie | New Lots Av | East 105 St | Weekday | 4:15 PM to 5:15 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 1,420 | 9% | 15,920 | 9% | 16,240 | 6% | 22,008 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | Weekday | 4:30 PM to 5:30 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) | 7.0 | 844 | 11% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | Weekday | 8:00 AM to 9:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 746 | 11% | 6,900 | 9% | 8,700 | 6% | 11,790 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | Weekday | 3:30 PM to 4:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 660 | 10% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 733 | 11% | 6,900 | 8% | 8,700 | 6% | 11,790 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | Weekday | 6:45 AM to 7:45 AM | 9 ![1](/src/mta_od_data/bullets/1.svg) | 9.0 | 831 | 9% | 8,800 | 8% | 9,900 | 6% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | Weekday | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,784 | 10% | 17,330 | 8% | 21,350 | 6% | 28,671 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | Weekday | 7:00 AM to 8:00 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 12.0 | 1,424 | 10% | 13,620 | 8% | 17,100 | 6% | 23,022 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 474 | 10% | 4,600 | 8% | 5,800 | 6% | 8,100 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 681 | 10% | 6,720 | 8% | 8,400 | 6% | 10,872 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 793 | 10% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | Weekday | 7:15 AM to 8:15 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 795 | 9% | 8,800 | 8% | 9,900 | 6% | 13,050 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | Weekday | 8:15 AM to 9:15 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 680 | 9% | 7,600 | 8% | 8,800 | 6% | 11,600 |
| Culver local | Avenue P | Kings Hwy | Weekday | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,204 | 8% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | Saturday | 4:45 PM to 5:45 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 528 | 15% | 3,600 | 8% | 7,000 | 6% | 9,060 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | Weekday | 6:45 AM to 7:45 AM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 820 | 8% | 10,000 | 7% | 11,000 | 6% | 14,500 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Weekday | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 811 | 9% | 9,280 | 7% | 11,200 | 6% | 14,496 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | Weekday | 4:15 PM to 5:15 PM | 13 ![L](/src/mta_od_data/bullets/L.svg) | 13.0 | 1,082 | 7% | 14,440 | 7% | 15,080 | 5% | 20,436 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | Weekday | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 933 | 9% | 10,850 | 7% | 13,050 | 5% | 18,225 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 7:00 AM to 8:00 AM | 6 ![Q](/src/mta_od_data/bullets/Q.svg) | 6.0 | 596 | 9% | 6,720 | 7% | 8,400 | 5% | 10,872 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | Weekday | 5:45 AM to 6:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 411 | 19% | 2,200 | 7% | 5,800 | 5% | 8,100 |
| Sea Beach | 86 St | Avenue U | Weekday | 8:00 AM to 9:00 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 695 | 9% | 8,000 | 7% | 9,800 | 5% | 12,684 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,541 | 7% | 21,750 | 7% | 21,750 | 5% | 29,475 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | Weekday | 7:45 AM to 8:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 613 | 8% | 7,600 | 7% | 8,800 | 5% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | Weekday | 8:00 AM to 9:00 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 579 | 9% | 6,720 | 7% | 8,400 | 5% | 10,872 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | Weekday | 8:15 AM to 9:15 AM | 6 ![6X](/src/mta_od_data/bullets/6X.svg) | 6.0 | 440 | 8% | 5,400 | 7% | 6,600 | 5% | 8,700 |
| Sea Beach | Avenue U | 86 St | Saturday | 4:00 PM to 5:00 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 464 | 13% | 3,600 | 7% | 7,000 | 5% | 9,060 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | Weekday | 7:00 AM to 8:00 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 538 | 8% | 6,440 | 7% | 8,120 | 5% | 11,004 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | Weekday | 4:00 PM to 5:00 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) | 7.0 | 509 | 8% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | Weekday | 7:30 AM to 8:30 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 652 | 8% | 8,050 | 6% | 10,150 | 5% | 13,755 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | Weekday | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 485 | 7% | 6,500 | 6% | 7,700 | 5% | 10,150 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | Weekday | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 816 | 8% | 10,850 | 6% | 13,050 | 5% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | Weekday | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 610 | 8% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 545 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | Weekday | 5:15 PM to 6:15 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 5.0 | 449 | 8% | 5,750 | 6% | 7,250 | 5% | 9,825 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | Weekday | 5:00 PM to 6:00 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 358 | 8% | 4,600 | 6% | 5,800 | 4% | 8,100 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | Weekday | 4:30 PM to 5:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 599 | 7% | 8,000 | 6% | 9,800 | 5% | 12,684 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | Weekday | 3:30 PM to 4:30 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 601 | 7% | 8,800 | 6% | 9,900 | 5% | 13,050 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | Weekday | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 532 | 7% | 7,600 | 6% | 8,800 | 5% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | Saturday | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 433 | 16% | 2,750 | 6% | 7,250 | 4% | 9,825 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | Weekday | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 511 | 7% | 7,600 | 6% | 8,800 | 4% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | Weekday | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 745 | 6% | 12,600 | 6% | 13,200 | 4% | 17,400 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | Saturday | 3:45 PM to 4:45 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) | 5.0 | 395 | 11% | 3,600 | 6% | 7,000 | 4% | 9,060 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | Weekday | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 443 | 7% | 6,440 | 5% | 8,120 | 4% | 11,004 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 439 | 7% | 6,720 | 5% | 8,400 | 4% | 10,872 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | Weekday | 6:00 AM to 7:00 AM | 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 1 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 189 | 14% | 1,375 | 5% | 3,625 | 4% | 5,062 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | Weekday | 7:00 AM to 8:00 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 400 | 6% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | Weekday | 7:00 AM to 8:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 513 | 6% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 510 | 6% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | Weekday | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) | 8.0 | 597 | 6% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | Weekday | 7:15 AM to 8:15 AM | 7 ![N](/src/mta_od_data/bullets/N.svg) | 7.0 | 497 | 6% | 8,000 | 5% | 9,800 | 4% | 12,684 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | Weekday | 4:00 PM to 5:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 141 | 6% | 2,300 | 5% | 2,900 | 3% | 4,050 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 396 | 6% | 6,900 | 5% | 8,700 | 3% | 11,790 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | Saturday | 3:00 PM to 4:00 PM | 4 ![F](/src/mta_od_data/bullets/F.svg) | 4.0 | 263 | 12% | 2,200 | 5% | 5,800 | 3% | 7,860 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | Weekday | 4:15 PM to 5:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 338 | 4% | 7,600 | 4% | 8,800 | 3% | 11,600 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | Weekday | 8:15 AM to 9:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 318 | 5% | 6,720 | 4% | 8,400 | 3% | 10,872 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | Weekday | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 161 | 5% | 3,450 | 4% | 4,350 | 3% | 5,895 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | Weekday | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 95 | 9% | 1,100 | 3% | 2,900 | 2% | 4,050 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | Weekday | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 277 | 4% | 7,600 | 3% | 8,800 | 2% | 11,600 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | Weekday | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 90 | 4% | 2,300 | 3% | 2,900 | 2% | 4,050 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | Weekday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 6.0 | 227 | 3% | 6,900 | 3% | 8,700 | 2% | 11,790 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | Weekday | 9:00 AM to 10:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 96 | 3% | 3,450 | 2% | 4,350 | 2% | 5,895 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | Weekday | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 63 | 6% | 1,100 | 2% | 2,900 | 2% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | Weekday | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 59 | 3% | 2,300 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | Weekday | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 46 | 4% | 1,100 | 2% | 2,900 | 1% | 4,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | Weekday | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 43 | 2% | 2,300 | 1% | 2,900 | 1% | 4,050 |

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
| ![F](/src/mta_od_data/bullets/F.svg) | Saturday | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) | 60% | 41% | 159% | 107% | 44% | 30% | 58% | 37% |
| ![G](/src/mta_od_data/bullets/G.svg) | Weekday | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 56% | 44% | 71% | 56% | 40% | 32% | 58% | 45% |
| ![L](/src/mta_od_data/bullets/L.svg) | Weekday | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 54% | 40% | 54% | 40% | 40% | 29% | 47% | 26% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | Weekday | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 51% | 37% | 60% | 43% | 40% | 28% | 44% | 29% |
| ![E](/src/mta_od_data/bullets/E.svg) | Weekday | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) | 50% | 37% | 51% | 38% | 37% | 28% | 43% | 26% |
| ![2](/src/mta_od_data/bullets/2.svg) | Weekday | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) | 50% | 28% | 54% | 31% | 38% | 22% | 43% | 25% |
| ![4](/src/mta_od_data/bullets/4.svg) | Weekday | 7:30 AM to 8:30 AM | ![4](/src/mta_od_data/bullets/4.svg) | 47% | 34% | 49% | 35% | 36% | 26% | 44% | 32% |
| ![5](/src/mta_od_data/bullets/5.svg) | Weekday | 7:30 AM to 8:30 AM | ![5](/src/mta_od_data/bullets/5.svg) | 46% | 32% | 49% | 33% | 35% | 24% | 45% | 31% |
| ![7](/src/mta_od_data/bullets/7.svg) | Weekday | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 46% | 38% | 47% | 39% | 35% | 29% | 38% | 26% |
| ![B](/src/mta_od_data/bullets/B.svg) | Weekday | 8:00 AM to 9:00 AM | ![B](/src/mta_od_data/bullets/B.svg) | 44% | 26% | 53% | 32% | 32% | 19% | 38% | 23% |
| ![C](/src/mta_od_data/bullets/C.svg) | Saturday | 4:45 PM to 5:45 PM | ![C](/src/mta_od_data/bullets/C.svg) | 43% | 29% | 114% | 78% | 31% | 21% | 39% | 27% |
| ![3](/src/mta_od_data/bullets/3.svg) | Weekday | 5:00 PM to 6:00 PM | ![3](/src/mta_od_data/bullets/3.svg) | 43% | 22% | 47% | 24% | 33% | 17% | 41% | 24% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Weekday | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 43% | 38% | 43% | 38% | 32% | 29% | 36% | 26% |
| ![N](/src/mta_od_data/bullets/N.svg) | Weekday | 7:30 AM to 8:30 AM | ![N](/src/mta_od_data/bullets/N.svg) | 42% | 29% | 48% | 33% | 33% | 23% | 38% | 25% |
| ![6](/src/mta_od_data/bullets/6.svg) | Weekday | 8:00 AM to 9:00 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 40% | 30% | 42% | 31% | 31% | 23% | 37% | 25% |
| ![M](/src/mta_od_data/bullets/M.svg) | Weekday | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 39% | 25% | 48% | 30% | 29% | 18% | 36% | 21% |
| ![1](/src/mta_od_data/bullets/1.svg) | Weekday | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 39% | 32% | 39% | 32% | 29% | 24% | 35% | 27% |
| ![W](/src/mta_od_data/bullets/W.svg) | Weekday | 8:15 AM to 9:15 AM | ![W](/src/mta_od_data/bullets/W.svg) | 38% | 27% | 39% | 28% | 30% | 21% | 33% | 19% |
| ![A](/src/mta_od_data/bullets/A.svg) | Weekday | 8:00 AM to 9:00 AM | ![A](/src/mta_od_data/bullets/A.svg) | 37% | 25% | 37% | 26% | 26% | 18% | 39% | 26% |
| ![D](/src/mta_od_data/bullets/D.svg) | Weekday | 7:45 AM to 8:45 AM | ![D](/src/mta_od_data/bullets/D.svg) | 36% | 26% | 41% | 30% | 28% | 20% | 34% | 24% |
| ![J](/src/mta_od_data/bullets/J.svg) | Weekday | 7:00 AM to 8:00 AM | ![J](/src/mta_od_data/bullets/J.svg) | 33% | 29% | 42% | 36% | 25% | 21% | 28% | 21% |
| ![R](/src/mta_od_data/bullets/R.svg) | Saturday | 4:45 PM to 5:45 PM | ![R](/src/mta_od_data/bullets/R.svg) | 32% | 26% | 85% | 69% | 24% | 19% | 30% | 25% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Weekday | 7:45 AM to 8:45 AM | ![Z](/src/mta_od_data/bullets/Z.svg) | 31% | 27% | 35% | 31% | 23% | 20% | 31% | 27% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Weekday | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 23% | 22% | 29% | 28% | 18% | 17% | 22% | 21% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Weekday | 5:30 AM to 6:30 AM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5% | 3% | 12% | 9% | 3% | 2% | 4% | 2% |
| **All, each in its peak hour** | | | | 45% | 31% | 55% | 37% | 33% | 23% | 41% | 27% |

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
| 6 Av local | Saturday | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) | 86% | 85% | 226% | 224% | 63% | 63% | 84% | 83% |
| 53 St | Weekday | 8:00 AM to 9:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 71% | 64% | 72% | 64% | 52% | 47% | 62% | 41% |
| 63 St | Saturday | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 65% | 58% | 168% | 145% | 48% | 43% | 57% | 52% |
| Broadway-7 Av express | Weekday | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 65% | 58% | 70% | 63% | 49% | 44% | 56% | 47% |
| Crosstown | Weekday | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 63% | 61% | 80% | 77% | 45% | 44% | 65% | 63% |
| 6 Av, other tracks | Saturday | 4:15 PM to 5:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) | 62% | 58% | 156% | 142% | 46% | 43% | 63% | 58% |
| Broadway express | Weekday | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 59% | 55% | 68% | 64% | 45% | 42% | 50% | 44% |
| Queens Blvd, other tracks | Saturday | 9:00 AM to 10:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) | 58% | 44% | 154% | 117% | 43% | 33% | 49% | 28% |
| Lexington Av express | Weekday | 7:45 AM to 8:45 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 57% | 52% | 60% | 54% | 43% | 39% | 56% | 47% |
| Queens Blvd express | Weekday | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 57% | 48% | 57% | 49% | 42% | 36% | 51% | 34% |
| 4 Av express | Weekday | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 55% | 53% | 63% | 61% | 42% | 41% | 49% | 39% |
| 6 Av express | Saturday | 4:30 PM to 5:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 55% | 54% | 106% | 104% | 42% | 41% | 50% | 49% |
| Canarsie | Weekday | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 54% | 40% | 54% | 40% | 40% | 29% | 47% | 26% |
| Manhattan Bridge | Weekday | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 54% | 49% | 62% | 57% | 41% | 38% | 47% | 34% |
| SAS Phase 1 | Weekday | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 54% | 40% | 61% | 46% | 41% | 31% | 45% | 31% |
| Flushing express | Weekday | 5:00 PM to 6:00 PM | ![7X](/src/mta_od_data/bullets/7X.svg) | 52% | 49% | 55% | 52% | 40% | 37% | 52% | 49% |
| Culver express | Weekday | 7:00 AM to 8:00 AM | ![FX](/src/mta_od_data/bullets/FX.svg) | 51% | 50% | 65% | 64% | 38% | 37% | 51% | 50% |
| 8 Av express | Weekday | 8:15 AM to 9:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 49% | 45% | 56% | 52% | 35% | 33% | 40% | 30% |
| Flushing local | Weekday | 7:00 AM to 8:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 47% | 37% | 48% | 38% | 36% | 28% | 37% | 20% |
| Flushing, other tracks | Weekday | 5:00 PM to 6:00 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 46% | 38% | 46% | 38% | 35% | 29% | 38% | 26% |
| Fulton St express | Weekday | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) | 46% | 40% | 46% | 40% | 33% | 29% | 42% | 32% |
| Jerome Av local | Weekday | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 46% | 36% | 47% | 37% | 35% | 27% | 41% | 30% |
| Brighton, other tracks | Weekday | 7:30 AM to 8:30 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 45% | 33% | 52% | 39% | 34% | 25% | 39% | 24% |
| 8 Av, other tracks | Weekday | 5:15 PM to 6:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 45% | 27% | 48% | 28% | 32% | 19% | 39% | 25% |
| Pelham express | Weekday | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) | 45% | 42% | 48% | 45% | 34% | 32% | 45% | 42% |
| Broadway-7 Av local | Saturday | 4:30 PM to 5:30 PM | ![1](/src/mta_od_data/bullets/1.svg) | 44% | 41% | 97% | 89% | 33% | 31% | 42% | 38% |
| Lexington Av, other tracks | Weekday | 8:00 AM to 9:00 AM | ![5](/src/mta_od_data/bullets/5.svg) ![4](/src/mta_od_data/bullets/4.svg) | 44% | 36% | 46% | 38% | 33% | 28% | 40% | 30% |
| Lexington Av local | Weekday | 8:15 AM to 9:15 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 43% | 32% | 43% | 32% | 33% | 25% | 39% | 28% |
| 42 St Shuttle | Weekday | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 43% | 38% | 43% | 38% | 32% | 29% | 36% | 26% |
| Broadway, other tracks | Weekday | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 43% | 28% | 45% | 31% | 33% | 22% | 37% | 23% |
| Lenox Av | Weekday | 7:45 AM to 8:45 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 42% | 30% | 45% | 32% | 32% | 23% | 36% | 22% |
| Astoria | Weekday | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 42% | 34% | 42% | 34% | 32% | 26% | 37% | 20% |
| Broadway local | Saturday | 5:30 PM to 6:30 PM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) | 41% | 37% | 94% | 85% | 31% | 28% | 39% | 35% |
| Eastern Pkwy express | Weekday | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 41% | 35% | 43% | 37% | 31% | 27% | 36% | 22% |
| Brighton express | Weekday | 7:15 AM to 8:15 AM | ![B](/src/mta_od_data/bullets/B.svg) | 40% | 35% | 48% | 42% | 29% | 25% | 36% | 26% |
| White Plains Rd express | Weekday | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 40% | 37% | 41% | 38% | 30% | 28% | 40% | 37% |
| 8 Av local | Saturday | 4:15 PM to 5:15 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 40% | 30% | 104% | 79% | 29% | 22% | 42% | 30% |
| Jamaica local | Weekday | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 39% | 35% | 48% | 42% | 29% | 26% | 33% | 19% |
| Pelham, other tracks | Weekday | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) ![6](/src/mta_od_data/bullets/6.svg) | 37% | 26% | 38% | 27% | 28% | 20% | 34% | 20% |
| White Plains Rd, other tracks | Weekday | 7:15 AM to 8:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 37% | 22% | 39% | 23% | 28% | 16% | 34% | 20% |
| West End | Weekday | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 37% | 29% | 43% | 33% | 29% | 22% | 32% | 20% |
| Jamaica express | Weekday | 7:30 AM to 8:30 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 37% | 35% | 41% | 38% | 27% | 26% | 37% | 35% |
| Broadway-7 Av, other tracks | Weekday | 5:00 PM to 6:00 PM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 36% | 30% | 38% | 31% | 28% | 23% | 33% | 25% |
| 4 Av, other tracks | Weekday | 8:00 AM to 9:00 AM | ![R](/src/mta_od_data/bullets/R.svg) | 36% | 27% | 43% | 32% | 27% | 20% | 31% | 18% |
| 4 Av local | Weekday | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 36% | 34% | 42% | 39% | 26% | 25% | 31% | 26% |
| Fulton St, other tracks | Weekday | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 35% | 26% | 37% | 27% | 25% | 19% | 32% | 20% |
| Eastern Pkwy, other tracks | Weekday | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 35% | 29% | 39% | 32% | 26% | 22% | 28% | 18% |
| Culver local | Weekday | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 34% | 25% | 39% | 28% | 25% | 18% | 28% | 15% |
| Concourse express | Weekday | 7:30 AM to 8:30 AM | ![D](/src/mta_od_data/bullets/D.svg) | 34% | 31% | 42% | 38% | 27% | 24% | 34% | 31% |
| Pelham local | Weekday | 5:15 AM to 6:15 AM | ![6](/src/mta_od_data/bullets/6.svg) | 34% | 31% | 75% | 69% | 26% | 24% | 31% | 25% |
| Jamaica, other tracks | Weekday | 7:15 AM to 8:15 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) ![M](/src/mta_od_data/bullets/M.svg) | 33% | 29% | 40% | 35% | 24% | 21% | 29% | 24% |
| White Plains Rd local | Weekday | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 33% | 31% | 38% | 36% | 25% | 23% | 26% | 20% |
| Fulton St local | Saturday | 11:15 PM to 12:15 AM | ![A](/src/mta_od_data/bullets/A.svg) | 32% | 27% | 85% | 72% | 23% | 20% | 27% | 20% |
| Eastern Pkwy local | Weekday | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 31% | 28% | 35% | 32% | 24% | 22% | 27% | 17% |
| Queens Blvd local | Saturday | 10:15 PM to 11:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) | 31% | 26% | 82% | 68% | 23% | 19% | 27% | 19% |
| Sea Beach | Weekday | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) | 28% | 21% | 31% | 23% | 22% | 16% | 24% | 16% |
| Myrtle Av | Weekday | 7:15 AM to 8:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 28% | 22% | 35% | 28% | 20% | 17% | 24% | 15% |
| Concourse local | Saturday | 5:00 PM to 6:00 PM | ![D](/src/mta_od_data/bullets/D.svg) | 27% | 23% | 53% | 45% | 21% | 18% | 23% | 19% |
| Nostrand Av | Weekday | 7:30 AM to 8:30 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 27% | 22% | 30% | 24% | 21% | 17% | 24% | 14% |
| Brighton local | Weekday | 7:15 AM to 8:15 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 27% | 22% | 31% | 25% | 21% | 17% | 23% | 18% |
| Dyre Av | Weekday | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 27% | 22% | 32% | 26% | 20% | 16% | 23% | 16% |
| Nassau St | Saturday | 5:45 PM to 6:45 PM | ![J](/src/mta_od_data/bullets/J.svg) | 25% | 20% | 65% | 52% | 18% | 14% | 22% | 18% |
| Franklin Av Shuttle | Weekday | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 23% | 22% | 29% | 28% | 18% | 17% | 22% | 21% |
| Culver, other tracks | Weekday | 7:30 AM to 8:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 21% | 12% | 26% | 16% | 15% | 9% | 20% | 11% |
| Rockaway | Weekday | 7:00 AM to 8:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 13% | 9% | 15% | 11% | 9% | 7% | 11% | 8% |
| Concourse, other tracks | Weekday | 5:30 PM to 6:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 5% | 5% | 6% | 6% | 4% | 4% | 4% | 4% |
| **All, each in its peak hour** | | | | 47% | 36% | 58% | 44% | 35% | 27% | 42% | 27% |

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
| ![L](/src/mta_od_data/bullets/L.svg) | 8:15 AM to 9:15 AM | 18,996 | 78% | 5:30 PM to 6:30 PM | 8,527 | 49% | 5:30 PM to 6:30 PM | 6,386 | 37% |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:00 AM to 9:00 AM | 18,084 | 83% | 5:45 PM to 6:45 PM | 6,847 | 94% | 4:45 PM to 5:45 PM | 5,462 | 63% |
| ![7](/src/mta_od_data/bullets/7.svg) | 5:00 PM to 6:00 PM | 15,127 | 50% | 5:00 PM to 6:00 PM | 8,085 | 45% | 5:00 PM to 6:00 PM | 5,606 | 39% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:30 AM to 8:30 AM | 14,919 | 69% | 7:15 PM to 8:15 PM | 4,975 | 57% | 5:00 PM to 6:00 PM | 4,526 | 62% |
| ![A](/src/mta_od_data/bullets/A.svg) | 7:30 AM to 8:30 AM | 12,387 | 53% | 4:00 PM to 5:00 PM | 4,124 | 47% | 4:00 PM to 5:00 PM | 3,236 | 37% |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:00 AM to 9:00 AM | 11,257 | 54% | 4:00 PM to 5:00 PM | 5,923 | 54% | 3:00 PM to 4:00 PM | 4,633 | 42% |
| ![5](/src/mta_od_data/bullets/5.svg) | 8:15 AM to 9:15 AM | 9,978 | 70% | 6:15 PM to 7:15 PM | 3,309 | 38% | 5:00 PM to 6:00 PM | 2,019 | 31% |
| ![4](/src/mta_od_data/bullets/4.svg) | 5:15 PM to 6:15 PM | 9,199 | 70% | 3:45 PM to 4:45 PM | 5,252 | 60% | 4:15 PM to 5:15 PM | 3,321 | 38% |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:00 AM to 9:00 AM | 9,089 | 69% | 4:45 PM to 5:45 PM | 5,355 | 61% | 5:00 PM to 6:00 PM | 4,093 | 47% |
| ![1](/src/mta_od_data/bullets/1.svg) | 7:30 AM to 8:30 AM | 9,074 | 49% | 4:15 PM to 5:15 PM | 6,706 | 61% | 4:45 PM to 5:45 PM | 5,058 | 46% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 8:00 AM to 9:00 AM | 8,935 | 64% | 5:15 PM to 6:15 PM | 6,003 | 54% | 4:45 PM to 5:45 PM | 5,693 | 51% |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:00 PM to 6:00 PM | 7,908 | 65% | 6:45 PM to 7:45 PM | 4,175 | 54% | 5:15 PM to 6:15 PM | 2,745 | 42% |
| ![B](/src/mta_od_data/bullets/B.svg) | 7:45 AM to 8:45 AM | 7,797 | 54% | | | | | | |
| ![N](/src/mta_od_data/bullets/N.svg) | 7:15 AM to 8:15 AM | 7,523 | 60% | 4:15 PM to 5:15 PM | 4,890 | 58% | 5:15 PM to 6:15 PM | 3,377 | 40% |
| ![D](/src/mta_od_data/bullets/D.svg) | 8:00 AM to 9:00 AM | 6,735 | 48% | 4:15 PM to 5:15 PM | 4,476 | 64% | 3:45 PM to 4:45 PM | 3,449 | 41% |
| ![R](/src/mta_od_data/bullets/R.svg) | 8:00 AM to 9:00 AM | 6,692 | 46% | 4:45 PM to 5:45 PM | 4,248 | 59% | 5:15 PM to 6:15 PM | 2,893 | 40% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | 5,820 | 52% | | | | | | |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:30 AM to 9:30 AM | 5,507 | 53% | 8:30 PM to 9:30 PM | 1,073 | 15% | 5:30 PM to 6:30 PM | 879 | 11% |
| ![C](/src/mta_od_data/bullets/C.svg) | 9:15 AM to 10:15 AM | 4,258 | 46% | 5:15 PM to 6:15 PM | 4,787 | 73% | 5:00 PM to 6:00 PM | 3,476 | 53% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:15 PM to 6:15 PM | 4,723 | 38% | 12:00 PM to 1:00 PM | 1,818 | 23% | 12:15 PM to 1:15 PM | 1,853 | 23% |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:30 PM to 6:30 PM | 4,204 | 72% | 5:00 PM to 6:00 PM | 2,086 | 36% | 4:00 PM to 5:00 PM | 1,540 | 27% |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:45 AM to 9:45 AM | 3,394 | 37% | 5:45 PM to 6:45 PM | 2,625 | 28% | 5:15 PM to 6:15 PM | 1,966 | 21% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:45 AM to 8:45 AM | 2,513 | 36% | | | | | | |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 8:00 AM to 9:00 AM | 537 | 26% | 5:00 PM to 6:00 PM | 434 | 21% | 3:45 PM to 4:45 PM | 357 | 17% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4:15 PM to 5:15 PM | 154 | 5% | 4:00 PM to 5:00 PM | 114 | 4% | 8:15 AM to 9:15 AM | 93 | 4% |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Each Route's Peak Load by Day](peak_loads-by-day.svg)

</details>

<details>
<summary>Table by % of Capacity</summary>

| Route | Weekday: Peak Hour | Weekday: Riders per Hour | Weekday: % of AW2 | Saturday: Peak Hour | Saturday: Riders per Hour | Saturday: % of AW2 | Sunday: Peak Hour | Sunday: Riders per Hour | Sunday: % of AW2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:30 AM to 9:30 AM | 15,923 | 92% | 5:45 PM to 6:45 PM | 6,847 | 94% | 5:30 PM to 6:30 PM | 5,035 | 69% |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:15 PM to 6:15 PM | 17,141 | 87% | 11:00 PM to 12:00 AM | 5,231 | 50% | 6:15 PM to 7:15 PM | 6,234 | 38% |
| ![5](/src/mta_od_data/bullets/5.svg) | 5:45 PM to 6:45 PM | 6,256 | 81% | 4:30 PM to 5:30 PM | 2,745 | 42% | 5:00 PM to 6:00 PM | 2,019 | 31% |
| ![4](/src/mta_od_data/bullets/4.svg) | 5:30 PM to 6:30 PM | 7,905 | 80% | 4:15 PM to 5:15 PM | 4,752 | 62% | 6:00 AM to 7:00 AM | 1,875 | 43% |
| ![7](/src/mta_od_data/bullets/7.svg) | 3:45 PM to 4:45 PM | 7,690 | 79% | 10:15 PM to 11:15 PM | 6,281 | 65% | 10:30 PM to 11:30 PM | 3,930 | 54% |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:15 PM to 6:15 PM | 3,855 | 76% | 7:00 PM to 8:00 PM | 1,797 | 41% | 4:00 PM to 5:00 PM | 1,540 | 27% |
| ![2](/src/mta_od_data/bullets/2.svg) | 5:15 PM to 6:15 PM | 7,506 | 76% | 11:00 PM to 12:00 AM | 3,663 | 67% | 4:15 PM to 5:15 PM | 3,692 | 48% |
| ![C](/src/mta_od_data/bullets/C.svg) | 8:45 AM to 9:45 AM | 3,786 | 48% | 5:15 PM to 6:15 PM | 4,787 | 73% | 5:00 PM to 6:00 PM | 3,476 | 53% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:15 AM to 8:15 AM | 14,034 | 69% | 5:15 PM to 6:15 PM | 4,725 | 65% | 5:00 PM to 6:00 PM | 4,526 | 62% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:00 PM to 6:00 PM | 8,617 | 68% | 5:45 PM to 6:45 PM | 5,377 | 55% | 5:00 PM to 6:00 PM | 5,296 | 54% |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:15 PM to 6:15 PM | 7,198 | 65% | 6:15 PM to 7:15 PM | 4,088 | 62% | 5:15 PM to 6:15 PM | 2,745 | 42% |
| ![1](/src/mta_od_data/bullets/1.svg) | 7:15 AM to 8:15 AM | 6,418 | 65% | 4:15 PM to 5:15 PM | 6,706 | 61% | 5:30 PM to 6:30 PM | 4,379 | 50% |
| ![D](/src/mta_od_data/bullets/D.svg) | 8:30 AM to 9:30 AM | 5,372 | 55% | 4:15 PM to 5:15 PM | 4,476 | 64% | 4:15 PM to 5:15 PM | 3,312 | 47% |
| ![A](/src/mta_od_data/bullets/A.svg) | 7:15 AM to 8:15 AM | 6,464 | 64% | 11:00 PM to 12:00 AM | 3,893 | 54% | 4:00 PM to 5:00 PM | 3,236 | 37% |
| ![N](/src/mta_od_data/bullets/N.svg) | 5:00 PM to 6:00 PM | 5,076 | 60% | 4:00 PM to 5:00 PM | 3,505 | 63% | 4:00 PM to 5:00 PM | 2,385 | 43% |
| ![B](/src/mta_od_data/bullets/B.svg) | 5:30 PM to 6:30 PM | 6,965 | 60% | | | | | | |
| ![W](/src/mta_od_data/bullets/W.svg) | 5:45 PM to 6:45 PM | 4,993 | 59% | | | | | | |
| ![R](/src/mta_od_data/bullets/R.svg) | 8:00 AM to 9:00 AM | 6,692 | 46% | 4:45 PM to 5:45 PM | 4,248 | 59% | 5:15 PM to 6:15 PM | 2,893 | 40% |
| ![6](/src/mta_od_data/bullets/6.svg) | 6:30 AM to 7:30 AM | 5,568 | 56% | 4:00 PM to 5:00 PM | 5,923 | 54% | 3:00 PM to 4:00 PM | 4,633 | 42% |
| ![M](/src/mta_od_data/bullets/M.svg) | 5:15 PM to 6:15 PM | 4,487 | 55% | 9:00 PM to 10:00 PM | 1,070 | 18% | 5:15 PM to 6:15 PM | 859 | 12% |
| ![J](/src/mta_od_data/bullets/J.svg) | 7:00 AM to 8:00 AM | 1,900 | 41% | 11:45 PM to 12:45 AM | 2,190 | 47% | 9:30 AM to 10:30 AM | 1,398 | 24% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:00 PM to 6:00 PM | 4,677 | 39% | 12:00 PM to 1:00 PM | 1,818 | 23% | 12:15 PM to 1:15 PM | 1,853 | 23% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:15 AM to 8:15 AM | 1,335 | 38% | | | | | | |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 8:00 AM to 9:00 AM | 537 | 26% | 5:00 PM to 6:00 PM | 434 | 21% | 3:45 PM to 4:45 PM | 357 | 17% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6:00 AM to 7:00 AM | 121 | 6% | 6:45 AM to 7:45 AM | 91 | 4% | 8:15 AM to 9:15 AM | 93 | 4% |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 31,558 | 76% | 41,650 | 75% | 42,050 | 55% | 56,985 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 17,788 | 73% | 24,360 | 73% | 24,360 | 54% | 33,012 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 15,803 | 52% | 30,487 | 49% | 32,388 | 35% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 15,701 | 63% | 24,800 | 56% | 28,000 | 43% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,435 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,125 | 42% | 31,460 | 42% | 31,460 | 32% | 41,470 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,535 | 53% | 21,690 | 45% | 25,650 | 33% | 34,533 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 9,702 | 38% | 25,200 | 37% | 26,400 | 28% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,657 | 48% | 20,160 | 42% | 23,200 | 31% | 31,440 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,401 | 43% | 22,000 | 43% | 22,000 | 32% | 29,000 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,783 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 7,487 | 40% | 18,800 | 36% | 20,900 | 27% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Weekday | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,079 | 45% | 11,300 | 42% | 12,100 | 32% | 15,950 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,073 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,770 | 41% | 9,280 | 34% | 11,200 | 26% | 14,496 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Weekday | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,356 | 39% | 8,680 | 18% | 18,400 | 14% | 24,408 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,279 | 19% | 17,600 | 19% | 17,600 | 14% | 23,200 |
| **All, in its busiest hour** | | | Weekday | 8:00 AM to 9:00 AM | | 338.0 | 193,005 | 46% | 420,637 | 45% | 427,518 | 34% | 571,422 |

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
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | Saturday | 9:15 AM to 10:15 AM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,723 | 208% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 29,462 | 82% | 36,100 | 78% | 37,700 | 58% | 51,090 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 17,788 | 73% | 24,360 | 73% | 24,360 | 54% | 33,012 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,474 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 13,043 | 70% | 18,560 | 58% | 22,400 | 45% | 28,992 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,501 | 57% | 27,187 | 53% | 29,488 | 38% | 41,023 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,657 | 111% | 3,300 | 50% | 7,260 | 38% | 9,570 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | Weekday | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,435 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 9,304 | 58% | 16,050 | 47% | 19,950 | 35% | 26,859 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 9,334 | 54% | 17,360 | 45% | 20,880 | 33% | 28,296 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | Sunday | 7:00 AM to 8:00 AM | 4 ![2](/src/mta_od_data/bullets/2.svg) | 4.0 | 1,909 | 95% | 2,000 | 43% | 4,400 | 33% | 5,800 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | Weekday | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,401 | 43% | 22,000 | 43% | 22,000 | 32% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| Concourse express | Tremont Av | 145 St | Weekday | 7:15 AM to 8:15 AM | 6 ![D](/src/mta_od_data/bullets/D.svg) | 6.0 | 3,425 | 51% | 6,720 | 41% | 8,400 | 32% | 10,872 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,340 | 45% | 16,400 | 39% | 18,700 | 30% | 24,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,422 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Concourse local | 161 St-Yankee Stadium | 155 St | Saturday | 2:15 PM to 3:15 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,276 | 63% | 3,600 | 33% | 7,000 | 25% | 9,060 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,687 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | Weekday | 8:15 AM to 9:15 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 2,510 | 25% | 10,000 | 23% | 11,000 | 17% | 14,500 |
| **All, in its busiest hour** | | | Weekday | 8:15 AM to 9:15 AM | | 314.0 | 185,880 | 48% | 389,416 | 47% | 397,566 | 35% | 531,552 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 24,871 | 60% | 41,650 | 59% | 42,050 | 44% | 56,985 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 15,966 | 76% | 20,880 | 76% | 20,880 | 56% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,114 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,836 | 64% | 21,680 | 55% | 25,200 | 42% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,660 | 43% | 31,460 | 43% | 31,460 | 33% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 10,715 | 43% | 25,200 | 41% | 26,400 | 31% | 34,800 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,060 | 50% | 20,130 | 41% | 24,250 | 31% | 32,721 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,592 | 53% | 16,200 | 49% | 17,400 | 36% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,816 | 44% | 17,920 | 37% | 20,880 | 28% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 7,464 | 28% | 26,500 | 27% | 27,500 | 21% | 36,250 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,687 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,576 | 37% | 17,600 | 37% | 17,600 | 28% | 23,200 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Weekday | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,085 | 41% | 10,000 | 37% | 11,000 | 28% | 14,500 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Weekday | 6:45 PM to 7:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 2 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 3,813 | 56% | 6,860 | 27% | 14,100 | 21% | 18,546 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,160 | 25% | 12,500 | 22% | 14,500 | 16% | 19,650 |
| Concourse express | 145 St | Tremont Av | Weekday | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,017 | 28% | 10,840 | 24% | 12,600 | 19% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,759 | 20% | 13,900 | 19% | 14,300 | 15% | 18,850 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 322.0 | 172,119 | 43% | 399,047 | 42% | 406,388 | 32% | 542,997 |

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
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | Saturday | 5:15 PM to 6:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 5,747 | 209% | 2,750 | 79% | 7,250 | 58% | 9,825 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,414 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,106 | 133% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,750 | 68% | 20,120 | 58% | 23,800 | 45% | 30,804 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,865 | 141% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | Weekday | 3:45 PM to 4:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,004 | 57% | 17,600 | 51% | 19,800 | 38% | 26,100 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 12,587 | 56% | 22,446 | 50% | 25,276 | 36% | 35,163 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,890 | 50% | 17,740 | 42% | 21,300 | 31% | 28,458 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | Saturday | 11:15 PM to 12:15 AM | 5 ![2](/src/mta_od_data/bullets/2.svg) | 5.0 | 2,273 | 91% | 2,500 | 41% | 5,500 | 31% | 7,250 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | Weekday | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,576 | 37% | 17,600 | 37% | 17,600 | 28% | 23,200 |
| Concourse local | 155 St | 161 St-Yankee Stadium | Saturday | 4:30 PM to 5:30 PM | 5 ![D](/src/mta_od_data/bullets/D.svg) | 5.0 | 2,408 | 67% | 3,600 | 34% | 7,000 | 27% | 9,060 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,687 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,837 | 35% | 16,500 | 31% | 18,700 | 24% | 24,650 |
| Concourse express | 145 St | Tremont Av | Weekday | 4:15 PM to 5:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 2,487 | 31% | 8,000 | 25% | 9,800 | 20% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,953 | 27% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | Weekday | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,666 | 21% | 12,600 | 20% | 13,200 | 15% | 17,400 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 322.0 | 172,119 | 43% | 399,047 | 42% | 406,388 | 32% | 542,997 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 31,558 | 76% | 41,650 | 75% | 42,050 | 55% | 56,985 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 17,788 | 73% | 24,360 | 73% | 24,360 | 54% | 33,012 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 15,803 | 52% | 30,487 | 49% | 32,388 | 35% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 15,701 | 63% | 24,800 | 56% | 28,000 | 43% | 36,240 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 15,258 | 58% | 26,500 | 55% | 27,500 | 42% | 36,250 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,160 | 71% | 21,300 | 66% | 23,100 | 50% | 30,450 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 13,468 | 57% | 23,630 | 50% | 27,150 | 37% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,125 | 42% | 31,460 | 42% | 31,460 | 32% | 41,470 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,535 | 53% | 21,690 | 45% | 25,650 | 33% | 34,533 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,556 | 51% | 20,900 | 51% | 20,900 | 38% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 9,702 | 38% | 25,200 | 37% | 26,400 | 28% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,657 | 48% | 20,160 | 42% | 23,200 | 31% | 31,440 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,480 | 63% | 13,520 | 55% | 15,400 | 43% | 19,932 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Weekday | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,783 | 48% | 16,200 | 45% | 17,400 | 33% | 23,580 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,605 | 38% | 19,800 | 38% | 19,800 | 29% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 7,487 | 40% | 18,800 | 36% | 20,900 | 27% | 27,550 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,189 | 40% | 15,337 | 32% | 19,338 | 23% | 26,848 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,073 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| **All, in its busiest hour** | | | Weekday | 8:00 AM to 9:00 AM | | 378.0 | 232,616 | 49% | 476,540 | 49% | 478,944 | 36% | 640,379 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 29,462 | 82% | 36,100 | 78% | 37,700 | 58% | 51,090 |
| Canarsie | Bedford Av | 1 Av | Weekday | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 17,788 | 73% | 24,360 | 73% | 24,360 | 54% | 33,012 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 14,665 | 73% | 20,100 | 67% | 22,000 | 51% | 29,000 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | Saturday | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,474 | 163% | 2,750 | 62% | 7,250 | 46% | 9,825 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 16.0 | 13,043 | 70% | 18,560 | 58% | 22,400 | 45% | 28,992 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,091 | 68% | 11,960 | 58% | 14,000 | 45% | 18,120 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 11,383 | 71% | 15,920 | 57% | 20,000 | 42% | 27,072 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,960 | 59% | 25,200 | 57% | 26,400 | 43% | 34,800 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | Weekday | 8:30 AM to 9:30 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 15,501 | 57% | 27,187 | 53% | 29,488 | 38% | 41,023 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,556 | 51% | 20,900 | 51% | 20,900 | 38% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,657 | 111% | 3,300 | 50% | 7,260 | 38% | 9,570 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,855 | 106% | 5,500 | 48% | 12,100 | 37% | 15,950 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | Weekday | 8:30 AM to 9:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 9,304 | 58% | 16,050 | 47% | 19,950 | 35% | 26,859 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | Weekday | 8:15 AM to 9:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 9,334 | 54% | 17,360 | 45% | 20,880 | 33% | 28,296 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | Weekday | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,340 | 45% | 16,400 | 39% | 18,700 | 30% | 24,650 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | Weekday | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,422 | 39% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | Weekday | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,687 | 34% | 10,850 | 28% | 13,050 | 21% | 17,685 |
| **All, in its busiest hour** | | | Weekday | 8:15 AM to 9:15 AM | | 361.0 | 227,036 | 50% | 454,070 | 50% | 457,194 | 37% | 611,472 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 24,871 | 60% | 41,650 | 59% | 42,050 | 44% | 56,985 |
| Canarsie | 1 Av | Bedford Av | Weekday | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 15,966 | 76% | 20,880 | 76% | 20,880 | 56% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,114 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Lexington Av express | 59 St | 86 St | Weekday | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,233 | 56% | 25,200 | 54% | 26,400 | 41% | 34,800 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,919 | 70% | 20,000 | 63% | 22,000 | 48% | 29,000 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,836 | 64% | 21,680 | 55% | 25,200 | 42% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,660 | 43% | 31,460 | 43% | 31,460 | 33% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,292 | 52% | 21,780 | 44% | 25,700 | 32% | 34,746 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,060 | 50% | 20,130 | 41% | 24,250 | 31% | 32,721 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,782 | 47% | 18,700 | 47% | 18,700 | 36% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Weekday | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,592 | 53% | 16,200 | 49% | 17,400 | 36% | 23,580 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,311 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Weekday | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,816 | 44% | 17,920 | 37% | 20,880 | 28% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 7,464 | 28% | 26,500 | 27% | 27,500 | 21% | 36,250 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,434 | 55% | 13,520 | 48% | 15,400 | 37% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,687 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Weekday | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,723 | 40% | 14,296 | 32% | 18,026 | 23% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,160 | 25% | 12,500 | 22% | 14,500 | 16% | 19,650 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 356.0 | 208,613 | 46% | 448,810 | 46% | 451,214 | 35% | 603,254 |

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
| Canarsie | 1 Av | Bedford Av | Weekday | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,414 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,919 | 70% | 20,000 | 63% | 22,000 | 48% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,106 | 133% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| Lexington Av express | 59 St | 86 St | Weekday | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,604 | 66% | 17,600 | 59% | 19,800 | 44% | 26,100 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,419 | 128% | 5,000 | 58% | 11,000 | 44% | 14,500 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | Weekday | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,750 | 68% | 20,120 | 58% | 23,800 | 45% | 30,804 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,467 | 62% | 8,800 | 55% | 9,900 | 42% | 13,050 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | Saturday | 4:15 PM to 5:15 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 3,865 | 141% | 2,750 | 53% | 7,250 | 39% | 9,825 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,590 | 61% | 9,120 | 50% | 11,200 | 39% | 14,496 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | Weekday | 5:45 PM to 6:45 PM | 12 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 18.0 | 12,587 | 56% | 22,446 | 50% | 25,276 | 36% | 35,163 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,166 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | Saturday | 11:45 PM to 12:45 AM | 4 ![J](/src/mta_od_data/bullets/J.svg) | 4.0 | 2,190 | 124% | 1,760 | 47% | 4,640 | 35% | 6,288 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,362 | 56% | 18,480 | 45% | 22,800 | 34% | 30,696 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | Weekday | 4:30 PM to 5:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,890 | 50% | 17,740 | 42% | 21,300 | 31% | 28,458 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | Weekday | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,687 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | Weekday | 6:00 PM to 7:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,837 | 35% | 16,500 | 31% | 18,700 | 24% | 24,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | Weekday | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,953 | 27% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 356.0 | 208,613 | 46% | 448,810 | 46% | 451,214 | 35% | 603,254 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 31,558 | 76% | 41,650 | 75% | 42,050 | 55% | 56,985 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 17,877 | 71% | 25,200 | 68% | 26,400 | 51% | 34,800 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 15,258 | 58% | 26,500 | 55% | 27,500 | 42% | 36,250 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,160 | 71% | 21,300 | 66% | 23,100 | 50% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 14,870 | 74% | 20,100 | 68% | 22,000 | 51% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 13,593 | 58% | 23,250 | 50% | 27,050 | 37% | 36,345 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 13,468 | 57% | 23,630 | 50% | 27,150 | 37% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,125 | 42% | 31,460 | 42% | 31,460 | 32% | 41,470 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,726 | 51% | 24,800 | 45% | 28,000 | 35% | 36,240 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,556 | 51% | 20,900 | 51% | 20,900 | 38% | 27,550 |
| 6 Av local | 23 St | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 9,183 | 40% | 23,030 | 35% | 26,390 | 26% | 35,763 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,480 | 63% | 13,520 | 55% | 15,400 | 43% | 19,932 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,605 | 38% | 19,800 | 38% | 19,800 | 29% | 26,100 |
| Lexington Av local | 28 St | 33 St | Weekday | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,374 | 35% | 20,900 | 35% | 20,900 | 27% | 27,550 |
| 8 Av local | 23 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,124 | 26% | 27,187 | 24% | 29,488 | 18% | 40,183 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,779 | 62% | 10,850 | 52% | 13,050 | 37% | 18,225 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Weekday | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,189 | 40% | 15,337 | 32% | 19,338 | 23% | 26,848 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Weekday | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,128 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| **All, in its busiest hour** | | | Weekday | 8:00 AM to 9:00 AM | | 394.0 | 216,745 | 43% | 500,440 | 43% | 501,164 | 32% | 668,629 |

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
| 6 Av local | 23 St | 34 St-Herald Sq | Saturday | 4:30 PM to 5:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,125 | 223% | 2,750 | 84% | 7,250 | 62% | 9,825 |
| 53 St | Court Sq-23 St | Lexington Av/53 St | Weekday | 8:15 AM to 9:15 AM | 13 ![E](/src/mta_od_data/bullets/E.svg) 13 ![F](/src/mta_od_data/bullets/F.svg) | 26.0 | 29,462 | 82% | 36,100 | 78% | 37,700 | 58% | 51,090 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | Weekday | 4:00 PM to 5:00 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 14,719 | 78% | 18,800 | 70% | 20,900 | 53% | 27,550 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | Weekday | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 14,870 | 74% | 20,100 | 68% | 22,000 | 51% | 29,000 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 14,665 | 73% | 20,100 | 67% | 22,000 | 51% | 29,000 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | Saturday | 1:45 PM to 2:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,766 | 173% | 2,750 | 66% | 7,250 | 49% | 9,825 |
| 8 Av local | 72 St | 59 St-Columbus Circle | Saturday | 5:00 PM to 6:00 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 4,251 | 171% | 2,489 | 65% | 6,563 | 47% | 9,052 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | Weekday | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 8,091 | 68% | 11,960 | 58% | 14,000 | 45% | 18,120 |
| 8 Av express | 125 St | 59 St-Columbus Circle | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) 6 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 11,383 | 71% | 15,920 | 57% | 20,000 | 42% | 27,072 |
| Lexington Av express | 86 St | 59 St | Weekday | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,960 | 59% | 25,200 | 57% | 26,400 | 43% | 34,800 |
| Broadway local | 28 St | 34 St-Herald Sq | Saturday | 5:30 PM to 6:30 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,745 | 122% | 6,350 | 54% | 14,250 | 41% | 18,885 |
| 8 Av express | 14 St | 34 St-Penn Station | Weekday | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,097 | 66% | 9,200 | 53% | 11,600 | 38% | 16,200 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | Weekday | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 12,607 | 63% | 20,130 | 52% | 24,250 | 39% | 32,721 |
| Lexington Av local | 68 St-Hunter College | 59 St | Weekday | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,556 | 51% | 20,900 | 51% | 20,900 | 38% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | Weekday | 5:00 AM to 6:00 AM | 6 ![7](/src/mta_od_data/bullets/7.svg) | 6.0 | 3,657 | 111% | 3,300 | 50% | 7,260 | 38% | 9,570 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | Weekday | 2:45 PM to 3:45 PM | 11 ![1](/src/mta_od_data/bullets/1.svg) | 11.0 | 5,855 | 106% | 5,500 | 48% | 12,100 | 37% | 15,950 |
| Lexington Av local | 28 St | 33 St | Saturday | 3:15 PM to 4:15 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,073 | 101% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | Saturday | 6:30 PM to 7:30 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 5,020 | 100% | 5,000 | 46% | 11,000 | 35% | 14,500 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | Weekday | 8:30 AM to 9:30 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 10,843 | 54% | 20,120 | 46% | 23,800 | 35% | 30,804 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | Weekday | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 14,415 | 46% | 31,600 | 42% | 34,000 | 32% | 44,712 |
| 8 Av local | 23 St | 34 St-Penn Station | Saturday | 6:15 PM to 7:15 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) 5 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 5,659 | 108% | 5,239 | 41% | 13,813 | 30% | 18,877 |
| **All, in its busiest hour** | | | Saturday | 3:15 PM to 4:15 PM | | 196.0 | 105,928 | 98% | 108,259 | 43% | 244,166 | 33% | 324,492 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | Weekday | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 24,871 | 60% | 41,650 | 59% | 42,050 | 44% | 56,985 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 16,816 | 63% | 26,500 | 61% | 27,500 | 46% | 36,250 |
| Lexington Av express | 59 St | 86 St | Weekday | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,233 | 56% | 25,200 | 54% | 26,400 | 41% | 34,800 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 14,013 | 66% | 21,300 | 61% | 23,100 | 46% | 30,450 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,980 | 64% | 21,680 | 55% | 25,200 | 43% | 32,616 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,919 | 70% | 20,000 | 63% | 22,000 | 48% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Weekday | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,660 | 43% | 31,460 | 43% | 31,460 | 33% | 41,470 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 13,313 | 61% | 21,690 | 52% | 25,650 | 39% | 34,533 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| 6 Av local | 34 St-Herald Sq | 23 St | Weekday | 5:00 PM to 6:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 11,964 | 55% | 21,710 | 47% | 25,230 | 35% | 34,191 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,292 | 52% | 21,780 | 44% | 25,700 | 32% | 34,746 |
| Lexington Av local | 33 St | 28 St | Weekday | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,015 | 41% | 22,000 | 41% | 22,000 | 31% | 29,000 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,782 | 47% | 18,700 | 47% | 18,700 | 36% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,311 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,025 | 37% | 21,750 | 37% | 21,750 | 26% | 30,375 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 5:00 PM to 6:00 PM | 6 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 11.0 | 7,507 | 106% | 7,070 | 48% | 15,650 | 36% | 20,697 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,434 | 55% | 13,520 | 48% | 15,400 | 37% | 19,932 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,125 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| 8 Av local | 34 St-Penn Station | 23 St | Weekday | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,755 | 24% | 27,996 | 23% | 29,626 | 17% | 40,338 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Weekday | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,723 | 40% | 14,296 | 32% | 18,026 | 23% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| **All, in its busiest hour** | | | Weekday | 5:00 PM to 6:00 PM | | 378.0 | 215,428 | 45% | 478,825 | 45% | 479,912 | 34% | 640,549 |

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
| 6 Av local | 34 St-Herald Sq | 23 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 6,437 | 234% | 2,750 | 89% | 7,250 | 66% | 9,825 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | Weekday | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 14,912 | 90% | 16,500 | 80% | 18,700 | 60% | 24,650 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | Saturday | 5:00 PM to 6:00 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) | 5.0 | 4,869 | 177% | 2,750 | 67% | 7,250 | 50% | 9,825 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | Saturday | 5:15 PM to 6:15 PM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 4,725 | 172% | 2,750 | 65% | 7,250 | 48% | 9,825 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | Weekday | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,919 | 70% | 20,000 | 63% | 22,000 | 48% | 29,000 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | Weekday | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,415 | 67% | 20,100 | 61% | 22,000 | 46% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | Saturday | 10:15 PM to 11:15 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 5,106 | 133% | 3,850 | 60% | 8,470 | 46% | 11,165 |
| Lexington Av express | 59 St | 86 St | Weekday | 4:00 PM to 5:00 PM | 9 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 11,604 | 66% | 17,600 | 59% | 19,800 | 44% | 26,100 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | Weekday | 3:00 PM to 4:00 PM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 6,419 | 128% | 5,000 | 58% | 11,000 | 44% | 14,500 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | Weekday | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 13,692 | 68% | 20,120 | 58% | 23,800 | 44% | 30,804 |
| Lexington Av local | 59 St | 68 St-Hunter College | Weekday | 6:30 AM to 7:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 5,467 | 62% | 8,800 | 55% | 9,900 | 42% | 13,050 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | Weekday | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 12,389 | 66% | 18,850 | 54% | 22,850 | 40% | 30,909 |
| Broadway local | 34 St-Herald Sq | 28 St | Saturday | 4:15 PM to 5:15 PM | 5 ![N](/src/mta_od_data/bullets/N.svg) 5 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,314 | 115% | 6,350 | 51% | 14,250 | 39% | 18,885 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | Weekday | 4:45 PM to 5:45 PM | 7 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,590 | 61% | 9,120 | 50% | 11,200 | 39% | 14,496 |
| 8 Av express | 34 St-Penn Station | 14 St | Weekday | 7:30 AM to 8:30 AM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 5,784 | 63% | 9,200 | 50% | 11,600 | 36% | 16,200 |
| Lexington Av local | 33 St | 28 St | Saturday | 3:30 PM to 4:30 PM | 10 ![6](/src/mta_od_data/bullets/6.svg) | 10.0 | 5,445 | 109% | 5,000 | 49% | 11,000 | 38% | 14,500 |
| 8 Av local | 59 St-Columbus Circle | 72 St | Saturday | 2:30 PM to 3:30 PM | 5 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 3,166 | 127% | 2,489 | 48% | 6,563 | 35% | 9,052 |
| 8 Av express | 59 St-Columbus Circle | 125 St | Weekday | 5:15 PM to 6:15 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 16.0 | 10,362 | 56% | 18,480 | 45% | 22,800 | 34% | 30,696 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Weekday | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 12,899 | 48% | 26,760 | 43% | 29,800 | 33% | 39,276 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | Weekday | 9:15 AM to 10:15 AM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 5,671 | 95% | 6,000 | 43% | 13,200 | 33% | 17,400 |
| 8 Av local | 34 St-Penn Station | 23 St | Saturday | 11:00 PM to 12:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 4 ![E](/src/mta_od_data/bullets/E.svg) | 9.0 | 4,777 | 97% | 4,950 | 37% | 13,050 | 27% | 17,985 |
| **All, in its busiest hour** | | | Weekday | 5:15 PM to 6:15 PM | | 368.0 | 213,959 | 46% | 466,145 | 46% | 467,232 | 34% | 623,385 |

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
