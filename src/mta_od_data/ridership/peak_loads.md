# Peak loads

Average weekday riders with fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22 (as `raptor assign-range` routes them).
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

(0.0%) 0 of the trains' 251,123 runs between two stops a day are between ones no line in `lines.json5` has, on a reroute, so on no track here.

Produced by `mta-od-data peak-loads --markdown-out src/mta_od_data/ridership/peak_loads.md`.

## By route

<details>
<summary>The table</summary>

| Route | From | To | Peak Hour | Routes | Trains | Riders per Hour | % of Guideline | Guideline | % of AW2 | AW2 | % of AW3 | AW3 |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 14 St-Union Sq | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 16,295 | 70% | 23,200 | 70% | 23,200 | 52% | 31,440 |
| ![L](/src/mta_od_data/bullets/L.svg) | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 17.4 ![L](/src/mta_od_data/bullets/L.svg) | 17.4 | 15,868 | 79% | 20,204 | 79% | 20,204 | 58% | 27,380 |
| ![E](/src/mta_od_data/bullets/E.svg) | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 14,481 | 67% | 21,750 | 67% | 21,750 | 49% | 29,475 |
| ![E](/src/mta_od_data/bullets/E.svg) | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 13,192 | 61% | 21,750 | 61% | 21,750 | 45% | 29,475 |
| ![7](/src/mta_od_data/bullets/7.svg) | 46 St-Bliss St | 40 St-Lowery St | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 14,182 | 40% | 35,090 | 40% | 35,090 | 31% | 46,255 |
| ![7](/src/mta_od_data/bullets/7.svg) | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| ![A](/src/mta_od_data/bullets/A.svg) | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,888 | 47% | 23,200 | 47% | 23,200 | 34% | 32,400 |
| ![A](/src/mta_od_data/bullets/A.svg) | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) | 14.4 | 9,881 | 48% | 20,672 | 47% | 20,905 | 34% | 29,195 |
| ![F](/src/mta_od_data/bullets/F.svg) | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) | 10.9 | 9,790 | 69% | 14,117 | 62% | 15,767 | 46% | 21,367 |
| ![F](/src/mta_od_data/bullets/F.svg) | Roosevelt Island | Lexington Av/63 St | 8:00 AM to 9:00 AM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) | 11.7 | 9,614 | 62% | 15,553 | 57% | 16,893 | 42% | 22,893 |
| ![6](/src/mta_od_data/bullets/6.svg) | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,789 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| ![6](/src/mta_od_data/bullets/6.svg) | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,724 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| ![1](/src/mta_od_data/bullets/1.svg) | 50 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,853 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| ![1](/src/mta_od_data/bullets/1.svg) | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,029 | 43% | 18,700 | 43% | 18,700 | 33% | 24,650 |
| ![4](/src/mta_od_data/bullets/4.svg) | Grand Central-42 St | 14 St-Union Sq | 5:15 PM to 6:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 8,656 | 77% | 11,300 | 72% | 12,100 | 54% | 15,950 |
| ![4](/src/mta_od_data/bullets/4.svg) | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 8,426 | 61% | 13,900 | 59% | 14,300 | 45% | 18,850 |
| ![2](/src/mta_od_data/bullets/2.svg) | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 8,008 | 64% | 12,600 | 61% | 13,200 | 46% | 17,400 |
| ![2](/src/mta_od_data/bullets/2.svg) | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) | 11.0 | 7,213 | 64% | 11,300 | 60% | 12,100 | 45% | 15,950 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | DeKalb Av | Canal St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,941 | 64% | 12,400 | 57% | 14,000 | 44% | 18,120 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | Canal St | DeKalb Av | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 7,135 | 58% | 12,400 | 51% | 14,000 | 39% | 18,120 |
| ![5](/src/mta_od_data/bullets/5.svg) | 14 St-Union Sq | Grand Central-42 St | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 7,877 | 57% | 13,900 | 55% | 14,300 | 42% | 18,850 |
| ![5](/src/mta_od_data/bullets/5.svg) | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 7,438 | 54% | 13,900 | 52% | 14,300 | 39% | 18,850 |
| ![3](/src/mta_od_data/bullets/3.svg) | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 6,781 | 60% | 11,300 | 56% | 12,100 | 43% | 15,950 |
| ![3](/src/mta_od_data/bullets/3.svg) | 14 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 5,764 | 65% | 8,800 | 58% | 9,900 | 44% | 13,050 |
| ![B](/src/mta_od_data/bullets/B.svg) | 7 Av | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 6,722 | 54% | 12,500 | 46% | 14,500 | 33% | 20,250 |
| ![B](/src/mta_od_data/bullets/B.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,309 | 58% | 10,850 | 48% | 13,050 | 35% | 18,225 |
| ![D](/src/mta_od_data/bullets/D.svg) | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 6,267 | 51% | 12,400 | 45% | 14,000 | 35% | 18,120 |
| ![D](/src/mta_od_data/bullets/D.svg) | 34 St-Herald Sq | W 4 St-Wash Sq | 4:45 PM to 5:45 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,920 | 48% | 12,400 | 42% | 14,000 | 33% | 18,120 |
| ![R](/src/mta_od_data/bullets/R.svg) | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,207 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| ![R](/src/mta_od_data/bullets/R.svg) | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,498 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| ![N](/src/mta_od_data/bullets/N.svg) | 36 St | Atlantic Av | 8:15 AM to 9:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 6,095 | 56% | 10,840 | 48% | 12,600 | 37% | 16,308 |
| ![N](/src/mta_od_data/bullets/N.svg) | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,987 | 55% | 10,840 | 48% | 12,600 | 37% | 16,308 |
| ![W](/src/mta_od_data/bullets/W.svg) | Queensboro Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) | 8.0 | 5,827 | 63% | 9,280 | 52% | 11,200 | 40% | 14,496 |
| ![W](/src/mta_od_data/bullets/W.svg) | Lexington Av/59 St | Queensboro Plaza | 5:15 PM to 6:15 PM | 7 ![W](/src/mta_od_data/bullets/W.svg) | 7.0 | 4,150 | 52% | 8,000 | 42% | 9,800 | 33% | 12,684 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,163 | 33% | 12,540 | 33% | 12,540 | 25% | 16,530 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,665 | 21% | 12,540 | 21% | 12,540 | 16% | 16,530 |
| ![M](/src/mta_od_data/bullets/M.svg) | Delancey St-Essex St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,145 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| ![M](/src/mta_od_data/bullets/M.svg) | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 7.8 ![M](/src/mta_od_data/bullets/M.svg) | 7.8 | 3,953 | 55% | 7,155 | 44% | 9,021 | 32% | 12,225 |
| ![C](/src/mta_od_data/bullets/C.svg) | High St | Fulton St | 8:15 AM to 9:15 AM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 3,943 | 58% | 6,853 | 46% | 8,640 | 33% | 11,917 |
| ![C](/src/mta_od_data/bullets/C.svg) | Fulton St | High St | 5:15 PM to 6:15 PM | 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 6.4 | 3,302 | 49% | 6,681 | 39% | 8,424 | 28% | 11,618 |
| ![G](/src/mta_od_data/bullets/G.svg) | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,525 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| ![G](/src/mta_od_data/bullets/G.svg) | Clinton-Washington Avs | Classon Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,288 | 71% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| ![J](/src/mta_od_data/bullets/J.svg) | Myrtle Av | Marcy Av | 8:45 AM to 9:45 AM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,441 | 47% | 7,360 | 37% | 9,280 | 27% | 12,576 |
| ![J](/src/mta_od_data/bullets/J.svg) | Delancey St-Essex St | Marcy Av | 6:00 PM to 7:00 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) | 8.0 | 3,221 | 44% | 7,360 | 35% | 9,280 | 26% | 12,576 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Marcy Av | Delancey St-Essex St | 7:45 AM to 8:45 AM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 2,391 | 43% | 5,520 | 34% | 6,960 | 25% | 9,432 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 6.0 | 1,947 | 35% | 5,520 | 28% | 6,960 | 21% | 9,432 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 484 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 372 | 22% | 1,680 | 18% | 2,100 | 14% | 2,718 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Beach 90 St | Broad Channel | 5:30 AM to 6:30 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 136 | 12% | 1,100 | 5% | 2,900 | 3% | 3,930 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | Broad Channel | Beach 90 St | 4:15 PM to 5:15 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4.0 | 135 | 6% | 2,300 | 5% | 2,900 | 3% | 3,930 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.3 | 19,164 | 63% | 30,183 | 58% | 33,266 | 43% | 45,081 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 23.6 | 17,385 | 57% | 30,347 | 53% | 32,590 | 39% | 44,165 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 18.1 | 16,722 | 66% | 25,345 | 64% | 26,283 | 47% | 35,618 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 18.3 | 14,505 | 57% | 25,602 | 55% | 26,607 | 40% | 36,057 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 16,295 | 70% | 23,200 | 70% | 23,200 | 52% | 31,440 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 17.4 ![L](/src/mta_od_data/bullets/L.svg) | 17.4 | 15,868 | 79% | 20,204 | 79% | 20,204 | 58% | 27,380 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 16,210 | 58% | 27,800 | 57% | 28,600 | 43% | 37,700 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 15,189 | 52% | 29,100 | 51% | 29,700 | 39% | 39,150 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 14,182 | 40% | 35,090 | 40% | 35,090 | 31% | 46,255 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 14,141 | 46% | 30,487 | 44% | 32,388 | 31% | 45,073 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 12,938 | 45% | 28,603 | 43% | 30,390 | 31% | 42,292 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 20.8 | 12,601 | 46% | 27,353 | 43% | 29,329 | 31% | 40,814 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,637 | 55% | 24,800 | 49% | 28,000 | 38% | 36,240 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,684 | 63% | 20,100 | 58% | 22,000 | 44% | 29,000 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,769 | 59% | 21,680 | 51% | 25,200 | 39% | 32,616 |
| Broadway express | Canal St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,711 | 47% | 24,800 | 42% | 28,000 | 32% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,336 | 36% | 28,410 | 33% | 31,250 | 25% | 41,241 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 12,281 | 53% | 23,340 | 45% | 27,100 | 34% | 36,558 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 11,526 | 50% | 23,250 | 43% | 27,050 | 32% | 36,345 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,823 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:45 PM to 5:45 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.4 | 9,622 | 43% | 22,552 | 37% | 26,305 | 27% | 35,591 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 11,737 | 39% | 30,400 | 38% | 30,800 | 29% | 40,600 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,385 | 43% | 23,900 | 41% | 25,300 | 31% | 33,350 |
| 4 Av express | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 11,641 | 50% | 23,240 | 44% | 26,600 | 34% | 34,428 |
| 4 Av express | Atlantic Av | 36 St | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,244 | 51% | 20,120 | 43% | 23,800 | 33% | 30,804 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8.6 ![B](/src/mta_od_data/bullets/B.svg) | 17.6 | 11,422 | 54% | 21,001 | 46% | 25,045 | 34% | 33,688 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 9.4 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 18.4 | 10,911 | 49% | 22,341 | 42% | 26,234 | 31% | 35,289 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 11,407 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 5:45 PM to 6:45 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 10,401 | 59% | 17,600 | 53% | 19,800 | 40% | 26,100 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7.2 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.2 | 10,960 | 48% | 22,845 | 43% | 25,779 | 31% | 34,935 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8.2 ![M](/src/mta_od_data/bullets/M.svg) | 23.2 | 10,118 | 34% | 29,405 | 32% | 31,289 | 24% | 42,402 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,888 | 47% | 23,200 | 47% | 23,200 | 34% | 32,400 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,432 | 43% | 21,750 | 43% | 21,750 | 31% | 30,375 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 12.9 | 10,785 | 68% | 15,965 | 60% | 18,098 | 44% | 24,526 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:00 AM to 9:00 AM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 10,571 | 61% | 17,402 | 55% | 19,224 | 41% | 26,052 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 10,754 | 70% | 15,290 | 68% | 15,730 | 52% | 20,735 |
| Flushing local | 69 St | 74 St-Broadway | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 23.0 | 9,472 | 34% | 27,830 | 34% | 27,830 | 26% | 36,685 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,789 | 47% | 20,900 | 47% | 20,900 | 36% | 27,550 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,724 | 39% | 19,800 | 39% | 19,800 | 30% | 26,100 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 9,670 | 56% | 17,402 | 50% | 19,224 | 37% | 26,052 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 8:15 AM to 9:15 AM | 10.1 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 11.9 | 9,096 | 64% | 14,323 | 54% | 16,713 | 40% | 22,649 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 10.8 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.8 | 9,612 | 61% | 15,787 | 56% | 17,076 | 42% | 23,141 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 8,371 | 52% | 16,200 | 48% | 17,400 | 35% | 23,580 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 25.0 | 9,510 | 36% | 26,500 | 35% | 27,500 | 26% | 36,250 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 22.0 | 7,659 | 34% | 22,700 | 32% | 24,200 | 24% | 31,900 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 9,338 | 38% | 24,900 | 33% | 28,500 | 24% | 38,370 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,940 | 41% | 21,690 | 35% | 25,650 | 26% | 34,533 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 9,254 | 46% | 20,130 | 38% | 24,250 | 28% | 32,721 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 8,728 | 37% | 23,340 | 32% | 27,100 | 24% | 36,558 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,202 | 29% | 31,850 | 27% | 34,050 | 21% | 44,865 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,593 | 25% | 30,130 | 23% | 32,650 | 18% | 43,053 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 10.4 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.4 | 9,017 | 42% | 21,359 | 42% | 21,359 | 32% | 28,155 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,719 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,853 | 54% | 16,500 | 54% | 16,500 | 41% | 21,750 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,600 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Eastern Pkwy express | Nevins St | Borough Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 8,709 | 36% | 23,900 | 34% | 25,300 | 26% | 33,350 |
| Eastern Pkwy express | Atlantic Av | Franklin Av-Medgar Evers College | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 6,618 | 28% | 23,900 | 26% | 25,300 | 20% | 33,350 |
| 8 Av local | 42 St-PABT | 50 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 8,466 | 30% | 27,996 | 29% | 29,626 | 21% | 40,338 |
| 8 Av local | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![C](/src/mta_od_data/bullets/C.svg) | 17.4 | 7,709 | 35% | 21,840 | 31% | 24,511 | 23% | 33,388 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,357 | 41% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,982 | 39% | 17,920 | 33% | 20,880 | 25% | 28,296 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,314 | 40% | 21,000 | 40% | 21,000 | 31% | 27,180 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,007 | 36% | 19,280 | 36% | 19,600 | 28% | 25,368 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,205 | 50% | 16,500 | 50% | 16,500 | 38% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,029 | 43% | 18,700 | 43% | 18,700 | 33% | 24,650 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,201 | 46% | 17,740 | 39% | 21,300 | 29% | 28,458 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,001 | 46% | 17,330 | 37% | 21,350 | 28% | 28,671 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 7,868 | 40% | 19,775 | 35% | 22,475 | 26% | 30,728 |
| Culver local | Bergen St | Carroll St | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,976 | 35% | 17,100 | 29% | 20,300 | 22% | 27,750 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9.2 ![M](/src/mta_od_data/bullets/M.svg) | 19.2 | 7,827 | 36% | 21,475 | 31% | 25,199 | 23% | 34,149 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7.4 ![M](/src/mta_od_data/bullets/M.svg) | 16.4 | 6,601 | 37% | 17,701 | 30% | 21,688 | 22% | 29,391 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 8:15 AM to 9:15 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 7,727 | 32% | 23,900 | 31% | 25,300 | 23% | 33,350 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 7,457 | 37% | 20,100 | 34% | 22,000 | 26% | 29,000 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 10.1 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 11.9 | 7,579 | 53% | 14,323 | 45% | 16,713 | 33% | 22,649 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 13.4 | 7,478 | 43% | 17,197 | 39% | 18,965 | 29% | 25,701 |
| Flushing express | 74 St-Broadway | Junction Blvd | 5:15 PM to 6:15 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 7,525 | 49% | 15,290 | 48% | 15,730 | 36% | 20,735 |
| Flushing express | Junction Blvd | 61 St-Woodside | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 5,215 | 29% | 18,150 | 29% | 18,150 | 22% | 23,925 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,398 | 55% | 13,520 | 48% | 15,400 | 37% | 19,932 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 6,664 | 56% | 11,960 | 48% | 14,000 | 37% | 18,120 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,259 | 54% | 13,520 | 47% | 15,400 | 36% | 19,932 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,395 | 47% | 13,520 | 42% | 15,400 | 32% | 19,932 |
| Lenox Av: Harlem-148 St to 96 St | 110 St-Malcolm X Plaza | 96 St | 8:00 AM to 9:00 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 7,244 | 30% | 23,900 | 29% | 25,300 | 22% | 33,350 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St-Malcolm X Plaza | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,721 | 35% | 16,400 | 31% | 18,700 | 23% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,232 | 41% | 17,800 | 37% | 19,800 | 28% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 7,182 | 47% | 15,200 | 47% | 15,400 | 35% | 20,300 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 6,683 | 53% | 12,600 | 51% | 13,200 | 38% | 17,400 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,597 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,820 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,207 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,862 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| Eastern Pkwy: Franklin Av-Medgar Evers College to President St-Medgar Evers College | President St-Medgar Evers College | Franklin Av-Medgar Evers College | 7:45 AM to 8:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 6,041 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Eastern Pkwy: Franklin Av-Medgar Evers College to President St-Medgar Evers College | Franklin Av-Medgar Evers College | President St-Medgar Evers College | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,283 | 32% | 16,500 | 28% | 18,700 | 21% | 24,650 |
| Nostrand Av | Sterling St | President St-Medgar Evers College | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 5,890 | 31% | 18,800 | 28% | 20,900 | 21% | 27,550 |
| Nostrand Av | President St-Medgar Evers College | Sterling St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 4,757 | 29% | 16,500 | 25% | 18,700 | 19% | 24,650 |
| Brighton express | Church Av | Prospect Park | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,788 | 53% | 10,850 | 44% | 13,050 | 32% | 18,225 |
| Brighton express | Prospect Park | Church Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,789 | 44% | 10,850 | 37% | 13,050 | 26% | 18,225 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,751 | 25% | 23,200 | 25% | 23,200 | 18% | 32,400 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,411 | 22% | 19,900 | 22% | 20,300 | 16% | 28,350 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 5,683 | 40% | 14,100 | 34% | 16,500 | 26% | 21,750 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,342 | 33% | 13,300 | 28% | 15,400 | 21% | 20,300 |
| 4 Av local | Union St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,629 | 45% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| 4 Av local | Atlantic Av | Union St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,394 | 35% | 12,500 | 30% | 14,500 | 22% | 19,650 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:15 PM to 6:15 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) 8 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,531 | 23% | 24,200 | 23% | 24,200 | 17% | 31,900 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,491 | 23% | 24,200 | 23% | 24,200 | 17% | 31,900 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,338 | 33% | 16,200 | 31% | 17,400 | 23% | 23,580 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,859 | 27% | 18,050 | 26% | 18,850 | 19% | 25,545 |
| Brighton local | Parkside Av | Prospect Park | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,251 | 48% | 10,840 | 42% | 12,600 | 32% | 16,308 |
| Brighton local | Prospect Park | Parkside Av | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,765 | 38% | 12,400 | 34% | 14,000 | 26% | 18,120 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,223 | 42% | 12,500 | 36% | 14,500 | 27% | 19,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,498 | 36% | 12,500 | 31% | 14,500 | 23% | 19,650 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,145 | 46% | 11,300 | 43% | 12,100 | 32% | 15,950 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,989 | 35% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,113 | 41% | 12,600 | 39% | 13,200 | 29% | 17,400 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,784 | 38% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:30 AM to 8:30 AM | 9.4 ![D](/src/mta_od_data/bullets/D.svg) | 9.4 | 5,022 | 44% | 11,491 | 38% | 13,184 | 29% | 17,064 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:00 PM to 6:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,500 | 36% | 12,400 | 32% | 14,000 | 25% | 18,120 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Sutphin Blvd-Archer Av-JFK Airport | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,012 | 31% | 16,200 | 29% | 17,400 | 21% | 23,580 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK Airport | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,414 | 27% | 16,200 | 25% | 17,400 | 19% | 23,580 |
| Sea Beach | 8 Av | 59 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,745 | 38% | 12,400 | 34% | 14,000 | 26% | 18,120 |
| Sea Beach | 59 St | 8 Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,302 | 40% | 10,840 | 34% | 12,600 | 26% | 16,308 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,630 | 30% | 15,200 | 30% | 15,400 | 23% | 20,300 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 3,834 | 28% | 13,900 | 27% | 14,300 | 20% | 18,850 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 6.2 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 9.3 | 4,621 | 50% | 9,312 | 39% | 11,741 | 29% | 15,911 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 4:45 PM to 5:45 PM | 6.2 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 9.6 | 4,188 | 44% | 9,568 | 35% | 12,065 | 26% | 16,350 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,494 | 35% | 12,960 | 32% | 13,920 | 24% | 18,864 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,531 | 27% | 12,960 | 25% | 13,920 | 19% | 18,864 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,425 | 27% | 16,500 | 27% | 16,500 | 20% | 21,750 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,735 | 19% | 19,800 | 19% | 19,800 | 14% | 26,100 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,312 | 38% | 11,480 | 34% | 12,760 | 25% | 17,292 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,258 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 4,163 | 33% | 12,540 | 33% | 12,540 | 25% | 16,530 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,665 | 21% | 12,540 | 21% | 12,540 | 16% | 16,530 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,158 | 53% | 7,790 | 24% | 17,050 | 18% | 22,809 |
| Concourse local | 155 St | 145 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,454 | 43% | 8,050 | 34% | 10,150 | 24% | 14,175 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,146 | 36% | 11,480 | 32% | 12,760 | 24% | 17,292 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,489 | 35% | 10,000 | 30% | 11,600 | 22% | 15,720 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,145 | 48% | 8,680 | 40% | 10,440 | 29% | 14,148 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,703 | 50% | 7,360 | 40% | 9,280 | 29% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 8:00 AM to 9:00 AM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 4,116 | 36% | 11,539 | 30% | 13,655 | 22% | 19,070 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 3,853 | 33% | 11,539 | 28% | 13,655 | 20% | 19,070 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 6.2 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.2 | 3,939 | 38% | 10,330 | 33% | 11,859 | 25% | 16,071 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,579 | 28% | 12,960 | 26% | 13,920 | 19% | 18,864 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,565 | 29% | 12,500 | 25% | 14,500 | 18% | 19,650 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,251 | 26% | 12,500 | 22% | 14,500 | 17% | 19,650 |
| Concourse express | Tremont Av | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,556 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| Concourse express | 145 St | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 8.4 ![D](/src/mta_od_data/bullets/D.svg) | 8.4 | 2,751 | 28% | 9,931 | 23% | 11,784 | 18% | 15,252 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,525 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,288 | 71% | 4,600 | 57% | 5,800 | 41% | 8,100 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 6.6 | 3,418 | 50% | 6,853 | 40% | 8,640 | 29% | 11,917 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:30 PM to 6:30 PM | 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 6.4 | 2,850 | 43% | 6,681 | 34% | 8,424 | 25% | 11,618 |
| Pelham local | Brook Av | 3 Av-138 St | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,334 | 83% | 4,000 | 38% | 8,800 | 29% | 11,600 |
| Pelham local | 3 Av-138 St | Brook Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,675 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 2,976 | 32% | 9,200 | 27% | 11,000 | 21% | 14,500 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 5:00 PM to 6:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,350 | 32% | 7,400 | 27% | 8,800 | 20% | 11,600 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:15 AM to 8:15 AM | 11.4 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.4 | 2,939 | 25% | 11,843 | 23% | 12,559 | 18% | 16,555 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,120 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | 8:00 AM to 9:00 AM | 8.8 ![M](/src/mta_od_data/bullets/M.svg) | 8.8 | 2,459 | 29% | 8,385 | 24% | 10,181 | 18% | 13,797 |
| Myrtle Av | Myrtle Av | Central Av | 5:30 PM to 6:30 PM | 7.2 ![M](/src/mta_od_data/bullets/M.svg) | 7.2 | 2,134 | 32% | 6,645 | 25% | 8,379 | 19% | 11,355 |
| Dyre Av | Morris Park | E 180 St | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,356 | 31% | 7,600 | 27% | 8,800 | 20% | 11,600 |
| Dyre Av | E 180 St | Morris Park | 4:30 PM to 5:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,603 | 21% | 7,600 | 18% | 8,800 | 14% | 11,600 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,059 | 9% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8.6 ![B](/src/mta_od_data/bullets/B.svg) | 17.6 | 1,816 | 9% | 21,001 | 7% | 25,045 | 5% | 33,688 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,027 | 37% | 5,425 | 31% | 6,525 | 22% | 9,112 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 1,743 | 38% | 4,600 | 30% | 5,800 | 22% | 8,100 |
| Jamaica: Jamaica Center-Parsons/Archer to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK Airport | 5:15 PM to 6:15 PM | 7.8 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.8 | 1,953 | 15% | 12,630 | 14% | 13,661 | 11% | 18,513 |
| Jamaica: Jamaica Center-Parsons/Archer to 121 St | Sutphin Blvd-Archer Av-JFK Airport | 121 St | 4:15 PM to 5:15 PM | 8.8 ![J](/src/mta_od_data/bullets/J.svg) | 8.8 | 1,935 | 23% | 8,385 | 19% | 10,181 | 14% | 13,797 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 7:00 AM to 8:00 AM | 9.4 ![A](/src/mta_od_data/bullets/A.svg) | 9.4 | 1,763 | 15% | 11,539 | 13% | 13,655 | 9% | 19,070 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,476 | 14% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,704 | 10% | 16,700 | 9% | 18,700 | 7% | 24,650 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,286 | 9% | 14,500 | 8% | 16,500 | 6% | 21,750 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,686 | 47% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,351 | 47% | 2,880 | 24% | 5,600 | 19% | 7,248 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,571 | 8% | 19,900 | 8% | 20,300 | 6% | 27,510 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:15 AM to 9:15 AM | 14.4 ![E](/src/mta_od_data/bullets/E.svg) | 14.4 | 1,470 | 7% | 20,672 | 7% | 20,905 | 5% | 28,330 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,351 | 59% | 2,300 | 47% | 2,900 | 34% | 3,930 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 886 | 39% | 2,300 | 31% | 2,900 | 23% | 3,930 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,071 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 757 | 9% | 8,050 | 7% | 10,150 | 6% | 13,755 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 857 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 837 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 747 | 9% | 8,000 | 8% | 9,800 | 6% | 12,684 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 7.6 ![D](/src/mta_od_data/bullets/D.svg) | 7.6 | 580 | 7% | 8,746 | 5% | 10,616 | 4% | 13,740 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:45 PM to 4:45 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 484 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 372 | 22% | 1,680 | 18% | 2,100 | 14% | 2,718 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 447 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:00 PM to 6:00 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 253 | 3% | 8,050 | 2% | 10,150 | 2% | 13,755 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 3.6 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 6.6 | 218 | 4% | 5,510 | 3% | 6,947 | 2% | 9,595 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 201 | 3% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Jerome Av express | 167 St | Burnside Av | 10:00 AM to 11:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 142 | 6% | 2,500 | 3% | 5,500 | 2% | 7,250 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.3 | 19,164 | 63% | 30,183 | 58% | 33,266 | 43% | 45,081 |
| Canarsie | Bedford Av | 1 Av | 8:00 AM to 9:00 AM | 20.4 ![L](/src/mta_od_data/bullets/L.svg) | 20.4 | 15,506 | 65% | 23,684 | 65% | 23,684 | 48% | 32,096 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,637 | 55% | 24,800 | 49% | 28,000 | 38% | 36,240 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,633 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 11,737 | 39% | 30,400 | 38% | 30,800 | 29% | 40,600 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:00 AM to 9:00 AM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 13.7 | 10,571 | 61% | 17,402 | 55% | 19,224 | 41% | 26,052 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 9,338 | 38% | 24,900 | 33% | 28,500 | 24% | 38,370 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 10.4 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.4 | 9,017 | 42% | 21,359 | 42% | 21,359 | 32% | 28,155 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,357 | 41% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 7,537 | 33% | 22,600 | 31% | 24,200 | 24% | 31,900 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,881 | 42% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,113 | 41% | 12,600 | 39% | 13,200 | 29% | 17,400 |
| Concourse express | 161 St-Yankee Stadium | 145 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,556 | 44% | 8,000 | 36% | 9,800 | 28% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,329 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:45 AM to 8:45 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,083 | 38% | 8,050 | 30% | 10,150 | 22% | 14,175 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,789 | 16% | 17,600 | 16% | 17,600 | 12% | 23,200 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 334.8 | 167,929 | 40% | 416,784 | 40% | 423,607 | 30% | 566,314 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 23.6 | 17,385 | 57% | 30,347 | 53% | 32,590 | 39% | 44,165 |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 14,137 | 72% | 19,720 | 72% | 19,720 | 53% | 26,724 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 20.8 | 12,601 | 46% | 27,353 | 43% | 29,329 | 31% | 40,814 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![M](/src/mta_od_data/bullets/M.svg) | 12.9 | 10,785 | 68% | 15,965 | 60% | 18,098 | 44% | 24,526 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 10,385 | 43% | 23,900 | 41% | 25,300 | 31% | 33,350 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,336 | 36% | 28,410 | 33% | 31,250 | 25% | 41,241 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,940 | 41% | 21,690 | 35% | 25,650 | 26% | 34,533 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,982 | 39% | 17,920 | 33% | 20,880 | 25% | 28,296 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,932 | 43% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 6,719 | 38% | 17,600 | 38% | 17,600 | 29% | 23,200 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,066 | 30% | 20,100 | 28% | 22,000 | 21% | 29,000 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,073 | 52% | 7,790 | 24% | 17,050 | 18% | 22,809 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,784 | 38% | 10,000 | 34% | 11,000 | 26% | 14,500 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,893 | 23% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| Concourse express | 145 St | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 8.4 ![D](/src/mta_od_data/bullets/D.svg) | 8.4 | 2,751 | 28% | 9,931 | 23% | 11,784 | 18% | 15,252 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,363 | 16% | 15,200 | 15% | 15,400 | 12% | 20,300 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 315.7 | 153,127 | 39% | 392,023 | 38% | 399,016 | 29% | 533,062 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.3 | 19,164 | 63% | 30,183 | 58% | 33,266 | 43% | 45,081 |
| Canarsie | Bedford Av | 1 Av | 8:00 AM to 9:00 AM | 20.4 ![L](/src/mta_od_data/bullets/L.svg) | 20.4 | 15,506 | 65% | 23,684 | 65% | 23,684 | 48% | 32,096 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 13,836 | 46% | 30,400 | 45% | 30,800 | 34% | 40,600 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 21.6 | 13,707 | 48% | 28,603 | 45% | 30,390 | 32% | 42,292 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 13,637 | 55% | 24,800 | 49% | 28,000 | 38% | 36,240 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,633 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,823 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,410 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 9,338 | 38% | 24,900 | 33% | 28,500 | 24% | 38,370 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 8,357 | 41% | 20,160 | 36% | 23,200 | 27% | 31,440 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:15 AM to 9:15 AM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 1.6 ![M](/src/mta_od_data/bullets/M.svg) | 12.4 | 8,238 | 53% | 15,555 | 47% | 17,580 | 35% | 23,824 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 7,537 | 33% | 22,600 | 31% | 24,200 | 24% | 31,900 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,259 | 54% | 13,520 | 47% | 15,400 | 36% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,192 | 44% | 16,500 | 38% | 18,700 | 29% | 24,650 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,881 | 42% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,484 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 15.6 | 5,337 | 30% | 17,703 | 25% | 21,690 | 18% | 30,142 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,329 | 27% | 12,500 | 23% | 14,500 | 17% | 19,650 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 376.6 | 198,773 | 42% | 474,307 | 42% | 476,922 | 31% | 637,701 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 23.6 | 17,385 | 57% | 30,347 | 53% | 32,590 | 39% | 44,165 |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 14,137 | 72% | 19,720 | 72% | 19,720 | 53% | 26,724 |
| Lexington Av express | 59 St | 86 St | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 13,408 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,633 | 58% | 21,680 | 50% | 25,200 | 39% | 32,616 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:15 PM to 6:15 PM | 14.4 ![A](/src/mta_od_data/bullets/A.svg) 6.4 ![C](/src/mta_od_data/bullets/C.svg) | 20.8 | 12,601 | 46% | 27,353 | 43% | 29,329 | 31% | 40,814 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,241 | 56% | 20,100 | 51% | 22,000 | 39% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,336 | 36% | 28,410 | 33% | 31,250 | 25% | 41,241 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:45 PM to 5:45 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.4 | 9,622 | 43% | 22,552 | 37% | 26,305 | 27% | 35,591 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,940 | 41% | 21,690 | 35% | 25,650 | 26% | 34,533 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,851 | 48% | 16,500 | 48% | 16,500 | 36% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 13.4 | 7,823 | 45% | 17,197 | 41% | 18,965 | 30% | 25,701 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,283 | 39% | 18,700 | 39% | 18,700 | 30% | 24,650 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 6,982 | 39% | 17,920 | 33% | 20,880 | 25% | 28,296 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 6,932 | 43% | 16,200 | 40% | 17,400 | 29% | 23,580 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,395 | 47% | 13,520 | 42% | 15,400 | 32% | 19,932 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,109 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,066 | 30% | 20,100 | 28% | 22,000 | 21% | 29,000 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,381 | 38% | 14,296 | 30% | 18,026 | 21% | 25,038 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,893 | 23% | 12,500 | 20% | 14,500 | 15% | 19,650 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 354.0 | 183,642 | 41% | 446,446 | 41% | 448,909 | 31% | 600,113 |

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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 3.3 ![F](/src/mta_od_data/bullets/F.svg) | 24.3 | 19,164 | 63% | 30,183 | 58% | 33,266 | 43% | 45,081 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 16,210 | 58% | 27,800 | 57% | 28,600 | 43% | 37,700 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 13,836 | 46% | 30,400 | 45% | 30,800 | 34% | 40,600 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 10.6 ![3](/src/mta_od_data/bullets/3.svg) | 22.6 | 13,346 | 57% | 23,357 | 54% | 24,841 | 41% | 32,745 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 12,687 | 42% | 30,200 | 39% | 32,600 | 30% | 42,900 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 12,684 | 63% | 20,100 | 58% | 22,000 | 44% | 29,000 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,633 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,823 | 54% | 21,780 | 46% | 25,700 | 34% | 34,746 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 11,258 | 45% | 24,800 | 40% | 28,000 | 31% | 36,240 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 9.4 ![D](/src/mta_od_data/bullets/D.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 18.4 | 10,911 | 49% | 22,341 | 42% | 26,234 | 31% | 35,289 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,410 | 45% | 20,900 | 45% | 20,900 | 34% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:15 AM to 9:15 AM | 10.9 ![F](/src/mta_od_data/bullets/F.svg) 1.6 ![M](/src/mta_od_data/bullets/M.svg) | 12.4 | 8,238 | 53% | 15,555 | 47% | 17,580 | 35% | 23,824 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11.2 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.2 | 8,050 | 34% | 23,443 | 30% | 26,714 | 22% | 36,202 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,259 | 54% | 13,520 | 47% | 15,400 | 36% | 19,932 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6.2 ![C](/src/mta_od_data/bullets/C.svg) | 19.2 | 7,175 | 29% | 24,468 | 27% | 26,942 | 20% | 36,706 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,484 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,185 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,091 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| 8 Av express | 14 St | 34 St-Penn Station | 4:30 PM to 5:30 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) | 10.4 | 5,543 | 42% | 13,272 | 37% | 15,105 | 26% | 21,095 |
| Broadway local | 28 St | 34 St-Herald Sq | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,355 | 28% | 18,850 | 23% | 22,850 | 18% | 30,369 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 4:30 PM to 5:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 15.6 | 5,337 | 30% | 17,703 | 25% | 21,690 | 18% | 30,142 |
| **All, in its busiest hour** | | | 8:15 AM to 9:15 AM | | 392.9 | 185,463 | 37% | 497,488 | 37% | 498,272 | 28% | 664,935 |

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
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 5.4 ![M](/src/mta_od_data/bullets/M.svg) 3.1 ![F](/src/mta_od_data/bullets/F.svg) | 23.6 | 17,385 | 57% | 30,347 | 53% | 32,590 | 39% | 44,165 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 15,189 | 52% | 29,100 | 51% | 29,700 | 39% | 39,150 |
| Lexington Av express | 59 St | 86 St | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 13,408 | 48% | 27,800 | 47% | 28,600 | 36% | 37,700 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,769 | 59% | 21,680 | 51% | 25,200 | 39% | 32,616 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 12,657 | 56% | 22,600 | 52% | 24,200 | 40% | 31,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,682 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 8.6 ![B](/src/mta_od_data/bullets/B.svg) | 17.6 | 11,422 | 54% | 21,001 | 46% | 25,045 | 34% | 33,688 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,241 | 56% | 20,100 | 51% | 22,000 | 39% | 29,000 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,336 | 36% | 28,410 | 33% | 31,250 | 25% | 41,241 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,084 | 45% | 22,640 | 40% | 25,520 | 29% | 34,584 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 4:45 PM to 5:45 PM | 10.4 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.4 | 9,622 | 43% | 22,552 | 37% | 26,305 | 27% | 35,591 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,851 | 48% | 16,500 | 48% | 16,500 | 36% | 21,750 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 11.7 ![F](/src/mta_od_data/bullets/F.svg) 1.8 ![M](/src/mta_od_data/bullets/M.svg) | 13.4 | 7,823 | 45% | 17,197 | 41% | 18,965 | 30% | 25,701 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,688 | 35% | 21,750 | 35% | 21,750 | 25% | 30,375 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 7,425 | 34% | 22,000 | 34% | 22,000 | 26% | 29,000 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,283 | 39% | 18,700 | 39% | 18,700 | 30% | 24,650 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,395 | 47% | 13,520 | 42% | 15,400 | 32% | 19,932 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,919 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 6.6 ![C](/src/mta_od_data/bullets/C.svg) | 20.6 | 5,906 | 22% | 26,753 | 20% | 28,940 | 15% | 39,427 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 5,381 | 38% | 14,296 | 30% | 18,026 | 21% | 25,038 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:45 AM to 9:45 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 4,590 | 25% | 18,480 | 20% | 22,800 | 15% | 30,216 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 368.6 | 188,996 | 41% | 466,562 | 40% | 468,108 | 30% | 624,569 |

</details>

<details open>
<summary>The chart by riders</summary>

![Out of Midtown (34 St to 60 St), by track](peak_loads-out-of-midtown.svg)

</details>

<details open>
<summary>The chart by % of capacity</summary>

![Out of Midtown (34 St to 60 St), by track, by % of capacity](peak_loads-out-of-midtown-full.svg)

</details>
