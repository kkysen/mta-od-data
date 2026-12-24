# Peak loads

Average weekday riders with fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22 (as `raptor assign-range` routes them).
Riders per hour are in one direction, on every train leaving one stop for the next,
over the 60 minutes with the most, starting on any quarter hour,
and the capacities are what those trains hold.
A route's or track's row in each direction is its peak load point:
where it has the most riders in an hour.
A track's trains are every route's that go over it.
Each of its routes has how many of its trains there are in that hour beside it,
an average over the weekdays, so not always whole.

- **Guideline** is NYCT's loading guideline,
  as in its [Rail Fleet Asset Management Plan](https://bqrail.substack.com/p/nyc-transit-rail-fleet-asset-management)
  and [July 2025's tables](https://www.mta.info/document/179601):
  at the peak, as many riders as AW2 if a route's trains come every 4 minutes or less,
  and fewer the less often they come;
  otherwise about 125% of the seats.
  The peak is 7 to 9:30 AM and 4 to 6:30 PM,
  so an hour mostly outside them, as from 3:15 PM, is against the off-peak guideline.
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

<details>
<summary>The table</summary>

| Car | Seats | AW2 | AW3 |
| --- | ---: | ---: | ---: |
| A Division | 40 | 110 | 145 |
| R143, R160, or R179 | 42 | 145 | 196 |
| R211 | 30 | 145 | 202 |
| R46, R68, or R68A | 72 | 175 | 226 |

</details>

(0.0%) 0 of the trains' 250,972 runs between two stops a day are between ones no line in `lines.json5` has, on a reroute, so on no track here.

Produced by `mta-od-data peak-loads --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/peak_loads.md`.

## By route

<details>
<summary>The table</summary>

| Route | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 14 St-Union Sq | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 18,466 | 80% | 23,200 | 80% | 23,200 | 59% | 31,440 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 16,871 | 86% | 19,720 | 86% | 19,720 | 63% | 26,724 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,206 | 75% | 21,750 | 75% | 21,750 | 55% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 14,829 | 68% | 21,750 | 68% | 21,750 | 50% | 29,475 |
| ![7](/src/mta_od_data/bullets/7.svg) | 46 St-Bliss St | 40 St-Lowery St | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 15,510 | 44% | 35,090 | 44% | 35,090 | 34% | 46,255 |
| ![7](/src/mta_od_data/bullets/7.svg) | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,236 | 67% | 19,900 | 65% | 20,300 | 48% | 27,510 |
| ![F](/src/mta_od_data/bullets/F.svg) | Roosevelt Island | Lexington Av/63 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,813 | 59% | 21,750 | 59% | 21,750 | 43% | 29,475 |
| ![A](/src/mta_od_data/bullets/A.svg) | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 7:45 AM to 8:45 AM | 17 ![A](/src/mta_od_data/bullets/A.svg) | 17.0 | 11,761 | 48% | 24,650 | 48% | 24,650 | 34% | 34,425 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 9,938 | 50% | 19,900 | 49% | 20,300 | 35% | 28,350 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,676 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,329 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 9,332 | 67% | 13,900 | 65% | 14,300 | 50% | 18,850 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:15 PM to 6:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 9,035 | 80% | 11,300 | 75% | 12,100 | 57% | 15,950 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,074 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,824 | 47% | 18,700 | 47% | 18,700 | 36% | 24,650 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 8,718 | 70% | 12,400 | 62% | 14,000 | 48% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 14 St-Union Sq | Canal St | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,857 | 63% | 12,400 | 56% | 14,000 | 43% | 18,120 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 8,604 | 62% | 13,900 | 60% | 14,300 | 46% | 18,850 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 8,173 | 59% | 13,900 | 57% | 14,300 | 43% | 18,850 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 8,426 | 67% | 12,600 | 64% | 13,200 | 48% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 7,735 | 68% | 11,300 | 64% | 12,100 | 48% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 7,589 | 67% | 11,300 | 63% | 12,100 | 48% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 6,011 | 68% | 8,800 | 61% | 9,900 | 46% | 13,050 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 7,300 | 58% | 12,500 | 50% | 14,500 | 36% | 20,250 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,637 | 61% | 10,850 | 51% | 13,050 | 36% | 18,225 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,819 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,768 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,620 | 53% | 12,400 | 47% | 14,000 | 37% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,130 | 49% | 12,400 | 44% | 14,000 | 34% | 18,120 |
| ![N](/src/mta_od_data/bullets/N.svg) | 59 St | 36 St | 7:15 AM to 8:15 AM | 11 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,578 | 47% | 14,120 | 43% | 15,400 | 33% | 19,932 |
| ![N](/src/mta_od_data/bullets/N.svg) | Canal St | Atlantic Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,195 | 57% | 10,840 | 49% | 12,600 | 38% | 16,308 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 6,271 | 68% | 9,280 | 56% | 11,200 | 43% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 4,406 | 55% | 8,000 | 45% | 9,800 | 35% | 12,684 |
| ![M](/src/mta_od_data/bullets/M.svg) | Court Sq-23 St | Lexington Av/53 St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,892 | 56% | 8,680 | 47% | 10,440 | 35% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,476 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| ![C](/src/mta_od_data/bullets/C.svg) | High St | Fulton St | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,874 | 67% | 7,287 | 53% | 9,188 | 38% | 12,673 |
| ![C](/src/mta_od_data/bullets/C.svg) | High St | Jay St-MetroTech | 4:45 PM to 5:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,757 | 52% | 7,287 | 41% | 9,188 | 30% | 12,673 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,186 | 35% | 11,880 | 35% | 11,880 | 27% | 15,660 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,725 | 22% | 12,540 | 22% | 12,540 | 16% | 16,530 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,769 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Clinton-Washington Avs | Classon Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,576 | 78% | 4,600 | 62% | 5,800 | 44% | 8,100 |
| ![J](/src/mta_od_data/bullets/J.svg) | Myrtle Av | Marcy Av | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,677 | 50% | 7,360 | 40% | 9,280 | 29% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,452 | 47% | 7,360 | 37% | 9,280 | 27% | 12,576 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,622 | 47% | 5,520 | 38% | 6,960 | 28% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Delancey St-Essex St | Marcy Av | 5:00 PM to 6:00 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,014 | 36% | 5,520 | 29% | 6,960 | 21% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:30 PM to 4:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 543 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 158 | 7% | 2,300 | 5% | 2,900 | 4% | 3,930 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 4:00 PM to 5:00 PM | 5 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5.0 | 156 | 5% | 2,875 | 4% | 3,625 | 3% | 4,912 |

</details>

<details open>
<summary>The chart by riders</summary>

![Each route's peak load point, each way](peak_loads-routes.svg)

</details>

<details open>
<summary>The chart by % of capacity</summary>

![Each route's peak load point, each way, by % of capacity](peak_loads-routes-full.svg)

</details>

## By track

<details>
<summary>The table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 18,466 | 80% | 23,200 | 80% | 23,200 | 59% | 31,440 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 16,871 | 86% | 19,720 | 86% | 19,720 | 63% | 26,724 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 17,835 | 64% | 27,800 | 62% | 28,600 | 47% | 37,700 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 16,802 | 58% | 29,100 | 57% | 29,700 | 43% | 39,150 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,206 | 75% | 21,750 | 75% | 21,750 | 55% | 29,475 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 13,985 | 32% | 43,500 | 32% | 43,500 | 24% | 58,950 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 15,510 | 44% | 35,090 | 44% | 35,090 | 34% | 46,255 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 15,258 | 50% | 30,487 | 47% | 32,388 | 34% | 45,073 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,546 | 47% | 29,037 | 44% | 30,938 | 31% | 43,048 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,268 | 46% | 29,037 | 43% | 30,938 | 31% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,786 | 60% | 24,800 | 53% | 28,000 | 41% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,421 | 67% | 20,100 | 61% | 22,000 | 46% | 29,000 |
| Broadway express | 14 St-Union Sq | Canal St | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 13,468 | 58% | 23,240 | 51% | 26,600 | 39% | 34,428 |
| Broadway express | Canal St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,806 | 52% | 24,800 | 46% | 28,000 | 35% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,382 | 57% | 23,340 | 49% | 27,100 | 37% | 36,558 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 12,432 | 53% | 23,250 | 46% | 27,050 | 34% | 36,345 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,236 | 67% | 19,900 | 65% | 20,300 | 48% | 27,510 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,813 | 59% | 21,750 | 59% | 21,750 | 43% | 29,475 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,740 | 58% | 21,780 | 50% | 25,700 | 37% | 34,746 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 12,659 | 42% | 30,400 | 41% | 30,800 | 31% | 40,600 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,387 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 12,596 | 53% | 23,900 | 50% | 25,300 | 38% | 33,350 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 8:15 AM to 9:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 11,141 | 40% | 27,800 | 39% | 28,600 | 30% | 37,700 |
| 4 Av express | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 12,584 | 54% | 23,240 | 47% | 26,600 | 37% | 34,428 |
| 4 Av express | Atlantic Av | 36 St | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,713 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,115 | 56% | 21,750 | 56% | 21,750 | 41% | 29,475 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,266 | 52% | 21,750 | 52% | 21,750 | 38% | 29,475 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,012 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,971 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 11,846 | 52% | 22,640 | 46% | 25,520 | 34% | 34,584 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 9,813 | 34% | 29,110 | 32% | 31,030 | 23% | 42,051 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 11,702 | 50% | 23,200 | 50% | 23,200 | 36% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,808 | 45% | 21,750 | 45% | 21,750 | 32% | 30,375 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 11,629 | 76% | 15,290 | 74% | 15,730 | 56% | 20,735 |
| Flushing local | 61 St-Woodside | 69 St | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) 11 ![7](/src/mta_od_data/bullets/7.svg) | 23.0 | 10,222 | 37% | 27,830 | 37% | 27,830 | 28% | 36,685 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 10,699 | 66% | 16,200 | 61% | 17,400 | 45% | 23,580 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,324 | 58% | 16,200 | 54% | 17,400 | 40% | 23,580 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,676 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,329 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 25.0 | 10,377 | 39% | 26,500 | 38% | 27,500 | 29% | 36,250 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 22.0 | 7,992 | 35% | 22,700 | 33% | 24,200 | 25% | 31,900 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 10,085 | 41% | 24,900 | 35% | 28,500 | 26% | 38,370 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,207 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,734 | 31% | 31,850 | 29% | 34,050 | 22% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,535 | 25% | 30,130 | 23% | 32,650 | 18% | 43,053 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,696 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,032 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| Eastern Pkwy express | Nevins St | Borough Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,442 | 40% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av-Medgar Evers College | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 6,991 | 29% | 23,900 | 28% | 25,300 | 21% | 33,350 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,403 | 40% | 23,340 | 35% | 27,100 | 26% | 36,558 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,387 | 43% | 21,690 | 37% | 25,650 | 27% | 34,533 |
| 8 Av local | 42 St-PABT | 50 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,265 | 33% | 27,996 | 31% | 29,626 | 23% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 8,164 | 38% | 21,405 | 34% | 23,963 | 25% | 32,632 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 9,204 | 51% | 18,050 | 49% | 18,850 | 36% | 25,545 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,119 | 42% | 21,750 | 42% | 21,750 | 31% | 29,475 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,095 | 45% | 20,160 | 39% | 23,200 | 29% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,457 | 42% | 17,920 | 36% | 20,880 | 26% | 28,296 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,074 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,874 | 48% | 16,500 | 48% | 16,500 | 36% | 21,750 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,993 | 43% | 21,000 | 43% | 21,000 | 33% | 27,180 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,393 | 38% | 19,280 | 38% | 19,600 | 29% | 25,368 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,824 | 47% | 18,700 | 47% | 18,700 | 36% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,666 | 53% | 16,500 | 53% | 16,500 | 40% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,716 | 50% | 17,330 | 41% | 21,350 | 30% | 28,671 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,659 | 49% | 17,740 | 41% | 21,300 | 30% | 28,458 |
| Flushing express | 74 St-Broadway | Junction Blvd | 5:15 PM to 6:15 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 8,653 | 57% | 15,290 | 55% | 15,730 | 42% | 20,735 |
| Flushing express | Junction Blvd | 61 St-Woodside | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 5,649 | 31% | 18,150 | 31% | 18,150 | 24% | 23,925 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 8,543 | 43% | 19,775 | 38% | 22,475 | 28% | 30,728 |
| Culver local | Bergen St | Carroll St | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,369 | 35% | 18,375 | 30% | 21,025 | 22% | 28,702 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,409 | 40% | 21,180 | 34% | 24,940 | 25% | 33,798 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 6,815 | 39% | 17,290 | 32% | 21,170 | 24% | 28,689 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 8:15 AM to 9:15 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 8,397 | 35% | 23,900 | 33% | 25,300 | 25% | 33,350 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,021 | 49% | 16,500 | 43% | 18,700 | 33% | 24,650 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,067 | 60% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,061 | 59% | 11,960 | 50% | 14,000 | 39% | 18,120 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,993 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,997 | 52% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,942 | 45% | 17,800 | 40% | 19,800 | 30% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 7,766 | 51% | 15,200 | 50% | 15,400 | 38% | 20,300 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 7,672 | 61% | 12,600 | 58% | 13,200 | 44% | 17,400 |
| Lenox Av: Harlem-148 St to 96 St | 110 St-Malcolm X Plaza | 96 St | 7:45 AM to 8:45 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 7,663 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St-Malcolm X Plaza | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,909 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,291 | 44% | 16,500 | 39% | 18,700 | 30% | 24,650 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,170 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,819 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,171 | 38% | 10,850 | 32% | 13,050 | 24% | 17,685 |
| Eastern Pkwy: Franklin Av-Medgar Evers College to President St-Medgar Evers College | President St-Medgar Evers College | Franklin Av-Medgar Evers College | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 16.0 | 6,586 | 43% | 15,300 | 37% | 17,600 | 28% | 23,200 |
| Eastern Pkwy: Franklin Av-Medgar Evers College to President St-Medgar Evers College | Franklin Av-Medgar Evers College | President St-Medgar Evers College | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,620 | 34% | 16,500 | 30% | 18,700 | 23% | 24,650 |
| Nostrand Av | Sterling St | President St-Medgar Evers College | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 16.0 | 6,319 | 41% | 15,300 | 36% | 17,600 | 27% | 23,200 |
| Nostrand Av | President St-Medgar Evers College | Sterling St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,037 | 31% | 16,500 | 27% | 18,700 | 20% | 24,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,260 | 27% | 23,200 | 27% | 23,200 | 19% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,631 | 23% | 19,900 | 23% | 20,300 | 16% | 28,350 |
| 4 Av local | Union St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,253 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,675 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| Brighton express | Church Av | Prospect Park | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,251 | 58% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| Brighton express | Prospect Park | Church Av | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,172 | 48% | 10,850 | 40% | 13,050 | 28% | 18,225 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,129 | 43% | 14,100 | 37% | 16,500 | 28% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,538 | 34% | 13,300 | 29% | 15,400 | 22% | 20,300 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,993 | 25% | 24,200 | 25% | 24,200 | 19% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,907 | 24% | 24,200 | 24% | 24,200 | 19% | 31,900 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,798 | 46% | 12,500 | 40% | 14,500 | 30% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,768 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,715 | 46% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| Brighton local | Prospect Park | Parkside Av | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,209 | 42% | 12,400 | 37% | 14,000 | 29% | 18,120 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,638 | 35% | 16,200 | 32% | 17,400 | 24% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,114 | 28% | 18,050 | 27% | 18,850 | 20% | 25,545 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,489 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,904 | 39% | 10,000 | 35% | 11,000 | 27% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,335 | 49% | 10,840 | 42% | 12,600 | 33% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:00 PM to 6:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,649 | 37% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Sutphin Blvd-Archer Av-JFK Airport | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,272 | 33% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK Airport | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,696 | 29% | 16,200 | 27% | 17,400 | 20% | 23,580 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,159 | 46% | 11,300 | 43% | 12,100 | 32% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,039 | 36% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| Sea Beach | 8 Av | 59 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,124 | 41% | 12,400 | 37% | 14,000 | 28% | 18,120 |
| Sea Beach | 59 St | 8 Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,354 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,098 | 34% | 15,200 | 33% | 15,400 | 25% | 20,300 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,073 | 29% | 13,900 | 28% | 14,300 | 22% | 18,850 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,893 | 38% | 12,960 | 35% | 13,920 | 26% | 18,864 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,743 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,673 | 41% | 11,480 | 37% | 12,760 | 27% | 17,292 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,437 | 27% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,545 | 40% | 11,480 | 36% | 12,760 | 26% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,737 | 37% | 10,000 | 32% | 11,600 | 24% | 15,720 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,502 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,935 | 20% | 19,800 | 20% | 19,800 | 15% | 26,100 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:45 AM to 8:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,488 | 41% | 10,850 | 34% | 13,050 | 25% | 18,225 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,966 | 37% | 10,850 | 30% | 13,050 | 22% | 18,225 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,478 | 57% | 7,790 | 26% | 17,050 | 20% | 22,809 |
| Concourse local | 155 St | 145 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,963 | 49% | 8,050 | 39% | 10,150 | 28% | 14,175 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,476 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,852 | 52% | 7,360 | 42% | 9,280 | 31% | 12,576 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,186 | 35% | 11,880 | 35% | 11,880 | 27% | 15,660 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,725 | 22% | 12,540 | 22% | 12,540 | 16% | 16,530 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,151 | 42% | 10,000 | 36% | 11,600 | 26% | 15,720 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,711 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,073 | 56% | 7,287 | 44% | 9,188 | 32% | 12,673 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:00 PM to 6:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,972 | 41% | 7,287 | 32% | 9,188 | 23% | 12,673 |
| Pelham local | Brook Av | 3 Av-138 St | 7:45 AM to 8:45 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,862 | 44% | 8,800 | 39% | 9,900 | 30% | 13,050 |
| Pelham local | 3 Av-138 St | Brook Av | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,013 | 40% | 7,600 | 34% | 8,800 | 26% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,854 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,251 | 26% | 12,500 | 22% | 14,500 | 17% | 19,650 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,769 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,576 | 78% | 4,600 | 62% | 5,800 | 44% | 8,100 |
| Concourse express | Tremont Av | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Concourse express | 145 St | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,818 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,416 | 39% | 8,680 | 33% | 10,440 | 24% | 14,148 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 6:15 PM to 7:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,958 | 84% | 3,520 | 32% | 9,280 | 24% | 12,576 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,293 | 36% | 9,200 | 30% | 11,000 | 23% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 5:00 PM to 6:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,365 | 32% | 7,400 | 27% | 8,800 | 20% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,211 | 28% | 11,300 | 27% | 12,100 | 20% | 15,950 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,287 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,698 | 31% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| Myrtle Av | Myrtle Av | Central Av | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,254 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Dyre Av | Morris Park | E 180 St | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,601 | 34% | 7,600 | 30% | 8,800 | 22% | 11,600 |
| Dyre Av | E 180 St | Morris Park | 4:30 PM to 5:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,717 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,213 | 10% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 1,923 | 9% | 21,690 | 7% | 25,650 | 6% | 34,533 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,179 | 40% | 5,425 | 33% | 6,525 | 24% | 9,112 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,877 | 47% | 4,025 | 37% | 5,075 | 26% | 7,088 |
| Jamaica: Jamaica Center-Parsons/Archer to 121 St | Sutphin Blvd-Archer Av-JFK Airport | 121 St | 4:15 PM to 5:15 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,083 | 24% | 8,680 | 20% | 10,440 | 15% | 14,148 |
| Jamaica: Jamaica Center-Parsons/Archer to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK Airport | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,062 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 6:45 AM to 7:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,987 | 18% | 10,850 | 15% | 13,050 | 11% | 18,225 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 4:45 PM to 5:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,559 | 17% | 9,200 | 13% | 11,600 | 10% | 16,200 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,936 | 12% | 16,700 | 10% | 18,700 | 8% | 24,650 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,370 | 9% | 14,500 | 8% | 16,500 | 6% | 21,750 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,687 | 47% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,391 | 48% | 2,880 | 25% | 5,600 | 19% | 7,248 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,553 | 8% | 19,900 | 8% | 20,300 | 6% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 16 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 1,481 | 6% | 23,200 | 6% | 23,200 | 5% | 31,440 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,523 | 66% | 2,300 | 53% | 2,900 | 39% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 998 | 43% | 2,300 | 34% | 2,900 | 25% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,163 | 7% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 793 | 10% | 8,050 | 8% | 10,150 | 6% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 909 | 8% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 894 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 836 | 10% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 625 | 7% | 9,280 | 6% | 11,200 | 4% | 14,496 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:30 PM to 4:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 543 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 499 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:00 PM to 4:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 276 | 6% | 4,400 | 2% | 11,600 | 2% | 15,720 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 241 | 4% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 229 | 4% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Jerome Av express | 167 St | Burnside Av | 10:00 AM to 11:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 146 | 6% | 2,500 | 3% | 5,500 | 2% | 7,250 |

</details>

<details open>
<summary>The chart by riders</summary>

![Each track's peak load point, each way](peak_loads-tracks.svg)

</details>

<details open>
<summary>The chart by % of capacity</summary>

![Each track's peak load point, each way, by % of capacity](peak_loads-tracks-full.svg)

</details>

## Into Manhattan

<details>
<summary>The table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| Canarsie | Bedford Av | 1 Av | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 17,276 | 74% | 23,200 | 74% | 23,200 | 55% | 31,440 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,786 | 60% | 24,800 | 53% | 28,000 | 41% | 36,240 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,817 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,813 | 59% | 21,750 | 59% | 21,750 | 43% | 29,475 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 12,659 | 42% | 30,400 | 41% | 30,800 | 31% | 40,600 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 10,085 | 41% | 24,900 | 35% | 28,500 | 26% | 38,370 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,696 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,095 | 45% | 20,160 | 39% | 23,200 | 29% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,242 | 36% | 22,600 | 34% | 24,200 | 26% | 31,900 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,669 | 47% | 16,200 | 44% | 17,400 | 33% | 23,580 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,489 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| Concourse express | 161 St-Yankee Stadium | 145 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,426 | 50% | 6,900 | 39% | 8,700 | 28% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,076 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 334.0 | 181,913 | 44% | 415,886 | 43% | 422,596 | 32% | 564,991 |

</details>

<details open>
<summary>The chart by riders</summary>

![Into Manhattan, by track](peak_loads-into-manhattan.svg)

</details>

<details open>
<summary>The chart by % of capacity</summary>

![Into Manhattan, by track, by % of capacity](peak_loads-into-manhattan-full.svg)

</details>

## Out of Manhattan

<details>
<summary>The table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,462 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,268 | 46% | 29,037 | 43% | 30,938 | 31% | 43,048 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,236 | 67% | 19,900 | 65% | 20,300 | 48% | 27,510 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,387 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,207 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,601 | 47% | 16,200 | 44% | 17,400 | 32% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,457 | 42% | 17,920 | 36% | 20,880 | 26% | 28,296 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,032 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,458 | 32% | 20,100 | 29% | 22,000 | 22% | 29,000 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,388 | 56% | 7,790 | 26% | 17,050 | 19% | 22,809 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,904 | 39% | 10,000 | 35% | 11,000 | 27% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| Concourse express | 145 St | 161 St-Yankee Stadium | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,818 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,497 | 16% | 15,200 | 16% | 15,400 | 12% | 20,300 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 314.0 | 164,115 | 42% | 389,716 | 41% | 396,906 | 31% | 530,218 |

</details>

<details open>
<summary>The chart by riders</summary>

![Out of Manhattan, by track](peak_loads-out-of-manhattan.svg)

</details>

<details open>
<summary>The chart by % of capacity</summary>

![Out of Manhattan, by track, by % of capacity](peak_loads-out-of-manhattan-full.svg)

</details>

## Into the core (Manhattan below 60 St)

<details>
<summary>The table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| Canarsie | Bedford Av | 1 Av | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 17,276 | 74% | 23,200 | 74% | 23,200 | 55% | 31,440 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 15,034 | 49% | 30,400 | 49% | 30,800 | 37% | 40,600 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,786 | 60% | 24,800 | 53% | 28,000 | 41% | 36,240 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,817 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,740 | 58% | 21,780 | 50% | 25,700 | 37% | 34,746 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,303 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 10,161 | 51% | 19,900 | 50% | 20,300 | 37% | 27,510 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 10,085 | 41% | 24,900 | 35% | 28,500 | 26% | 38,370 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,095 | 45% | 20,160 | 39% | 23,200 | 29% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,242 | 36% | 22,600 | 34% | 24,200 | 26% | 31,900 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,993 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,669 | 47% | 16,200 | 44% | 17,400 | 33% | 23,580 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 6,904 | 37% | 18,700 | 37% | 18,700 | 28% | 24,650 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,732 | 37% | 15,446 | 29% | 19,476 | 21% | 27,063 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 376.0 | 215,750 | 46% | 473,405 | 45% | 476,172 | 34% | 636,695 |

</details>

<details open>
<summary>The chart by riders</summary>

![Into the core (Manhattan below 60 St), by track](peak_loads-into-the-core.svg)

</details>

<details open>
<summary>The chart by % of capacity</summary>

![Into the core (Manhattan below 60 St), by track, by % of capacity](peak_loads-into-the-core-full.svg)

</details>

## Out of the core (Manhattan below 60 St)

<details>
<summary>The table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,462 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| Lexington Av express | 59 St | 86 St | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 15,023 | 54% | 27,800 | 53% | 28,600 | 40% | 37,700 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,268 | 46% | 29,037 | 43% | 30,938 | 31% | 43,048 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,711 | 58% | 20,100 | 53% | 22,000 | 40% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,682 | 45% | 21,750 | 45% | 21,750 | 33% | 29,475 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,207 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,972 | 48% | 16,500 | 48% | 16,500 | 37% | 21,750 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,842 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,601 | 47% | 16,200 | 44% | 17,400 | 32% | 23,580 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,457 | 42% | 17,920 | 36% | 20,880 | 26% | 28,296 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,997 | 52% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,458 | 32% | 20,100 | 29% | 22,000 | 22% | 29,000 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,129 | 43% | 14,296 | 34% | 18,026 | 24% | 25,038 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 354.0 | 196,442 | 44% | 446,345 | 44% | 449,032 | 33% | 600,265 |

</details>

<details open>
<summary>The chart by riders</summary>

![Out of the core (Manhattan below 60 St), by track](peak_loads-out-of-the-core.svg)

</details>

<details open>
<summary>The chart by % of capacity</summary>

![Out of the core (Manhattan below 60 St), by track, by % of capacity](peak_loads-out-of-the-core-full.svg)

</details>

## Into Midtown (34 St to 60 St)

<details>
<summary>The table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 17,835 | 64% | 27,800 | 62% | 28,600 | 47% | 37,700 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 15,034 | 49% | 30,400 | 49% | 30,800 | 37% | 40,600 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,817 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,421 | 67% | 20,100 | 61% | 22,000 | 46% | 29,000 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,740 | 58% | 21,780 | 50% | 25,700 | 37% | 34,746 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,417 | 50% | 24,800 | 44% | 28,000 | 34% | 36,240 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,971 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,303 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 10,161 | 51% | 19,900 | 50% | 20,300 | 37% | 27,510 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,451 | 37% | 23,030 | 32% | 26,390 | 24% | 35,763 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 8,243 | 33% | 25,337 | 29% | 28,038 | 22% | 38,218 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,993 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 6,904 | 37% | 18,700 | 37% | 18,700 | 28% | 24,650 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,488 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,444 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,732 | 37% | 15,446 | 29% | 19,476 | 21% | 27,063 |
| 8 Av express | 14 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,713 | 46% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,310 | 28% | 18,850 | 23% | 22,850 | 17% | 30,369 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 394.0 | 200,601 | 40% | 498,455 | 40% | 499,542 | 30% | 666,620 |

</details>

<details open>
<summary>The chart by riders</summary>

![Into Midtown (34 St to 60 St), by track](peak_loads-into-midtown.svg)

</details>

<details open>
<summary>The chart by % of capacity</summary>

![Into Midtown (34 St to 60 St), by track, by % of capacity](peak_loads-into-midtown-full.svg)

</details>

## Out of Midtown (34 St to 60 St)

<details>
<summary>The table</summary>

| Track | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 16,802 | 58% | 29,100 | 57% | 29,700 | 43% | 39,150 |
| Lexington Av express | 59 St | 86 St | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 15,023 | 54% | 27,800 | 53% | 28,600 | 40% | 37,700 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 13,843 | 61% | 22,600 | 57% | 24,200 | 43% | 31,900 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,226 | 61% | 21,680 | 52% | 25,200 | 41% | 32,616 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,012 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,711 | 58% | 20,100 | 53% | 22,000 | 40% | 29,000 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,743 | 47% | 22,640 | 42% | 25,520 | 31% | 34,584 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,682 | 45% | 21,750 | 45% | 21,750 | 33% | 29,475 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,877 | 41% | 21,750 | 41% | 21,750 | 29% | 30,375 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,309 | 38% | 22,000 | 38% | 22,000 | 29% | 29,000 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,972 | 48% | 16,500 | 48% | 16,500 | 37% | 21,750 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,842 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,997 | 52% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,684 | 25% | 27,187 | 23% | 29,488 | 17% | 40,183 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,475 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,129 | 43% | 14,296 | 34% | 18,026 | 24% | 25,038 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 4,981 | 24% | 20,500 | 20% | 24,300 | 15% | 32,334 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 369.0 | 201,140 | 43% | 466,921 | 43% | 468,689 | 32% | 625,352 |

</details>

<details open>
<summary>The chart by riders</summary>

![Out of Midtown (34 St to 60 St), by track](peak_loads-out-of-midtown.svg)

</details>

<details open>
<summary>The chart by % of capacity</summary>

![Out of Midtown (34 St to 60 St), by track, by % of capacity](peak_loads-out-of-midtown-full.svg)

</details>
