# Peak Loads on Thursdays

[Highest](../peak_loads.md) | [Weekday](../weekday/peak_loads.md) | [Monday](../monday/peak_loads.md) | [Tuesday](../tuesday/peak_loads.md) | [Wednesday](../wednesday/peak_loads.md) | **Thursday** | [Friday](../friday/peak_loads.md) | [Weekend](../weekend/peak_loads.md) | [Saturday](../saturday/peak_loads.md) | [Sunday](../sunday/peak_loads.md)

Average Thursday riders with fare evaders, over 5 Thursdays as on 2026-10-15 (as `raptor assign-range` routes them).
Riders per hour are in one direction, on every train leaving one stop for the next,
over the 60 minutes with the most, starting on any quarter hour,
and the capacities are what those trains hold.
A route's or track's row in each direction is its peak load point:
where it has the most riders in an hour.
An interstation is between two stations next to each other on a track,
so an express one passes the local stations between them,
and each has a row in each direction, in its own busiest hour.
A track's trains are every route's that go over it.
Each of its routes has how many of its trains there are in that hour beside it,
an average over the days, so not always whole.

The average loads are over the whole of each route or line,
of every train leaving a stop in its **peak hour**, by the minutes to its next.
That's the 60 minutes, starting on any quarter hour,
that riders spend the most time on its trains in, in one direction:

- The **average train**'s is how full trains are, each counted alike.
- The **average rider**'s is how full riders' trains are, each rider counted alike,
  so a packed train counts for more than an empty one.
- They're in the **peak direction**, the one with that hour,
  and **both ways** together in the same hour.
- A line's express and local tracks are apart, with every route's trains on them,
  and its **other tracks** are where it doesn't have both.
  Its routes are those with at least 5% of its trains' minutes in the hour,
  the most first.
- Riders here are an average day's of each month and day of the week,
  so days busier than others, and trains late or bunched, aren't in either average.

The capacities:

- **Guideline** is NYCT's loading guideline,
  as in its [Rail Fleet Asset Management Plan](https://bqrail.substack.com/p/nyc-transit-rail-fleet-asset-management)
  and [July 2025's tables](https://www.mta.info/document/179601):
  at the peak, as many riders as AW2 if a route's trains come every 4 minutes or less,
  and fewer the less often they come;
  otherwise about 125% of the seats.
  The peak is 7:00 to 9:30 AM and 4:00 to 6:30 PM on weekdays,
  so an hour mostly outside them, as from 3:15 PM, is against the off-peak guideline,
  and so is every hour on a weekend.
- **AW2** is every seat taken and 3 square feet a standing rider,
  and **AW3**, a crush load, 2 square feet,
  as NYCT's newest cars' specifications have them, like the [R211's](https://web.archive.org/web/20230604084254/https://transitinnovation.org/wp-content/uploads/2019/12/R211%20Tech%20Spec.pdf).
  AW2 is the most the guideline ever is, as that's its room for a standing rider too,
  and what the fleet plan's own volume/capacity ratios are of.
  AW3 is worked out from AW2 and the seats.
  The older [R142](https://web.archive.org/web/20200405195752/https://transitinnovation.org/wp-content/uploads/2019/12/R142%20Contract%20Specification.pdf)
  and [R142A](https://web.archive.org/web/20200208062944/https://transitinnovation.org/wp-content/uploads/2019/12/R142A-Contract-Specifications.pdf)
  specifications mean something else by both:
  AW2 is as many standing as sitting, 68 or 80 riders a car, and AW3 is 182,
  about 1.5 square feet a standing rider.
  Every car here is on the newer basis, so they compare,
  but by the R142's, the A Division's % of AW3 would be a fifth less.
- Each route's trains are as in NYCT's November 2025 car assignments,
  with what's changed by these dates (`peak_loads.json5`). A car holds:

<details open>
<summary>What Each Car Holds</summary>

| Car | Seats | AW2 | AW3 |
| --- | ---: | ---: | ---: |
| A Division | 40 | 110 | 145 |
| R143, R160, or R179 | 42 | 145 | 196 |
| R211 | 30 | 145 | 202 |
| R46, R68, or R68A | 72 | 175 | 226 |

</details>

(0.0%) 0 of the trains' 227,691 runs between two stops a day are on no track in `lines.json5`, as on some reroutes, so on none here.

Produced by `mta-od-data peak-loads --month 2026-10 --each-day --markdown-out src/mta_od_data/ridership/2026-10/peak_loads.md`.

<details>
<summary><h2>By Route</h2></summary>

<details>
<summary>Table</summary>

| Route | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,030 | 86% | 24,360 | 86% | 24,360 | 64% | 33,012 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 19,427 | 93% | 20,880 | 93% | 20,880 | 69% | 28,296 |
| ![F](/src/mta_od_data/bullets/F.svg) | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 19,438 | 89% | 21,750 | 89% | 21,750 | 66% | 29,475 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 13,567 | 62% | 21,750 | 62% | 21,750 | 46% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 15,745 | 72% | 21,750 | 72% | 21,750 | 53% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 13,009 | 60% | 21,750 | 60% | 21,750 | 44% | 29,475 |
| ![7](/src/mta_od_data/bullets/7.svg) | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,207 | 50% | 30,250 | 50% | 30,250 | 38% | 39,875 |
| ![7](/src/mta_od_data/bullets/7.svg) | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,752 | 45% | 32,670 | 45% | 32,670 | 34% | 43,065 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 13,122 | 60% | 21,750 | 60% | 21,750 | 43% | 30,375 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 13,097 | 60% | 21,750 | 60% | 21,750 | 43% | 30,375 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,241 | 59% | 20,900 | 59% | 20,900 | 44% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,969 | 48% | 20,900 | 48% | 20,900 | 36% | 27,550 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 10,873 | 78% | 13,900 | 76% | 14,300 | 58% | 18,850 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 10,123 | 80% | 12,600 | 77% | 13,200 | 58% | 17,400 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 9,978 | 80% | 12,400 | 71% | 14,000 | 55% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 9,125 | 74% | 12,400 | 65% | 14,000 | 50% | 18,120 |
| ![2](/src/mta_od_data/bullets/2.svg) | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 9,885 | 78% | 12,600 | 75% | 13,200 | 57% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 8,325 | 83% | 10,000 | 76% | 11,000 | 57% | 14,500 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 9,769 | 78% | 12,600 | 74% | 13,200 | 56% | 17,400 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 9,276 | 93% | 10,000 | 84% | 11,000 | 64% | 14,500 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,602 | 51% | 18,700 | 51% | 18,700 | 39% | 24,650 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | 59 St-Columbus Circle | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,410 | 57% | 16,500 | 57% | 16,500 | 43% | 21,750 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 8,568 | 76% | 11,300 | 71% | 12,100 | 54% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 6,990 | 70% | 10,000 | 64% | 11,000 | 48% | 14,500 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 8,390 | 77% | 10,850 | 64% | 13,050 | 46% | 18,225 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 8,357 | 67% | 12,500 | 58% | 14,500 | 41% | 20,250 |
| ![N](/src/mta_od_data/bullets/N.svg) | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 7,994 | 74% | 10,840 | 63% | 12,600 | 49% | 16,308 |
| ![N](/src/mta_od_data/bullets/N.svg) | Canal St | Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,713 | 62% | 10,840 | 53% | 12,600 | 41% | 16,308 |
| ![D](/src/mta_od_data/bullets/D.svg) | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 7,343 | 59% | 12,400 | 52% | 14,000 | 41% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,843 | 55% | 12,400 | 49% | 14,000 | 38% | 18,120 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,258 | 58% | 12,500 | 50% | 14,500 | 37% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,745 | 46% | 12,500 | 40% | 14,500 | 29% | 19,650 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 6,405 | 69% | 9,280 | 57% | 11,200 | 44% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:30 PM to 6:30 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 5,712 | 71% | 8,000 | 58% | 9,800 | 45% | 12,684 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,094 | 70% | 8,680 | 58% | 10,440 | 43% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,478 | 63% | 8,680 | 52% | 10,440 | 39% | 14,148 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 5,285 | 42% | 12,540 | 42% | 12,540 | 32% | 16,530 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,372 | 27% | 12,540 | 27% | 12,540 | 20% | 16,530 |
| ![C](/src/mta_od_data/bullets/C.svg) | Lafayette Av | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,539 | 62% | 7,287 | 49% | 9,188 | 36% | 12,673 |
| ![C](/src/mta_od_data/bullets/C.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,493 | 62% | 7,287 | 49% | 9,188 | 35% | 12,673 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,534 | 99% | 4,600 | 78% | 5,800 | 56% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,249 | 92% | 4,600 | 73% | 5,800 | 52% | 8,100 |
| ![J](/src/mta_od_data/bullets/J.svg) | Myrtle Av | Marcy Av | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,738 | 51% | 7,360 | 40% | 9,280 | 30% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,543 | 48% | 7,360 | 38% | 9,280 | 28% | 12,576 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,707 | 49% | 5,520 | 39% | 6,960 | 29% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,141 | 39% | 5,520 | 31% | 6,960 | 23% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 580 | 35% | 1,680 | 28% | 2,100 | 21% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 516 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 153 | 14% | 1,100 | 5% | 2,900 | 4% | 4,050 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 150 | 7% | 2,300 | 5% | 2,900 | 4% | 4,050 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Each Route's Peak Load Point, Each Way](peak_loads-routes.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Each Route's Peak Load Point, Each Way, by Capacity](peak_loads-routes-capacity.svg)

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Each Route's Peak Load Point, Each Way, by % of Capacity](peak_loads-routes-full.svg)

</details>

</details>

<details>
<summary><h2>By Track</h2></summary>

<details>
<summary>Table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 33,863 | 81% | 41,650 | 81% | 42,050 | 59% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,477 | 64% | 41,650 | 63% | 42,050 | 46% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 32,214 | 74% | 43,500 | 74% | 43,500 | 55% | 58,950 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 23,877 | 57% | 41,650 | 57% | 42,050 | 42% | 56,985 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,030 | 86% | 24,360 | 86% | 24,360 | 64% | 33,012 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 19,427 | 93% | 20,880 | 93% | 20,880 | 69% | 28,296 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 19,295 | 77% | 25,200 | 73% | 26,400 | 55% | 34,800 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 18,282 | 69% | 26,500 | 66% | 27,500 | 50% | 36,250 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 17,513 | 57% | 30,487 | 54% | 32,388 | 39% | 45,073 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 16,784 | 60% | 27,996 | 57% | 29,626 | 41% | 41,238 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 17,136 | 56% | 30,487 | 53% | 32,388 | 38% | 45,073 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 16,158 | 56% | 29,037 | 52% | 30,938 | 38% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,021 | 69% | 24,800 | 61% | 28,000 | 47% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,513 | 67% | 21,680 | 58% | 25,200 | 44% | 32,616 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,513 | 78% | 21,300 | 71% | 23,100 | 54% | 30,450 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 16,086 | 80% | 20,100 | 73% | 22,000 | 55% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 15,713 | 50% | 31,600 | 46% | 34,000 | 35% | 44,712 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 13,418 | 50% | 26,760 | 45% | 29,800 | 34% | 39,276 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,699 | 62% | 25,200 | 59% | 26,400 | 45% | 34,800 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,011 | 52% | 25,200 | 49% | 26,400 | 37% | 34,800 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,352 | 71% | 21,690 | 60% | 25,650 | 44% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,952 | 60% | 23,340 | 51% | 27,100 | 38% | 36,558 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,207 | 50% | 30,250 | 50% | 30,250 | 38% | 39,875 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,752 | 45% | 32,670 | 45% | 32,670 | 34% | 43,065 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,021 | 69% | 21,680 | 60% | 25,200 | 46% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 14,899 | 64% | 23,240 | 56% | 26,600 | 43% | 34,428 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 14,858 | 64% | 23,250 | 55% | 27,050 | 41% | 36,345 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,606 | 67% | 21,690 | 57% | 25,650 | 42% | 34,533 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 14,757 | 63% | 23,560 | 55% | 26,680 | 41% | 36,156 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 12,283 | 42% | 29,110 | 40% | 31,030 | 29% | 42,051 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 14,695 | 74% | 19,900 | 72% | 20,300 | 53% | 27,510 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,085 | 51% | 21,750 | 51% | 21,750 | 38% | 29,475 |
| 4 Av express | 36 St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 14,471 | 62% | 23,240 | 54% | 26,600 | 42% | 34,428 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,925 | 59% | 20,120 | 50% | 23,800 | 39% | 30,804 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 14,392 | 61% | 23,630 | 53% | 27,150 | 39% | 36,771 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,711 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,161 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,152 | 44% | 25,200 | 42% | 26,400 | 32% | 34,800 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 13,061 | 56% | 23,200 | 56% | 23,200 | 40% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 11,330 | 52% | 21,750 | 52% | 21,750 | 37% | 30,375 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,538 | 58% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,602 | 53% | 20,130 | 44% | 24,250 | 32% | 32,721 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,241 | 59% | 20,900 | 59% | 20,900 | 44% | 27,550 |
| Lexington Av local | Grand Central-42 St | 51 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,969 | 48% | 20,900 | 48% | 20,900 | 36% | 27,550 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,164 | 75% | 16,200 | 70% | 17,400 | 52% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 10,721 | 66% | 16,200 | 62% | 17,400 | 45% | 23,580 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,880 | 55% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,404 | 53% | 21,690 | 44% | 25,650 | 33% | 34,533 |
| Flushing local | 69 St | 61 St-Woodside | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,510 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,645 | 91% | 8,360 | 79% | 9,680 | 60% | 12,760 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,450 | 45% | 25,200 | 43% | 26,400 | 33% | 34,800 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,497 | 38% | 25,200 | 36% | 26,400 | 27% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 11,402 | 45% | 25,200 | 43% | 26,400 | 33% | 34,800 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,340 | 47% | 20,000 | 42% | 22,000 | 32% | 29,000 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 10,893 | 34% | 31,850 | 32% | 34,050 | 24% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,892 | 36% | 30,130 | 33% | 32,650 | 25% | 43,053 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 10,606 | 51% | 21,000 | 51% | 21,000 | 39% | 27,180 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 8,244 | 39% | 21,000 | 39% | 21,000 | 30% | 27,180 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,574 | 78% | 13,520 | 69% | 15,400 | 53% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,936 | 66% | 11,960 | 57% | 14,000 | 44% | 18,120 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 10,542 | 52% | 20,160 | 45% | 23,200 | 34% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,146 | 45% | 17,920 | 39% | 20,880 | 29% | 28,296 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 10,284 | 52% | 19,775 | 46% | 22,475 | 33% | 30,728 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 7,737 | 45% | 17,100 | 38% | 20,300 | 28% | 27,750 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,855 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,945 | 39% | 17,600 | 39% | 17,600 | 30% | 23,200 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 9,770 | 43% | 22,500 | 37% | 26,100 | 28% | 35,370 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 7,530 | 45% | 16,560 | 36% | 20,880 | 27% | 28,296 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 9,744 | 52% | 18,800 | 47% | 20,900 | 35% | 27,550 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 9,140 | 43% | 21,300 | 40% | 23,100 | 30% | 30,450 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,602 | 51% | 18,700 | 51% | 18,700 | 39% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,392 | 57% | 16,500 | 57% | 16,500 | 43% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,533 | 55% | 17,330 | 45% | 21,350 | 33% | 28,671 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 9,199 | 49% | 18,890 | 40% | 22,750 | 30% | 30,483 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,425 | 70% | 13,520 | 61% | 15,400 | 47% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,797 | 58% | 13,520 | 51% | 15,400 | 39% | 19,932 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,410 | 57% | 16,500 | 57% | 16,500 | 43% | 21,750 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,008 | 55% | 16,500 | 55% | 16,500 | 41% | 21,750 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,172 | 33% | 27,996 | 31% | 29,626 | 23% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | 5:00 PM to 6:00 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 8,563 | 35% | 24,296 | 32% | 26,726 | 24% | 36,408 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,831 | 64% | 13,900 | 62% | 14,300 | 47% | 18,850 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 7,125 | 63% | 11,300 | 59% | 12,100 | 45% | 15,950 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 8,501 | 40% | 21,300 | 37% | 23,100 | 28% | 30,450 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,697 | 33% | 20,000 | 30% | 22,000 | 23% | 29,000 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,244 | 44% | 18,800 | 39% | 20,900 | 30% | 27,550 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,123 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 8,038 | 44% | 18,150 | 44% | 18,150 | 34% | 23,925 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 7,973 | 58% | 13,860 | 55% | 14,520 | 42% | 19,140 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,603 | 61% | 12,500 | 52% | 14,500 | 38% | 20,250 |
| Brighton express | Prospect Park | Church Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,786 | 53% | 10,850 | 44% | 13,050 | 32% | 18,225 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,600 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,481 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,336 | 39% | 18,800 | 35% | 20,900 | 27% | 27,550 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,000 | 30% | 20,000 | 27% | 22,000 | 21% | 29,000 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 7,281 | 39% | 18,800 | 35% | 20,900 | 26% | 27,550 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 6,292 | 30% | 21,300 | 27% | 23,100 | 21% | 30,450 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,258 | 58% | 12,500 | 50% | 14,500 | 37% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,620 | 45% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| 4 Av local | Union St | Atlantic Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,815 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,745 | 46% | 12,500 | 40% | 14,500 | 29% | 19,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,645 | 29% | 23,200 | 29% | 23,200 | 21% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 5,083 | 26% | 19,900 | 25% | 20,300 | 18% | 28,350 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,520 | 27% | 24,200 | 27% | 24,200 | 20% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,097 | 25% | 24,200 | 25% | 24,200 | 19% | 31,900 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,442 | 46% | 14,100 | 39% | 16,500 | 30% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,208 | 65% | 8,000 | 30% | 17,600 | 22% | 23,200 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,405 | 51% | 12,500 | 44% | 14,500 | 33% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,443 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 6,130 | 54% | 11,300 | 51% | 12,100 | 38% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,403 | 39% | 11,300 | 36% | 12,100 | 28% | 15,950 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,094 | 70% | 8,680 | 58% | 10,440 | 43% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,116 | 59% | 8,680 | 49% | 10,440 | 36% | 14,148 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 6,052 | 37% | 16,200 | 35% | 17,400 | 26% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,347 | 30% | 18,050 | 28% | 18,850 | 21% | 25,545 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,991 | 55% | 10,840 | 48% | 12,600 | 37% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,043 | 47% | 10,840 | 40% | 12,600 | 31% | 16,308 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,913 | 48% | 12,400 | 42% | 14,000 | 33% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,468 | 76% | 7,200 | 39% | 14,000 | 30% | 18,120 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,688 | 35% | 16,200 | 33% | 17,400 | 24% | 23,580 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,913 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| Jamaica local | Hewes St | Marcy Av | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 5,639 | 56% | 10,000 | 49% | 11,600 | 36% | 15,720 |
| Jamaica local | Marcy Av | Hewes St | 7:30 PM to 8:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 4 ![J](/src/mta_od_data/bullets/J.svg) | 12.0 | 3,775 | 71% | 5,280 | 27% | 13,920 | 20% | 18,864 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,628 | 40% | 13,900 | 39% | 14,300 | 30% | 18,850 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,073 | 36% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| Sea Beach | 8 Av | 59 St | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,526 | 45% | 12,400 | 39% | 14,000 | 30% | 18,120 |
| Sea Beach | 59 St | 8 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,465 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,478 | 63% | 8,680 | 52% | 10,440 | 39% | 14,148 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,043 | 69% | 7,360 | 54% | 9,280 | 40% | 12,576 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,442 | 48% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,261 | 43% | 10,000 | 39% | 11,000 | 29% | 14,500 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,434 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,650 | 23% | 19,800 | 23% | 19,800 | 18% | 26,100 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 5,285 | 42% | 12,540 | 42% | 12,540 | 32% | 16,530 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,372 | 27% | 12,540 | 27% | 12,540 | 20% | 16,530 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,232 | 42% | 12,500 | 36% | 14,500 | 26% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,976 | 40% | 12,500 | 34% | 14,500 | 25% | 20,250 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,989 | 43% | 11,480 | 39% | 12,760 | 29% | 17,292 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,639 | 28% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,697 | 41% | 11,480 | 37% | 12,760 | 27% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,865 | 39% | 10,000 | 33% | 11,600 | 25% | 15,720 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,690 | 41% | 11,480 | 37% | 12,760 | 27% | 17,292 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,910 | 30% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,539 | 62% | 7,287 | 49% | 9,188 | 36% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,870 | 53% | 7,287 | 42% | 9,188 | 31% | 12,673 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,534 | 99% | 4,600 | 78% | 5,800 | 56% | 8,100 |
| Crosstown | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,249 | 92% | 4,600 | 73% | 5,800 | 52% | 8,100 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,509 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,956 | 32% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,990 | 43% | 9,280 | 36% | 11,200 | 28% | 14,496 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,140 | 29% | 10,840 | 25% | 12,600 | 19% | 16,308 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,949 | 62% | 6,350 | 28% | 14,250 | 21% | 19,185 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,497 | 40% | 8,680 | 19% | 18,400 | 14% | 24,408 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,901 | 38% | 10,300 | 32% | 12,100 | 24% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,783 | 32% | 8,800 | 28% | 9,900 | 21% | 13,050 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,821 | 52% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,468 | 40% | 8,680 | 33% | 10,440 | 25% | 14,148 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,571 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 9:45 PM to 10:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,529 | 80% | 4,400 | 30% | 11,600 | 22% | 15,720 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,497 | 87% | 4,000 | 40% | 8,800 | 30% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,521 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,189 | 43% | 7,360 | 34% | 9,280 | 25% | 12,576 |
| Myrtle Av | Myrtle Av | Central Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,604 | 66% | 3,960 | 25% | 10,440 | 18% | 14,148 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 3,097 | 25% | 12,600 | 23% | 13,200 | 18% | 17,400 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,237 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,745 | 60% | 4,600 | 47% | 5,800 | 34% | 8,100 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,323 | 51% | 4,600 | 40% | 5,800 | 29% | 8,100 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,630 | 40% | 6,500 | 34% | 7,700 | 26% | 10,150 |
| Dyre Av | E 180 St | Morris Park | 4:15 PM to 5:15 PM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,987 | 23% | 8,800 | 20% | 9,900 | 15% | 13,050 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,381 | 10% | 23,250 | 9% | 27,050 | 7% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,921 | 9% | 21,600 | 8% | 25,600 | 6% | 34,320 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 2,378 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,615 | 56% | 2,880 | 29% | 5,600 | 22% | 7,248 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,254 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,220 | 26% | 8,680 | 21% | 10,440 | 16% | 14,148 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,210 | 18% | 12,500 | 15% | 14,500 | 11% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,823 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,009 | 11% | 17,800 | 10% | 19,800 | 8% | 26,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,582 | 13% | 11,800 | 12% | 13,200 | 9% | 17,400 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,818 | 9% | 19,900 | 9% | 20,300 | 7% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,653 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,665 | 72% | 2,300 | 57% | 2,900 | 42% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,086 | 47% | 2,300 | 37% | 2,900 | 28% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,301 | 8% | 16,200 | 7% | 17,400 | 6% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 986 | 12% | 8,050 | 10% | 10,150 | 7% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 939 | 9% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 784 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 6:45 AM to 7:45 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 772 | 10% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 656 | 6% | 10,840 | 5% | 12,600 | 4% | 16,308 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 580 | 35% | 1,680 | 28% | 2,100 | 21% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 516 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 516 | 6% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 259 | 3% | 8,050 | 3% | 10,150 | 2% | 13,755 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 286 | 6% | 5,175 | 4% | 6,525 | 3% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 261 | 5% | 5,750 | 4% | 7,250 | 3% | 10,125 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Each Track's Peak Load Point, Each Way](peak_loads-tracks.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Each Track's Peak Load Point, Each Way, by Capacity](peak_loads-tracks-capacity.svg)

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Each Track's Peak Load Point, Each Way, by % of Capacity](peak_loads-tracks-full.svg)

</details>

</details>

<details>
<summary><h2>By Interstation</h2></summary>

<details>
<summary>Table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 33,863 | 81% | 41,650 | 81% | 42,050 | 59% | 56,985 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 32,214 | 74% | 43,500 | 74% | 43,500 | 55% | 58,950 |
| 53 St | Queens Plaza | Court Sq-23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 31,751 | 76% | 41,650 | 76% | 42,050 | 56% | 56,985 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,477 | 64% | 41,650 | 63% | 42,050 | 46% | 56,985 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 13 ![E](/src/mta_od_data/bullets/E.svg) | 27.0 | 26,193 | 69% | 37,950 | 67% | 39,150 | 49% | 53,055 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 24,053 | 58% | 41,650 | 57% | 42,050 | 42% | 56,985 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 23,877 | 57% | 41,650 | 57% | 42,050 | 42% | 56,985 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 21,832 | 52% | 41,650 | 52% | 42,050 | 38% | 56,985 |
| Canarsie | 1 Av | 3 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 21,030 | 86% | 24,360 | 86% | 24,360 | 64% | 33,012 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 20,027 | 82% | 24,360 | 82% | 24,360 | 61% | 33,012 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 19,620 | 81% | 24,360 | 81% | 24,360 | 59% | 33,012 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 19,427 | 93% | 20,880 | 93% | 20,880 | 69% | 28,296 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 19,295 | 77% | 25,200 | 73% | 26,400 | 55% | 34,800 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 18,700 | 95% | 19,720 | 95% | 19,720 | 70% | 26,724 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 18,282 | 69% | 26,500 | 66% | 27,500 | 50% | 36,250 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 17,513 | 57% | 30,487 | 54% | 32,388 | 39% | 45,073 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,310 | 83% | 20,880 | 83% | 20,880 | 61% | 28,296 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 17,172 | 65% | 26,500 | 62% | 27,500 | 47% | 36,250 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 17,136 | 56% | 30,487 | 53% | 32,388 | 38% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,021 | 69% | 24,800 | 61% | 28,000 | 47% | 36,240 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 16,784 | 60% | 27,996 | 57% | 29,626 | 41% | 41,238 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 16,666 | 60% | 27,996 | 56% | 29,626 | 40% | 41,238 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 16,626 | 38% | 43,500 | 38% | 43,500 | 28% | 58,950 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,513 | 78% | 21,300 | 71% | 23,100 | 54% | 30,450 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,225 | 61% | 26,500 | 59% | 27,500 | 45% | 36,250 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 16,158 | 56% | 29,037 | 52% | 30,938 | 38% | 43,048 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 16,086 | 80% | 20,100 | 73% | 22,000 | 55% | 29,000 |
| Canarsie | Lorimer St | Bedford Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 15,869 | 65% | 24,360 | 65% | 24,360 | 48% | 33,012 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 15,713 | 50% | 31,600 | 46% | 34,000 | 35% | 44,712 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,699 | 62% | 25,200 | 59% | 26,400 | 45% | 34,800 |
| Lexington Av express | Grand Central-42 St | 59 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 15,680 | 62% | 25,200 | 59% | 26,400 | 45% | 34,800 |
| Lexington Av express | 59 St | Grand Central-42 St | 7:30 AM to 8:30 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 15,606 | 59% | 26,500 | 57% | 27,500 | 43% | 36,250 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 15,602 | 78% | 20,000 | 71% | 22,000 | 54% | 29,000 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,528 | 73% | 21,400 | 67% | 23,100 | 51% | 30,450 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,352 | 71% | 21,690 | 60% | 25,650 | 44% | 34,533 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,287 | 72% | 21,300 | 66% | 23,100 | 50% | 30,450 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 8:00 AM to 9:00 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 15,279 | 64% | 23,900 | 60% | 25,300 | 46% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 15,207 | 50% | 30,250 | 50% | 30,250 | 38% | 39,875 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,021 | 69% | 21,680 | 60% | 25,200 | 46% | 32,616 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,974 | 59% | 25,200 | 57% | 26,400 | 43% | 34,800 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 14,973 | 53% | 27,996 | 51% | 29,626 | 36% | 41,238 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 14,933 | 70% | 21,400 | 65% | 23,100 | 49% | 30,450 |
| Broadway express | 14 St-Union Sq | Canal St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,930 | 69% | 21,680 | 59% | 25,200 | 46% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 14,899 | 64% | 23,240 | 56% | 26,600 | 43% | 34,428 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,863 | 47% | 31,460 | 47% | 31,460 | 36% | 41,470 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 14,858 | 64% | 23,250 | 55% | 27,050 | 41% | 36,345 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 14 ![F](/src/mta_od_data/bullets/F.svg) | 29.0 | 14,825 | 36% | 41,650 | 35% | 42,050 | 26% | 56,985 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 14,757 | 63% | 23,560 | 55% | 26,680 | 41% | 36,156 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,752 | 45% | 32,670 | 45% | 32,670 | 34% | 43,065 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 14,695 | 74% | 19,900 | 72% | 20,300 | 53% | 27,510 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 14,645 | 73% | 20,000 | 67% | 22,000 | 50% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,608 | 45% | 32,670 | 45% | 32,670 | 34% | 43,065 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,606 | 67% | 21,690 | 57% | 25,650 | 42% | 34,533 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,513 | 67% | 21,680 | 58% | 25,200 | 44% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 14,500 | 50% | 29,040 | 50% | 29,040 | 38% | 38,280 |
| 4 Av express | 36 St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 14,471 | 62% | 23,240 | 54% | 26,600 | 42% | 34,428 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 18.0 | 14,400 | 69% | 20,790 | 60% | 24,070 | 44% | 32,619 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 14,392 | 61% | 23,630 | 53% | 27,150 | 39% | 36,771 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,306 | 57% | 25,200 | 54% | 26,400 | 41% | 34,800 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,282 | 66% | 21,690 | 56% | 25,650 | 41% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,269 | 45% | 31,460 | 45% | 31,460 | 34% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,266 | 45% | 31,460 | 45% | 31,460 | 34% | 41,470 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,242 | 57% | 24,900 | 50% | 28,500 | 37% | 38,370 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,177 | 45% | 31,460 | 45% | 31,460 | 34% | 41,470 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,161 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,952 | 60% | 23,340 | 51% | 27,100 | 38% | 36,558 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 13,891 | 43% | 32,670 | 43% | 32,670 | 32% | 43,065 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,851 | 56% | 24,800 | 49% | 28,000 | 38% | 36,240 |
| Canarsie | Graham Av | Lorimer St | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 13,828 | 57% | 24,360 | 57% | 24,360 | 42% | 33,012 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 13,796 | 69% | 20,040 | 57% | 24,200 | 42% | 32,508 |
| Canarsie | Bedford Av | Lorimer St | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 13,694 | 66% | 20,880 | 66% | 20,880 | 48% | 28,296 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 13,561 | 42% | 32,670 | 42% | 32,670 | 31% | 43,065 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 13,526 | 67% | 20,040 | 56% | 24,200 | 42% | 32,508 |
| Broadway-7 Av express | Chambers St | 14 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 13,504 | 72% | 18,800 | 65% | 20,900 | 49% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,446 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 4:45 PM to 5:45 PM | 11 ![7X](/src/mta_od_data/bullets/7X.svg) 10 ![7](/src/mta_od_data/bullets/7.svg) | 21.0 | 13,446 | 53% | 25,410 | 53% | 25,410 | 40% | 33,495 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 13,418 | 50% | 26,760 | 45% | 29,800 | 34% | 39,276 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 13,285 | 59% | 22,640 | 52% | 25,520 | 38% | 34,584 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 13,061 | 56% | 23,200 | 56% | 23,200 | 40% | 32,400 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 13,011 | 52% | 25,200 | 49% | 26,400 | 37% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 12,988 | 40% | 32,670 | 40% | 32,670 | 30% | 43,065 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 12,976 | 55% | 23,560 | 49% | 26,680 | 36% | 36,156 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 12,941 | 55% | 23,340 | 48% | 27,100 | 35% | 36,558 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 12,891 | 48% | 26,730 | 44% | 29,290 | 32% | 39,693 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 12,876 | 44% | 29,037 | 42% | 30,938 | 30% | 43,048 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,816 | 59% | 21,690 | 50% | 25,650 | 37% | 34,533 |
| Lexington Av express | 86 St | 125 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 12,628 | 53% | 23,900 | 50% | 25,300 | 38% | 33,350 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,538 | 58% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,502 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 12,489 | 55% | 22,640 | 49% | 25,520 | 36% | 34,584 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 12,283 | 42% | 29,110 | 40% | 31,030 | 29% | 42,051 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,276 | 57% | 21,690 | 48% | 25,650 | 36% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 12,262 | 41% | 30,250 | 41% | 30,250 | 31% | 39,875 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 12,241 | 59% | 20,900 | 59% | 20,900 | 44% | 27,550 |
| Canarsie | Grand St | Graham Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 12,219 | 50% | 24,360 | 50% | 24,360 | 37% | 33,012 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 12,164 | 75% | 16,200 | 70% | 17,400 | 52% | 23,580 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,112 | 38% | 31,460 | 38% | 31,460 | 29% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 12,089 | 36% | 33,880 | 36% | 33,880 | 27% | 44,660 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,049 | 38% | 31,460 | 38% | 31,460 | 29% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,030 | 38% | 31,460 | 38% | 31,460 | 29% | 41,470 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 11,974 | 54% | 22,000 | 54% | 22,000 | 41% | 29,000 |
| 4 Av express | Atlantic Av | 36 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) | 17.0 | 11,925 | 59% | 20,120 | 50% | 23,800 | 39% | 30,804 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,880 | 55% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| Broadway-7 Av express | 14 St | Chambers St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,855 | 59% | 20,100 | 54% | 22,000 | 41% | 29,000 |
| Canarsie | Montrose Av | Grand St | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 11,756 | 48% | 24,360 | 48% | 24,360 | 36% | 33,012 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 11,752 | 47% | 24,880 | 42% | 27,840 | 31% | 37,728 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,711 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,711 | 54% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 11,700 | 35% | 33,880 | 35% | 33,880 | 26% | 44,660 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 11,675 | 42% | 27,996 | 39% | 29,626 | 28% | 41,238 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 11,656 | 59% | 19,720 | 59% | 19,720 | 44% | 26,724 |
| Lexington Av local | 59 St | 51 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 11,643 | 53% | 22,000 | 53% | 22,000 | 40% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 25.0 | 11,558 | 38% | 30,250 | 38% | 30,250 | 29% | 39,875 |
| Flushing local | 69 St | 61 St-Woodside | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,510 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Broadway-7 Av express | 72 St | 96 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,496 | 57% | 20,000 | 52% | 22,000 | 40% | 29,000 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,462 | 55% | 20,900 | 55% | 20,900 | 42% | 27,550 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,450 | 45% | 25,200 | 43% | 26,400 | 33% | 34,800 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,404 | 53% | 21,690 | 44% | 25,650 | 33% | 34,533 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 24.0 | 11,402 | 45% | 25,200 | 43% | 26,400 | 33% | 34,800 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 11,330 | 52% | 21,750 | 52% | 21,750 | 37% | 30,375 |
| Eastern Pkwy express | Nevins St | Borough Hall | 7:30 AM to 8:30 AM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,288 | 47% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Canarsie | Morgan Av | Montrose Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 11,249 | 46% | 24,360 | 46% | 24,360 | 34% | 33,012 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,152 | 44% | 25,200 | 42% | 26,400 | 32% | 34,800 |
| Flushing local | 74 St-Broadway | 69 St | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 11,131 | 34% | 32,670 | 34% | 32,670 | 26% | 43,065 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,085 | 51% | 21,750 | 51% | 21,750 | 38% | 29,475 |
| Canarsie | Graham Av | Grand St | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 11,048 | 53% | 20,880 | 53% | 20,880 | 39% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 11,037 | 42% | 26,500 | 40% | 27,500 | 30% | 36,250 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 10,946 | 68% | 16,200 | 63% | 17,400 | 46% | 23,580 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,932 | 54% | 20,130 | 45% | 24,250 | 33% | 32,721 |
| Eastern Pkwy express | Franklin Av | Atlantic Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 10,931 | 46% | 23,900 | 43% | 25,300 | 33% | 33,350 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 10,893 | 34% | 31,850 | 32% | 34,050 | 24% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 10,892 | 36% | 30,130 | 33% | 32,650 | 25% | 43,053 |
| 53 St | 5 Av/53 St | 7 Av | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 10,773 | 50% | 21,750 | 50% | 21,750 | 37% | 29,475 |
| 53 St | 7 Av | 5 Av/53 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 10,748 | 49% | 21,750 | 49% | 21,750 | 36% | 29,475 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 10,721 | 66% | 16,200 | 62% | 17,400 | 45% | 23,580 |
| Fulton St express | Utica Av | Nostrand Av | 7:30 AM to 8:30 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 10,679 | 49% | 21,750 | 49% | 21,750 | 35% | 30,375 |
| Lexington Av local | Grand Central-42 St | 33 St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,632 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 10,606 | 51% | 21,000 | 51% | 21,000 | 39% | 27,180 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,602 | 53% | 20,130 | 44% | 24,250 | 32% | 32,721 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 10,574 | 78% | 13,520 | 69% | 15,400 | 53% | 19,932 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 10,542 | 52% | 20,160 | 45% | 23,200 | 34% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 10,521 | 42% | 25,200 | 40% | 26,400 | 30% | 34,800 |
| Canarsie | Jefferson St | Morgan Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 10,481 | 43% | 24,360 | 43% | 24,360 | 32% | 33,012 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) | 14.0 | 10,414 | 62% | 16,720 | 61% | 16,940 | 47% | 22,330 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 10,284 | 52% | 19,775 | 46% | 22,475 | 33% | 30,728 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 10,281 | 44% | 23,340 | 38% | 27,100 | 28% | 36,558 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,262 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,158 | 44% | 23,030 | 38% | 26,390 | 28% | 35,763 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,153 | 44% | 23,030 | 38% | 26,390 | 28% | 35,763 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 10,134 | 48% | 21,000 | 48% | 21,000 | 37% | 27,180 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,998 | 31% | 31,780 | 29% | 34,100 | 22% | 45,018 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 7:30 AM to 8:30 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,998 | 42% | 23,900 | 40% | 25,300 | 30% | 33,350 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 25.0 | 9,984 | 30% | 33,500 | 28% | 35,500 | 21% | 46,830 |
| Canarsie | Grand St | Montrose Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,969 | 51% | 19,720 | 51% | 19,720 | 37% | 26,724 |
| Lexington Av local | Grand Central-42 St | 51 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,969 | 48% | 20,900 | 48% | 20,900 | 36% | 27,550 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 8:00 AM to 9:00 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 9,922 | 28% | 35,090 | 28% | 35,090 | 21% | 46,255 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,915 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| 6 Av local | 14 St | 23 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 9,892 | 46% | 21,710 | 39% | 25,230 | 29% | 34,191 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:15 PM to 6:15 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 9,861 | 47% | 20,880 | 47% | 20,880 | 35% | 28,296 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,855 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Canarsie | DeKalb Av | Jefferson St | 7:30 AM to 8:30 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 9,770 | 42% | 23,200 | 42% | 23,200 | 31% | 31,440 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 9,770 | 43% | 22,500 | 37% | 26,100 | 28% | 35,370 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 9,744 | 52% | 18,800 | 47% | 20,900 | 35% | 27,550 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 9,677 | 45% | 21,710 | 38% | 25,230 | 28% | 34,191 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 9,602 | 51% | 18,700 | 51% | 18,700 | 39% | 24,650 |
| Lexington Av local | 51 St | 59 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,539 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 8:00 AM to 9:00 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 9,533 | 55% | 17,330 | 45% | 21,350 | 33% | 28,671 |
| Eastern Pkwy express | Atlantic Av | Franklin Av | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,497 | 38% | 25,200 | 36% | 26,400 | 27% | 34,800 |
| Canarsie | 14 St-Union Sq | 6 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 9,469 | 39% | 24,360 | 39% | 24,360 | 29% | 33,012 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,425 | 70% | 13,520 | 61% | 15,400 | 47% | 19,932 |
| Fulton St express | Nostrand Av | Utica Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,421 | 43% | 21,750 | 43% | 21,750 | 31% | 30,375 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,410 | 57% | 16,500 | 57% | 16,500 | 43% | 21,750 |
| Lexington Av local | 33 St | Grand Central-42 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,408 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,392 | 57% | 16,500 | 57% | 16,500 | 43% | 21,750 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 9,391 | 61% | 15,290 | 60% | 15,730 | 45% | 20,735 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,386 | 58% | 16,200 | 54% | 17,400 | 40% | 23,580 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 9,340 | 47% | 20,000 | 42% | 22,000 | 32% | 29,000 |
| Canarsie | Montrose Av | Morgan Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,330 | 47% | 19,720 | 47% | 19,720 | 35% | 26,724 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,308 | 57% | 16,200 | 53% | 17,400 | 39% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,277 | 57% | 16,200 | 53% | 17,400 | 39% | 23,580 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,269 | 56% | 16,500 | 56% | 16,500 | 43% | 21,750 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,266 | 50% | 18,700 | 50% | 18,700 | 38% | 24,650 |
| Astoria | Broadway | 36 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 9,261 | 44% | 21,000 | 44% | 21,000 | 34% | 27,180 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,220 | 68% | 13,520 | 60% | 15,400 | 46% | 19,932 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 4:45 PM to 5:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 9,199 | 49% | 18,890 | 40% | 22,750 | 30% | 30,483 |
| Fulton St express | Broadway Junction | Utica Av | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,183 | 42% | 21,750 | 42% | 21,750 | 30% | 30,375 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 9,174 | 64% | 14,350 | 58% | 15,950 | 42% | 21,615 |
| 8 Av local | 42 St-PABT | 50 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,172 | 33% | 27,996 | 31% | 29,626 | 23% | 40,338 |
| 8 Av express | Chambers St | Canal St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,159 | 42% | 21,750 | 42% | 21,750 | 30% | 30,375 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 9,146 | 48% | 18,890 | 40% | 22,750 | 30% | 30,483 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 9,140 | 43% | 21,300 | 40% | 23,100 | 30% | 30,450 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,008 | 55% | 16,500 | 55% | 16,500 | 41% | 21,750 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,977 | 63% | 14,350 | 56% | 15,950 | 42% | 21,615 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,891 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,831 | 64% | 13,900 | 62% | 14,300 | 47% | 18,850 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,789 | 31% | 27,996 | 30% | 29,626 | 22% | 40,338 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,779 | 49% | 17,740 | 41% | 21,300 | 31% | 28,458 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,675 | 40% | 21,750 | 40% | 21,750 | 29% | 30,375 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,667 | 49% | 17,600 | 44% | 19,800 | 33% | 26,100 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,657 | 46% | 18,700 | 46% | 18,700 | 35% | 24,650 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 8,643 | 30% | 28,480 | 28% | 31,200 | 21% | 41,088 |
| Canarsie | Morgan Av | Jefferson St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,606 | 44% | 19,720 | 44% | 19,720 | 32% | 26,724 |
| Lexington Av local | 28 St | 23 St-Baruch College | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 8,598 | 46% | 18,700 | 46% | 18,700 | 35% | 24,650 |
| Broadway local | 57 St-7 Av | 49 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,593 | 27% | 31,850 | 25% | 34,050 | 19% | 44,865 |
| 8 Av express | Canal St | Chambers St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,589 | 39% | 21,750 | 39% | 21,750 | 28% | 30,375 |
| 8 Av local | 50 St | 42 St-PABT | 5:00 PM to 6:00 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 8,563 | 35% | 24,296 | 32% | 26,726 | 24% | 36,408 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,533 | 53% | 16,200 | 49% | 17,400 | 36% | 23,580 |
| Culver local | Smith-9 Sts | Carroll St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,519 | 42% | 20,225 | 38% | 22,475 | 28% | 30,668 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 96 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 8,501 | 40% | 21,300 | 37% | 23,100 | 28% | 30,450 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 5:15 PM to 6:15 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 8,500 | 36% | 23,900 | 34% | 25,300 | 25% | 33,350 |
| Fulton St express | Utica Av | Broadway Junction | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 8,488 | 37% | 23,200 | 37% | 23,200 | 26% | 32,400 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,472 | 48% | 17,600 | 43% | 19,800 | 32% | 26,100 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 7:00 AM to 8:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 8,421 | 39% | 21,750 | 39% | 21,750 | 29% | 29,475 |
| Broadway local | 49 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,317 | 28% | 30,060 | 25% | 32,700 | 19% | 43,206 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 8,290 | 36% | 23,200 | 36% | 23,200 | 26% | 32,400 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 5:30 PM to 6:30 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 8,280 | 35% | 23,900 | 33% | 25,300 | 25% | 33,350 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,275 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 8,259 | 44% | 18,950 | 38% | 21,750 | 28% | 29,715 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 103 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,251 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,244 | 44% | 18,800 | 39% | 20,900 | 30% | 27,550 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 8,244 | 39% | 21,000 | 39% | 21,000 | 30% | 27,180 |
| Broadway local | Times Sq-42 St | 49 St | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,240 | 27% | 30,200 | 25% | 32,600 | 19% | 42,900 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,239 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,228 | 47% | 17,600 | 42% | 19,800 | 32% | 26,100 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,146 | 45% | 17,920 | 39% | 20,880 | 29% | 28,296 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 6:00 PM to 7:00 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 8,132 | 45% | 18,050 | 43% | 18,850 | 32% | 25,545 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 8,130 | 46% | 17,600 | 41% | 19,800 | 31% | 26,100 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 7:45 AM to 8:45 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 8,129 | 33% | 24,360 | 33% | 24,360 | 25% | 33,012 |
| Lexington Av local | 68 St-Hunter College | 77 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,117 | 39% | 20,900 | 39% | 20,900 | 29% | 27,550 |
| 53 St | 7 Av | 50 St | 7:30 AM to 8:30 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 8,099 | 37% | 21,750 | 37% | 21,750 | 27% | 29,475 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 13.0 | 8,078 | 46% | 17,560 | 44% | 18,200 | 34% | 23,556 |
| 8 Av express | 145 St | 125 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,061 | 64% | 12,500 | 56% | 14,500 | 40% | 20,250 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,058 | 39% | 20,900 | 39% | 20,900 | 29% | 27,550 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,045 | 37% | 21,750 | 37% | 21,750 | 26% | 30,375 |
| Flushing express | Junction Blvd | 74 St-Broadway | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 8,038 | 44% | 18,150 | 44% | 18,150 | 34% | 23,925 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 8,027 | 28% | 28,480 | 26% | 31,200 | 20% | 41,088 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,022 | 56% | 14,350 | 50% | 15,950 | 37% | 21,615 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 8:15 AM to 9:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 8,006 | 64% | 12,500 | 55% | 14,500 | 40% | 20,250 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 8,004 | 31% | 26,146 | 28% | 28,176 | 21% | 38,373 |
| Flushing express | 61 St-Woodside | Junction Blvd | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 12.0 | 7,973 | 58% | 13,860 | 55% | 14,520 | 42% | 19,140 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 7,972 | 32% | 25,200 | 30% | 26,400 | 23% | 34,800 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 110 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,967 | 48% | 16,500 | 48% | 16,500 | 37% | 21,750 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,941 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,936 | 66% | 11,960 | 57% | 14,000 | 44% | 18,120 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,916 | 64% | 12,400 | 57% | 14,000 | 44% | 18,120 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 7,890 | 30% | 26,500 | 29% | 27,500 | 22% | 36,250 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,861 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| Canarsie | Jefferson St | DeKalb Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,842 | 40% | 19,720 | 40% | 19,720 | 29% | 26,724 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,839 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,831 | 37% | 21,300 | 34% | 23,100 | 26% | 30,450 |
| Eastern Pkwy express | Borough Hall | Nevins St | 5:15 PM to 6:15 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 7,817 | 29% | 26,500 | 28% | 27,500 | 22% | 36,250 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,800 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,798 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,797 | 58% | 13,520 | 51% | 15,400 | 39% | 19,932 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,759 | 37% | 20,900 | 37% | 20,900 | 28% | 27,550 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 7,737 | 45% | 17,100 | 38% | 20,300 | 28% | 27,750 |
| 53 St | 50 St | 7 Av | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 7,714 | 39% | 19,900 | 38% | 20,300 | 28% | 27,510 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,690 | 55% | 13,900 | 54% | 14,300 | 41% | 18,850 |
| Broadway-7 Av local | 79 St | 72 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,684 | 39% | 19,800 | 39% | 19,800 | 29% | 26,100 |
| 4 Av express | 59 St | 36 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,680 | 62% | 12,400 | 55% | 14,000 | 42% | 18,120 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,678 | 37% | 20,800 | 33% | 23,200 | 24% | 31,680 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,677 | 47% | 16,500 | 47% | 16,500 | 35% | 21,750 |
| 8 Av local | 14 St | 23 St | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 7,673 | 29% | 26,146 | 27% | 28,176 | 20% | 38,373 |
| Lexington Av local | 23 St-Baruch College | 28 St | 8:15 AM to 9:15 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,663 | 37% | 20,900 | 37% | 20,900 | 28% | 27,550 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 7,651 | 55% | 13,900 | 54% | 14,300 | 41% | 18,850 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,650 | 28% | 27,187 | 26% | 29,488 | 19% | 40,183 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,645 | 91% | 8,360 | 79% | 9,680 | 60% | 12,760 |
| Brighton express | Church Av | Prospect Park | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,603 | 61% | 12,500 | 52% | 14,500 | 38% | 20,250 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,600 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,599 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Broadway-7 Av local | 72 St | 79 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,590 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 110 St | 116 St-Columbia | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,574 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 7,530 | 45% | 16,560 | 36% | 20,880 | 27% | 28,296 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,519 | 43% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 7,515 | 26% | 28,480 | 24% | 31,200 | 18% | 41,088 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,514 | 38% | 19,800 | 38% | 19,800 | 29% | 26,100 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 4:45 PM to 5:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,510 | 35% | 21,750 | 35% | 21,750 | 25% | 30,375 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 110 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,506 | 38% | 19,800 | 38% | 19,800 | 29% | 26,100 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,487 | 34% | 22,000 | 34% | 22,000 | 26% | 29,000 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,460 | 42% | 17,600 | 38% | 19,800 | 29% | 26,100 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,436 | 49% | 15,290 | 47% | 15,730 | 36% | 20,735 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 5:15 PM to 6:15 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 7,422 | 37% | 19,900 | 37% | 20,300 | 26% | 28,350 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 7,418 | 35% | 21,400 | 32% | 23,100 | 24% | 30,450 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 18.0 | 7,370 | 37% | 19,860 | 31% | 23,780 | 23% | 32,226 |
| Eastern Pkwy: Franklin Av to President St | President St | Franklin Av | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 7,336 | 39% | 18,800 | 35% | 20,900 | 27% | 27,550 |
| SAS Phase 1 | 86 St | 72 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,328 | 54% | 13,520 | 48% | 15,400 | 37% | 19,932 |
| 8 Av express | 168 St | 145 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,310 | 58% | 12,500 | 50% | 14,500 | 36% | 20,250 |
| Nostrand Av | Sterling St | President St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 7,281 | 39% | 18,800 | 35% | 20,900 | 26% | 27,550 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,270 | 26% | 27,996 | 25% | 29,626 | 18% | 40,338 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 7,258 | 58% | 12,500 | 50% | 14,500 | 37% | 19,650 |
| Astoria | 36 Av | Broadway | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,232 | 38% | 19,280 | 37% | 19,600 | 29% | 25,368 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,199 | 66% | 10,850 | 55% | 13,050 | 40% | 18,225 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,169 | 43% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| Broadway-7 Av local | 79 St | 86 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 7,163 | 41% | 17,600 | 41% | 17,600 | 31% | 23,200 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 4:00 PM to 5:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 7,125 | 74% | 9,680 | 65% | 10,890 | 50% | 14,355 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 7,125 | 63% | 11,300 | 59% | 12,100 | 45% | 15,950 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,123 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia | 125 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 7,095 | 40% | 17,600 | 40% | 17,600 | 31% | 23,200 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 7,092 | 38% | 18,850 | 31% | 22,850 | 23% | 30,369 |
| Astoria | 30 Av | Broadway | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,080 | 34% | 21,000 | 34% | 21,000 | 26% | 27,180 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,075 | 49% | 14,350 | 44% | 15,950 | 33% | 21,615 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,061 | 84% | 8,360 | 73% | 9,680 | 55% | 12,760 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,018 | 43% | 16,500 | 43% | 16,500 | 32% | 21,750 |
| Queens Blvd local | Steinway St | 36 St | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 7,000 | 31% | 22,500 | 27% | 26,100 | 20% | 35,370 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,988 | 58% | 11,960 | 50% | 14,000 | 39% | 18,120 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,945 | 39% | 17,600 | 39% | 17,600 | 30% | 23,200 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,882 | 42% | 16,500 | 42% | 16,500 | 32% | 21,750 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,853 | 30% | 23,200 | 30% | 23,200 | 21% | 32,400 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 6,850 | 63% | 10,850 | 52% | 13,050 | 38% | 18,225 |
| Lexington Av local | 110 St | 103 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,848 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| 4 Av local | Union St | Atlantic Av | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,815 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 7:45 AM to 8:45 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 6,811 | 31% | 21,750 | 31% | 21,750 | 23% | 29,475 |
| Broadway-7 Av local | 86 St | 79 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,810 | 34% | 19,800 | 34% | 19,800 | 26% | 26,100 |
| Fulton St express | Euclid Av | Broadway Junction | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,804 | 31% | 21,750 | 31% | 21,750 | 22% | 30,375 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,803 | 39% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,797 | 34% | 20,100 | 31% | 22,000 | 23% | 29,000 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,790 | 44% | 15,337 | 35% | 19,338 | 25% | 26,848 |
| Broadway-7 Av local | 28 St | 23 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,788 | 34% | 19,800 | 34% | 19,800 | 26% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,776 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| 8 Av express | 125 St | 145 St | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 6,766 | 54% | 12,500 | 47% | 14,500 | 33% | 20,250 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 6,761 | 34% | 19,720 | 34% | 19,720 | 25% | 26,724 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,747 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:30 PM to 6:30 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 6,712 | 73% | 9,200 | 58% | 11,600 | 41% | 16,200 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,701 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,697 | 33% | 20,000 | 30% | 22,000 | 23% | 29,000 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,645 | 29% | 23,200 | 29% | 23,200 | 21% | 32,400 |
| Jerome Av local | 170 St | 167 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,634 | 48% | 13,900 | 46% | 14,300 | 35% | 18,850 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:15 PM to 5:15 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 6,622 | 66% | 10,000 | 60% | 11,000 | 46% | 14,500 |
| Brighton express | Newkirk Plaza | Church Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,620 | 53% | 12,500 | 46% | 14,500 | 33% | 20,250 |
| Lexington Av local | 77 St | 86 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,612 | 32% | 20,900 | 32% | 20,900 | 24% | 27,550 |
| Culver local | Carroll St | Smith-9 Sts | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,588 | 36% | 18,375 | 31% | 21,025 | 23% | 28,702 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,587 | 35% | 18,950 | 30% | 21,750 | 22% | 29,715 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,566 | 43% | 15,200 | 43% | 15,400 | 32% | 20,300 |
| Queens Blvd local | 36 St | Steinway St | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,537 | 79% | 8,250 | 30% | 21,750 | 22% | 29,475 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,526 | 30% | 21,750 | 30% | 21,750 | 22% | 29,475 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,520 | 27% | 24,200 | 27% | 24,200 | 20% | 31,900 |
| 8 Av local | 23 St | 14 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,499 | 23% | 27,996 | 22% | 29,626 | 16% | 40,338 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,481 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 6,477 | 52% | 12,400 | 46% | 14,000 | 36% | 18,120 |
| Nostrand Av | Winthrop St | Sterling St | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 6,474 | 34% | 18,800 | 31% | 20,900 | 23% | 27,550 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,459 | 39% | 16,400 | 35% | 18,700 | 26% | 24,650 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,453 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Lexington Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,444 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,442 | 46% | 14,100 | 39% | 16,500 | 30% | 21,750 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,435 | 42% | 15,290 | 41% | 15,730 | 31% | 20,735 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,433 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,421 | 36% | 17,600 | 36% | 17,600 | 28% | 23,200 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,405 | 51% | 12,500 | 44% | 14,500 | 33% | 19,650 |
| Lexington Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,396 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,349 | 52% | 12,100 | 44% | 14,300 | 34% | 18,850 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 6,340 | 32% | 19,530 | 27% | 23,490 | 20% | 31,833 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 6,295 | 32% | 19,900 | 31% | 20,300 | 23% | 27,510 |
| Nostrand Av | President St | Sterling St | 5:30 PM to 6:30 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) 10 ![2](/src/mta_od_data/bullets/2.svg) | 21.0 | 6,292 | 30% | 21,300 | 27% | 23,100 | 21% | 30,450 |
| Queens Blvd local | Steinway St | 46 St | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,289 | 76% | 8,250 | 29% | 21,750 | 21% | 29,475 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 6,279 | 45% | 13,900 | 44% | 14,300 | 33% | 18,850 |
| Lenox Av: Harlem-148 St to 96 St | 110 St | 116 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 6,264 | 31% | 20,000 | 28% | 22,000 | 22% | 29,000 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 6,243 | 30% | 20,500 | 26% | 24,300 | 19% | 32,334 |
| 8 Av local | 81 St | 72 St | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,232 | 41% | 15,337 | 32% | 19,338 | 23% | 26,848 |
| Queens Blvd local | 46 St | Steinway St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 6,201 | 30% | 20,850 | 25% | 24,650 | 19% | 33,405 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 6,190 | 20% | 31,460 | 20% | 31,460 | 15% | 41,470 |
| Broadway local | 23 St | 28 St | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,170 | 36% | 17,200 | 29% | 21,400 | 22% | 28,404 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:30 PM to 6:30 PM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,160 | 35% | 17,600 | 35% | 17,600 | 27% | 23,200 |
| Lexington Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,150 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,137 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 6,131 | 25% | 24,296 | 23% | 26,726 | 17% | 36,408 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 6,130 | 54% | 11,300 | 51% | 12,100 | 38% | 15,950 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,116 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 6,097 | 25% | 24,200 | 25% | 24,200 | 19% | 31,900 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 6,094 | 70% | 8,680 | 58% | 10,440 | 43% | 14,148 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 6,094 | 23% | 26,146 | 22% | 28,176 | 16% | 38,373 |
| White Plains Rd local | Prospect Av | Intervale Av | 3:15 PM to 4:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 6,085 | 76% | 8,000 | 35% | 17,600 | 26% | 23,200 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 6,055 | 34% | 18,050 | 32% | 18,850 | 24% | 25,545 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 6,053 | 44% | 13,900 | 42% | 14,300 | 32% | 18,850 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 6,052 | 37% | 16,200 | 35% | 17,400 | 26% | 23,580 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 6,046 | 32% | 18,700 | 32% | 18,700 | 25% | 24,650 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,041 | 72% | 8,360 | 62% | 9,680 | 47% | 12,760 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 6,039 | 31% | 19,800 | 31% | 19,800 | 23% | 26,100 |
| Queens Blvd local | 46 St | Northern Blvd | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,029 | 73% | 8,250 | 28% | 21,750 | 20% | 29,475 |
| Eastern Pkwy: Franklin Av to President St | Franklin Av | President St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,000 | 30% | 20,000 | 27% | 22,000 | 21% | 29,000 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,991 | 55% | 10,840 | 48% | 12,600 | 37% | 16,308 |
| Broadway-7 Av local | 23 St | 18 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,954 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 3:30 PM to 4:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,940 | 53% | 11,300 | 49% | 12,100 | 37% | 15,950 |
| Lexington Av local | 96 St | 103 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,937 | 28% | 20,900 | 28% | 20,900 | 22% | 27,550 |
| Fulton St express | Broadway Junction | Euclid Av | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,931 | 26% | 23,200 | 26% | 23,200 | 18% | 32,400 |
| Queens Blvd local | Northern Blvd | 65 St | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,922 | 72% | 8,250 | 27% | 21,750 | 20% | 29,475 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,913 | 48% | 12,400 | 42% | 14,000 | 33% | 18,120 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,899 | 41% | 14,296 | 33% | 18,026 | 24% | 25,038 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 8:15 AM to 9:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,896 | 21% | 27,996 | 20% | 29,626 | 15% | 40,338 |
| Broadway-7 Av local | 23 St | 28 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,878 | 36% | 16,500 | 36% | 16,500 | 27% | 21,750 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 8:15 AM to 9:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 5,857 | 18% | 32,670 | 18% | 32,670 | 14% | 43,065 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,847 | 25% | 23,200 | 25% | 23,200 | 18% | 32,400 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,810 | 70% | 8,250 | 27% | 21,750 | 20% | 29,475 |
| Broadway-7 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,805 | 29% | 19,800 | 29% | 19,800 | 22% | 26,100 |
| Brighton express | Prospect Park | Church Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,786 | 53% | 10,850 | 44% | 13,050 | 32% | 18,225 |
| 4 Av local | 4 Av-9 St | Union St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,768 | 46% | 12,500 | 40% | 14,500 | 29% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,760 | 33% | 17,600 | 33% | 17,600 | 25% | 23,200 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,745 | 46% | 12,500 | 40% | 14,500 | 29% | 19,650 |
| 8 Av express | 145 St | 168 St | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,738 | 53% | 10,850 | 44% | 13,050 | 31% | 18,225 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 5,728 | 29% | 19,720 | 29% | 19,720 | 21% | 26,724 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,726 | 29% | 19,900 | 28% | 20,300 | 21% | 27,510 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 5,718 | 34% | 16,720 | 34% | 16,940 | 26% | 22,330 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,706 | 30% | 18,950 | 26% | 21,750 | 19% | 29,715 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,688 | 35% | 16,200 | 33% | 17,400 | 24% | 23,580 |
| 8 Av local | 86 St | 81 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,677 | 40% | 14,296 | 31% | 18,026 | 23% | 25,038 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 5,671 | 41% | 13,900 | 40% | 14,300 | 30% | 18,850 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 4:30 PM to 5:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,657 | 32% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Broadway local | 23 St | 14 St-Union Sq | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,654 | 29% | 19,220 | 25% | 22,900 | 19% | 30,522 |
| Lexington Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,651 | 27% | 20,900 | 27% | 20,900 | 21% | 27,550 |
| Jamaica local | Hewes St | Marcy Av | 8:00 AM to 9:00 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 5,639 | 56% | 10,000 | 49% | 11,600 | 36% | 15,720 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 5,628 | 40% | 13,900 | 39% | 14,300 | 30% | 18,850 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,620 | 45% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| White Plains Rd local | Intervale Av | Simpson St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,617 | 43% | 13,000 | 36% | 15,400 | 28% | 20,300 |
| Broadway-7 Av local | 86 St | 96 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,617 | 34% | 16,500 | 34% | 16,500 | 26% | 21,750 |
| Flushing express | Junction Blvd | Mets-Willets Point | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 5,605 | 37% | 15,290 | 36% | 15,730 | 27% | 20,735 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,590 | 45% | 12,400 | 40% | 14,000 | 31% | 18,120 |
| Astoria | Broadway | 30 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 5,569 | 29% | 19,280 | 28% | 19,600 | 22% | 25,368 |
| 4 Av express | 36 St | 59 St | 5:30 PM to 6:30 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 5,558 | 60% | 9,280 | 50% | 11,200 | 38% | 14,496 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 7:30 AM to 8:30 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,551 | 45% | 12,400 | 40% | 14,000 | 31% | 18,120 |
| 4 Av local | Prospect Av | 4 Av-9 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 5,537 | 46% | 11,970 | 38% | 14,450 | 28% | 19,497 |
| Nostrand Av | Church Av | Winthrop St | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 18.0 | 5,535 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Sea Beach | 8 Av | 59 St | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,526 | 45% | 12,400 | 39% | 14,000 | 30% | 18,120 |
| Brighton local | Church Av | Parkside Av | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,522 | 45% | 12,400 | 39% | 14,000 | 30% | 18,120 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,521 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| Flushing local | 61 St-Woodside | 69 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,518 | 66% | 8,360 | 57% | 9,680 | 43% | 12,760 |
| Flushing local | 69 St | 74 St-Broadway | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,518 | 66% | 8,360 | 57% | 9,680 | 43% | 12,760 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,517 | 44% | 12,400 | 39% | 14,000 | 30% | 18,120 |
| Jerome Av local | 167 St | 170 St | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,514 | 49% | 11,300 | 46% | 12,100 | 35% | 15,950 |
| Lexington Av local | Bleecker St | Astor Pl | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,508 | 26% | 20,900 | 26% | 20,900 | 20% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,478 | 63% | 8,680 | 52% | 10,440 | 39% | 14,148 |
| Brighton local | Prospect Park | Parkside Av | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,468 | 76% | 7,200 | 39% | 14,000 | 30% | 18,120 |
| 4 Av local | 45 St | 36 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,453 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| Broadway-7 Av local | 18 St | 14 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,451 | 28% | 19,800 | 28% | 19,800 | 21% | 26,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,443 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,442 | 48% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| Culver local | 4 Av-9 St | 7 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,436 | 32% | 17,100 | 27% | 20,300 | 20% | 27,750 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,434 | 33% | 16,500 | 33% | 16,500 | 25% | 21,750 |
| Queens Blvd local | Northern Blvd | 46 St | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 19.0 | 5,409 | 26% | 20,850 | 22% | 24,650 | 16% | 33,405 |
| SAS Phase 1 | 72 St | 86 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,392 | 45% | 11,960 | 39% | 14,000 | 30% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,381 | 35% | 15,200 | 35% | 15,400 | 27% | 20,300 |
| Lexington Av local | Astor Pl | Bleecker St | 5:00 PM to 6:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 5,359 | 27% | 19,800 | 27% | 19,800 | 21% | 26,100 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,347 | 30% | 18,050 | 28% | 18,850 | 21% | 25,545 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,346 | 32% | 16,500 | 32% | 16,500 | 25% | 21,750 |
| Broadway local | 28 St | 23 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 5,345 | 26% | 20,500 | 22% | 24,300 | 17% | 32,334 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,324 | 35% | 15,200 | 35% | 15,400 | 26% | 20,300 |
| Nostrand Av | Sterling St | Winthrop St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 5,315 | 27% | 20,000 | 24% | 22,000 | 18% | 29,000 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,289 | 26% | 20,000 | 24% | 22,000 | 18% | 29,000 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 5,285 | 42% | 12,540 | 42% | 12,540 | 32% | 16,530 |
| Eastern Pkwy local | Eastern Pkwy | Grand Army Plaza | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,272 | 30% | 17,600 | 27% | 19,800 | 20% | 26,100 |
| White Plains Rd local | Freeman St | 174 St | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,266 | 37% | 14,100 | 32% | 16,500 | 24% | 21,750 |
| Brighton express | Kings Hwy | Newkirk Plaza | 7:15 AM to 8:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,259 | 48% | 10,850 | 40% | 13,050 | 29% | 18,225 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,232 | 42% | 12,500 | 36% | 14,500 | 26% | 20,250 |
| White Plains Rd local | Simpson St | Freeman St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,228 | 40% | 13,000 | 34% | 15,400 | 26% | 20,300 |
| Broadway-7 Av local | Houston St | Canal St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,223 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,209 | 42% | 12,400 | 37% | 14,000 | 29% | 18,120 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 9:15 AM to 10:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,208 | 65% | 8,000 | 30% | 17,600 | 22% | 23,200 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 5,206 | 23% | 22,500 | 20% | 26,100 | 15% | 35,370 |
| Broadway-7 Av local | 18 St | 23 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,203 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,201 | 19% | 27,996 | 18% | 29,626 | 13% | 40,338 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 5,154 | 40% | 12,960 | 37% | 13,920 | 27% | 18,864 |
| Canarsie | 8 Av | 6 Av | 5:45 PM to 6:45 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 5,144 | 25% | 20,880 | 25% | 20,880 | 18% | 28,296 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,138 | 41% | 12,400 | 37% | 14,000 | 28% | 18,120 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,118 | 59% | 8,680 | 49% | 10,440 | 36% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,116 | 59% | 8,680 | 49% | 10,440 | 36% | 14,148 |
| Brighton express | Church Av | Newkirk Plaza | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,090 | 47% | 10,850 | 39% | 13,050 | 28% | 18,225 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 5:30 PM to 6:30 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,089 | 27% | 18,900 | 24% | 20,900 | 18% | 27,550 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 5,083 | 26% | 19,900 | 25% | 20,300 | 18% | 28,350 |
| Lexington Av local | 110 St | 116 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,069 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,058 | 58% | 8,680 | 48% | 10,440 | 36% | 14,148 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,043 | 69% | 7,360 | 54% | 9,280 | 40% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,043 | 47% | 10,840 | 40% | 12,600 | 31% | 16,308 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 5,040 | 60% | 8,360 | 52% | 9,680 | 39% | 12,760 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,027 | 46% | 10,840 | 40% | 12,600 | 31% | 16,308 |
| 4 Av local | Union St | 4 Av-9 St | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,014 | 46% | 10,850 | 38% | 13,050 | 28% | 17,685 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,989 | 43% | 11,480 | 39% | 12,760 | 29% | 17,292 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 4,982 | 25% | 19,900 | 25% | 20,300 | 18% | 27,510 |
| Jerome Av local | Burnside Av | 176 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,978 | 36% | 13,900 | 35% | 14,300 | 26% | 18,850 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,978 | 57% | 8,680 | 48% | 10,440 | 35% | 14,148 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 4,976 | 40% | 12,500 | 34% | 14,500 | 25% | 20,250 |
| Queens Blvd local | 65 St | Northern Blvd | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,957 | 23% | 21,180 | 20% | 24,940 | 15% | 33,798 |
| Canarsie | 6 Av | 8 Av | 8:00 AM to 9:00 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 4,949 | 20% | 24,360 | 20% | 24,360 | 15% | 33,012 |
| Broadway local | 14 St-Union Sq | 23 St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,940 | 28% | 17,570 | 23% | 21,450 | 17% | 28,557 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,919 | 28% | 17,600 | 28% | 17,600 | 21% | 23,200 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK | 4:45 PM to 5:45 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,913 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| 4 Av local | 25 St | Prospect Av | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,905 | 39% | 12,500 | 34% | 14,500 | 25% | 19,650 |
| 8 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,898 | 34% | 14,296 | 27% | 18,026 | 20% | 25,038 |
| Jerome Av local | 170 St | Mt Eden Av | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,890 | 43% | 11,300 | 40% | 12,100 | 31% | 15,950 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,845 | 24% | 19,900 | 24% | 20,300 | 17% | 28,350 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,844 | 26% | 18,850 | 21% | 22,850 | 16% | 30,369 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 4,838 | 64% | 7,600 | 55% | 8,800 | 42% | 11,600 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 4,833 | 34% | 14,100 | 29% | 16,500 | 22% | 21,750 |
| Broadway-7 Av local | 14 St | 18 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,818 | 29% | 16,500 | 29% | 16,500 | 22% | 21,750 |
| Lexington Av local | 116 St | 125 St | 4:30 PM to 5:30 PM | 9 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 17.0 | 4,793 | 26% | 18,700 | 26% | 18,700 | 19% | 24,650 |
| Canarsie | Wilson Av | Halsey St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,791 | 26% | 18,560 | 26% | 18,560 | 19% | 25,152 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,788 | 27% | 18,050 | 25% | 18,850 | 19% | 25,545 |
| Brighton local | Parkside Av | Church Av | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,780 | 66% | 7,200 | 34% | 14,000 | 26% | 18,120 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,770 | 20% | 24,296 | 18% | 26,726 | 13% | 36,408 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,751 | 25% | 18,950 | 22% | 21,750 | 16% | 29,715 |
| 8 Av local | 72 St | 81 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,749 | 33% | 14,296 | 26% | 18,026 | 19% | 25,038 |
| Nassau St | Bowery | Canal St | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,736 | 37% | 12,960 | 34% | 13,920 | 25% | 18,864 |
| Eastern Pkwy local | Franklin Av | Eastern Pkwy | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,720 | 27% | 17,600 | 24% | 19,800 | 18% | 26,100 |
| Jerome Av local | Mt Eden Av | 176 St | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,701 | 47% | 10,000 | 43% | 11,000 | 32% | 14,500 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,697 | 41% | 11,480 | 37% | 12,760 | 27% | 17,292 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 4,692 | 22% | 21,180 | 19% | 24,940 | 14% | 33,798 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,690 | 41% | 11,480 | 37% | 12,760 | 27% | 17,292 |
| 4 Av local | 36 St | 45 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,683 | 43% | 10,850 | 36% | 13,050 | 26% | 17,685 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,675 | 24% | 19,720 | 24% | 19,720 | 17% | 26,724 |
| White Plains Rd local | Prospect Av | Jackson Av | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,661 | 38% | 12,400 | 33% | 14,300 | 25% | 18,850 |
| White Plains Rd local | Simpson St | Intervale Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,660 | 30% | 15,300 | 26% | 17,600 | 20% | 23,200 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,650 | 23% | 19,800 | 23% | 19,800 | 18% | 26,100 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av | 7:15 AM to 8:15 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,649 | 35% | 13,100 | 33% | 14,300 | 25% | 18,850 |
| Astoria | Astoria Blvd | 30 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,649 | 22% | 21,000 | 22% | 21,000 | 17% | 27,180 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,644 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| 4 Av local | 4 Av-9 St | Prospect Av | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,642 | 43% | 10,850 | 36% | 13,050 | 26% | 17,685 |
| 4 Av local | 36 St | 25 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,616 | 39% | 11,970 | 32% | 14,450 | 24% | 19,497 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,597 | 30% | 15,200 | 30% | 15,400 | 23% | 20,300 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,591 | 33% | 13,900 | 32% | 14,300 | 24% | 18,850 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,585 | 53% | 8,680 | 44% | 10,440 | 32% | 14,148 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,582 | 37% | 12,500 | 32% | 14,500 | 23% | 19,650 |
| Pelham express | Parkchester | Hunts Point Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,542 | 40% | 11,300 | 38% | 12,100 | 28% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,539 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,539 | 62% | 7,287 | 49% | 9,188 | 36% | 12,673 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,534 | 99% | 4,600 | 78% | 5,800 | 56% | 8,100 |
| Jamaica local | Gates Av | Kosciuszko St | 7:45 AM to 8:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,530 | 35% | 12,960 | 33% | 13,920 | 24% | 18,864 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:00 AM to 8:00 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,509 | 21% | 21,750 | 21% | 21,750 | 15% | 30,375 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,509 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Nostrand Av | Winthrop St | Church Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 4,505 | 23% | 20,000 | 20% | 22,000 | 16% | 29,000 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,503 | 36% | 12,400 | 32% | 14,000 | 25% | 18,120 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,496 | 36% | 12,400 | 32% | 14,000 | 25% | 18,120 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,479 | 41% | 10,840 | 36% | 12,600 | 27% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,477 | 41% | 10,840 | 36% | 12,600 | 27% | 16,308 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:45 PM to 6:45 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 4,467 | 36% | 12,500 | 31% | 14,500 | 22% | 20,250 |
| Sea Beach | 59 St | 8 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,465 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,460 | 23% | 19,720 | 23% | 19,720 | 17% | 26,724 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 8:30 AM to 9:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,449 | 24% | 18,850 | 19% | 22,850 | 15% | 30,369 |
| 8 Av express | 145 St | 125 St | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,438 | 41% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,435 | 25% | 17,600 | 22% | 19,800 | 17% | 26,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,419 | 20% | 21,750 | 20% | 21,750 | 15% | 30,375 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,412 | 44% | 10,000 | 38% | 11,600 | 28% | 15,720 |
| Broadway-7 Av local | Canal St | Franklin St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,411 | 22% | 19,800 | 22% | 19,800 | 17% | 26,100 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,403 | 39% | 11,300 | 36% | 12,100 | 28% | 15,950 |
| 4 Av local | Prospect Av | 25 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,401 | 35% | 12,500 | 30% | 14,500 | 22% | 19,650 |
| 8 Av local | 103 St | 96 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,394 | 31% | 14,296 | 24% | 18,026 | 18% | 25,038 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,387 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,386 | 60% | 7,287 | 48% | 9,188 | 35% | 12,673 |
| 4 Av local | 53 St | 45 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,374 | 37% | 11,970 | 30% | 14,450 | 22% | 19,497 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,369 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,362 | 38% | 11,480 | 34% | 12,760 | 25% | 17,292 |
| Nostrand Av | Beverly Rd | Church Av | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 4,343 | 23% | 18,800 | 21% | 20,900 | 16% | 27,550 |
| White Plains Rd local | Intervale Av | Prospect Av | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,334 | 35% | 12,400 | 30% | 14,300 | 23% | 18,850 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 6:00 PM to 7:00 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 4,329 | 22% | 19,530 | 18% | 23,490 | 14% | 31,833 |
| Jerome Av local | 176 St | Burnside Av | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 4,316 | 43% | 10,000 | 39% | 11,000 | 30% | 14,500 |
| Brighton local | Beverley Rd | Church Av | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,314 | 40% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| Broadway-7 Av local | Canal St | Houston St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,313 | 26% | 16,500 | 26% | 16,500 | 20% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,304 | 24% | 17,600 | 24% | 17,600 | 19% | 23,200 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 4,298 | 58% | 7,360 | 46% | 9,280 | 34% | 12,576 |
| Jerome Av local | 183 St | Burnside Av | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 4,292 | 31% | 13,900 | 30% | 14,300 | 23% | 18,850 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,261 | 43% | 10,000 | 39% | 11,000 | 29% | 14,500 |
| Crosstown | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,249 | 92% | 4,600 | 73% | 5,800 | 52% | 8,100 |
| 8 Av local | 81 St | 86 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,218 | 32% | 13,146 | 25% | 16,576 | 18% | 23,013 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,194 | 23% | 18,050 | 22% | 18,850 | 16% | 25,545 |
| Crosstown | Greenpoint Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,187 | 91% | 4,600 | 72% | 5,800 | 52% | 8,100 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,179 | 32% | 13,000 | 27% | 15,400 | 21% | 20,300 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,165 | 22% | 18,560 | 22% | 18,560 | 17% | 25,152 |
| 4 Av local | 25 St | 36 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,164 | 33% | 12,500 | 29% | 14,500 | 21% | 19,650 |
| Culver local | 7 Av | 15 St-Prospect Park | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 4,162 | 23% | 18,375 | 20% | 21,025 | 14% | 28,702 |
| Crosstown | 21 St | Court Sq | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,148 | 90% | 4,600 | 72% | 5,800 | 51% | 8,100 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy | 6:15 PM to 7:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,144 | 46% | 9,000 | 21% | 19,800 | 16% | 26,100 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,140 | 90% | 4,600 | 71% | 5,800 | 51% | 8,100 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 4,126 | 20% | 20,800 | 18% | 23,200 | 13% | 31,680 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,113 | 38% | 10,850 | 32% | 13,050 | 23% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,113 | 30% | 13,900 | 29% | 14,300 | 22% | 18,850 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 4,113 | 23% | 18,050 | 22% | 18,850 | 16% | 25,545 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,111 | 36% | 11,480 | 32% | 12,760 | 24% | 17,292 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:45 AM to 8:45 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,084 | 33% | 12,400 | 29% | 14,000 | 23% | 18,120 |
| Crosstown | Court Sq | 21 St | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,084 | 89% | 4,600 | 70% | 5,800 | 50% | 8,100 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 4,083 | 89% | 4,600 | 70% | 5,800 | 50% | 8,100 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 4,076 | 23% | 18,000 | 21% | 19,800 | 16% | 26,100 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 4:45 PM to 5:45 PM | 11 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 4,073 | 36% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| Crosstown | Clinton-Washington Avs | Fulton St | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 4,052 | 75% | 5,425 | 62% | 6,525 | 44% | 9,112 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,051 | 37% | 10,840 | 32% | 12,600 | 25% | 16,308 |
| 8 Av local | 110 St | 103 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,044 | 28% | 14,296 | 22% | 18,026 | 16% | 25,038 |
| Brighton local | Church Av | Beverley Rd | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,010 | 56% | 7,200 | 29% | 14,000 | 22% | 18,120 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:45 PM to 6:45 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 4,009 | 18% | 21,750 | 18% | 21,750 | 13% | 30,375 |
| Crosstown | Nassau Av | Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,999 | 87% | 4,600 | 69% | 5,800 | 49% | 8,100 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,990 | 43% | 9,280 | 36% | 11,200 | 28% | 14,496 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,956 | 32% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Flushing local | 111 St | 103 St-Corona Plaza | 3:00 PM to 4:00 PM | 15 ![7](/src/mta_od_data/bullets/7.svg) | 15.0 | 3,952 | 48% | 8,250 | 22% | 18,150 | 17% | 23,925 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,949 | 62% | 6,350 | 28% | 14,250 | 21% | 19,185 |
| 8 Av local | Spring St | Canal St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 3,942 | 14% | 27,996 | 13% | 29,626 | 10% | 40,338 |
| White Plains Rd local | Freeman St | Simpson St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,932 | 28% | 14,100 | 24% | 16,500 | 18% | 21,750 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,922 | 22% | 17,800 | 20% | 19,800 | 15% | 26,100 |
| Crosstown | Broadway | Metropolitan Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,918 | 85% | 4,600 | 68% | 5,800 | 48% | 8,100 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,910 | 30% | 12,960 | 28% | 13,920 | 21% | 18,864 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,901 | 38% | 10,300 | 32% | 12,100 | 24% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,883 | 31% | 12,400 | 28% | 14,000 | 21% | 18,120 |
| Eastern Pkwy local | Eastern Pkwy | Franklin Av | 10:00 PM to 11:00 PM | 7 ![4](/src/mta_od_data/bullets/4.svg) 6 ![2](/src/mta_od_data/bullets/2.svg) 5 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 3,883 | 43% | 9,000 | 20% | 19,800 | 15% | 26,100 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,870 | 53% | 7,287 | 42% | 9,188 | 31% | 12,673 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,866 | 34% | 11,480 | 30% | 12,760 | 22% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,865 | 39% | 10,000 | 33% | 11,600 | 25% | 15,720 |
| Sea Beach | 18 Av | New Utrecht Av | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,859 | 31% | 12,400 | 28% | 14,000 | 21% | 18,120 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 4:45 PM to 5:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,850 | 84% | 4,600 | 66% | 5,800 | 48% | 8,100 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,849 | 61% | 6,350 | 27% | 14,250 | 20% | 19,185 |
| Crosstown | Metropolitan Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,843 | 84% | 4,600 | 66% | 5,800 | 47% | 8,100 |
| Crosstown | Classon Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,837 | 71% | 5,425 | 59% | 6,525 | 42% | 9,112 |
| 4 Av local | 59 St | 53 St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,837 | 31% | 12,500 | 26% | 14,500 | 20% | 19,650 |
| Canarsie | Atlantic Av | Broadway Junction | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,823 | 19% | 19,720 | 19% | 19,720 | 14% | 26,724 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,821 | 52% | 7,360 | 41% | 9,280 | 30% | 12,576 |
| Canarsie | Halsey St | Wilson Av | 4:30 PM to 5:30 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,814 | 21% | 18,560 | 21% | 18,560 | 15% | 25,152 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,803 | 44% | 8,680 | 36% | 10,440 | 27% | 14,148 |
| Pelham express | Hunts Point Av | Parkchester | 4:45 PM to 5:45 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 3,802 | 43% | 8,800 | 38% | 9,900 | 29% | 13,050 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,800 | 21% | 18,050 | 20% | 18,850 | 15% | 25,545 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,797 | 35% | 10,840 | 30% | 12,600 | 23% | 16,308 |
| 4 Av local | 45 St | 53 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,785 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Crosstown | Metropolitan Av | Broadway | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,780 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| Jamaica local | Marcy Av | Hewes St | 7:30 PM to 8:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 4 ![J](/src/mta_od_data/bullets/J.svg) | 12.0 | 3,775 | 71% | 5,280 | 27% | 13,920 | 20% | 18,864 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,775 | 35% | 10,840 | 30% | 12,600 | 23% | 16,308 |
| Jerome Av local | Burnside Av | 183 St | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,763 | 33% | 11,300 | 31% | 12,100 | 24% | 15,950 |
| Crosstown | Nassau Av | Greenpoint Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,754 | 82% | 4,600 | 65% | 5,800 | 46% | 8,100 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 3,747 | 43% | 8,800 | 16% | 23,200 | 12% | 31,440 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 4:45 PM to 5:45 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,745 | 27% | 13,900 | 26% | 14,300 | 20% | 18,850 |
| Jerome Av local | Fordham Rd | 183 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 3,738 | 27% | 13,900 | 26% | 14,300 | 20% | 18,850 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,736 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| 8 Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,734 | 26% | 14,187 | 21% | 17,888 | 15% | 24,823 |
| White Plains Rd local | 174 St | Freeman St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,733 | 26% | 14,100 | 23% | 16,500 | 17% | 21,750 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,717 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,710 | 21% | 18,050 | 20% | 18,850 | 15% | 25,545 |
| Jamaica local | Halsey St | Gates Av | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,710 | 32% | 11,480 | 29% | 12,760 | 21% | 17,292 |
| Broadway local | Prince St | 8 St-NYU | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,706 | 20% | 18,850 | 16% | 22,850 | 12% | 30,369 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,704 | 81% | 4,600 | 64% | 5,800 | 46% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,670 | 21% | 17,600 | 21% | 17,600 | 16% | 23,200 |
| Flushing local | Mets-Willets Point | 111 St | 4:45 PM to 5:45 PM | 19 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 3,665 | 16% | 22,990 | 16% | 22,990 | 12% | 30,305 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,663 | 28% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| Crosstown | Flushing Av | Broadway | 8:30 AM to 9:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,657 | 67% | 5,425 | 56% | 6,525 | 40% | 9,112 |
| 8 Av express | 125 St | 145 St | 3:30 PM to 4:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,649 | 39% | 9,280 | 33% | 11,200 | 25% | 14,496 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,639 | 28% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| Broadway-7 Av local | Franklin St | Chambers St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,636 | 18% | 19,800 | 18% | 19,800 | 14% | 26,100 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,635 | 90% | 4,025 | 72% | 5,075 | 51% | 7,088 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,632 | 28% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| Astoria | 30 Av | Astoria Blvd | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 3,622 | 19% | 19,280 | 18% | 19,600 | 14% | 25,368 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,622 | 32% | 11,480 | 28% | 12,760 | 21% | 17,292 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,619 | 17% | 21,750 | 17% | 21,750 | 12% | 30,375 |
| Queens Blvd local | 36 St | Queens Plaza | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,614 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,596 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| Nassau St | Canal St | Bowery | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,595 | 28% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| Brighton local | Beverley Rd | Cortelyou Rd | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,591 | 29% | 12,400 | 26% | 14,000 | 20% | 18,120 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 36 St | 21 St-Queensbridge | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,571 | 41% | 8,680 | 34% | 10,440 | 25% | 14,148 |
| Jamaica local | Hewes St | Lorimer St | 7:45 PM to 8:45 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 5 ![J](/src/mta_od_data/bullets/J.svg) | 12.0 | 3,563 | 67% | 5,280 | 26% | 13,920 | 19% | 18,864 |
| 8 Av local | 116 St | 110 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,561 | 25% | 14,296 | 20% | 18,026 | 14% | 25,038 |
| Queens Blvd local | Queens Plaza | 36 St | 10:15 PM to 11:15 PM | 7 ![E](/src/mta_od_data/bullets/E.svg) | 7.0 | 3,560 | 92% | 3,850 | 35% | 10,150 | 26% | 13,755 |
| Broadway-7 Av local | Franklin St | Canal St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,546 | 21% | 16,500 | 21% | 16,500 | 16% | 21,750 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,541 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,540 | 18% | 19,720 | 18% | 19,720 | 13% | 26,724 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | 36 St | 9:45 PM to 10:45 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 3,529 | 80% | 4,400 | 30% | 11,600 | 22% | 15,720 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,525 | 48% | 7,287 | 38% | 9,188 | 28% | 12,673 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,520 | 19% | 18,375 | 17% | 21,025 | 12% | 28,702 |
| Pelham local | Brook Av | 3 Av-138 St | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,497 | 87% | 4,000 | 40% | 8,800 | 30% | 11,600 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,497 | 40% | 8,680 | 19% | 18,400 | 14% | 24,408 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,496 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Broadway local | 8 St-NYU | Prince St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 3,495 | 17% | 20,500 | 14% | 24,300 | 11% | 32,334 |
| Sea Beach | New Utrecht Av | 18 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,482 | 32% | 10,840 | 28% | 12,600 | 21% | 16,308 |
| Canarsie | Sutter Av | Atlantic Av | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,482 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,480 | 25% | 14,100 | 21% | 16,500 | 16% | 21,750 |
| Jamaica local | Lorimer St | Flushing Av | 7:45 PM to 8:45 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 5 ![J](/src/mta_od_data/bullets/J.svg) | 12.0 | 3,476 | 66% | 5,280 | 25% | 13,920 | 18% | 18,864 |
| Jamaica local | Flushing Av | Myrtle Av | 8:15 PM to 9:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) | 13.0 | 3,470 | 61% | 5,720 | 23% | 15,080 | 17% | 20,436 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,468 | 40% | 8,680 | 33% | 10,440 | 25% | 14,148 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,465 | 30% | 11,480 | 27% | 12,760 | 20% | 17,292 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,459 | 40% | 8,680 | 33% | 10,440 | 24% | 14,148 |
| Nassau St | Canal St | Chambers St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,446 | 30% | 11,480 | 27% | 12,760 | 20% | 17,292 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,445 | 23% | 15,300 | 20% | 17,600 | 15% | 23,200 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 3,444 | 48% | 7,240 | 22% | 15,600 | 17% | 20,784 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,438 | 20% | 17,600 | 20% | 17,600 | 15% | 23,200 |
| 4 Av local | 53 St | 59 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,429 | 27% | 12,500 | 24% | 14,500 | 17% | 19,650 |
| Lexington Av local | Spring St | Bleecker St | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 3,427 | 17% | 19,800 | 17% | 19,800 | 13% | 26,100 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,421 | 26% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 7:45 AM to 8:45 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,413 | 63% | 5,425 | 52% | 6,525 | 37% | 9,112 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,412 | 74% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:30 AM to 8:30 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 3,411 | 18% | 18,800 | 16% | 20,900 | 12% | 27,550 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,395 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,390 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Canarsie | Livonia Av | Sutter Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,387 | 17% | 19,720 | 17% | 19,720 | 13% | 26,724 |
| Culver local | Ditmas Av | Church Av | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 3,382 | 21% | 16,200 | 19% | 17,400 | 14% | 23,580 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:00 PM to 6:00 PM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 3,375 | 24% | 14,350 | 21% | 15,950 | 15% | 22,275 |
| Nostrand Av | Church Av | Beverly Rd | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 3,374 | 18% | 18,800 | 16% | 20,900 | 12% | 27,550 |
| Jamaica local | Chauncey St | Halsey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,374 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 3,372 | 27% | 12,540 | 27% | 12,540 | 20% | 16,530 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,363 | 29% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,361 | 18% | 18,560 | 18% | 18,560 | 13% | 25,152 |
| Concourse local | 155 St | 145 St | 4:00 PM to 5:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 3,345 | 18% | 18,890 | 15% | 22,750 | 11% | 30,483 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,337 | 19% | 17,800 | 17% | 19,800 | 13% | 26,100 |
| Jerome Av local | 183 St | Fordham Rd | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 3,326 | 33% | 10,000 | 30% | 11,000 | 23% | 14,500 |
| Concourse local | 167 St | 170 St | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,321 | 42% | 7,960 | 20% | 17,000 | 15% | 22,596 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,320 | 25% | 13,255 | 20% | 16,713 | 14% | 23,227 |
| Pelham local | Cypress Av | Brook Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,318 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Sea Beach | 20 Av | 18 Av | 7:00 AM to 8:00 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,311 | 27% | 12,400 | 24% | 14,000 | 18% | 18,120 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,308 | 72% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| 8 Av local | 96 St | 103 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 3,294 | 21% | 15,337 | 17% | 19,338 | 12% | 26,848 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 3,265 | 17% | 19,530 | 14% | 23,490 | 10% | 31,833 |
| Pelham local | Longwood Av | E 149 St | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,261 | 72% | 4,500 | 33% | 9,900 | 25% | 13,050 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,258 | 81% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| 8 Av local | 125 St | 135 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,248 | 23% | 14,296 | 18% | 18,026 | 13% | 25,038 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,237 | 26% | 12,400 | 23% | 14,000 | 18% | 18,120 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:30 PM to 11:30 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,227 | 39% | 8,250 | 15% | 21,750 | 11% | 29,475 |
| Flushing local | 111 St | Mets-Willets Point | 3:45 PM to 4:45 PM | 7 ![7](/src/mta_od_data/bullets/7.svg) | 7.0 | 3,224 | 45% | 7,150 | 38% | 8,470 | 29% | 11,165 |
| 8 Av local | 125 St | 116 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,223 | 23% | 14,296 | 18% | 18,026 | 13% | 25,038 |
| Sea Beach | Bay Pkwy | 20 Av | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,219 | 26% | 12,400 | 23% | 14,000 | 18% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 3,215 | 31% | 10,300 | 27% | 12,100 | 20% | 15,950 |
| Jamaica local | Broadway Junction | Chauncey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,213 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,190 | 44% | 7,287 | 35% | 9,188 | 25% | 12,673 |
| Myrtle Av | Central Av | Myrtle Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,189 | 43% | 7,360 | 34% | 9,280 | 25% | 12,576 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:30 AM to 6:30 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,163 | 79% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,156 | 79% | 4,000 | 36% | 8,800 | 27% | 11,600 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,140 | 29% | 10,840 | 25% | 12,600 | 19% | 16,308 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,103 | 27% | 11,480 | 24% | 12,760 | 18% | 17,292 |
| Broadway local | Rector St | Cortlandt St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,100 | 16% | 19,220 | 14% | 22,900 | 10% | 30,522 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,098 | 23% | 13,600 | 20% | 15,400 | 15% | 20,300 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 3,097 | 25% | 12,600 | 23% | 13,200 | 18% | 17,400 |
| Queens Blvd local | Parsons Blvd | 169 St | 5:00 PM to 6:00 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 3,090 | 16% | 19,900 | 15% | 20,300 | 11% | 27,510 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 3,084 | 22% | 13,900 | 22% | 14,300 | 16% | 18,850 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,083 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Broadway local | Whitehall St-South Ferry | Rector St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 3,067 | 15% | 20,500 | 13% | 24,300 | 9% | 32,334 |
| White Plains Rd local | E 180 St | Bronx Park East | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 3,064 | 27% | 11,500 | 23% | 13,200 | 18% | 17,400 |
| Broadway local | City Hall | Canal St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 3,061 | 15% | 20,130 | 13% | 24,250 | 10% | 32,181 |
| Jamaica local | Kosciuszko St | Gates Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,054 | 31% | 10,000 | 26% | 11,600 | 19% | 15,720 |
| Culver local | 18 Av | Ditmas Av | 7:45 AM to 8:45 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 3,042 | 19% | 16,200 | 17% | 17,400 | 13% | 23,580 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,041 | 28% | 10,840 | 24% | 12,600 | 19% | 16,308 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,036 | 24% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,033 | 37% | 8,250 | 14% | 21,750 | 10% | 29,475 |
| Queens Blvd local | 169 St | Parsons Blvd | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 3,013 | 19% | 16,200 | 17% | 17,400 | 13% | 23,580 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,009 | 67% | 4,500 | 30% | 9,900 | 23% | 13,050 |
| Broadway local | Rector St | Whitehall St-South Ferry | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,007 | 16% | 19,220 | 13% | 22,900 | 10% | 30,522 |
| Sea Beach | 18 Av | 20 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,001 | 28% | 10,840 | 24% | 12,600 | 18% | 16,308 |
| Broadway-7 Av local | Chambers St | Franklin St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,001 | 18% | 16,500 | 18% | 16,500 | 14% | 21,750 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,001 | 23% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 2,997 | 18% | 16,200 | 17% | 17,400 | 13% | 23,580 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,984 | 18% | 16,500 | 18% | 16,500 | 14% | 21,750 |
| 8 Av local | 103 St | 110 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,974 | 21% | 14,296 | 16% | 18,026 | 12% | 25,038 |
| Brighton local | Avenue H | Newkirk Plaza | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,973 | 24% | 12,400 | 21% | 14,000 | 16% | 18,120 |
| Eastern Pkwy local | Franklin Av | Nostrand Av | 6:00 PM to 7:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,970 | 39% | 7,600 | 34% | 8,800 | 26% | 11,600 |
| Broadway local | Prince St | Canal St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,958 | 15% | 19,220 | 13% | 22,900 | 10% | 30,522 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,954 | 34% | 8,680 | 28% | 10,440 | 21% | 14,148 |
| Brighton express | Sheepshead Bay | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,943 | 24% | 12,500 | 20% | 14,500 | 15% | 20,250 |
| Eastern Pkwy express | Franklin Av | Crown Hts-Utica Av | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 2,932 | 18% | 16,600 | 17% | 17,600 | 13% | 23,200 |
| Broadway local | Cortlandt St | Rector St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,920 | 15% | 19,220 | 13% | 22,900 | 10% | 30,522 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,916 | 21% | 13,900 | 20% | 14,300 | 15% | 18,850 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,914 | 21% | 13,900 | 20% | 14,300 | 15% | 18,850 |
| Myrtle Av | Knickerbocker Av | Central Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,908 | 34% | 8,680 | 28% | 10,440 | 21% | 14,148 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,892 | 38% | 7,600 | 33% | 8,800 | 25% | 11,600 |
| Broadway local | City Hall | Cortlandt St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,891 | 15% | 19,220 | 13% | 22,900 | 9% | 30,522 |
| Canarsie | Broadway Junction | Atlantic Av | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,883 | 16% | 18,560 | 16% | 18,560 | 11% | 25,152 |
| Brighton local | Newkirk Plaza | Avenue H | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,880 | 23% | 12,400 | 21% | 14,000 | 16% | 18,120 |
| Fulton St local | Nostrand Av | Franklin Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,868 | 39% | 7,287 | 31% | 9,188 | 23% | 12,673 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,866 | 16% | 17,600 | 16% | 17,600 | 12% | 23,200 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,864 | 72% | 4,000 | 33% | 8,800 | 25% | 11,600 |
| Eastern Pkwy local | Nostrand Av | Franklin Av | 7:45 AM to 8:45 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,859 | 32% | 8,800 | 29% | 9,900 | 22% | 13,050 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 9:15 AM to 10:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,842 | 36% | 7,960 | 17% | 17,000 | 13% | 22,596 |
| Broadway local | Canal St | City Hall | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,841 | 15% | 19,220 | 12% | 22,900 | 9% | 30,522 |
| Culver local | Fort Hamilton Pkwy | Church Av | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 2,838 | 15% | 18,950 | 13% | 21,750 | 10% | 29,715 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,804 | 22% | 12,500 | 19% | 14,500 | 14% | 19,650 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,797 | 26% | 10,840 | 22% | 12,600 | 17% | 16,308 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,788 | 24% | 11,480 | 22% | 12,760 | 16% | 17,292 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 4:00 PM to 5:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,783 | 32% | 8,800 | 28% | 9,900 | 21% | 13,050 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,777 | 21% | 12,960 | 20% | 13,920 | 15% | 18,864 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 5:45 PM to 6:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,776 | 38% | 7,287 | 30% | 9,188 | 22% | 12,673 |
| Concourse express | Fordham Rd | Tremont Av | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,774 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| Canarsie | New Lots Av | Livonia Av | 7:00 AM to 8:00 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,774 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Brighton local | Avenue J | Avenue H | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,769 | 22% | 12,400 | 20% | 14,000 | 15% | 18,120 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,763 | 15% | 18,800 | 13% | 20,900 | 10% | 27,550 |
| 8 Av local | Canal St | Chambers St | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,752 | 38% | 7,287 | 30% | 9,188 | 22% | 12,673 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,749 | 22% | 12,500 | 19% | 14,500 | 14% | 20,250 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 5:00 PM to 6:00 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,745 | 60% | 4,600 | 47% | 5,800 | 34% | 8,100 |
| Brighton local | Avenue H | Avenue J | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,733 | 38% | 7,200 | 20% | 14,000 | 15% | 18,120 |
| Canarsie | Atlantic Av | Sutter Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,729 | 14% | 19,720 | 14% | 19,720 | 10% | 26,724 |
| Brighton local | Avenue U | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,720 | 22% | 12,400 | 19% | 14,000 | 15% | 18,120 |
| SAS Phase 1 | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,709 | 20% | 13,520 | 18% | 15,400 | 14% | 19,932 |
| Jamaica local | Gates Av | Halsey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,694 | 23% | 11,480 | 21% | 12,760 | 16% | 17,292 |
| White Plains Rd local | Burke Av | Allerton Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,668 | 16% | 16,700 | 14% | 18,700 | 11% | 24,650 |
| Queens Blvd: Jamaica Center to Briarwood | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:15 PM to 6:15 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 2,661 | 13% | 19,900 | 13% | 20,300 | 10% | 27,510 |
| Broadway local | Canal St | Prince St | 4:45 PM to 5:45 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,661 | 14% | 18,480 | 12% | 22,800 | 9% | 30,216 |
| Dyre Av | Morris Park | E 180 St | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,630 | 40% | 6,500 | 34% | 7,700 | 26% | 10,150 |
| Fulton St local | Franklin Av | Nostrand Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,625 | 69% | 3,798 | 26% | 10,013 | 19% | 13,960 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,605 | 36% | 7,287 | 28% | 9,188 | 21% | 12,673 |
| Myrtle Av | Myrtle Av | Central Av | 6:15 PM to 7:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,604 | 66% | 3,960 | 25% | 10,440 | 18% | 14,148 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 5:00 PM to 6:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,599 | 23% | 11,300 | 21% | 12,100 | 16% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,597 | 25% | 10,300 | 21% | 12,100 | 16% | 15,950 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 7:45 AM to 8:45 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,596 | 12% | 21,000 | 12% | 21,000 | 10% | 27,180 |
| Lexington Av local | Canal St | Spring St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,588 | 12% | 20,900 | 12% | 20,900 | 9% | 27,550 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,587 | 20% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| Broadway local | Cortlandt St | City Hall | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,582 | 13% | 20,500 | 11% | 24,300 | 8% | 32,334 |
| 8 Av local | 110 St | 116 St | 5:45 PM to 6:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,579 | 18% | 14,296 | 14% | 18,026 | 10% | 25,038 |
| Nostrand Av | Flatbush Av | Newkirk Av-Little Haiti | 7:15 AM to 8:15 AM | 10 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 19.0 | 2,577 | 14% | 18,800 | 12% | 20,900 | 9% | 27,550 |
| Canarsie | Sutter Av | Livonia Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 2,572 | 12% | 20,880 | 12% | 20,880 | 9% | 28,296 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,561 | 30% | 8,500 | 26% | 9,900 | 20% | 13,050 |
| Sea Beach | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,556 | 24% | 10,840 | 20% | 12,600 | 16% | 16,308 |
| Nassau St | Chambers St | Fulton St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,548 | 22% | 11,480 | 20% | 12,760 | 15% | 17,292 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 5:45 PM to 6:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,544 | 35% | 7,287 | 28% | 9,188 | 20% | 12,673 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,533 | 18% | 14,350 | 16% | 15,950 | 12% | 21,615 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,525 | 56% | 4,500 | 26% | 9,900 | 19% | 13,050 |
| Concourse local | 170 St | 174-175 Sts | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,523 | 38% | 6,690 | 18% | 14,150 | 13% | 18,759 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,521 | 33% | 7,600 | 29% | 8,800 | 22% | 11,600 |
| 8 Av local | 135 St | 145 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,498 | 31% | 8,050 | 25% | 10,150 | 18% | 14,175 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,496 | 14% | 17,800 | 13% | 19,800 | 10% | 26,100 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 2,489 | 28% | 8,800 | 25% | 9,900 | 19% | 13,050 |
| Myrtle Av | Forest Av | Seneca Av | 7:45 AM to 8:45 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,489 | 29% | 8,680 | 24% | 10,440 | 18% | 14,148 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,469 | 15% | 16,200 | 14% | 17,400 | 10% | 23,580 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 2,467 | 14% | 17,330 | 12% | 21,350 | 9% | 28,671 |
| Culver local | Bay Pkwy | Avenue I | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,457 | 17% | 14,350 | 15% | 15,950 | 11% | 21,615 |
| 8 Av local | 145 St | 135 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,457 | 31% | 8,050 | 24% | 10,150 | 17% | 14,175 |
| Brighton local | Avenue M | Avenue J | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,447 | 23% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Concourse express | Tremont Av | Fordham Rd | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,445 | 23% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Queens Blvd: Jamaica Center to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,445 | 89% | 2,750 | 34% | 7,250 | 25% | 9,825 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 7:30 AM to 8:30 AM | 9 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 2,444 | 25% | 9,700 | 22% | 11,000 | 17% | 14,500 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,444 | 15% | 16,500 | 15% | 16,500 | 11% | 21,750 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,440 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Concourse local | 170 St | 167 St | 4:00 PM to 5:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 2,440 | 12% | 20,450 | 10% | 24,150 | 8% | 32,295 |
| Nassau St | Chambers St | Canal St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,433 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Concourse local | 174-175 Sts | Tremont Av | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,428 | 34% | 7,070 | 16% | 15,650 | 12% | 20,997 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,426 | 12% | 19,800 | 12% | 19,800 | 9% | 26,100 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 2,426 | 20% | 12,400 | 17% | 14,300 | 13% | 18,850 |
| Lexington Av local | Bleecker St | Spring St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,419 | 12% | 20,900 | 12% | 20,900 | 9% | 27,550 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,414 | 28% | 8,680 | 23% | 10,440 | 17% | 14,148 |
| Brighton local | Avenue J | Avenue M | 6:30 PM to 7:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,413 | 34% | 7,200 | 17% | 14,000 | 13% | 18,120 |
| Queens Blvd local | Jamaica-179 St | 169 St | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,407 | 13% | 18,050 | 13% | 18,850 | 9% | 25,545 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,402 | 21% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| Culver local | Church Av | Ditmas Av | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,393 | 15% | 16,200 | 14% | 17,400 | 10% | 23,580 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,387 | 37% | 6,440 | 29% | 8,120 | 22% | 11,004 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,381 | 10% | 23,250 | 9% | 27,050 | 7% | 36,345 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 2,378 | 66% | 3,600 | 34% | 7,000 | 26% | 9,060 |
| Queens Blvd: Jamaica Center to Briarwood | Briarwood | Jamaica-Van Wyck | 8:00 PM to 9:00 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) | 11.0 | 2,376 | 39% | 6,050 | 15% | 15,950 | 11% | 21,615 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,367 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Jamaica local | Halsey St | Chauncey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,338 | 20% | 11,480 | 18% | 12,760 | 14% | 17,292 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,323 | 51% | 4,600 | 40% | 5,800 | 29% | 8,100 |
| 8 Av local | 116 St | 125 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,320 | 16% | 14,296 | 13% | 18,026 | 9% | 25,038 |
| 8 Av local | Chambers St | Canal St | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,306 | 32% | 7,287 | 25% | 9,188 | 18% | 12,673 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,305 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,298 | 31% | 7,360 | 25% | 9,280 | 18% | 12,576 |
| Sea Beach | Kings Hwy | Bay Pkwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,296 | 19% | 12,400 | 16% | 14,000 | 13% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 2,295 | 27% | 8,500 | 23% | 9,900 | 18% | 13,050 |
| Fulton St local | Ralph Av | Utica Av | 7:30 AM to 8:30 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,263 | 31% | 7,287 | 25% | 9,188 | 18% | 12,673 |
| Myrtle Av | Central Av | Knickerbocker Av | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,262 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 8:00 AM to 9:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,260 | 21% | 10,850 | 17% | 13,050 | 13% | 17,685 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,260 | 17% | 12,960 | 16% | 13,920 | 12% | 18,864 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 2,258 | 21% | 10,850 | 17% | 13,050 | 12% | 18,225 |
| Jamaica: Jamaica Center to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK | 6:45 AM to 7:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 2,254 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,237 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,235 | 19% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Jamaica local | Chauncey St | Broadway Junction | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,225 | 19% | 11,480 | 17% | 12,760 | 13% | 17,292 |
| Jerome Av local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 2,223 | 16% | 13,900 | 16% | 14,300 | 12% | 18,850 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | 121 St | 4:30 PM to 5:30 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,220 | 26% | 8,680 | 21% | 10,440 | 16% | 14,148 |
| Pelham local | Brook Av | Cypress Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,215 | 29% | 7,600 | 25% | 8,800 | 19% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,210 | 18% | 12,500 | 15% | 14,500 | 11% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,210 | 20% | 10,850 | 17% | 13,050 | 12% | 18,225 |
| Queens Blvd local | 169 St | Jamaica-179 St | 4:30 PM to 5:30 PM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 2,184 | 13% | 16,200 | 13% | 17,400 | 9% | 23,580 |
| Concourse local | 174-175 Sts | 170 St | 5:15 AM to 6:15 AM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,182 | 34% | 6,350 | 15% | 14,250 | 11% | 19,185 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,178 | 17% | 12,500 | 15% | 14,500 | 11% | 20,250 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,176 | 13% | 16,500 | 13% | 16,500 | 10% | 21,750 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 2,176 | 11% | 19,280 | 11% | 19,600 | 9% | 25,368 |
| Canarsie | East 105 St | New Lots Av | 7:30 AM to 8:30 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,174 | 11% | 19,720 | 11% | 19,720 | 8% | 26,724 |
| Culver local | Ditmas Av | 18 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,171 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,165 | 57% | 3,798 | 22% | 10,013 | 16% | 13,960 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,157 | 17% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Dyre Av | Pelham Pkwy | Morris Park | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 2,128 | 33% | 6,500 | 28% | 7,700 | 21% | 10,150 |
| Concourse local | Tremont Av | 174-175 Sts | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 3 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 2,124 | 26% | 8,130 | 13% | 16,950 | 9% | 22,383 |
| Brighton local | Kings Hwy | Avenue M | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,109 | 17% | 12,400 | 15% | 14,000 | 12% | 18,120 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,099 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,092 | 19% | 11,300 | 17% | 12,100 | 13% | 15,950 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 2,078 | 77% | 2,698 | 29% | 7,113 | 21% | 9,910 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,076 | 17% | 12,500 | 14% | 14,500 | 10% | 20,250 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,071 | 14% | 14,350 | 13% | 15,950 | 10% | 21,615 |
| Nassau St | Fulton St | Chambers St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,069 | 21% | 10,000 | 18% | 11,600 | 13% | 15,720 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 7:30 AM to 8:30 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 2,068 | 14% | 15,200 | 13% | 15,400 | 10% | 20,300 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,060 | 20% | 10,300 | 17% | 12,100 | 13% | 15,950 |
| White Plains Rd local | Allerton Av | Burke Av | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 2,058 | 17% | 12,400 | 14% | 14,300 | 11% | 18,850 |
| Culver local | 18 Av | Avenue I | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 2,046 | 11% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 7:30 AM to 8:30 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,043 | 19% | 10,840 | 16% | 12,600 | 13% | 16,308 |
| SAS Phase 1 | 86 St | 96 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,034 | 15% | 13,520 | 13% | 15,400 | 10% | 19,932 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,033 | 45% | 4,500 | 21% | 9,900 | 16% | 13,050 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 3:30 PM to 4:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,032 | 28% | 7,287 | 22% | 9,188 | 16% | 12,673 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,023 | 16% | 12,500 | 14% | 14,500 | 10% | 19,650 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Aqueduct-N Conduit Av | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,019 | 16% | 12,500 | 14% | 14,500 | 10% | 20,250 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,017 | 11% | 18,800 | 10% | 20,900 | 7% | 27,550 |
| Canarsie | Livonia Av | New Lots Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,015 | 10% | 19,720 | 10% | 19,720 | 8% | 26,724 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,009 | 11% | 17,800 | 10% | 19,800 | 8% | 26,100 |
| Brighton local | Kings Hwy | Avenue U | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,008 | 22% | 9,280 | 18% | 11,200 | 14% | 14,496 |
| Myrtle Av | Seneca Av | Forest Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,002 | 27% | 7,360 | 22% | 9,280 | 16% | 12,576 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,992 | 26% | 7,600 | 23% | 8,800 | 17% | 11,600 |
| Dyre Av | E 180 St | Morris Park | 4:15 PM to 5:15 PM | 9 ![5](/src/mta_od_data/bullets/5.svg) | 9.0 | 1,987 | 23% | 8,800 | 20% | 9,900 | 15% | 13,050 |
| Culver local | Avenue I | Bay Pkwy | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,980 | 11% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Brighton local | Avenue M | Kings Hwy | 7:00 PM to 8:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,968 | 27% | 7,200 | 14% | 14,000 | 11% | 18,120 |
| Concourse local | Tremont Av | 182-183 Sts | 3:15 PM to 4:15 PM | 6 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 1,955 | 28% | 7,070 | 12% | 15,650 | 9% | 20,997 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,944 | 51% | 3,798 | 19% | 10,013 | 14% | 13,960 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 7:15 AM to 8:15 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 1,938 | 9% | 22,500 | 7% | 26,100 | 5% | 35,370 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 18.0 | 1,921 | 9% | 21,600 | 8% | 25,600 | 6% | 34,320 |
| Brighton local | Neck Rd | Avenue U | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,912 | 15% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,908 | 17% | 11,300 | 16% | 12,100 | 12% | 15,950 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 7:00 AM to 8:00 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 1,900 | 15% | 12,600 | 14% | 13,200 | 11% | 17,400 |
| Culver local | Bay Pkwy | Avenue N | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,893 | 10% | 18,050 | 10% | 18,850 | 7% | 25,545 |
| Sea Beach | Bay Pkwy | Kings Hwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,871 | 17% | 10,840 | 15% | 12,600 | 11% | 16,308 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 5:00 PM to 6:00 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 1,836 | 15% | 12,400 | 13% | 14,300 | 10% | 18,850 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 4:30 PM to 5:30 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![D](/src/mta_od_data/bullets/D.svg) | 14.0 | 1,828 | 11% | 16,050 | 9% | 19,950 | 7% | 26,859 |
| Fulton St local | Rockaway Av | Ralph Av | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,825 | 68% | 2,698 | 26% | 7,113 | 18% | 9,910 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,823 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,823 | 15% | 12,500 | 13% | 14,500 | 9% | 20,250 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,818 | 9% | 19,900 | 9% | 20,300 | 7% | 27,510 |
| Concourse local | 182-183 Sts | Fordham Rd | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,812 | 23% | 7,960 | 11% | 17,000 | 8% | 22,596 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 7:15 AM to 8:15 AM | 12 ![L](/src/mta_od_data/bullets/L.svg) | 12.0 | 1,785 | 14% | 12,960 | 13% | 13,920 | 9% | 18,864 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,784 | 16% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:30 PM to 5:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 1,783 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,771 | 27% | 6,500 | 23% | 7,700 | 17% | 10,150 |
| Pelham local | Longwood Av | Hunts Point Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,741 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,726 | 10% | 17,600 | 10% | 17,600 | 7% | 23,200 |
| Pelham local | E 149 St | Longwood Av | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,712 | 23% | 7,600 | 19% | 8,800 | 15% | 11,600 |
| Concourse local | 182-183 Sts | Tremont Av | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,709 | 20% | 8,510 | 9% | 18,450 | 7% | 24,621 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,704 | 23% | 7,360 | 18% | 9,280 | 14% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,700 | 22% | 7,600 | 19% | 8,800 | 15% | 11,600 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,698 | 15% | 11,300 | 14% | 12,100 | 11% | 15,950 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,689 | 16% | 10,850 | 13% | 13,050 | 9% | 18,225 |
| Pelham local | Parkchester | St Lawrence Av | 3:15 PM to 4:15 PM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 1,674 | 18% | 9,500 | 8% | 20,900 | 6% | 27,550 |
| Culver local | Kings Hwy | Avenue P | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,666 | 12% | 14,350 | 10% | 15,950 | 8% | 21,615 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,665 | 72% | 2,300 | 57% | 2,900 | 42% | 3,930 |
| Pelham local | Hunts Point Av | Whitlock Av | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,663 | 22% | 7,600 | 19% | 8,800 | 14% | 11,600 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 1,653 | 8% | 21,750 | 8% | 21,750 | 6% | 29,475 |
| Fulton St local | Broadway Junction | Rockaway Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,649 | 75% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Brighton local | Avenue U | Neck Rd | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,644 | 15% | 10,840 | 13% | 12,600 | 10% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK | 6:45 AM to 7:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,636 | 13% | 12,500 | 11% | 14,500 | 8% | 20,250 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,632 | 74% | 2,200 | 28% | 5,800 | 20% | 8,100 |
| Canarsie | New Lots Av | East 105 St | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,622 | 9% | 18,560 | 9% | 18,560 | 6% | 25,152 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,621 | 16% | 10,300 | 13% | 12,100 | 10% | 15,950 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,620 | 25% | 6,500 | 21% | 7,700 | 16% | 10,150 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,615 | 56% | 2,880 | 29% | 5,600 | 22% | 7,248 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,615 | 28% | 5,750 | 22% | 7,250 | 16% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,611 | 15% | 10,850 | 12% | 13,050 | 9% | 18,225 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,609 | 10% | 16,500 | 9% | 18,700 | 7% | 24,650 |
| Fulton St local | Utica Av | Ralph Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,604 | 42% | 3,798 | 16% | 10,013 | 11% | 13,960 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,600 | 11% | 14,900 | 9% | 18,500 | 6% | 24,834 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 1,589 | 8% | 18,700 | 8% | 18,700 | 6% | 24,650 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,582 | 13% | 11,800 | 12% | 13,200 | 9% | 17,400 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,581 | 72% | 2,200 | 27% | 5,800 | 20% | 8,100 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,568 | 18% | 8,800 | 16% | 9,900 | 12% | 13,050 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,527 | 57% | 2,698 | 21% | 7,113 | 15% | 9,910 |
| Pelham local | Whitlock Av | Elder Av | 4:45 PM to 5:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,525 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,515 | 12% | 12,400 | 11% | 14,000 | 8% | 18,120 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,510 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Lexington Av local | Spring St | Canal St | 5:30 PM to 6:30 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 1,502 | 8% | 18,700 | 8% | 18,700 | 6% | 24,650 |
| Culver local | Avenue N | Avenue P | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,480 | 10% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,475 | 38% | 3,850 | 15% | 10,150 | 10% | 14,175 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,472 | 18% | 8,050 | 14% | 10,150 | 10% | 14,175 |
| Fulton St local | Ralph Av | Rockaway Av | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,450 | 38% | 3,798 | 14% | 10,013 | 10% | 13,960 |
| Concourse local | Fordham Rd | 182-183 Sts | 3:15 PM to 4:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,445 | 17% | 8,510 | 8% | 18,450 | 6% | 24,621 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 1,442 | 10% | 13,900 | 10% | 14,300 | 8% | 18,850 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,440 | 20% | 7,360 | 16% | 9,280 | 11% | 12,576 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,423 | 13% | 11,300 | 12% | 12,100 | 9% | 15,950 |
| Fulton St local | Euclid Av | Shepherd Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,404 | 52% | 2,698 | 20% | 7,113 | 14% | 9,910 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,398 | 8% | 17,330 | 7% | 21,350 | 5% | 28,671 |
| 8 Av local | 155 St | 145 St | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,378 | 22% | 6,246 | 18% | 7,876 | 13% | 10,863 |
| Culver express | Church Av | 7 Av | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,377 | 60% | 2,300 | 47% | 2,900 | 35% | 3,930 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK | Broad Channel | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,356 | 12% | 10,850 | 10% | 13,050 | 7% | 18,225 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,349 | 23% | 5,750 | 19% | 7,250 | 13% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 7:15 AM to 8:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,335 | 7% | 18,000 | 7% | 19,800 | 5% | 26,100 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,332 | 19% | 6,900 | 15% | 8,700 | 11% | 12,150 |
| Sea Beach | Avenue U | Kings Hwy | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,330 | 12% | 10,840 | 11% | 12,600 | 8% | 16,308 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 4:45 PM to 5:45 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,324 | 7% | 18,560 | 7% | 18,560 | 5% | 25,152 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 1,316 | 7% | 17,880 | 6% | 22,040 | 4% | 29,868 |
| Jerome Av local | Bedford Park Blvd | Mosholu Pkwy | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,306 | 12% | 11,300 | 11% | 12,100 | 8% | 15,950 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,301 | 8% | 16,200 | 7% | 17,400 | 6% | 23,580 |
| Jamaica: Jamaica Center to 121 St | Sutphin Blvd-Archer Av-JFK | Jamaica Center | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 1,300 | 10% | 12,960 | 9% | 13,920 | 7% | 18,864 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,294 | 12% | 10,600 | 11% | 12,100 | 8% | 15,950 |
| Nassau St | Fulton St | Broad St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,293 | 11% | 11,480 | 10% | 12,760 | 7% | 17,292 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,279 | 12% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Fulton St local | Broadway Junction | Liberty Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,271 | 33% | 3,850 | 13% | 10,150 | 9% | 14,175 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 5:00 PM to 6:00 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,262 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Dyre Av | Baychester Av | Gun Hill Rd | 7:00 AM to 8:00 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,256 | 19% | 6,500 | 16% | 7,700 | 12% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 1,252 | 14% | 8,800 | 13% | 9,900 | 10% | 13,050 |
| Pelham local | St Lawrence Av | Parkchester | 8:00 AM to 9:00 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 1,252 | 8% | 16,500 | 8% | 16,500 | 6% | 21,750 |
| Culver local | Avenue P | Kings Hwy | 4:45 PM to 5:45 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,241 | 9% | 14,350 | 8% | 15,950 | 6% | 21,615 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,237 | 11% | 10,840 | 10% | 12,600 | 8% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,222 | 15% | 8,050 | 12% | 10,150 | 9% | 14,175 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,220 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,217 | 32% | 3,850 | 12% | 10,150 | 9% | 14,175 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,215 | 16% | 7,600 | 14% | 8,800 | 10% | 11,600 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,212 | 44% | 2,750 | 17% | 7,250 | 12% | 10,125 |
| Nassau St | Broad St | Fulton St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,198 | 10% | 11,480 | 9% | 12,760 | 7% | 17,292 |
| Pelham local | Elder Av | Morrison Av-Soundview | 7:45 AM to 8:45 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 1,194 | 8% | 15,200 | 8% | 15,400 | 6% | 20,300 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 7:00 AM to 8:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,192 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 1,192 | 12% | 10,300 | 10% | 12,100 | 7% | 15,950 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 7:30 AM to 8:30 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,178 | 11% | 10,850 | 9% | 13,050 | 6% | 18,225 |
| 8 Av local | 145 St | 135 St | 4:30 PM to 5:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,157 | 12% | 9,696 | 9% | 12,226 | 7% | 16,938 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 1,125 | 33% | 3,450 | 26% | 4,350 | 19% | 5,895 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 7:45 AM to 8:45 AM | 13 ![6](/src/mta_od_data/bullets/6.svg) | 13.0 | 1,121 | 8% | 13,900 | 8% | 14,300 | 6% | 18,850 |
| Jamaica: Jamaica Center to 121 St | Jamaica Center | Sutphin Blvd-Archer Av-JFK | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) | 6.0 | 1,117 | 20% | 5,520 | 16% | 6,960 | 12% | 9,432 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:00 AM to 8:00 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 1,117 | 18% | 6,246 | 14% | 7,876 | 10% | 10,863 |
| Brighton local | Neck Rd | Sheepshead Bay | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,103 | 12% | 9,280 | 10% | 11,200 | 8% | 14,496 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,096 | 16% | 6,900 | 13% | 8,700 | 9% | 12,150 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,086 | 47% | 2,300 | 37% | 2,900 | 28% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,071 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 5:15 PM to 6:15 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,067 | 11% | 9,280 | 10% | 11,200 | 7% | 14,496 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,048 | 38% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:30 PM to 6:30 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,042 | 8% | 12,500 | 7% | 14,500 | 5% | 20,250 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,026 | 27% | 3,798 | 10% | 10,013 | 7% | 13,960 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 1,022 | 9% | 10,840 | 8% | 12,600 | 6% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 994 | 13% | 7,600 | 11% | 8,800 | 9% | 11,600 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 993 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 986 | 12% | 8,050 | 10% | 10,150 | 7% | 13,755 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 980 | 17% | 5,750 | 14% | 7,250 | 10% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 978 | 7% | 13,600 | 6% | 15,400 | 5% | 20,300 |
| Fulton St local | Shepherd Av | Euclid Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 968 | 25% | 3,798 | 10% | 10,013 | 7% | 13,960 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 963 | 14% | 6,900 | 11% | 8,700 | 8% | 12,150 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 946 | 5% | 19,800 | 5% | 19,800 | 4% | 26,100 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 943 | 6% | 16,700 | 5% | 18,700 | 4% | 24,650 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 939 | 9% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 7:00 AM to 8:00 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 929 | 9% | 10,000 | 8% | 11,000 | 6% | 14,500 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 7:00 AM to 8:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 928 | 8% | 11,300 | 8% | 12,100 | 6% | 15,950 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 4:45 PM to 5:45 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 925 | 10% | 9,280 | 8% | 11,200 | 6% | 14,496 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 917 | 28% | 3,248 | 11% | 8,563 | 8% | 11,935 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 898 | 13% | 6,900 | 10% | 8,700 | 7% | 12,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 4:45 PM to 5:45 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 892 | 10% | 8,500 | 9% | 9,900 | 7% | 13,050 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 887 | 11% | 8,050 | 9% | 10,150 | 6% | 14,175 |
| Dyre Av | Gun Hill Rd | Baychester Av | 5:30 PM to 6:30 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 881 | 14% | 6,500 | 11% | 7,700 | 9% | 10,150 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:30 AM to 8:30 AM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 870 | 9% | 10,000 | 8% | 11,000 | 6% | 14,500 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 870 | 7% | 12,500 | 6% | 14,500 | 4% | 19,650 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 828 | 24% | 3,450 | 19% | 4,350 | 14% | 5,895 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 823 | 10% | 8,050 | 8% | 10,150 | 6% | 14,175 |
| Culver express | 7 Av | Church Av | 5:15 PM to 6:15 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 818 | 36% | 2,300 | 28% | 2,900 | 21% | 3,930 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 804 | 12% | 6,900 | 9% | 8,700 | 7% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 790 | 6% | 12,600 | 6% | 13,200 | 5% | 17,400 |
| Sea Beach | 86 St | Avenue U | 7:45 AM to 8:45 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 787 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 7:45 AM to 8:45 AM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 784 | 8% | 9,280 | 7% | 11,200 | 5% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 7:00 AM to 8:00 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 9.0 | 781 | 7% | 10,850 | 6% | 13,050 | 4% | 17,685 |
| Sea Beach | Avenue U | 86 St | 4:15 PM to 5:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 778 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 778 | 10% | 8,050 | 8% | 10,150 | 6% | 13,755 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 773 | 8% | 10,300 | 6% | 12,100 | 5% | 15,950 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 6:45 AM to 7:45 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 772 | 10% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 766 | 7% | 11,300 | 6% | 12,100 | 5% | 15,950 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 7:15 AM to 8:15 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 761 | 12% | 6,500 | 10% | 7,700 | 7% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 748 | 11% | 6,900 | 9% | 8,700 | 6% | 12,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 741 | 9% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 707 | 11% | 6,246 | 9% | 7,876 | 7% | 10,863 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 700 | 6% | 11,300 | 6% | 12,100 | 4% | 15,950 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 698 | 6% | 12,500 | 5% | 14,500 | 4% | 19,650 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 670 | 8% | 8,000 | 7% | 9,800 | 5% | 12,684 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 4 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 658 | 5% | 13,600 | 4% | 15,400 | 3% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 657 | 7% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 656 | 6% | 10,840 | 5% | 12,600 | 4% | 16,308 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 654 | 7% | 10,000 | 6% | 11,000 | 5% | 14,500 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 5:15 PM to 6:15 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 651 | 3% | 19,800 | 3% | 19,800 | 2% | 26,100 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:30 AM to 8:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 645 | 7% | 8,680 | 6% | 10,440 | 5% | 14,148 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 635 | 11% | 5,750 | 9% | 7,250 | 6% | 10,125 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 634 | 7% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 601 | 26% | 2,300 | 21% | 2,900 | 15% | 3,930 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 584 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 4:15 PM to 5:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 581 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 580 | 35% | 1,680 | 28% | 2,100 | 21% | 2,718 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 5:30 PM to 6:30 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 565 | 5% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 559 | 7% | 8,500 | 6% | 9,900 | 4% | 13,050 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:15 AM to 8:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 557 | 6% | 10,000 | 5% | 11,000 | 4% | 14,500 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 7:30 AM to 8:30 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 554 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 5:45 PM to 6:45 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 544 | 7% | 8,050 | 5% | 10,150 | 4% | 13,755 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 5:45 PM to 6:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 541 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 535 | 7% | 7,360 | 6% | 9,280 | 4% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 534 | 7% | 8,050 | 5% | 10,150 | 4% | 14,175 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 533 | 8% | 6,900 | 6% | 8,700 | 4% | 12,150 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 516 | 6% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 5:45 PM to 6:45 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 516 | 8% | 6,500 | 7% | 7,700 | 5% | 10,150 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 516 | 31% | 1,680 | 25% | 2,100 | 19% | 2,718 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 503 | 30% | 1,680 | 24% | 2,100 | 18% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 8:00 AM to 9:00 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 484 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 470 | 6% | 7,600 | 5% | 8,800 | 4% | 11,600 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 462 | 6% | 8,050 | 5% | 10,150 | 3% | 13,755 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 451 | 20% | 2,300 | 16% | 2,900 | 11% | 3,930 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 400 | 6% | 6,900 | 5% | 8,700 | 3% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 8:00 AM to 9:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 374 | 5% | 8,000 | 4% | 9,800 | 3% | 12,684 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 5:45 PM to 6:45 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 365 | 3% | 11,300 | 3% | 12,100 | 2% | 15,950 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 5:15 PM to 6:15 PM | 10 ![3](/src/mta_od_data/bullets/3.svg) | 10.0 | 333 | 3% | 10,000 | 3% | 11,000 | 2% | 14,500 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 286 | 6% | 5,175 | 4% | 6,525 | 3% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 261 | 5% | 5,750 | 4% | 7,250 | 3% | 10,125 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 259 | 3% | 8,050 | 3% | 10,150 | 2% | 13,755 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 5:30 PM to 6:30 PM | 2 ![5](/src/mta_od_data/bullets/5.svg) | 2.0 | 254 | 14% | 1,800 | 12% | 2,200 | 9% | 2,900 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 7:15 AM to 8:15 AM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 179 | 3% | 5,175 | 3% | 6,525 | 2% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 7:00 AM to 8:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 145 | 2% | 6,325 | 2% | 7,975 | 1% | 11,138 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 135 | 3% | 5,175 | 2% | 6,525 | 1% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 98 | 2% | 5,750 | 1% | 7,250 | 1% | 10,125 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 90 | 2% | 5,175 | 1% | 6,525 | 1% | 9,112 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 65 | 1% | 5,175 | 1% | 6,525 | 1% | 9,112 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Each Interstation's Peak Load, Each Way](peak_loads-interstations.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Each Interstation's Peak Load, Each Way, by Capacity](peak_loads-interstations-capacity.svg)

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
| ![G](/src/mta_od_data/bullets/G.svg) | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 60% | 47% | 75% | 59% | 43% | 34% | 61% | 47% |
| ![L](/src/mta_od_data/bullets/L.svg) | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 58% | 43% | 58% | 43% | 43% | 32% | 50% | 28% |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) | 57% | 27% | 57% | 28% | 42% | 20% | 49% | 25% |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) | 54% | 31% | 58% | 33% | 41% | 23% | 46% | 27% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) | 54% | 39% | 62% | 45% | 41% | 30% | 46% | 31% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) | 53% | 39% | 53% | 40% | 39% | 29% | 45% | 28% |
| ![4](/src/mta_od_data/bullets/4.svg) | 7:30 AM to 8:30 AM | ![4](/src/mta_od_data/bullets/4.svg) | 50% | 36% | 51% | 37% | 38% | 27% | 46% | 34% |
| ![5](/src/mta_od_data/bullets/5.svg) | 7:30 AM to 8:30 AM | ![5](/src/mta_od_data/bullets/5.svg) | 49% | 34% | 52% | 36% | 37% | 26% | 48% | 33% |
| ![B](/src/mta_od_data/bullets/B.svg) | 8:00 AM to 9:00 AM | ![B](/src/mta_od_data/bullets/B.svg) | 47% | 28% | 57% | 34% | 34% | 20% | 40% | 25% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 47% | 42% | 47% | 42% | 35% | 32% | 39% | 30% |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:00 PM to 6:00 PM | ![3](/src/mta_od_data/bullets/3.svg) | 46% | 23% | 50% | 26% | 35% | 18% | 43% | 26% |
| ![N](/src/mta_od_data/bullets/N.svg) | 7:30 AM to 8:30 AM | ![N](/src/mta_od_data/bullets/N.svg) | 45% | 31% | 51% | 35% | 35% | 24% | 40% | 27% |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:00 AM to 9:00 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 43% | 32% | 44% | 33% | 33% | 24% | 39% | 26% |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 42% | 27% | 51% | 33% | 31% | 20% | 38% | 22% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | ![W](/src/mta_od_data/bullets/W.svg) | 41% | 30% | 42% | 31% | 32% | 23% | 35% | 20% |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 41% | 34% | 41% | 35% | 31% | 26% | 37% | 29% |
| ![A](/src/mta_od_data/bullets/A.svg) | 8:00 AM to 9:00 AM | ![A](/src/mta_od_data/bullets/A.svg) | 39% | 27% | 39% | 27% | 28% | 19% | 41% | 27% |
| ![7](/src/mta_od_data/bullets/7.svg) | 8:00 AM to 9:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 39% | 34% | 39% | 34% | 29% | 26% | 33% | 22% |
| ![D](/src/mta_od_data/bullets/D.svg) | 7:45 AM to 8:45 AM | ![D](/src/mta_od_data/bullets/D.svg) | 37% | 28% | 43% | 32% | 29% | 21% | 36% | 26% |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:45 AM to 9:45 AM | ![J](/src/mta_od_data/bullets/J.svg) | 35% | 26% | 44% | 33% | 26% | 19% | 28% | 16% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:45 AM to 8:45 AM | ![Z](/src/mta_od_data/bullets/Z.svg) | 32% | 29% | 37% | 33% | 24% | 21% | 32% | 29% |
| ![C](/src/mta_od_data/bullets/C.svg) | 5:30 PM to 6:30 PM | ![C](/src/mta_od_data/bullets/C.svg) | 31% | 22% | 39% | 28% | 22% | 16% | 27% | 20% |
| ![R](/src/mta_od_data/bullets/R.svg) | 5:00 PM to 6:00 PM | ![R](/src/mta_od_data/bullets/R.svg) | 26% | 19% | 31% | 23% | 19% | 14% | 24% | 18% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 24% | 23% | 30% | 29% | 19% | 18% | 23% | 22% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5:30 AM to 6:30 AM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5% | 3% | 12% | 9% | 3% | 2% | 4% | 2% |
| **All, each in its peak hour** | | | 46% | 31% | 49% | 33% | 34% | 23% | 41% | 26% |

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
| 53 St | 8:00 AM to 9:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 75% | 68% | 76% | 69% | 55% | 50% | 65% | 44% |
| Broadway-7 Av express | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 69% | 64% | 75% | 69% | 52% | 48% | 60% | 51% |
| Crosstown | 5:15 PM to 6:15 PM | ![G](/src/mta_od_data/bullets/G.svg) | 67% | 65% | 84% | 81% | 48% | 46% | 68% | 67% |
| Broadway express | 5:15 PM to 6:15 PM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 62% | 58% | 72% | 68% | 48% | 45% | 52% | 46% |
| Lexington Av express | 7:45 AM to 8:45 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 61% | 56% | 63% | 58% | 46% | 42% | 59% | 51% |
| Queens Blvd express | 7:30 AM to 8:30 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 60% | 51% | 60% | 51% | 44% | 38% | 53% | 36% |
| Canarsie | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 58% | 43% | 58% | 43% | 43% | 32% | 50% | 28% |
| 4 Av express | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 57% | 56% | 66% | 64% | 44% | 43% | 51% | 41% |
| 63 St | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 57% | 51% | 68% | 61% | 43% | 39% | 49% | 35% |
| Manhattan Bridge | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 57% | 53% | 66% | 61% | 44% | 41% | 50% | 36% |
| SAS Phase 1 | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 57% | 45% | 65% | 51% | 44% | 34% | 48% | 34% |
| 6 Av local | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 55% | 52% | 63% | 60% | 41% | 39% | 46% | 39% |
| Culver express | 7:00 AM to 8:00 AM | ![FX](/src/mta_od_data/bullets/FX.svg) | 54% | 53% | 68% | 67% | 40% | 39% | 54% | 53% |
| 6 Av express | 8:00 AM to 9:00 AM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 53% | 49% | 62% | 58% | 39% | 37% | 47% | 41% |
| 6 Av, other tracks | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) ![M](/src/mta_od_data/bullets/M.svg) | 52% | 47% | 59% | 54% | 39% | 35% | 46% | 40% |
| 8 Av express | 8:15 AM to 9:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 51% | 48% | 59% | 56% | 37% | 35% | 42% | 32% |
| Flushing express | 5:00 PM to 6:00 PM | ![7X](/src/mta_od_data/bullets/7X.svg) | 51% | 48% | 54% | 51% | 39% | 36% | 51% | 48% |
| Flushing local | 7:00 AM to 8:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 50% | 39% | 51% | 40% | 38% | 30% | 40% | 21% |
| Brighton, other tracks | 7:30 AM to 8:30 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 48% | 36% | 55% | 41% | 35% | 27% | 41% | 25% |
| Fulton St express | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) | 48% | 42% | 48% | 42% | 34% | 30% | 43% | 34% |
| 8 Av, other tracks | 5:15 PM to 6:15 PM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 47% | 28% | 50% | 30% | 34% | 20% | 41% | 26% |
| Jerome Av local | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 47% | 37% | 48% | 39% | 36% | 28% | 42% | 31% |
| Pelham express | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) | 47% | 45% | 50% | 48% | 36% | 34% | 47% | 45% |
| 42 St Shuttle | 5:15 PM to 6:15 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 47% | 42% | 47% | 42% | 35% | 32% | 39% | 30% |
| Lexington Av, other tracks | 8:00 AM to 9:00 AM | ![5](/src/mta_od_data/bullets/5.svg) ![4](/src/mta_od_data/bullets/4.svg) | 46% | 39% | 49% | 41% | 35% | 30% | 42% | 33% |
| Broadway, other tracks | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 46% | 31% | 48% | 33% | 35% | 23% | 40% | 25% |
| Lexington Av local | 8:15 AM to 9:15 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 46% | 35% | 46% | 35% | 35% | 27% | 42% | 30% |
| Flushing, other tracks | 5:15 PM to 6:15 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 46% | 39% | 46% | 39% | 35% | 29% | 38% | 27% |
| Lenox Av | 7:45 AM to 8:45 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 45% | 32% | 48% | 35% | 34% | 24% | 38% | 24% |
| Astoria | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 45% | 38% | 45% | 38% | 34% | 29% | 40% | 22% |
| Broadway-7 Av local | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 44% | 40% | 44% | 40% | 33% | 30% | 41% | 37% |
| Eastern Pkwy express | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 43% | 38% | 45% | 40% | 32% | 29% | 38% | 23% |
| White Plains Rd express | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 42% | 39% | 43% | 40% | 32% | 30% | 42% | 39% |
| Brighton express | 7:15 AM to 8:15 AM | ![B](/src/mta_od_data/bullets/B.svg) | 42% | 37% | 50% | 45% | 30% | 27% | 37% | 27% |
| Jamaica local | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 42% | 37% | 51% | 46% | 31% | 28% | 35% | 20% |
| White Plains Rd, other tracks | 7:15 AM to 8:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 40% | 23% | 41% | 24% | 30% | 18% | 36% | 21% |
| Pelham, other tracks | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) ![6](/src/mta_od_data/bullets/6.svg) | 39% | 28% | 40% | 28% | 30% | 21% | 35% | 21% |
| Jamaica, other tracks | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 39% | 31% | 46% | 36% | 29% | 23% | 33% | 23% |
| Jamaica express | 7:30 AM to 8:30 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 39% | 37% | 43% | 41% | 29% | 27% | 39% | 37% |
| 4 Av, other tracks | 8:00 AM to 9:00 AM | ![R](/src/mta_od_data/bullets/R.svg) | 39% | 30% | 45% | 35% | 29% | 22% | 33% | 19% |
| Broadway-7 Av, other tracks | 5:00 PM to 6:00 PM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 38% | 32% | 40% | 33% | 29% | 24% | 35% | 26% |
| West End | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 38% | 30% | 44% | 34% | 29% | 23% | 33% | 21% |
| 4 Av local | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 38% | 36% | 44% | 42% | 28% | 26% | 32% | 27% |
| Fulton St, other tracks | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 37% | 28% | 39% | 29% | 27% | 20% | 33% | 21% |
| Culver local | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 37% | 27% | 41% | 31% | 27% | 20% | 30% | 16% |
| Eastern Pkwy, other tracks | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 37% | 31% | 41% | 35% | 28% | 24% | 30% | 19% |
| Concourse express | 7:30 AM to 8:30 AM | ![D](/src/mta_od_data/bullets/D.svg) | 36% | 33% | 44% | 40% | 28% | 26% | 36% | 33% |
| Pelham local | 5:15 AM to 6:15 AM | ![6](/src/mta_od_data/bullets/6.svg) | 34% | 32% | 76% | 70% | 26% | 24% | 31% | 25% |
| Queens Blvd, other tracks | 7:00 AM to 8:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg) | 34% | 30% | 37% | 33% | 25% | 22% | 30% | 23% |
| White Plains Rd local | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 34% | 32% | 40% | 38% | 26% | 24% | 27% | 21% |
| Fulton St local | 8:00 AM to 9:00 AM | ![C](/src/mta_od_data/bullets/C.svg) | 34% | 24% | 43% | 30% | 24% | 17% | 29% | 16% |
| Eastern Pkwy local | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 33% | 31% | 38% | 35% | 25% | 23% | 29% | 19% |
| Sea Beach | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) | 30% | 22% | 33% | 24% | 23% | 17% | 26% | 17% |
| Nostrand Av | 7:30 AM to 8:30 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 29% | 23% | 32% | 26% | 22% | 17% | 24% | 15% |
| Myrtle Av | 7:30 AM to 8:30 AM | ![M](/src/mta_od_data/bullets/M.svg) | 28% | 23% | 36% | 29% | 21% | 17% | 24% | 14% |
| Dyre Av | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 28% | 23% | 34% | 28% | 21% | 17% | 24% | 17% |
| Brighton local | 7:15 AM to 8:15 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 28% | 23% | 32% | 27% | 22% | 18% | 24% | 19% |
| Broadway local | 5:15 PM to 6:15 PM | ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg) ![N](/src/mta_od_data/bullets/N.svg) | 26% | 21% | 29% | 24% | 20% | 16% | 25% | 20% |
| 8 Av local | 8:00 AM to 9:00 AM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![B](/src/mta_od_data/bullets/B.svg) | 26% | 21% | 31% | 25% | 19% | 16% | 22% | 16% |
| Concourse local | 3:00 PM to 4:00 PM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 25% | 16% | 50% | 33% | 20% | 12% | 22% | 14% |
| Queens Blvd local | 7:15 AM to 8:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 25% | 21% | 28% | 23% | 19% | 15% | 22% | 16% |
| Franklin Av Shuttle | 7:30 AM to 8:30 AM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 24% | 23% | 30% | 29% | 19% | 18% | 23% | 22% |
| Nassau St | 5:00 PM to 6:00 PM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 23% | 20% | 25% | 22% | 17% | 15% | 20% | 16% |
| Culver, other tracks | 7:30 AM to 8:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 22% | 13% | 28% | 16% | 16% | 9% | 21% | 11% |
| Rockaway | 7:00 AM to 8:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 13% | 10% | 16% | 12% | 9% | 7% | 12% | 8% |
| Concourse, other tracks | 5:30 PM to 6:30 PM | ![D](/src/mta_od_data/bullets/D.svg) | 5% | 5% | 6% | 6% | 4% | 4% | 5% | 4% |
| **All, each in its peak hour** | | | 48% | 36% | 52% | 40% | 36% | 27% | 42% | 28% |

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
<summary>Table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 33,863 | 81% | 41,650 | 81% | 42,050 | 59% | 56,985 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 19,620 | 81% | 24,360 | 81% | 24,360 | 59% | 33,012 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 17,136 | 56% | 30,487 | 53% | 32,388 | 38% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,021 | 69% | 24,800 | 61% | 28,000 | 47% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 15,713 | 50% | 31,600 | 46% | 34,000 | 35% | 44,712 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,269 | 45% | 31,460 | 45% | 31,460 | 34% | 41,470 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,161 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,538 | 58% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 10,542 | 52% | 20,160 | 45% | 23,200 | 34% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 10,521 | 42% | 25,200 | 40% | 26,400 | 30% | 34,800 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,855 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,533 | 53% | 16,200 | 49% | 17,400 | 36% | 23,580 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,244 | 44% | 18,800 | 39% | 20,900 | 30% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 5,478 | 63% | 8,680 | 52% | 10,440 | 39% | 14,148 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:45 AM to 8:45 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 5,442 | 48% | 11,300 | 45% | 12,100 | 34% | 15,950 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,582 | 37% | 12,500 | 32% | 14,500 | 23% | 19,650 |
| Concourse express | Tremont Av | 145 St | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,990 | 43% | 9,280 | 36% | 11,200 | 28% | 14,496 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 9:15 AM to 10:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,497 | 40% | 8,680 | 19% | 18,400 | 14% | 24,408 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,438 | 20% | 17,600 | 20% | 17,600 | 15% | 23,200 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 338.0 | 208,516 | 50% | 420,637 | 49% | 427,518 | 36% | 571,422 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Into Manhattan, by Track](peak_loads-into-manhattan.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Into Manhattan, by Track, by Capacity](peak_loads-into-manhattan-capacity.svg)

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Into Manhattan, by Track, by % of Capacity](peak_loads-into-manhattan-full.svg)

</details>

</details>

<details>
<summary><h2>Out of Manhattan</h2></summary>

<details>
<summary>Table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,477 | 64% | 41,650 | 63% | 42,050 | 46% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,310 | 83% | 20,880 | 83% | 20,880 | 61% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 16,158 | 56% | 29,037 | 52% | 30,938 | 38% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,513 | 67% | 21,680 | 58% | 25,200 | 44% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,266 | 45% | 31,460 | 45% | 31,460 | 34% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 13,418 | 50% | 26,760 | 45% | 29,800 | 34% | 39,276 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 11,152 | 44% | 25,200 | 42% | 26,400 | 32% | 34,800 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,602 | 53% | 20,130 | 44% | 24,250 | 32% | 32,721 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,308 | 57% | 16,200 | 53% | 17,400 | 39% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,146 | 45% | 17,920 | 39% | 20,880 | 29% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 7,890 | 30% | 26,500 | 29% | 27,500 | 22% | 36,250 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,123 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:30 PM to 5:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,945 | 39% | 17,600 | 39% | 17,600 | 30% | 23,200 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 5,043 | 69% | 7,360 | 54% | 9,280 | 40% | 12,576 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 4:45 PM to 5:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 4,261 | 43% | 10,000 | 39% | 11,000 | 29% | 14,500 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:15 PM to 4:15 PM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,849 | 61% | 6,350 | 27% | 14,250 | 20% | 19,185 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,395 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Concourse express | 145 St | Tremont Av | 5:15 PM to 6:15 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,140 | 29% | 10,840 | 25% | 12,600 | 19% | 16,308 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,914 | 21% | 13,900 | 20% | 14,300 | 15% | 18,850 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 322.0 | 182,109 | 46% | 399,047 | 45% | 406,388 | 34% | 542,997 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Out of Manhattan, by Track](peak_loads-out-of-manhattan.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Out of Manhattan, by Track, by Capacity](peak_loads-out-of-manhattan-capacity.svg)

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Manhattan, by Track, by % of Capacity](peak_loads-out-of-manhattan-full.svg)

</details>

</details>

<details>
<summary><h2>Into the Core (Manhattan Below 60 St)</h2></summary>

<details>
<summary>Table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 33,863 | 81% | 41,650 | 81% | 42,050 | 59% | 56,985 |
| Canarsie | Bedford Av | 1 Av | 8:15 AM to 9:15 AM | 21 ![L](/src/mta_od_data/bullets/L.svg) | 21.0 | 19,620 | 81% | 24,360 | 81% | 24,360 | 59% | 33,012 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 17,136 | 56% | 30,487 | 53% | 32,388 | 38% | 45,073 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 17,021 | 69% | 24,800 | 61% | 28,000 | 47% | 36,240 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,513 | 78% | 21,300 | 71% | 23,100 | 54% | 30,450 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,225 | 61% | 26,500 | 59% | 27,500 | 45% | 36,250 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 15,713 | 50% | 31,600 | 46% | 34,000 | 35% | 44,712 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 14,392 | 61% | 23,630 | 53% | 27,150 | 39% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,269 | 45% | 31,460 | 45% | 31,460 | 34% | 41,470 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,538 | 58% | 21,690 | 49% | 25,650 | 36% | 34,533 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,462 | 55% | 20,900 | 55% | 20,900 | 42% | 27,550 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 10,542 | 52% | 20,160 | 45% | 23,200 | 34% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 10,521 | 42% | 25,200 | 40% | 26,400 | 30% | 34,800 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,425 | 70% | 13,520 | 61% | 15,400 | 47% | 19,932 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,533 | 53% | 16,200 | 49% | 17,400 | 36% | 23,580 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,275 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 8,244 | 44% | 18,800 | 39% | 20,900 | 30% | 27,550 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,790 | 44% | 15,337 | 35% | 19,338 | 25% | 26,848 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,582 | 37% | 12,500 | 32% | 14,500 | 23% | 19,650 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,459 | 40% | 8,680 | 33% | 10,440 | 24% | 14,148 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 378.0 | 252,592 | 53% | 476,540 | 53% | 478,944 | 39% | 640,379 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Into the Core (Manhattan Below 60 St), by Track](peak_loads-into-the-core.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Into the Core (Manhattan Below 60 St), by Track, by Capacity](peak_loads-into-the-core-capacity.svg)

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Into the Core (Manhattan Below 60 St), by Track, by % of Capacity](peak_loads-into-the-core-full.svg)

</details>

</details>

<details>
<summary><h2>Out of the Core (Manhattan Below 60 St)</h2></summary>

<details>
<summary>Table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,477 | 64% | 41,650 | 63% | 42,050 | 46% | 56,985 |
| Canarsie | 1 Av | Bedford Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 17,310 | 83% | 20,880 | 83% | 20,880 | 61% | 28,296 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 16,158 | 56% | 29,037 | 52% | 30,938 | 38% | 43,048 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,974 | 59% | 25,200 | 57% | 26,400 | 43% | 34,800 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 14,645 | 73% | 20,000 | 67% | 22,000 | 50% | 29,000 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 14,513 | 67% | 21,680 | 58% | 25,200 | 44% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,266 | 45% | 31,460 | 45% | 31,460 | 34% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 13,418 | 50% | 26,760 | 45% | 29,800 | 34% | 39,276 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,711 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,602 | 53% | 20,130 | 44% | 24,250 | 32% | 32,721 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 9,308 | 57% | 16,200 | 53% | 17,400 | 39% | 23,580 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,266 | 50% | 18,700 | 50% | 18,700 | 38% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,891 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 8,146 | 45% | 17,920 | 39% | 20,880 | 29% | 28,296 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 7,890 | 30% | 26,500 | 29% | 27,500 | 22% | 36,250 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,797 | 58% | 13,520 | 51% | 15,400 | 39% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,123 | 40% | 17,600 | 36% | 19,800 | 27% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,899 | 41% | 14,296 | 33% | 18,026 | 24% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,803 | 44% | 8,680 | 36% | 10,440 | 27% | 14,148 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,395 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 356.0 | 220,796 | 49% | 448,810 | 49% | 451,214 | 37% | 603,254 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Out of the Core (Manhattan Below 60 St), by Track](peak_loads-out-of-the-core.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Out of the Core (Manhattan Below 60 St), by Track, by Capacity](peak_loads-out-of-the-core-capacity.svg)

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of the Core (Manhattan Below 60 St), by Track, by % of Capacity](peak_loads-out-of-the-core-full.svg)

</details>

</details>

<details>
<summary><h2>Into Midtown (34 St to 60 St)</h2></summary>

<details>
<summary>Table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 33,863 | 81% | 41,650 | 81% | 42,050 | 59% | 56,985 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 19,295 | 77% | 25,200 | 73% | 26,400 | 55% | 34,800 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 16,513 | 78% | 21,300 | 71% | 23,100 | 54% | 30,450 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 25.0 | 16,225 | 61% | 26,500 | 59% | 27,500 | 45% | 36,250 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![3](/src/mta_od_data/bullets/3.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 20.0 | 16,086 | 80% | 20,100 | 73% | 22,000 | 55% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 15,713 | 50% | 31,600 | 46% | 34,000 | 35% | 44,712 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 14,858 | 64% | 23,250 | 55% | 27,050 | 41% | 36,345 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 14,392 | 61% | 23,630 | 53% | 27,150 | 39% | 36,771 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,269 | 45% | 31,460 | 45% | 31,460 | 34% | 41,470 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,851 | 56% | 24,800 | 49% | 28,000 | 38% | 36,240 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 11,462 | 55% | 20,900 | 55% | 20,900 | 42% | 27,550 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 10,153 | 44% | 23,030 | 38% | 26,390 | 28% | 35,763 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 9,425 | 70% | 13,520 | 61% | 15,400 | 47% | 19,932 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 8,275 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 8,058 | 39% | 20,900 | 39% | 20,900 | 29% | 27,550 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,650 | 28% | 27,187 | 26% | 29,488 | 19% | 40,183 |
| 8 Av express | 14 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 7,199 | 66% | 10,850 | 55% | 13,050 | 40% | 18,225 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 7,092 | 38% | 18,850 | 31% | 22,850 | 23% | 30,369 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 6,790 | 44% | 15,337 | 35% | 19,338 | 25% | 26,848 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,747 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,459 | 40% | 8,680 | 33% | 10,440 | 24% | 14,148 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 394.0 | 235,184 | 47% | 500,440 | 47% | 501,164 | 35% | 668,629 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Into Midtown (34 St to 60 St), by Track](peak_loads-into-midtown.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Into Midtown (34 St to 60 St), by Track, by Capacity](peak_loads-into-midtown-capacity.svg)

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Into Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-into-midtown-full.svg)

</details>

</details>

<details>
<summary><h2>Out of Midtown (34 St to 60 St)</h2></summary>

<details>
<summary>Table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 14 ![E](/src/mta_od_data/bullets/E.svg) | 29.0 | 26,477 | 64% | 41,650 | 63% | 42,050 | 46% | 56,985 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 18,282 | 69% | 26,500 | 66% | 27,500 | 50% | 36,250 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 15,287 | 72% | 21,300 | 66% | 23,100 | 50% | 30,450 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 15,021 | 69% | 21,680 | 60% | 25,200 | 46% | 32,616 |
| Lexington Av express | 59 St | 86 St | 5:00 PM to 6:00 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 14,974 | 59% | 25,200 | 57% | 26,400 | 43% | 34,800 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 14,645 | 73% | 20,000 | 67% | 22,000 | 50% | 29,000 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 14,282 | 66% | 21,690 | 56% | 25,650 | 41% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 14,266 | 45% | 31,460 | 45% | 31,460 | 34% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 21.0 | 13,418 | 50% | 26,760 | 45% | 29,800 | 34% | 39,276 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 20.0 | 12,976 | 55% | 23,560 | 49% | 26,680 | 36% | 36,156 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,711 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 9,915 | 45% | 22,000 | 45% | 22,000 | 34% | 29,000 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 9,266 | 50% | 18,700 | 50% | 18,700 | 38% | 24,650 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:45 PM to 6:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,891 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,675 | 40% | 21,750 | 40% | 21,750 | 29% | 30,375 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,839 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:15 PM to 6:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,797 | 58% | 13,520 | 51% | 15,400 | 39% | 19,932 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 7,270 | 26% | 27,996 | 25% | 29,626 | 18% | 40,338 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 6,243 | 30% | 20,500 | 26% | 24,300 | 19% | 32,334 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,899 | 41% | 14,296 | 33% | 18,026 | 24% | 25,038 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,803 | 44% | 8,680 | 36% | 10,440 | 27% | 14,148 |
| **All, in its busiest hour** | | | 5:00 PM to 6:00 PM | | 378.0 | 229,230 | 48% | 478,825 | 48% | 479,912 | 36% | 640,549 |

</details>

<details open>
<summary>Chart by Ridership</summary>

![Out of Midtown (34 St to 60 St), by Track](peak_loads-out-of-midtown.svg)

</details>

<details open>
<summary>Chart by Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by Capacity](peak_loads-out-of-midtown-capacity.svg)

</details>

<details open>
<summary>Chart by % of Capacity</summary>

![Out of Midtown (34 St to 60 St), by Track, by % of Capacity](peak_loads-out-of-midtown-full.svg)

</details>

</details>
