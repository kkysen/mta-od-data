# Peak Loads

Average weekday riders with fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22 (as `raptor assign-range` routes them).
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
an average over the weekdays, so not always whole.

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
- Riders here are an average weekday's of each month and day of the week,
  so days busier than others, and trains late or bunched, aren't in either average.

The capacities:

- **Guideline** is NYCT's loading guideline,
  as in its [Rail Fleet Asset Management Plan](https://bqrail.substack.com/p/nyc-transit-rail-fleet-asset-management)
  and [July 2025's tables](https://www.mta.info/document/179601):
  at the peak, as many riders as AW2 if a route's trains come every 4 minutes or less,
  and fewer the less often they come;
  otherwise about 125% of the seats.
  The peak is 7:00 to 9:30 AM and 4:00 to 6:30 PM,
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

<details open>
<summary>What Each Car Holds</summary>

| Car | Seats | AW2 | AW3 |
| --- | ---: | ---: | ---: |
| A Division | 40 | 110 | 145 |
| R143, R160, or R179 | 42 | 145 | 196 |
| R211 | 30 | 145 | 202 |
| R46, R68, or R68A | 72 | 175 | 226 |

</details>

(0.0%) 0 of the trains' 226,870 runs between two stops a day are on no track in `lines.json5`, as on some reroutes, so on none here.

Produced by `mta-od-data peak-loads --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/peak_loads.md`.

<details>
<summary><h2>Average Load by Route</h2></summary>

<details>
<summary>Table</summary>

| Route | Peak Hour | Routes | Average Rider, % of AW2 | Average Train, % of AW2 | Average Rider, % of Guideline | Average Train, % of Guideline | Average Rider, % of AW3 | Average Train, % of AW3 | Both Ways: Average Rider, % of AW2 | Both Ways: Average Train, % of AW2 |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ![L](/src/mta_od_data/bullets/L.svg) | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 56% | 41% | 57% | 41% | 42% | 30% | 49% | 26% |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:30 PM to 6:30 PM | ![G](/src/mta_od_data/bullets/G.svg) | 53% | 40% | 67% | 51% | 38% | 29% | 51% | 39% |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:45 AM to 8:45 AM | ![E](/src/mta_od_data/bullets/E.svg) | 51% | 37% | 52% | 37% | 38% | 27% | 43% | 26% |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 49% | 36% | 56% | 42% | 38% | 28% | 43% | 30% |
| ![3](/src/mta_od_data/bullets/3.svg) | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) | 44% | 21% | 47% | 23% | 34% | 16% | 42% | 24% |
| ![4](/src/mta_od_data/bullets/4.svg) | 7:30 AM to 8:30 AM | ![4](/src/mta_od_data/bullets/4.svg) | 42% | 31% | 43% | 32% | 32% | 24% | 42% | 31% |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) | 42% | 26% | 45% | 28% | 32% | 19% | 38% | 24% |
| ![5](/src/mta_od_data/bullets/5.svg) | 7:30 AM to 8:30 AM | ![5](/src/mta_od_data/bullets/5.svg) | 42% | 30% | 44% | 31% | 32% | 22% | 43% | 31% |
| ![7](/src/mta_od_data/bullets/7.svg) | 5:15 PM to 6:15 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 41% | 34% | 42% | 35% | 31% | 26% | 35% | 25% |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:15 AM to 9:15 AM | ![W](/src/mta_od_data/bullets/W.svg) | 41% | 26% | 42% | 27% | 32% | 20% | 35% | 18% |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:00 PM to 6:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 41% | 35% | 41% | 35% | 31% | 27% | 34% | 24% |
| ![N](/src/mta_od_data/bullets/N.svg) | 5:15 PM to 6:15 PM | ![N](/src/mta_od_data/bullets/N.svg) | 41% | 30% | 47% | 35% | 31% | 23% | 35% | 25% |
| ![F](/src/mta_od_data/bullets/F.svg) | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) | 39% | 25% | 39% | 25% | 29% | 18% | 37% | 24% |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:15 PM to 6:15 PM | ![1](/src/mta_od_data/bullets/1.svg) | 38% | 31% | 38% | 31% | 29% | 23% | 34% | 25% |
| ![B](/src/mta_od_data/bullets/B.svg) | 7:45 AM to 8:45 AM | ![B](/src/mta_od_data/bullets/B.svg) | 37% | 25% | 44% | 30% | 27% | 18% | 33% | 21% |
| ![6](/src/mta_od_data/bullets/6.svg) | 7:45 AM to 8:45 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 36% | 29% | 37% | 30% | 27% | 22% | 33% | 23% |
| ![C](/src/mta_od_data/bullets/C.svg) | 8:15 AM to 9:15 AM | ![C](/src/mta_od_data/bullets/C.svg) | 35% | 21% | 45% | 27% | 26% | 15% | 30% | 18% |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:15 AM to 9:15 AM | ![M](/src/mta_od_data/bullets/M.svg) | 34% | 21% | 42% | 26% | 25% | 16% | 33% | 19% |
| ![A](/src/mta_od_data/bullets/A.svg) | 5:00 PM to 6:00 PM | ![A](/src/mta_od_data/bullets/A.svg) | 34% | 25% | 35% | 26% | 24% | 18% | 34% | 26% |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:45 AM to 9:45 AM | ![J](/src/mta_od_data/bullets/J.svg) | 33% | 25% | 42% | 32% | 25% | 19% | 27% | 15% |
| ![D](/src/mta_od_data/bullets/D.svg) | 7:45 AM to 8:45 AM | ![D](/src/mta_od_data/bullets/D.svg) | 33% | 23% | 39% | 27% | 26% | 18% | 34% | 23% |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:45 AM to 8:45 AM | ![Z](/src/mta_od_data/bullets/Z.svg) | 32% | 28% | 37% | 33% | 24% | 21% | 32% | 28% |
| ![R](/src/mta_od_data/bullets/R.svg) | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 29% | 18% | 34% | 21% | 22% | 13% | 24% | 16% |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 3:30 PM to 4:30 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 23% | 22% | 29% | 28% | 18% | 17% | 20% | 18% |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4:00 PM to 5:00 PM | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 4% | 3% | 5% | 4% | 3% | 2% | 4% | 3% |
| **All, each in its peak hour** | | | 41% | 28% | 44% | 30% | 31% | 21% | 37% | 24% |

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
| Flushing local | 3:45 PM to 4:45 PM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 66% | 56% | 74% | 62% | 50% | 42% | 50% | 34% |
| 63 St | 8:15 AM to 9:15 AM | ![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 63% | 57% | 66% | 60% | 47% | 43% | 55% | 38% |
| 53 St | 8:00 AM to 9:00 AM | ![E](/src/mta_od_data/bullets/E.svg) ![M](/src/mta_od_data/bullets/M.svg) | 60% | 52% | 63% | 55% | 44% | 38% | 52% | 35% |
| Crosstown | 5:30 PM to 6:30 PM | ![G](/src/mta_od_data/bullets/G.svg) | 60% | 58% | 75% | 73% | 43% | 42% | 58% | 56% |
| Broadway-7 Av express | 8:15 AM to 9:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 59% | 53% | 63% | 56% | 45% | 40% | 53% | 46% |
| Canarsie | 8:00 AM to 9:00 AM | ![L](/src/mta_od_data/bullets/L.svg) | 56% | 41% | 57% | 41% | 42% | 30% | 49% | 26% |
| Flushing express | 5:15 PM to 6:15 PM | ![7X](/src/mta_od_data/bullets/7X.svg) | 56% | 53% | 58% | 55% | 42% | 40% | 56% | 53% |
| Queens Blvd express | 7:15 AM to 8:15 AM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 52% | 43% | 52% | 44% | 38% | 32% | 46% | 33% |
| Queens Blvd, other tracks | 5:15 PM to 6:15 PM | ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) | 51% | 38% | 52% | 39% | 38% | 28% | 43% | 28% |
| Manhattan Bridge | 8:00 AM to 9:00 AM | ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 51% | 44% | 59% | 51% | 39% | 34% | 45% | 31% |
| Lexington Av express | 7:45 AM to 8:45 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 51% | 47% | 52% | 48% | 39% | 36% | 52% | 46% |
| Broadway express | 8:15 AM to 9:15 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 51% | 45% | 59% | 52% | 39% | 35% | 45% | 38% |
| Culver express | 7:00 AM to 8:00 AM | ![FX](/src/mta_od_data/bullets/FX.svg) | 49% | 48% | 62% | 60% | 36% | 35% | 49% | 48% |
| 4 Av express | 7:15 AM to 8:15 AM | ![N](/src/mta_od_data/bullets/N.svg) ![D](/src/mta_od_data/bullets/D.svg) | 48% | 46% | 54% | 52% | 37% | 35% | 43% | 35% |
| 8 Av express | 8:00 AM to 9:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![D](/src/mta_od_data/bullets/D.svg) | 48% | 45% | 57% | 53% | 35% | 33% | 38% | 28% |
| 8 Av, other tracks | 8:15 AM to 9:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) | 47% | 25% | 51% | 28% | 34% | 18% | 38% | 21% |
| Fulton St express | 7:30 AM to 8:30 AM | ![A](/src/mta_od_data/bullets/A.svg) | 47% | 40% | 47% | 40% | 33% | 28% | 42% | 32% |
| SAS Phase 1 | 8:00 AM to 9:00 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![N](/src/mta_od_data/bullets/N.svg) | 47% | 36% | 54% | 41% | 36% | 28% | 42% | 30% |
| 6 Av express | 8:00 AM to 9:00 AM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 46% | 42% | 54% | 50% | 34% | 31% | 41% | 35% |
| 6 Av local | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 45% | 42% | 52% | 49% | 33% | 31% | 38% | 33% |
| 6 Av, other tracks | 5:15 PM to 6:15 PM | ![F](/src/mta_od_data/bullets/F.svg) ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) ![M](/src/mta_od_data/bullets/M.svg) | 44% | 38% | 50% | 44% | 32% | 28% | 39% | 34% |
| Brighton, other tracks | 7:30 AM to 8:30 AM | ![Q](/src/mta_od_data/bullets/Q.svg) ![B](/src/mta_od_data/bullets/B.svg) | 43% | 32% | 50% | 37% | 32% | 24% | 37% | 23% |
| Broadway, other tracks | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 43% | 27% | 45% | 29% | 33% | 20% | 37% | 21% |
| Pelham express | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) | 43% | 41% | 46% | 43% | 32% | 31% | 43% | 41% |
| Broadway-7 Av local | 5:00 PM to 6:00 PM | ![1](/src/mta_od_data/bullets/1.svg) | 42% | 37% | 42% | 38% | 32% | 28% | 38% | 32% |
| Lexington Av local | 8:15 AM to 9:15 AM | ![6](/src/mta_od_data/bullets/6.svg) ![6X](/src/mta_od_data/bullets/6X.svg) | 42% | 31% | 42% | 31% | 32% | 24% | 37% | 26% |
| Eastern Pkwy express | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 41% | 34% | 44% | 36% | 31% | 26% | 36% | 21% |
| 42 St Shuttle | 5:00 PM to 6:00 PM | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 41% | 35% | 41% | 35% | 31% | 27% | 34% | 24% |
| Lexington Av, other tracks | 8:00 AM to 9:00 AM | ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 40% | 34% | 43% | 36% | 31% | 25% | 36% | 28% |
| Astoria | 8:00 AM to 9:00 AM | ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg) | 40% | 31% | 40% | 32% | 31% | 24% | 35% | 18% |
| Eastern Pkwy, other tracks | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 39% | 31% | 45% | 35% | 30% | 24% | 33% | 18% |
| Lenox Av | 8:00 AM to 9:00 AM | ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 39% | 27% | 42% | 29% | 30% | 21% | 34% | 22% |
| Jerome Av local | 7:15 AM to 8:15 AM | ![4](/src/mta_od_data/bullets/4.svg) | 39% | 31% | 39% | 32% | 29% | 24% | 37% | 29% |
| 4 Av local | 7:30 AM to 8:30 AM | ![R](/src/mta_od_data/bullets/R.svg) | 39% | 37% | 46% | 43% | 29% | 27% | 33% | 26% |
| Flushing, other tracks | 8:00 AM to 9:00 AM | ![7](/src/mta_od_data/bullets/7.svg) ![7X](/src/mta_od_data/bullets/7X.svg) | 38% | 33% | 38% | 33% | 29% | 25% | 33% | 22% |
| Pelham, other tracks | 7:15 AM to 8:15 AM | ![6X](/src/mta_od_data/bullets/6X.svg) ![6](/src/mta_od_data/bullets/6.svg) | 38% | 28% | 39% | 29% | 29% | 22% | 34% | 21% |
| Jamaica express | 7:30 AM to 8:30 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 37% | 36% | 42% | 40% | 28% | 26% | 37% | 36% |
| White Plains Rd express | 7:00 AM to 8:00 AM | ![5](/src/mta_od_data/bullets/5.svg) | 37% | 33% | 37% | 33% | 28% | 25% | 37% | 33% |
| Concourse express | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 37% | 36% | 45% | 44% | 29% | 28% | 37% | 36% |
| Eastern Pkwy local | 8:00 AM to 9:00 AM | ![3](/src/mta_od_data/bullets/3.svg) ![2](/src/mta_od_data/bullets/2.svg) | 37% | 31% | 43% | 36% | 28% | 23% | 31% | 17% |
| 4 Av, other tracks | 7:45 AM to 8:45 AM | ![R](/src/mta_od_data/bullets/R.svg) | 36% | 25% | 42% | 29% | 27% | 18% | 31% | 17% |
| White Plains Rd, other tracks | 7:15 AM to 8:15 AM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 36% | 22% | 37% | 23% | 27% | 16% | 33% | 21% |
| Brighton express | 7:30 AM to 8:30 AM | ![B](/src/mta_od_data/bullets/B.svg) | 36% | 32% | 43% | 39% | 26% | 23% | 32% | 24% |
| Fulton St, other tracks | 7:15 AM to 8:15 AM | ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 35% | 26% | 37% | 28% | 25% | 19% | 32% | 20% |
| Jamaica local | 8:00 AM to 9:00 AM | ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 35% | 32% | 43% | 40% | 26% | 24% | 29% | 17% |
| West End | 7:15 AM to 8:15 AM | ![D](/src/mta_od_data/bullets/D.svg) | 34% | 27% | 39% | 30% | 27% | 20% | 30% | 19% |
| Pelham local | 5:15 AM to 6:15 AM | ![6](/src/mta_od_data/bullets/6.svg) | 34% | 31% | 74% | 68% | 25% | 24% | 30% | 24% |
| Broadway-7 Av, other tracks | 7:30 AM to 8:30 AM | ![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) | 32% | 26% | 33% | 26% | 25% | 19% | 31% | 24% |
| Jamaica, other tracks | 7:15 AM to 8:15 AM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) ![M](/src/mta_od_data/bullets/M.svg) | 32% | 28% | 39% | 34% | 24% | 20% | 29% | 23% |
| White Plains Rd local | 3:30 PM to 4:30 PM | ![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg) | 32% | 30% | 38% | 36% | 25% | 23% | 26% | 19% |
| Culver local | 8:00 AM to 9:00 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 32% | 23% | 36% | 26% | 23% | 17% | 26% | 14% |
| Nostrand Av | 7:15 AM to 8:15 AM | ![5](/src/mta_od_data/bullets/5.svg) ![2](/src/mta_od_data/bullets/2.svg) | 31% | 23% | 36% | 27% | 24% | 18% | 27% | 15% |
| Fulton St local | 8:00 AM to 9:00 AM | ![C](/src/mta_od_data/bullets/C.svg) | 30% | 20% | 37% | 25% | 21% | 14% | 25% | 14% |
| 8 Av local | 5:30 PM to 6:30 PM | ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![B](/src/mta_od_data/bullets/B.svg) | 29% | 23% | 35% | 27% | 21% | 17% | 27% | 20% |
| Sea Beach | 7:30 AM to 8:30 AM | ![N](/src/mta_od_data/bullets/N.svg) | 28% | 20% | 32% | 23% | 22% | 16% | 25% | 16% |
| Brighton local | 7:15 AM to 8:15 AM | ![Q](/src/mta_od_data/bullets/Q.svg) | 28% | 23% | 33% | 26% | 22% | 18% | 24% | 19% |
| Dyre Av | 7:15 AM to 8:15 AM | ![5](/src/mta_od_data/bullets/5.svg) | 25% | 19% | 29% | 23% | 19% | 15% | 22% | 15% |
| Myrtle Av | 7:30 AM to 8:30 AM | ![M](/src/mta_od_data/bullets/M.svg) | 24% | 19% | 30% | 24% | 18% | 14% | 21% | 13% |
| Concourse local | 3:15 PM to 4:15 PM | ![D](/src/mta_od_data/bullets/D.svg) ![B](/src/mta_od_data/bullets/B.svg) | 24% | 17% | 50% | 36% | 18% | 13% | 20% | 14% |
| Broadway local | 8:15 AM to 9:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg) ![N](/src/mta_od_data/bullets/N.svg) | 23% | 16% | 25% | 18% | 18% | 12% | 20% | 13% |
| Franklin Av Shuttle | 3:30 PM to 4:30 PM | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 23% | 22% | 29% | 28% | 18% | 17% | 20% | 18% |
| Queens Blvd local | 7:15 AM to 8:15 AM | ![R](/src/mta_od_data/bullets/R.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) | 22% | 18% | 25% | 20% | 16% | 13% | 19% | 14% |
| Nassau St | 5:00 PM to 6:00 PM | ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 22% | 18% | 24% | 20% | 16% | 14% | 19% | 15% |
| Culver, other tracks | 7:30 AM to 8:30 AM | ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) | 18% | 11% | 22% | 14% | 13% | 8% | 18% | 10% |
| Rockaway | 7:00 AM to 8:00 AM | ![A](/src/mta_od_data/bullets/A.svg) ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 13% | 9% | 15% | 11% | 9% | 6% | 11% | 8% |
| Concourse, other tracks | 7:00 AM to 8:00 AM | ![D](/src/mta_od_data/bullets/D.svg) | 9% | 9% | 11% | 10% | 7% | 7% | 8% | 6% |
| Jerome Av express | 10:00 AM to 11:00 AM | ![4](/src/mta_od_data/bullets/4.svg) | 3% | 3% | 7% | 6% | 2% | 2% | 3% | 3% |
| **All, each in its peak hour** | | | 43% | 32% | 47% | 36% | 32% | 24% | 38% | 25% |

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
<summary><h2>By Route</h2></summary>

<details>
<summary>Table</summary>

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
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Concourse express | 145 St | Tremont Av | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,818 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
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
| 53 St | Court Sq-23 St | Lexington Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 19,217 | 67% | 28,580 | 63% | 30,740 | 46% | 41,658 |
| Canarsie | 3 Av | 14 St-Union Sq | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 18,466 | 80% | 23,200 | 80% | 23,200 | 59% | 31,440 |
| Canarsie | 1 Av | 3 Av | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 17,927 | 77% | 23,200 | 77% | 23,200 | 57% | 31,440 |
| Lexington Av express | 14 St-Union Sq | Grand Central-42 St | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 17,835 | 64% | 27,800 | 62% | 28,600 | 47% | 37,700 |
| 53 St | Queens Plaza | Court Sq-23 St | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 24.0 | 17,452 | 57% | 30,430 | 54% | 32,190 | 40% | 43,623 |
| Canarsie | Bedford Av | 1 Av | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 17,276 | 74% | 23,200 | 74% | 23,200 | 55% | 31,440 |
| 53 St | Lexington Av/53 St | Court Sq-23 St | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 22.0 | 17,248 | 61% | 28,190 | 58% | 29,870 | 43% | 40,479 |
| Canarsie | 3 Av | 1 Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 16,871 | 86% | 19,720 | 86% | 19,720 | 63% | 26,724 |
| Lexington Av express | Grand Central-42 St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 16,802 | 58% | 29,100 | 57% | 29,700 | 43% | 39,150 |
| Canarsie | 14 St-Union Sq | 3 Av | 5:30 PM to 6:30 PM | 18 ![L](/src/mta_od_data/bullets/L.svg) | 18.0 | 16,790 | 80% | 20,880 | 80% | 20,880 | 59% | 28,296 |
| 53 St | Court Sq-23 St | Queens Plaza | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 16,570 | 57% | 29,110 | 53% | 31,030 | 39% | 42,051 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Queens Plaza | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 16,206 | 75% | 21,750 | 75% | 21,750 | 55% | 29,475 |
| Lexington Av express | 125 St | 86 St | 7:15 AM to 8:15 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 27.0 | 15,741 | 54% | 29,100 | 53% | 29,700 | 40% | 39,150 |
| Lexington Av express | Grand Central-42 St | 59 St | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 15,602 | 56% | 27,800 | 55% | 28,600 | 41% | 37,700 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 40 St-Lowery St | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 15,510 | 44% | 35,090 | 44% | 35,090 | 34% | 46,255 |
| Canarsie | 1 Av | Bedford Av | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 15,462 | 78% | 19,720 | 78% | 19,720 | 58% | 26,724 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 33 St-Rawson St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 15,364 | 47% | 32,670 | 47% | 32,670 | 36% | 43,065 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Hoyt-Schermerhorn Sts | Jay St-MetroTech | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 15,258 | 50% | 30,487 | 47% | 32,388 | 34% | 45,073 |
| Queens Blvd express | Forest Hills-71 Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 15,090 | 35% | 43,500 | 35% | 43,500 | 26% | 58,950 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Fulton St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 15,042 | 52% | 29,037 | 49% | 30,938 | 35% | 43,048 |
| Lexington Av express | 86 St | 59 St | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 14 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 15,034 | 49% | 30,400 | 49% | 30,800 | 37% | 40,600 |
| Lexington Av express | 59 St | 86 St | 5:15 PM to 6:15 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 26.0 | 15,023 | 54% | 27,800 | 53% | 28,600 | 40% | 37,700 |
| Manhattan Bridge: Canal St to DeKalb Av | DeKalb Av / Atlantic Av | Canal St | 8:00 AM to 9:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 14,786 | 60% | 24,800 | 53% | 28,000 | 41% | 36,240 |
| 8 Av: Chambers St to Jay St-MetroTech | Jay St-MetroTech | High St | 8:15 AM to 9:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 14,665 | 51% | 29,037 | 47% | 30,938 | 34% | 43,048 |
| Broadway-7 Av express | 72 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 14,543 | 61% | 23,900 | 57% | 25,300 | 44% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | Queensboro Plaza | 7:15 AM to 8:15 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 27.0 | 14,403 | 44% | 32,670 | 44% | 32,670 | 33% | 43,065 |
| Lexington Av express | Brooklyn Bridge-City Hall | 14 St-Union Sq | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,367 | 52% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Canarsie | Lorimer St | Bedford Av | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 14,323 | 62% | 23,200 | 62% | 23,200 | 46% | 31,440 |
| Lexington Av express | 59 St | Grand Central-42 St | 7:30 AM to 8:30 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) 12 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 14,180 | 51% | 27,800 | 50% | 28,600 | 38% | 37,700 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 61 St-Woodside | 52 St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,072 | 43% | 32,670 | 43% | 32,670 | 33% | 43,065 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 46 St-Bliss St | 7:15 AM to 8:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 14,072 | 43% | 32,670 | 43% | 32,670 | 33% | 43,065 |
| 53 St | Lexington Av/53 St | 5 Av/53 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 14,056 | 49% | 28,580 | 46% | 30,740 | 34% | 41,658 |
| Queens Blvd express | Jackson Hts-Roosevelt Av | Forest Hills-71 Av | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 15 ![F](/src/mta_od_data/bullets/F.svg) | 30.0 | 13,985 | 32% | 43,500 | 32% | 43,500 | 24% | 58,950 |
| Broadway-7 Av express | 34 St-Penn Station | 14 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 13,843 | 61% | 22,600 | 57% | 24,200 | 43% | 31,900 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Grand Central-42 St | 8:15 AM to 9:15 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 13,817 | 44% | 31,460 | 44% | 31,460 | 33% | 41,470 |
| 53 St | 5 Av/53 St | Lexington Av/53 St | 4:45 PM to 5:45 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 13,762 | 47% | 29,110 | 44% | 31,030 | 33% | 42,051 |
| Broadway-7 Av express | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 13,657 | 57% | 23,900 | 54% | 25,300 | 41% | 33,350 |
| Fulton St: Jay St-MetroTech to Hoyt-Schermerhorn Sts | Jay St-MetroTech | Hoyt-Schermerhorn Sts | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,546 | 47% | 29,037 | 44% | 30,938 | 31% | 43,048 |
| Broadway express | 14 St-Union Sq | Canal St | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 13,468 | 58% | 23,240 | 51% | 26,600 | 39% | 34,428 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Queensboro Plaza / Queens Plaza | Lexington Av/59 St | 8:15 AM to 9:15 AM | 8 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 13,447 | 45% | 30,200 | 41% | 32,600 | 31% | 42,900 |
| Manhattan Bridge: Canal St to DeKalb Av | Canal St | DeKalb Av / Atlantic Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,436 | 62% | 21,680 | 53% | 25,200 | 41% | 32,616 |
| Queens Blvd express | Queens Plaza | Jackson Hts-Roosevelt Av | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 13,427 | 62% | 21,750 | 62% | 21,750 | 46% | 29,475 |
| Broadway-7 Av express | 14 St | 34 St-Penn Station | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 13,421 | 67% | 20,100 | 61% | 22,000 | 46% | 29,000 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 19.0 | 13,382 | 57% | 23,340 | 49% | 27,100 | 37% | 36,558 |
| Lexington Av express | 14 St-Union Sq | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 13,378 | 48% | 27,800 | 47% | 28,600 | 35% | 37,700 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | High St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 13,268 | 46% | 29,037 | 43% | 30,938 | 31% | 43,048 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | Roosevelt Island | 5:15 PM to 6:15 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 13,236 | 67% | 19,900 | 65% | 20,300 | 48% | 27,510 |
| Broadway express | 34 St-Herald Sq | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 13,226 | 61% | 21,680 | 52% | 25,200 | 41% | 32,616 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | 21 St-Queensbridge | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 13,009 | 60% | 21,750 | 60% | 21,750 | 44% | 29,475 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | Vernon Blvd-Jackson Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,948 | 41% | 31,460 | 41% | 31,460 | 31% | 41,470 |
| 8 Av: Chambers St to Jay St-MetroTech | High St | Jay St-MetroTech | 5:00 PM to 6:00 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 12,830 | 44% | 29,446 | 41% | 31,076 | 30% | 43,263 |
| 63 St: 21 St-Queensbridge to 57 St | Roosevelt Island | Lexington Av/63 St | 8:00 AM to 9:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,813 | 59% | 21,750 | 59% | 21,750 | 43% | 29,475 |
| Broadway express | Canal St | 14 St-Union Sq | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,806 | 52% | 24,800 | 46% | 28,000 | 35% | 36,240 |
| 8 Av express | 125 St | 59 St-Columbus Circle | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,740 | 58% | 21,780 | 50% | 25,700 | 37% | 34,746 |
| Brighton: DeKalb Av to Prospect Park | Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 12,690 | 59% | 21,690 | 49% | 25,650 | 37% | 34,533 |
| Lexington Av express | 86 St | 125 St | 4:45 PM to 5:45 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) 10 ![4](/src/mta_od_data/bullets/4.svg) | 24.0 | 12,678 | 50% | 25,200 | 48% | 26,400 | 36% | 34,800 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | 33 St-Rawson St | 5:00 PM to 6:00 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 12 ![7](/src/mta_od_data/bullets/7.svg) | 25.0 | 12,669 | 42% | 30,250 | 42% | 30,250 | 32% | 39,875 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 138 St-Grand Concourse | 125 St | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 28.0 | 12,659 | 42% | 30,400 | 41% | 30,800 | 31% | 40,600 |
| Broadway-7 Av express | 34 St-Penn Station | Times Sq-42 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 12,632 | 67% | 18,800 | 60% | 20,900 | 46% | 27,550 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Brooklyn Bridge-City Hall | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 12,596 | 53% | 23,900 | 50% | 25,300 | 38% | 33,350 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 33 St-Rawson St | 40 St-Lowery St | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 12,587 | 40% | 31,460 | 40% | 31,460 | 30% | 41,470 |
| 4 Av express | 36 St | Atlantic Av | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) 9 ![N](/src/mta_od_data/bullets/N.svg) | 19.0 | 12,584 | 54% | 23,240 | 47% | 26,600 | 37% | 34,428 |
| 63 St: 21 St-Queensbridge to 57 St | 21 St-Queensbridge | Roosevelt Island | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 12,576 | 63% | 19,900 | 62% | 20,300 | 46% | 27,510 |
| Canarsie | Bedford Av | Lorimer St | 5:15 PM to 6:15 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 12,471 | 63% | 19,720 | 63% | 19,720 | 47% | 26,724 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | 7 Av | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 12,432 | 53% | 23,250 | 46% | 27,050 | 34% | 36,345 |
| Broadway express | 14 St-Union Sq | 34 St-Herald Sq | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 20.0 | 12,417 | 50% | 24,800 | 44% | 28,000 | 34% | 36,240 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 40 St-Lowery St | 46 St-Bliss St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 12,294 | 42% | 29,040 | 42% | 29,040 | 32% | 38,280 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Queensboro Plaza | Court Sq | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 12,252 | 36% | 33,880 | 36% | 33,880 | 27% | 44,660 |
| Brighton: DeKalb Av to Prospect Park | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 8 ![B](/src/mta_od_data/bullets/B.svg) | 17.0 | 12,238 | 61% | 20,040 | 51% | 24,200 | 38% | 32,508 |
| Canarsie | Graham Av | Lorimer St | 8:00 AM to 9:00 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 12,138 | 55% | 22,040 | 55% | 22,040 | 41% | 29,868 |
| Broadway-7 Av express | 14 St | Chambers St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 12,121 | 54% | 22,600 | 50% | 24,200 | 38% | 31,900 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 12,115 | 56% | 21,750 | 56% | 21,750 | 41% | 29,475 |
| 6 Av express | 34 St-Herald Sq | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 12,012 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av express | W 4 St-Wash Sq | 34 St-Herald Sq | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,971 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| 6 Av express | 42 St-Bryant Pk | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 11,954 | 55% | 21,690 | 47% | 25,650 | 35% | 34,533 |
| Brighton: DeKalb Av to Prospect Park | DeKalb Av | Atlantic Av | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 11,912 | 55% | 21,690 | 46% | 25,650 | 34% | 34,533 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Grand Central-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,860 | 38% | 31,460 | 38% | 31,460 | 29% | 41,470 |
| 6 Av local | W 4 St-Wash Sq | Broadway-Lafayette St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 11,846 | 52% | 22,640 | 46% | 25,520 | 34% | 34,584 |
| Broadway-7 Av express | Times Sq-42 St | 72 St | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,711 | 58% | 20,100 | 53% | 22,000 | 40% | 29,000 |
| Fulton St express | Nostrand Av | Hoyt-Schermerhorn Sts | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 11,702 | 50% | 23,200 | 50% | 23,200 | 36% | 32,400 |
| Flushing local | 82 St-Jackson Hts | 74 St-Broadway | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 11,629 | 76% | 15,290 | 74% | 15,730 | 56% | 20,735 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Vernon Blvd-Jackson Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 11,596 | 34% | 33,880 | 34% | 33,880 | 26% | 44,660 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Hunters Point Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 11,584 | 34% | 33,880 | 34% | 33,880 | 26% | 44,660 |
| 6 Av express | 34 St-Herald Sq | 42 St-Bryant Pk | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 11,574 | 50% | 23,340 | 43% | 27,100 | 32% | 36,558 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Court Sq | Queensboro Plaza | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,538 | 37% | 31,460 | 37% | 31,460 | 28% | 41,470 |
| Broadway-7 Av express | 96 St | 72 St | 8:00 AM to 9:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 22.0 | 11,521 | 51% | 22,600 | 48% | 24,200 | 36% | 31,900 |
| Canarsie | Grand St | Graham Av | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 11,495 | 50% | 23,200 | 50% | 23,200 | 37% | 31,440 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 52 St | 61 St-Woodside | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 12 ![7X](/src/mta_od_data/bullets/7X.svg) | 24.0 | 11,457 | 39% | 29,040 | 39% | 29,040 | 30% | 38,280 |
| Lexington Av: 138 St-Grand Concourse to 125 St | 125 St | 138 St-Grand Concourse | 4:45 PM to 5:45 PM | 12 ![5](/src/mta_od_data/bullets/5.svg) 11 ![4](/src/mta_od_data/bullets/4.svg) | 23.0 | 11,387 | 48% | 23,900 | 45% | 25,300 | 34% | 33,350 |
| Queens Blvd: Jackson Hts-Roosevelt Av to 21 St-Queensbridge | Jackson Hts-Roosevelt Av / 36 St | 21 St-Queensbridge | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 11,266 | 52% | 21,750 | 52% | 21,750 | 38% | 29,475 |
| Broadway-7 Av express | Chambers St | 14 St | 5:00 PM to 6:00 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 11,264 | 56% | 20,100 | 51% | 22,000 | 39% | 29,000 |
| 8 Av: Chambers St to Jay St-MetroTech | Fulton St | Chambers St | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 23.0 | 11,206 | 37% | 30,487 | 35% | 32,388 | 25% | 45,073 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Vernon Blvd-Jackson Av | Hunters Point Av | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,205 | 36% | 31,460 | 36% | 31,460 | 27% | 41,470 |
| Canarsie | Montrose Av | Grand St | 7:45 AM to 8:45 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 11,148 | 48% | 23,200 | 48% | 23,200 | 35% | 31,440 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Brooklyn Bridge-City Hall | Fulton St | 8:15 AM to 9:15 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 13 ![5](/src/mta_od_data/bullets/5.svg) | 26.0 | 11,141 | 40% | 27,800 | 39% | 28,600 | 30% | 37,700 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Hunters Point Av | Court Sq | 5:15 PM to 6:15 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 11,134 | 35% | 31,460 | 35% | 31,460 | 27% | 41,470 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 46 St-Bliss St | 52 St | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 23.0 | 11,131 | 40% | 27,830 | 40% | 27,830 | 30% | 36,685 |
| 53 St | 7 Av | 5 Av/53 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 10,995 | 51% | 21,750 | 51% | 21,750 | 37% | 29,475 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Grand Central-42 St | 5 Av | 8:00 AM to 9:00 AM | 14 ![7](/src/mta_od_data/bullets/7.svg) 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 28.0 | 10,910 | 32% | 33,880 | 32% | 33,880 | 24% | 44,660 |
| 6 Av local | 42 St-Bryant Pk | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,877 | 50% | 21,710 | 43% | 25,230 | 32% | 34,191 |
| 6 Av local | 34 St-Herald Sq | 23 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,743 | 47% | 22,640 | 42% | 25,520 | 31% | 34,584 |
| Broadway: Queensboro Plaza to Lexington Av/59 St | Lexington Av/59 St | Queensboro Plaza / Queens Plaza | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 22.0 | 10,736 | 38% | 28,410 | 34% | 31,250 | 26% | 41,241 |
| 8 Av: Chambers St to Jay St-MetroTech | Chambers St | Fulton St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 10,721 | 38% | 27,996 | 36% | 29,626 | 26% | 41,238 |
| 4 Av express | Atlantic Av | 36 St | 5:30 PM to 6:30 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,713 | 53% | 20,120 | 45% | 23,800 | 35% | 30,804 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Broadway-Lafayette St | 2 Av | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 10,699 | 66% | 16,200 | 61% | 17,400 | 45% | 23,580 |
| Flushing local | 90 St-Elmhurst Av | 82 St-Jackson Hts | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 10,688 | 70% | 15,290 | 68% | 15,730 | 52% | 20,735 |
| Lexington Av local | 51 St | Grand Central-42 St | 8:15 AM to 9:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 10,676 | 51% | 20,900 | 51% | 20,900 | 39% | 27,550 |
| Lexington Av local | 77 St | 68 St-Hunter College | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 10,659 | 48% | 22,000 | 48% | 22,000 | 37% | 29,000 |
| 6 Av express | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 10,625 | 49% | 21,690 | 41% | 25,650 | 31% | 34,533 |
| 6 Av local | 23 St | 14 St | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,562 | 47% | 22,640 | 41% | 25,520 | 31% | 34,584 |
| Brighton: DeKalb Av to Prospect Park | 7 Av | Prospect Park | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 10,552 | 49% | 21,690 | 41% | 25,650 | 31% | 34,533 |
| Canarsie | Lorimer St | Graham Av | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 10,524 | 57% | 18,560 | 57% | 18,560 | 42% | 25,152 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 3 Av-149 St | 149 St-Hostos | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 25.0 | 10,377 | 39% | 26,500 | 38% | 27,500 | 29% | 36,250 |
| Lexington Av local | 68 St-Hunter College | 59 St | 8:15 AM to 9:15 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 10,303 | 49% | 20,900 | 49% | 20,900 | 37% | 27,550 |
| Flushing local | 61 St-Woodside | 69 St | 5:00 PM to 6:00 PM | 12 ![7X](/src/mta_od_data/bullets/7X.svg) 11 ![7](/src/mta_od_data/bullets/7.svg) | 23.0 | 10,222 | 37% | 27,830 | 37% | 27,830 | 28% | 36,685 |
| Canarsie | Morgan Av | Montrose Av | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 10,208 | 44% | 23,200 | 44% | 23,200 | 32% | 31,440 |
| Flushing local | 69 St | 74 St-Broadway | 5:00 PM to 6:00 PM | 12 ![7](/src/mta_od_data/bullets/7.svg) 11 ![7X](/src/mta_od_data/bullets/7X.svg) | 23.0 | 10,208 | 37% | 27,830 | 37% | 27,830 | 28% | 36,685 |
| Fulton St express | Utica Av | Nostrand Av | 7:30 AM to 8:30 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 10,187 | 44% | 23,200 | 44% | 23,200 | 31% | 32,400 |
| 8 Av express | 59 St-Columbus Circle | 125 St | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 17.0 | 10,181 | 51% | 20,130 | 42% | 24,250 | 31% | 32,721 |
| 63 St: 21 St-Queensbridge to 57 St | Lexington Av/63 St | 57 St | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 10,161 | 51% | 19,900 | 50% | 20,300 | 37% | 27,510 |
| 6 Av local | 14 St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 19.0 | 10,150 | 45% | 22,640 | 40% | 25,520 | 29% | 34,584 |
| Manhattan Bridge: Grand St to DeKalb Av | DeKalb Av / Atlantic Av | Grand St | 7:45 AM to 8:45 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 10 ![D](/src/mta_od_data/bullets/D.svg) | 20.0 | 10,085 | 41% | 24,900 | 35% | 28,500 | 26% | 38,370 |
| Canarsie | Jefferson St | Morgan Av | 7:45 AM to 8:45 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 9,991 | 43% | 23,200 | 43% | 23,200 | 32% | 31,440 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 5 Av | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 9,848 | 31% | 31,460 | 31% | 31,460 | 24% | 41,470 |
| 6 Av local | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 9,813 | 34% | 29,110 | 32% | 31,030 | 23% | 42,051 |
| Fulton St express | Hoyt-Schermerhorn Sts | Nostrand Av | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 9,808 | 45% | 21,750 | 45% | 21,750 | 32% | 30,375 |
| 6 Av express | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,774 | 45% | 21,690 | 38% | 25,650 | 28% | 34,533 |
| 6 Av express | W 4 St-Wash Sq | Broadway-Lafayette St | 5:00 PM to 6:00 PM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,748 | 42% | 23,340 | 36% | 27,100 | 27% | 36,558 |
| Broadway local | Lexington Av/59 St | 5 Av/59 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 9,734 | 31% | 31,850 | 29% | 34,050 | 22% | 44,865 |
| 53 St | 5 Av/53 St | 7 Av | 7:45 AM to 8:45 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 9,702 | 45% | 21,750 | 45% | 21,750 | 33% | 29,475 |
| Pelham: 3 Av-138 St to 125 St | 3 Av-138 St | 125 St | 7:15 AM to 8:15 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 9,696 | 46% | 20,900 | 46% | 20,900 | 35% | 27,550 |
| 63 St: 21 St-Queensbridge to 57 St | 57 St | Lexington Av/63 St | 5:15 PM to 6:15 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,682 | 45% | 21,750 | 45% | 21,750 | 33% | 29,475 |
| Lexington Av local | 86 St | 77 St | 8:00 AM to 9:00 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 10 ![6X](/src/mta_od_data/bullets/6X.svg) | 20.0 | 9,643 | 44% | 22,000 | 44% | 22,000 | 33% | 29,000 |
| Canarsie | Graham Av | Grand St | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 9,631 | 49% | 19,720 | 49% | 19,720 | 36% | 26,724 |
| Broadway-7 Av express | 72 St | 96 St | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 9,601 | 48% | 20,100 | 44% | 22,000 | 33% | 29,000 |
| Lexington Av local | 59 St | 51 St | 8:15 AM to 9:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 18.0 | 9,572 | 48% | 19,800 | 48% | 19,800 | 37% | 26,100 |
| Eastern Pkwy express | Nevins St | Borough Hall | 8:00 AM to 9:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 9,442 | 40% | 23,900 | 37% | 25,300 | 28% | 33,350 |
| 6 Av: Broadway-Lafayette St to Grand St | Grand St | Broadway-Lafayette St | 8:00 AM to 9:00 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 19.0 | 9,403 | 40% | 23,340 | 35% | 27,100 | 26% | 36,558 |
| 6 Av: Broadway-Lafayette St to Grand St | Broadway-Lafayette St | Grand St | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,387 | 43% | 21,690 | 37% | 25,650 | 27% | 34,533 |
| 6 Av local | 47-50 Sts-Rockefeller Ctr | 42 St-Bryant Pk | 8:15 AM to 9:15 AM | 14 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 23.0 | 9,375 | 33% | 28,580 | 30% | 30,740 | 23% | 41,658 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 9,324 | 58% | 16,200 | 54% | 17,400 | 40% | 23,580 |
| Canarsie | Grand St | Montrose Av | 5:00 PM to 6:00 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 9,271 | 50% | 18,560 | 50% | 18,560 | 37% | 25,152 |
| 8 Av local | 42 St-PABT | 50 St | 5:00 PM to 6:00 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 9,265 | 33% | 27,996 | 31% | 29,626 | 23% | 40,338 |
| Eastern Pkwy express | Franklin Av-Medgar Evers College | Atlantic Av | 7:15 AM to 8:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 21.0 | 9,252 | 43% | 21,400 | 40% | 23,100 | 30% | 30,450 |
| Manhattan Bridge: Grand St to DeKalb Av | Grand St | DeKalb Av / Atlantic Av | 5:00 PM to 6:00 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 9,207 | 42% | 21,690 | 36% | 25,650 | 27% | 34,533 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 57 St | 47-50 Sts-Rockefeller Ctr | 8:30 AM to 9:30 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 9,204 | 51% | 18,050 | 49% | 18,850 | 36% | 25,545 |
| Canarsie | DeKalb Av | Jefferson St | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 9,183 | 40% | 23,200 | 40% | 23,200 | 29% | 31,440 |
| 6 Av local | 34 St-Herald Sq | 42 St-Bryant Pk | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 9,180 | 37% | 24,880 | 33% | 27,840 | 24% | 37,728 |
| Lexington Av local | Grand Central-42 St | 33 St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 9,135 | 44% | 20,900 | 44% | 20,900 | 33% | 27,550 |
| 6 Av: 57 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 57 St | 5:00 PM to 6:00 PM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 9,119 | 42% | 21,750 | 42% | 21,750 | 31% | 29,475 |
| Eastern Pkwy express | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 9,117 | 40% | 22,600 | 38% | 24,200 | 29% | 31,900 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Fulton St | 8:00 AM to 9:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 24.0 | 9,114 | 36% | 25,200 | 35% | 26,400 | 26% | 34,800 |
| Jamaica: Marcy Av to Delancey St-Essex St | Marcy Av | Delancey St-Essex St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 20.0 | 9,095 | 45% | 20,160 | 39% | 23,200 | 29% | 31,440 |
| Broadway-7 Av local | 50 St | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 9,074 | 55% | 16,500 | 55% | 16,500 | 42% | 21,750 |
| Flushing local | 74 St-Broadway | 82 St-Jackson Hts | 3:15 PM to 4:15 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 9,050 | 206% | 4,400 | 93% | 9,680 | 71% | 12,760 |
| 6 Av local | Broadway-Lafayette St | W 4 St-Wash Sq | 8:15 AM to 9:15 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 21.0 | 9,005 | 36% | 24,880 | 32% | 27,840 | 24% | 37,728 |
| Astoria | 39 Av-Dutch Kills | Queensboro Plaza | 8:00 AM to 9:00 AM | 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 15.0 | 8,993 | 43% | 21,000 | 43% | 21,000 | 33% | 27,180 |
| 6 Av express | 42 St-Bryant Pk | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) 8 ![D](/src/mta_od_data/bullets/D.svg) | 18.0 | 8,948 | 41% | 21,780 | 35% | 25,700 | 26% | 34,746 |
| 8 Av express | 34 St-Penn Station | 14 St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,877 | 41% | 21,750 | 41% | 21,750 | 29% | 30,375 |
| Fulton St express | Nostrand Av | Utica Av | 5:30 PM to 6:30 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,849 | 41% | 21,750 | 41% | 21,750 | 29% | 30,375 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | 96 St | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 8,824 | 47% | 18,700 | 47% | 18,700 | 36% | 24,650 |
| Canarsie | Montrose Av | Morgan Av | 5:00 PM to 6:00 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 8,758 | 47% | 18,560 | 47% | 18,560 | 35% | 25,152 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | 2 Av | Delancey St-Essex St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 8,722 | 61% | 14,350 | 55% | 15,950 | 40% | 21,615 |
| Broadway local | Times Sq-42 St | 34 St-Herald Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 8,718 | 29% | 30,130 | 27% | 32,650 | 20% | 43,053 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 47-50 Sts-Rockefeller Ctr | 8:15 AM to 9:15 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,716 | 50% | 17,330 | 41% | 21,350 | 30% | 28,671 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 59 St-Columbus Circle | 7 Av | 8:15 AM to 9:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 16.0 | 8,712 | 46% | 18,890 | 38% | 22,750 | 29% | 30,483 |
| 6 Av local | 14 St | 23 St | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,711 | 37% | 23,560 | 33% | 26,680 | 24% | 36,156 |
| Broadway local | 5 Av/59 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 8,681 | 27% | 31,850 | 25% | 34,050 | 19% | 44,865 |
| Flushing local | Junction Blvd | 90 St-Elmhurst Av | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 8,673 | 57% | 15,290 | 55% | 15,730 | 42% | 20,735 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 96 St | 103 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,666 | 53% | 16,500 | 53% | 16,500 | 40% | 21,750 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 7 Av | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 8,659 | 49% | 17,740 | 41% | 21,300 | 30% | 28,458 |
| Flushing express | 74 St-Broadway | Junction Blvd | 5:15 PM to 6:15 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 8,653 | 57% | 15,290 | 55% | 15,730 | 42% | 20,735 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 5 Av | Times Sq-42 St | 8:00 AM to 9:00 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) 14 ![7](/src/mta_od_data/bullets/7.svg) | 29.0 | 8,616 | 25% | 35,090 | 25% | 35,090 | 19% | 46,255 |
| Culver local | Carroll St | Bergen St | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 8,543 | 43% | 19,775 | 38% | 22,475 | 28% | 30,728 |
| Broadway-7 Av local | Times Sq-42 St | 50 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 8,505 | 52% | 16,500 | 52% | 16,500 | 39% | 21,750 |
| 6 Av local | W 4 St-Wash Sq | 14 St | 8:30 AM to 9:30 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,494 | 36% | 23,560 | 32% | 26,680 | 23% | 36,156 |
| Flushing local | 82 St-Jackson Hts | 90 St-Elmhurst Av | 4:00 PM to 5:00 PM | 9 ![7](/src/mta_od_data/bullets/7.svg) | 9.0 | 8,463 | 87% | 9,680 | 78% | 10,890 | 59% | 14,355 |
| 6 Av local | 23 St | 34 St-Herald Sq | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 8,451 | 37% | 23,030 | 32% | 26,390 | 24% | 35,763 |
| Fulton St express | Broadway Junction | Utica Av | 7:15 AM to 8:15 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 8,442 | 42% | 19,900 | 42% | 20,300 | 30% | 28,350 |
| Queens Blvd local | Elmhurst Av | Jackson Hts-Roosevelt Av | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 8,409 | 40% | 21,180 | 34% | 24,940 | 25% | 33,798 |
| Broadway-7 Av: Chambers St to Wall St | Chambers St | Park Pl | 8:15 AM to 9:15 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 8,397 | 35% | 23,900 | 33% | 25,300 | 25% | 33,350 |
| 8 Av local | 34 St-Penn Station | 42 St-PABT | 6:00 PM to 7:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 8,337 | 35% | 23,487 | 31% | 26,588 | 23% | 36,253 |
| Lexington Av local | Grand Central-42 St | 51 St | 8:15 AM to 9:15 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 8,329 | 42% | 19,800 | 42% | 19,800 | 32% | 26,100 |
| Astoria | 36 Av | 39 Av-Dutch Kills | 8:15 AM to 9:15 AM | 9 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 8,317 | 37% | 22,400 | 37% | 22,400 | 29% | 28,992 |
| Lexington Av local | 33 St | 28 St | 8:15 AM to 9:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 8,309 | 38% | 22,000 | 38% | 22,000 | 29% | 29,000 |
| 8 Av local | 23 St | 34 St-Penn Station | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 20.0 | 8,243 | 33% | 25,337 | 29% | 28,038 | 22% | 38,218 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Borough Hall | Bowling Green | 8:00 AM to 9:00 AM | 11 ![4](/src/mta_od_data/bullets/4.svg) 11 ![5](/src/mta_od_data/bullets/5.svg) | 22.0 | 8,242 | 36% | 22,600 | 34% | 24,200 | 26% | 31,900 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | 2 Av | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 8,222 | 57% | 14,350 | 52% | 15,950 | 38% | 21,615 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Delancey St-Essex St | East Broadway | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 8,174 | 50% | 16,200 | 47% | 17,400 | 35% | 23,580 |
| 8 Av local | 50 St | 42 St-PABT | 5:15 PM to 6:15 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 5 ![C](/src/mta_od_data/bullets/C.svg) | 17.0 | 8,164 | 38% | 21,405 | 34% | 23,963 | 25% | 32,632 |
| Canarsie | 6 Av | 14 St-Union Sq | 5:00 PM to 6:00 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 8,126 | 41% | 19,720 | 41% | 19,720 | 30% | 26,724 |
| Canarsie | Myrtle-Wyckoff Avs | DeKalb Av | 7:30 AM to 8:30 AM | 19 ![L](/src/mta_od_data/bullets/L.svg) | 19.0 | 8,114 | 37% | 22,040 | 37% | 22,040 | 27% | 29,868 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Wall St | 8:15 AM to 9:15 AM | 13 ![5](/src/mta_od_data/bullets/5.svg) 12 ![4](/src/mta_od_data/bullets/4.svg) | 25.0 | 8,104 | 31% | 26,500 | 29% | 27,500 | 22% | 36,250 |
| 8 Av express | 42 St-PABT | 34 St-Penn Station | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 8,087 | 37% | 21,750 | 37% | 21,750 | 27% | 30,375 |
| SAS Phase 1 | 72 St | Lexington Av/63 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 8,067 | 60% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| Broadway-7 Av: Chambers St to Wall St | Wall St | Fulton St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 8,021 | 49% | 16,500 | 43% | 18,700 | 33% | 24,650 |
| Canarsie | Morgan Av | Jefferson St | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 7,994 | 41% | 19,720 | 41% | 19,720 | 30% | 26,724 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | Lexington Av/63 St | 57 St-7 Av | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 7,993 | 59% | 13,520 | 52% | 15,400 | 40% | 19,932 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | Delancey St-Essex St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,993 | 56% | 14,350 | 50% | 15,950 | 37% | 21,615 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 3 Av-149 St | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) 9 ![2](/src/mta_od_data/bullets/2.svg) | 22.0 | 7,992 | 35% | 22,700 | 33% | 24,200 | 25% | 31,900 |
| Broadway-7 Av local | 59 St-Columbus Circle | 66 St-Lincoln Center | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,972 | 48% | 16,500 | 48% | 16,500 | 37% | 21,750 |
| Eastern Pkwy: Wall St to Borough Hall | Borough Hall | Clark St | 8:15 AM to 9:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,942 | 45% | 17,800 | 40% | 19,800 | 30% | 26,100 |
| Broadway local | 57 St-7 Av | 49 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 24.0 | 7,933 | 25% | 31,850 | 23% | 34,050 | 18% | 44,865 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Chambers St | 8:30 AM to 9:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,928 | 45% | 17,600 | 40% | 19,800 | 30% | 26,100 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Wall St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,920 | 48% | 16,500 | 42% | 18,700 | 32% | 24,650 |
| Astoria | Broadway | 36 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 7,895 | 38% | 21,000 | 38% | 21,000 | 29% | 27,180 |
| Broadway-7 Av local | 50 St | Times Sq-42 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,874 | 48% | 16,500 | 48% | 16,500 | 36% | 21,750 |
| Lexington Av local | 23 St-Baruch College | 14 St-Union Sq | 4:45 PM to 5:45 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,860 | 40% | 19,800 | 40% | 19,800 | 30% | 26,100 |
| Lexington Av local | 59 St | 68 St-Hunter College | 7:45 AM to 8:45 AM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 7,842 | 42% | 18,700 | 42% | 18,700 | 32% | 24,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 103 St | Cathedral Pkwy (110 St) | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,832 | 47% | 16,500 | 47% | 16,500 | 36% | 21,750 |
| Culver local | Bergen St | Jay St-MetroTech | 8:15 AM to 9:15 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,804 | 54% | 14,350 | 49% | 15,950 | 36% | 21,615 |
| 6 Av: 59 St-Columbus Circle to 47-50 Sts-Rockefeller Ctr | 7 Av | 59 St-Columbus Circle | 5:15 PM to 6:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 14.0 | 7,790 | 48% | 16,180 | 39% | 19,900 | 29% | 26,646 |
| Queens Blvd express | Kew Gardens-Union Tpke | Forest Hills-71 Av | 7:15 AM to 8:15 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 7,786 | 36% | 21,750 | 36% | 21,750 | 26% | 29,475 |
| Jerome Av local | 161 St-Yankee Stadium | 149 St-Hostos | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 7,766 | 51% | 15,200 | 50% | 15,400 | 38% | 20,300 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Park Pl | 8:30 AM to 9:30 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 7,707 | 44% | 17,600 | 39% | 19,800 | 30% | 26,100 |
| Jerome Av local | 149 St-Hostos | 161 St-Yankee Stadium | 5:15 PM to 6:15 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 7,672 | 61% | 12,600 | 58% | 13,200 | 44% | 17,400 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | East Broadway | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,669 | 47% | 16,200 | 44% | 17,400 | 33% | 23,580 |
| Broadway-7 Av local | 72 St | 79 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,667 | 46% | 16,500 | 46% | 16,500 | 35% | 21,750 |
| Lenox Av: Harlem-148 St to 96 St | 110 St-Malcolm X Plaza | 96 St | 7:45 AM to 8:45 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 7,663 | 32% | 23,900 | 30% | 25,300 | 23% | 33,350 |
| Lexington Av local | 28 St | 23 St-Baruch College | 4:45 PM to 5:45 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 7,619 | 38% | 19,800 | 38% | 19,800 | 29% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Cathedral Pkwy (110 St) | 103 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,610 | 38% | 19,800 | 38% | 19,800 | 29% | 26,100 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | East Broadway | York St | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,601 | 47% | 16,200 | 44% | 17,400 | 32% | 23,580 |
| Lexington Av local | 51 St | 59 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,594 | 36% | 20,900 | 36% | 20,900 | 28% | 27,550 |
| 8 Av express | 14 St | W 4 St-Wash Sq | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,588 | 35% | 21,750 | 35% | 21,750 | 25% | 30,375 |
| 8 Av local | 14 St | 23 St | 5:30 PM to 6:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 7,574 | 31% | 24,296 | 28% | 26,726 | 21% | 36,408 |
| Lexington Av local | 33 St | Grand Central-42 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 7,563 | 36% | 20,900 | 36% | 20,900 | 27% | 27,550 |
| Canarsie | 14 St-Union Sq | 6 Av | 8:00 AM to 9:00 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 7,560 | 33% | 23,200 | 33% | 23,200 | 24% | 31,440 |
| Flushing local | 74 St-Broadway | 69 St | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,548 | 49% | 15,290 | 48% | 15,730 | 36% | 20,735 |
| Flushing local | 69 St | 61 St-Woodside | 7:00 AM to 8:00 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 7,548 | 49% | 15,290 | 48% | 15,730 | 36% | 20,735 |
| Broadway local | 34 St-Herald Sq | Times Sq-42 St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,535 | 25% | 30,130 | 23% | 32,650 | 18% | 43,053 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Fulton St | Wall St | 5:30 PM to 6:30 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 7,525 | 37% | 20,200 | 34% | 22,000 | 26% | 29,000 |
| Fulton St express | Utica Av | Broadway Junction | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,525 | 35% | 21,750 | 35% | 21,750 | 25% | 30,375 |
| 8 Av express | 59 St-Columbus Circle | 42 St-PABT | 8:15 AM to 9:15 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 7,515 | 60% | 12,500 | 52% | 14,500 | 37% | 20,250 |
| Jerome Av local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 7,464 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| Jamaica: Marcy Av to Delancey St-Essex St | Delancey St-Essex St | Marcy Av | 5:15 PM to 6:15 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 18.0 | 7,457 | 42% | 17,920 | 36% | 20,880 | 26% | 28,296 |
| Canarsie | Jefferson St | DeKalb Av | 4:45 PM to 5:45 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 7,424 | 43% | 17,400 | 43% | 17,400 | 31% | 23,580 |
| 53 St | 50 St | 7 Av | 4:45 PM to 5:45 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 7,419 | 34% | 21,750 | 34% | 21,750 | 25% | 29,475 |
| Broadway-7 Av local | 66 St-Lincoln Center | 72 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 7,406 | 45% | 16,500 | 45% | 16,500 | 34% | 21,750 |
| Astoria | Queensboro Plaza | 39 Av-Dutch Kills | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 7,393 | 38% | 19,280 | 38% | 19,600 | 29% | 25,368 |
| Flushing express | Junction Blvd | Mets-Willets Point | 5:45 PM to 6:45 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 13.0 | 7,379 | 48% | 15,290 | 47% | 15,730 | 36% | 20,735 |
| Jerome Av local | 138 St-Grand Concourse | 149 St-Hostos | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 7,361 | 65% | 11,300 | 61% | 12,100 | 46% | 15,950 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | Jay St-MetroTech | York St | 8:30 AM to 9:30 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 7,297 | 51% | 14,350 | 46% | 15,950 | 34% | 21,615 |
| Broadway local | 49 St | Times Sq-42 St | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) | 24.0 | 7,296 | 23% | 31,850 | 21% | 34,050 | 16% | 44,865 |
| Eastern Pkwy local | Nevins St | Hoyt St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 7,291 | 44% | 16,500 | 39% | 18,700 | 30% | 24,650 |
| Culver local | Smith-9 Sts | Carroll St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 7,284 | 36% | 20,225 | 32% | 22,475 | 24% | 30,668 |
| 6 Av: Broadway-Lafayette St to Jay St-MetroTech | York St | Jay St-MetroTech | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 7,270 | 45% | 16,200 | 42% | 17,400 | 31% | 23,580 |
| Broadway-7 Av local | 79 St | 72 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,264 | 37% | 19,800 | 37% | 19,800 | 28% | 26,100 |
| 8 Av express | W 4 St-Wash Sq | Canal St | 5:00 PM to 6:00 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 7,225 | 33% | 21,750 | 33% | 21,750 | 24% | 30,375 |
| Broadway-7 Av local | 59 St-Columbus Circle | 50 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,213 | 36% | 19,800 | 36% | 19,800 | 28% | 26,100 |
| Flushing local | 90 St-Elmhurst Av | Junction Blvd | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 7,207 | 86% | 8,360 | 74% | 9,680 | 56% | 12,760 |
| 8 Av express | Chambers St | Canal St | 8:15 AM to 9:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 7,193 | 31% | 23,200 | 31% | 23,200 | 22% | 32,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 116 St-Columbia University | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 7,175 | 38% | 18,700 | 38% | 18,700 | 29% | 24,650 |
| 8 Av express | Canal St | Chambers St | 5:15 PM to 6:15 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 7,143 | 36% | 19,900 | 35% | 20,300 | 25% | 28,350 |
| Broadway-7 Av local | 72 St | 66 St-Lincoln Center | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 7,114 | 36% | 19,800 | 36% | 19,800 | 27% | 26,100 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 110 St-Malcolm X Plaza | 8:00 AM to 9:00 AM | 12 ![3](/src/mta_od_data/bullets/3.svg) 11 ![2](/src/mta_od_data/bullets/2.svg) | 23.0 | 7,107 | 30% | 23,900 | 28% | 25,300 | 21% | 33,350 |
| Broadway express | Times Sq-42 St | 57 St-7 Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,070 | 59% | 11,960 | 51% | 14,000 | 39% | 18,120 |
| SAS Phase 1 | Lexington Av/63 St | 72 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 7,061 | 59% | 11,960 | 50% | 14,000 | 39% | 18,120 |
| Broadway local | 5 Av/59 St | Lexington Av/59 St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 7,044 | 23% | 30,130 | 22% | 32,650 | 16% | 43,053 |
| 8 Av local | 42 St-PABT | 34 St-Penn Station | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 22.0 | 7,043 | 24% | 29,037 | 23% | 30,938 | 17% | 42,148 |
| Pelham: 3 Av-138 St to 125 St | 125 St | 3 Av-138 St | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 7,032 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| 63 St: Lexington Av/63 St to 57 St-7 Av | 57 St-7 Av | Lexington Av/63 St | 5:30 PM to 6:30 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,997 | 52% | 13,520 | 45% | 15,400 | 35% | 19,932 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia University | Cathedral Pkwy (110 St) | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,995 | 40% | 17,600 | 40% | 17,600 | 30% | 23,200 |
| Fulton St express | Euclid Av | Broadway Junction | 7:15 AM to 8:15 AM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 6,995 | 32% | 21,750 | 32% | 21,750 | 23% | 30,375 |
| Culver local | 4 Av-9 St | Smith-9 Sts | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 6,993 | 37% | 18,950 | 32% | 21,750 | 24% | 29,715 |
| Eastern Pkwy express | Atlantic Av | Franklin Av-Medgar Evers College | 5:15 PM to 6:15 PM | 13 ![4](/src/mta_od_data/bullets/4.svg) 10 ![5](/src/mta_od_data/bullets/5.svg) | 23.0 | 6,991 | 29% | 23,900 | 28% | 25,300 | 21% | 33,350 |
| Astoria | 39 Av-Dutch Kills | 36 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,972 | 36% | 19,280 | 36% | 19,600 | 27% | 25,368 |
| Lexington Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,946 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Broadway-7 Av local | 66 St-Lincoln Center | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 6,904 | 37% | 18,700 | 37% | 18,700 | 28% | 24,650 |
| Lexington Av local | 68 St-Hunter College | 77 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,891 | 33% | 20,900 | 33% | 20,900 | 25% | 27,550 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 116 St | 8:00 AM to 9:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 11 ![3](/src/mta_od_data/bullets/3.svg) | 23.0 | 6,884 | 29% | 23,900 | 27% | 25,300 | 21% | 33,350 |
| Broadway-7 Av: Chambers St to Wall St | Fulton St | Wall St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,869 | 39% | 17,600 | 35% | 19,800 | 26% | 26,100 |
| 53 St | 7 Av | 50 St | 5:00 PM to 6:00 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 6,842 | 38% | 18,050 | 36% | 18,850 | 27% | 25,545 |
| Lexington Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 20.0 | 6,830 | 31% | 22,000 | 31% | 22,000 | 24% | 29,000 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Cathedral Pkwy (110 St) | 116 St-Columbia University | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,827 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Wall St | Bowling Green | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,821 | 34% | 20,100 | 31% | 22,000 | 24% | 29,000 |
| 4 Av: DeKalb Av to Atlantic Av | Atlantic Av | DeKalb Av | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,819 | 55% | 12,500 | 47% | 14,500 | 35% | 19,650 |
| Broadway express | 57 St-7 Av | Times Sq-42 St | 8:15 AM to 9:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,816 | 50% | 13,520 | 44% | 15,400 | 34% | 19,932 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | Elmhurst Av | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![M](/src/mta_od_data/bullets/M.svg) | 16.0 | 6,815 | 39% | 17,290 | 32% | 21,170 | 24% | 28,689 |
| Jerome Av local | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 6,785 | 41% | 16,500 | 41% | 16,500 | 31% | 21,750 |
| Eastern Pkwy local | Hoyt St | Borough Hall | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,744 | 41% | 16,500 | 36% | 18,700 | 27% | 24,650 |
| Broadway-7 Av: Chambers St to Wall St | Park Pl | Fulton St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,725 | 38% | 17,600 | 34% | 19,800 | 26% | 26,100 |
| Broadway-7 Av local | 86 St | 79 St | 8:00 AM to 9:00 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,724 | 34% | 19,800 | 34% | 19,800 | 26% | 26,100 |
| 8 Av local | 34 St-Penn Station | 23 St | 8:00 AM to 9:00 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 6,684 | 25% | 27,187 | 23% | 29,488 | 17% | 40,183 |
| Broadway-7 Av local | 79 St | 86 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 6,665 | 44% | 15,200 | 43% | 15,400 | 33% | 20,300 |
| Culver local | 7 Av | 4 Av-9 St | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 6,652 | 32% | 20,800 | 29% | 23,200 | 21% | 31,680 |
| Flushing local | 103 St-Corona Plaza | Junction Blvd | 6:45 AM to 7:45 AM | 13 ![7](/src/mta_od_data/bullets/7.svg) | 13.0 | 6,642 | 43% | 15,290 | 42% | 15,730 | 32% | 20,735 |
| Eastern Pkwy local | Atlantic Av | Nevins St | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 6,625 | 40% | 16,500 | 35% | 18,700 | 27% | 24,650 |
| Eastern Pkwy: Wall St to Borough Hall | Wall St | Clark St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,594 | 37% | 17,600 | 33% | 19,800 | 25% | 26,100 |
| Eastern Pkwy: Franklin Av-Medgar Evers College to President St-Medgar Evers College | President St-Medgar Evers College | Franklin Av-Medgar Evers College | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 16.0 | 6,586 | 43% | 15,300 | 37% | 17,600 | 28% | 23,200 |
| 4 Av express | 59 St | 36 St | 7:15 AM to 8:15 AM | 11 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 6,578 | 47% | 14,120 | 43% | 15,400 | 33% | 19,932 |
| Queens Blvd local | Grand Av-Newtown | Elmhurst Av | 7:00 AM to 8:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 6,547 | 34% | 19,530 | 28% | 23,490 | 21% | 31,833 |
| Broadway-7 Av local | 34 St-Penn Station | Times Sq-42 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,533 | 40% | 16,500 | 40% | 16,500 | 30% | 21,750 |
| Eastern Pkwy express | Nevins St | Atlantic Av | 6:00 PM to 7:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,515 | 34% | 18,900 | 31% | 20,900 | 24% | 27,550 |
| Eastern Pkwy express | Borough Hall | Nevins St | 5:45 PM to 6:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 6,503 | 34% | 18,900 | 31% | 20,900 | 24% | 27,550 |
| Broadway-7 Av local | 28 St | 34 St-Penn Station | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,488 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Broadway-7 Av local | 34 St-Penn Station | 28 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,475 | 33% | 19,800 | 33% | 19,800 | 25% | 26,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 125 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,462 | 39% | 16,500 | 39% | 16,500 | 30% | 21,750 |
| Broadway local | 57 St-7 Av | 5 Av/59 St | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 23.0 | 6,462 | 21% | 30,130 | 20% | 32,650 | 15% | 43,053 |
| Lexington Av: Brooklyn Bridge-City Hall to Borough Hall | Bowling Green | Borough Hall | 5:30 PM to 6:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 20.0 | 6,458 | 32% | 20,100 | 29% | 22,000 | 22% | 29,000 |
| Lexington Av local | 28 St | 33 St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,444 | 31% | 20,900 | 31% | 20,900 | 23% | 27,550 |
| Queens Blvd local | 36 St | Steinway St | 10:00 PM to 11:00 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 6,425 | 73% | 8,800 | 28% | 23,200 | 20% | 31,440 |
| 8 Av express | Canal St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,413 | 28% | 23,200 | 28% | 23,200 | 20% | 32,400 |
| Broadway express | 34 St-Herald Sq | Times Sq-42 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,380 | 59% | 10,840 | 51% | 12,600 | 39% | 16,308 |
| Culver local | Bergen St | Carroll St | 5:45 PM to 6:45 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 6,369 | 35% | 18,375 | 30% | 21,025 | 22% | 28,702 |
| Broadway express | Times Sq-42 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 6,361 | 59% | 10,840 | 50% | 12,600 | 39% | 16,308 |
| Astoria | 36 Av | Broadway | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 6,356 | 33% | 19,280 | 32% | 19,600 | 25% | 25,368 |
| Broadway-7 Av local | Times Sq-42 St | 34 St-Penn Station | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 6,342 | 32% | 19,800 | 32% | 19,800 | 24% | 26,100 |
| Lexington Av local | 110 St | 103 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,336 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Nostrand Av | Sterling St | President St-Medgar Evers College | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 16.0 | 6,319 | 41% | 15,300 | 36% | 17,600 | 27% | 23,200 |
| Queens Blvd express | Forest Hills-71 Av | Kew Gardens-Union Tpke | 5:15 PM to 6:15 PM | 15 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 6,291 | 29% | 21,750 | 29% | 21,750 | 21% | 29,475 |
| Canarsie | DeKalb Av | Myrtle-Wyckoff Avs | 5:30 PM to 6:30 PM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 6,285 | 32% | 19,720 | 32% | 19,720 | 24% | 26,724 |
| Lexington Av local | 14 St-Union Sq | 23 St-Baruch College | 8:30 AM to 9:30 AM | 19 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,268 | 30% | 20,900 | 30% | 20,900 | 23% | 27,550 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | Euclid Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 6,260 | 27% | 23,200 | 27% | 23,200 | 19% | 32,400 |
| 4 Av local | Union St | Atlantic Av | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 6,253 | 50% | 12,500 | 43% | 14,500 | 32% | 19,650 |
| Brighton express | Church Av | Prospect Park | 8:00 AM to 9:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 6,251 | 58% | 10,850 | 48% | 13,050 | 34% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 137 St-City College | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 6,235 | 35% | 17,600 | 35% | 17,600 | 27% | 23,200 |
| Jerome Av local | 170 St | 167 St | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 6,229 | 41% | 15,200 | 40% | 15,400 | 31% | 20,300 |
| 8 Av local | W 4 St-Wash Sq | 14 St | 5:45 PM to 6:45 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 6,212 | 26% | 23,487 | 23% | 26,588 | 17% | 36,253 |
| Culver local | Jay St-MetroTech | Bergen St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) | 11.0 | 6,203 | 43% | 14,350 | 39% | 15,950 | 29% | 21,615 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 116 St-Columbia University | 125 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,201 | 38% | 16,500 | 38% | 16,500 | 29% | 21,750 |
| Eastern Pkwy: Wall St to Borough Hall | Clark St | Borough Hall | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,175 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| Eastern Pkwy local | Hoyt St | Nevins St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,170 | 35% | 17,600 | 31% | 19,800 | 24% | 26,100 |
| 8 Av local | 59 St-Columbus Circle | 72 St | 5:15 PM to 6:15 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 6,129 | 43% | 14,296 | 34% | 18,026 | 24% | 25,038 |
| White Plains Rd local | Jackson Av | Prospect Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 6,129 | 43% | 14,100 | 37% | 16,500 | 28% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 125 St | 137 St-City College | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 6,121 | 37% | 16,500 | 37% | 16,500 | 28% | 21,750 |
| Lexington Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 6,111 | 29% | 20,900 | 29% | 20,900 | 22% | 27,550 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 149 St-Hostos | 138 St-Grand Concourse | 7:15 AM to 8:15 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 6,111 | 40% | 15,200 | 40% | 15,400 | 30% | 20,300 |
| Eastern Pkwy local | Bergen St | Atlantic Av | 8:15 AM to 9:15 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,086 | 35% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Flushing local | Junction Blvd | 103 St-Corona Plaza | 3:45 PM to 4:45 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 6,074 | 73% | 8,360 | 63% | 9,680 | 48% | 12,760 |
| Eastern Pkwy local | Borough Hall | Hoyt St | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 6,068 | 34% | 17,600 | 31% | 19,800 | 23% | 26,100 |
| Astoria | 30 Av | Broadway | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 6,046 | 29% | 21,000 | 29% | 21,000 | 22% | 27,180 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 125 St | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 10 ![3](/src/mta_od_data/bullets/3.svg) | 21.0 | 6,024 | 28% | 21,300 | 26% | 23,100 | 20% | 30,450 |
| Lexington Av local | 23 St-Baruch College | 28 St | 8:00 AM to 9:00 AM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 6,004 | 30% | 19,800 | 30% | 19,800 | 23% | 26,100 |
| 8 Av express | 145 St | 125 St | 7:45 AM to 8:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,995 | 55% | 10,850 | 46% | 13,050 | 33% | 18,225 |
| Flushing: Flushing-Main St to Mets-Willets Point | Mets-Willets Point | Flushing-Main St | 5:30 PM to 6:30 PM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,993 | 25% | 24,200 | 25% | 24,200 | 19% | 31,900 |
| White Plains Rd local | 3 Av-149 St | Jackson Av | 3:30 PM to 4:30 PM | 7 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,977 | 46% | 13,000 | 39% | 15,400 | 29% | 20,300 |
| Nostrand Av | Winthrop St | Sterling St | 7:15 AM to 8:15 AM | 9 ![5](/src/mta_od_data/bullets/5.svg) 8 ![2](/src/mta_od_data/bullets/2.svg) | 17.0 | 5,969 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| 8 Av express | 125 St | 145 St | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 5,965 | 55% | 10,850 | 46% | 13,050 | 33% | 18,225 |
| Broadway-7 Av local | 86 St | 96 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,955 | 39% | 15,200 | 39% | 15,400 | 29% | 20,300 |
| Jerome Av local | Mt Eden Av | 170 St | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 5,949 | 36% | 16,500 | 36% | 16,500 | 27% | 21,750 |
| Lexington Av local | 125 St | 116 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,919 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| SAS Phase 1 | 86 St | 72 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 5,916 | 44% | 13,520 | 38% | 15,400 | 30% | 19,932 |
| Lenox Av: Harlem-148 St to 96 St | 96 St | 110 St-Malcolm X Plaza | 4:30 PM to 5:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,909 | 36% | 16,400 | 32% | 18,700 | 24% | 24,650 |
| Flushing: Flushing-Main St to Mets-Willets Point | Flushing-Main St | Mets-Willets Point | 8:00 AM to 9:00 AM | 13 ![7X](/src/mta_od_data/bullets/7X.svg) 7 ![7](/src/mta_od_data/bullets/7.svg) | 20.0 | 5,907 | 24% | 24,200 | 24% | 24,200 | 19% | 31,900 |
| 8 Av local | 23 St | 14 St | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,891 | 21% | 27,996 | 20% | 29,626 | 15% | 40,338 |
| Lexington Av local | 77 St | 86 St | 4:45 PM to 5:45 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 9 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,885 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Lenox Av: Harlem-148 St to 96 St | 110 St-Malcolm X Plaza | 116 St | 5:15 PM to 6:15 PM | 11 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 20.0 | 5,874 | 29% | 20,100 | 27% | 22,000 | 20% | 29,000 |
| Jerome Av local | 161 St-Yankee Stadium | 167 St | 4:30 PM to 5:30 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,869 | 52% | 11,300 | 49% | 12,100 | 37% | 15,950 |
| 8 Av express | 34 St-Penn Station | 42 St-PABT | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,860 | 47% | 12,500 | 40% | 14,500 | 29% | 20,250 |
| Brighton express | Newkirk Plaza | Church Av | 7:30 AM to 8:30 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 5,848 | 47% | 12,500 | 40% | 14,500 | 29% | 20,250 |
| Queens Blvd local | Steinway St | 46 St | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,840 | 71% | 8,250 | 27% | 21,750 | 20% | 29,475 |
| 8 Av express | 168 St | 145 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,836 | 47% | 12,500 | 40% | 14,500 | 29% | 20,250 |
| Lexington Av local | 116 St | 110 St | 7:45 AM to 8:45 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 5,828 | 28% | 20,900 | 28% | 20,900 | 21% | 27,550 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | DeKalb Av | Jay St-MetroTech | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,798 | 46% | 12,500 | 40% | 14,500 | 30% | 19,650 |
| Broadway local | Times Sq-42 St | 49 St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) 6 ![N](/src/mta_od_data/bullets/N.svg) | 23.0 | 5,795 | 19% | 30,130 | 18% | 32,650 | 13% | 43,053 |
| Queens Blvd local | 36 St | Queens Plaza | 8:15 AM to 9:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 17.0 | 5,774 | 32% | 18,210 | 26% | 22,330 | 19% | 30,261 |
| Lexington Av local | 96 St | 103 St | 4:45 PM to 5:45 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 5,772 | 29% | 19,800 | 29% | 19,800 | 22% | 26,100 |
| Lexington Av local | 103 St | 110 St | 4:30 PM to 5:30 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,749 | 31% | 18,700 | 31% | 18,700 | 23% | 24,650 |
| Eastern Pkwy local | Nevins St | Atlantic Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,745 | 33% | 17,600 | 29% | 19,800 | 22% | 26,100 |
| Broadway-7 Av local | Christopher St-Stonewall | 14 St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,732 | 35% | 16,500 | 35% | 16,500 | 26% | 21,750 |
| 8 Av local | 72 St | 59 St-Columbus Circle | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,732 | 37% | 15,446 | 29% | 19,476 | 21% | 27,063 |
| Broadway-7 Av local | 96 St | 86 St | 7:45 AM to 8:45 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,723 | 29% | 19,800 | 29% | 19,800 | 22% | 26,100 |
| Brighton local | Parkside Av | Prospect Park | 7:30 AM to 8:30 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,715 | 46% | 12,400 | 41% | 14,000 | 32% | 18,120 |
| 8 Av express | 14 St | 34 St-Penn Station | 4:15 PM to 5:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,713 | 46% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| 8 Av local | W 4 St-Wash Sq | Spring St | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 5,693 | 21% | 27,187 | 19% | 29,488 | 14% | 40,183 |
| 8 Av express | 42 St-PABT | 59 St-Columbus Circle | 5:00 PM to 6:00 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,680 | 45% | 12,500 | 39% | 14,500 | 28% | 20,250 |
| Broadway-7 Av local | 23 St | 28 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,680 | 34% | 16,500 | 34% | 16,500 | 26% | 21,750 |
| Queens Blvd local | Steinway St | 36 St | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 5,676 | 29% | 19,530 | 24% | 23,490 | 18% | 31,833 |
| Fulton St express | Broadway Junction | Euclid Av | 5:15 PM to 6:15 PM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,662 | 24% | 23,200 | 24% | 23,200 | 17% | 32,400 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 145 St | 7:30 AM to 8:30 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,662 | 32% | 17,600 | 32% | 17,600 | 24% | 23,200 |
| 8 Av local | Spring St | W 4 St-Wash Sq | 5:15 PM to 6:15 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 5,656 | 23% | 24,296 | 21% | 26,726 | 16% | 36,408 |
| Flushing express | Junction Blvd | 61 St-Woodside | 7:30 AM to 8:30 AM | 15 ![7X](/src/mta_od_data/bullets/7X.svg) | 15.0 | 5,649 | 31% | 18,150 | 31% | 18,150 | 24% | 23,925 |
| White Plains Rd local | Prospect Av | Intervale Av | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 5,641 | 40% | 14,100 | 34% | 16,500 | 26% | 21,750 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Jamaica-Van Wyck | Kew Gardens-Union Tpke | 7:15 AM to 8:15 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,638 | 35% | 16,200 | 32% | 17,400 | 24% | 23,580 |
| Queens Blvd local | 46 St | Northern Blvd | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,631 | 68% | 8,250 | 26% | 21,750 | 19% | 29,475 |
| Eastern Pkwy: Franklin Av-Medgar Evers College to President St-Medgar Evers College | Franklin Av-Medgar Evers College | President St-Medgar Evers College | 5:15 PM to 6:15 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,620 | 34% | 16,500 | 30% | 18,700 | 23% | 24,650 |
| 4 Av local | 4 Av-9 St | Union St | 7:45 AM to 8:45 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,616 | 45% | 12,500 | 39% | 14,500 | 29% | 19,650 |
| Jerome Av local | 176 St | Mt Eden Av | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 5,584 | 34% | 16,500 | 34% | 16,500 | 26% | 21,750 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | Grant Av | 7:15 AM to 8:15 AM | 16 ![A](/src/mta_od_data/bullets/A.svg) | 16.0 | 5,562 | 24% | 23,200 | 24% | 23,200 | 17% | 32,400 |
| 8 Av express | W 4 St-Wash Sq | 14 St | 4:45 PM to 5:45 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,562 | 44% | 12,500 | 38% | 14,500 | 27% | 20,250 |
| Culver local | Carroll St | Smith-9 Sts | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 5,551 | 30% | 18,375 | 26% | 21,025 | 19% | 28,702 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 168 St-Washington Hts | 7:30 AM to 8:30 AM | 17 ![1](/src/mta_od_data/bullets/1.svg) | 17.0 | 5,548 | 30% | 18,700 | 30% | 18,700 | 23% | 24,650 |
| Culver local | Smith-9 Sts | 4 Av-9 St | 5:30 PM to 6:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 5,535 | 29% | 18,950 | 25% | 21,750 | 19% | 29,715 |
| Eastern Pkwy local | Atlantic Av | Bergen St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 5,512 | 31% | 17,600 | 28% | 19,800 | 21% | 26,100 |
| White Plains Rd local | Intervale Av | Simpson St | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 5,507 | 39% | 14,100 | 33% | 16,500 | 25% | 21,750 |
| 8 Av express | 145 St | 168 St | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 5,497 | 44% | 12,500 | 38% | 14,500 | 27% | 20,250 |
| Queens Blvd local | Northern Blvd | 65 St | 10:00 PM to 11:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,493 | 67% | 8,250 | 25% | 21,750 | 19% | 29,475 |
| Lenox Av: 149 St-Hostos to 135 St | 149 St-Hostos | 135 St | 7:30 AM to 8:30 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) | 12.0 | 5,489 | 44% | 12,600 | 42% | 13,200 | 32% | 17,400 |
| Queens Blvd local | 65 St | Jackson Hts-Roosevelt Av | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 5,471 | 66% | 8,250 | 25% | 21,750 | 19% | 29,475 |
| Queens Blvd local | Elmhurst Av | Grand Av-Newtown | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 5,471 | 33% | 16,560 | 26% | 20,880 | 19% | 28,296 |
| 4 Av local | Prospect Av | 4 Av-9 St | 7:30 AM to 8:30 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 5,470 | 50% | 10,850 | 42% | 13,050 | 31% | 17,685 |
| Broadway-7 Av local | 14 St | Christopher St-Stonewall | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,457 | 28% | 19,800 | 28% | 19,800 | 21% | 26,100 |
| Queens Blvd local | Forest Hills-71 Av | 75 Av | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 5,454 | 27% | 19,900 | 27% | 20,300 | 20% | 27,510 |
| 4 Av local | 45 St | 36 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 5,446 | 44% | 12,500 | 38% | 14,500 | 28% | 19,650 |
| Broadway local | 49 St | 57 St-7 Av | 5:15 PM to 6:15 PM | 8 ![R](/src/mta_od_data/bullets/R.svg) 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 22.0 | 5,429 | 19% | 28,480 | 17% | 31,200 | 13% | 41,088 |
| Queens Blvd local | 75 Av | Forest Hills-71 Av | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 5,418 | 25% | 21,750 | 25% | 21,750 | 18% | 29,475 |
| Broadway-7 Av local | 28 St | 23 St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,409 | 27% | 19,800 | 27% | 19,800 | 21% | 26,100 |
| Canarsie | Halsey St | Myrtle-Wyckoff Avs | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 5,389 | 29% | 18,560 | 29% | 18,560 | 21% | 25,152 |
| Eastern Pkwy local | Grand Army Plaza | Bergen St | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 5,359 | 32% | 16,500 | 29% | 18,700 | 22% | 24,650 |
| 8 Av local | 81 St-Museum of Natural History | 72 St | 8:15 AM to 9:15 AM | 8 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 5,351 | 35% | 15,446 | 27% | 19,476 | 20% | 27,063 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | 36 St | 7:15 AM to 8:15 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 5,335 | 49% | 10,840 | 42% | 12,600 | 33% | 16,308 |
| Broadway local | 28 St | 34 St-Herald Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 5,310 | 28% | 18,850 | 23% | 22,850 | 17% | 30,369 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Sutphin Blvd-Archer Av-JFK Airport | Jamaica-Van Wyck | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 5,272 | 33% | 16,200 | 30% | 17,400 | 22% | 23,580 |
| Lexington Av local | 14 St-Union Sq | Astor Pl | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 5,256 | 28% | 18,700 | 28% | 18,700 | 21% | 24,650 |
| Broadway-7 Av local | Houston St | Christopher St-Stonewall | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,249 | 32% | 16,500 | 32% | 16,500 | 24% | 21,750 |
| Jerome Av local | 167 St | 170 St | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 5,224 | 46% | 11,300 | 43% | 12,100 | 33% | 15,950 |
| Nostrand Av | Church Av | Winthrop St | 7:00 AM to 8:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 5,212 | 34% | 15,200 | 30% | 17,600 | 22% | 23,200 |
| Brighton local | Prospect Park | Parkside Av | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 5,209 | 42% | 12,400 | 37% | 14,000 | 29% | 18,120 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 9 Av | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 5,203 | 42% | 12,400 | 37% | 14,000 | 29% | 18,120 |
| Lexington Av local | Astor Pl | 14 St-Union Sq | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 5,184 | 26% | 19,800 | 26% | 19,800 | 20% | 26,100 |
| 8 Av local | 72 St | 81 St-Museum of Natural History | 5:30 PM to 6:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 5,181 | 37% | 14,187 | 29% | 17,888 | 21% | 24,823 |
| Lenox Av: Harlem-148 St to 96 St | 116 St | 125 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 5,181 | 28% | 18,800 | 25% | 20,900 | 19% | 27,550 |
| Brighton express | Prospect Park | Church Av | 5:15 PM to 6:15 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 5,172 | 48% | 10,850 | 40% | 13,050 | 28% | 18,225 |
| White Plains Rd local | Simpson St | Freeman St | 3:30 PM to 4:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) 7 ![2](/src/mta_od_data/bullets/2.svg) | 15.0 | 5,162 | 37% | 14,100 | 31% | 16,500 | 24% | 21,750 |
| Lexington Av local | 110 St | 116 St | 4:15 PM to 5:15 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 5,159 | 31% | 16,500 | 31% | 16,500 | 24% | 21,750 |
| Pelham express | Hunts Point Av | 3 Av-138 St | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 5,159 | 46% | 11,300 | 43% | 12,100 | 32% | 15,950 |
| Broadway-7 Av local | 18 St | 23 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 5,155 | 31% | 16,500 | 31% | 16,500 | 24% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 137 St-City College | 145 St | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 5,153 | 34% | 15,200 | 33% | 15,400 | 25% | 20,300 |
| 4 Av express | 36 St | 59 St | 5:45 PM to 6:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 5,142 | 47% | 10,840 | 41% | 12,600 | 32% | 16,308 |
| Queens Blvd local | Kew Gardens-Union Tpke | 75 Av | 7:15 AM to 8:15 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 5,138 | 24% | 21,750 | 24% | 21,750 | 17% | 29,475 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | 181 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 5,128 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Sea Beach | 8 Av | 59 St | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 5,124 | 41% | 12,400 | 37% | 14,000 | 28% | 18,120 |
| 4 Av local | 25 St | Prospect Av | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 5,115 | 43% | 11,970 | 35% | 14,450 | 26% | 19,497 |
| Queens Blvd: Jamaica-Van Wyck to Kew Gardens-Union Tpke | Kew Gardens-Union Tpke | Jamaica-Van Wyck | 4:30 PM to 5:30 PM | 13 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 5,114 | 28% | 18,050 | 27% | 18,850 | 20% | 25,545 |
| White Plains Rd express | E 180 St | 3 Av-149 St | 7:00 AM to 8:00 AM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 5,098 | 34% | 15,200 | 33% | 15,400 | 25% | 20,300 |
| Lexington Av local | 116 St | 125 St | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 16.0 | 5,068 | 29% | 17,600 | 29% | 17,600 | 22% | 23,200 |
| Broadway-7 Av local | Christopher St-Stonewall | Houston St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 5,053 | 26% | 19,800 | 26% | 19,800 | 19% | 26,100 |
| Nostrand Av | President St-Medgar Evers College | Sterling St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 5,037 | 31% | 16,500 | 27% | 18,700 | 20% | 24,650 |
| Brighton local | Church Av | Parkside Av | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 5,005 | 46% | 10,840 | 40% | 12,600 | 31% | 16,308 |
| Eastern Pkwy local | Bergen St | Grand Army Plaza | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,997 | 30% | 16,400 | 27% | 18,700 | 20% | 24,650 |
| Broadway local | 34 St-Herald Sq | 28 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 4,981 | 24% | 20,500 | 20% | 24,300 | 15% | 32,334 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 157 St | 7:15 AM to 8:15 AM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,975 | 30% | 16,500 | 30% | 16,500 | 23% | 21,750 |
| Culver local | 15 St-Prospect Park | 7 Av | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,967 | 26% | 18,950 | 23% | 21,750 | 17% | 29,715 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | Fort Hamilton Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,962 | 40% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 62 St | 7:30 AM to 8:30 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,914 | 40% | 12,400 | 35% | 14,000 | 27% | 18,120 |
| Queens Blvd local | 75 Av | Kew Gardens-Union Tpke | 7:30 PM to 8:30 PM | 11 ![E](/src/mta_od_data/bullets/E.svg) 11 ![F](/src/mta_od_data/bullets/F.svg) | 22.0 | 4,913 | 41% | 12,100 | 15% | 31,900 | 11% | 43,230 |
| 4 Av local | 36 St | 25 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,897 | 41% | 11,970 | 34% | 14,450 | 25% | 19,497 |
| Jamaica local | Kosciuszko St | Myrtle Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,893 | 38% | 12,960 | 35% | 13,920 | 26% | 18,864 |
| Broadway-7 Av local | 23 St | 18 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,886 | 25% | 19,800 | 25% | 19,800 | 19% | 26,100 |
| Astoria | Broadway | 30 Av | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 4,879 | 25% | 19,280 | 25% | 19,600 | 19% | 25,368 |
| 8 Av local | 14 St | W 4 St-Wash Sq | 8:00 AM to 9:00 AM | 15 ![E](/src/mta_od_data/bullets/E.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,877 | 17% | 27,996 | 16% | 29,626 | 12% | 40,338 |
| Queens Blvd local | 46 St | Steinway St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 17.0 | 4,864 | 27% | 17,880 | 22% | 22,040 | 16% | 29,868 |
| Lenox Av: Harlem-148 St to 96 St | 125 St | 135 St | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![3](/src/mta_od_data/bullets/3.svg) | 19.0 | 4,864 | 26% | 18,800 | 23% | 20,900 | 18% | 27,550 |
| Broadway local | 23 St | 28 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 4,855 | 24% | 20,130 | 20% | 24,250 | 15% | 32,181 |
| Pelham express | Parkchester | Hunts Point Av | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,849 | 43% | 11,300 | 40% | 12,100 | 30% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 55 St | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,820 | 39% | 12,400 | 34% | 14,000 | 27% | 18,120 |
| SAS Phase 1 | 72 St | 86 St | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,797 | 40% | 11,960 | 34% | 14,000 | 26% | 18,120 |
| Broadway-7 Av local | 14 St | 18 St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,780 | 29% | 16,500 | 29% | 16,500 | 22% | 21,750 |
| 8 Av local | Canal St | Spring St | 5:30 PM to 6:30 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 19.0 | 4,774 | 20% | 23,487 | 18% | 26,588 | 13% | 36,253 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | DeKalb Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,768 | 38% | 12,500 | 33% | 14,500 | 24% | 19,650 |
| 8 Av local | 86 St | 81 St-Museum of Natural History | 8:15 AM to 9:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 14.0 | 4,764 | 31% | 15,337 | 25% | 19,338 | 18% | 26,848 |
| Jerome Av local | Burnside Av | 176 St | 7:00 AM to 8:00 AM | 14 ![4](/src/mta_od_data/bullets/4.svg) | 14.0 | 4,758 | 31% | 15,200 | 31% | 15,400 | 23% | 20,300 |
| Jerome Av local | 170 St | Mt Eden Av | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,743 | 42% | 11,300 | 39% | 12,100 | 30% | 15,950 |
| Brighton local | Parkside Av | Church Av | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,716 | 44% | 10,840 | 37% | 12,600 | 29% | 16,308 |
| Queens Blvd local | Briarwood | Kew Gardens-Union Tpke | 5:15 AM to 6:15 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 4,715 | 66% | 7,150 | 25% | 18,850 | 18% | 25,545 |
| Eastern Pkwy local | Eastern Pkwy-Brooklyn Museum | Grand Army Plaza | 7:30 AM to 8:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 17.0 | 4,704 | 29% | 16,400 | 25% | 18,700 | 19% | 24,650 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | 80 St | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,701 | 24% | 19,900 | 23% | 20,300 | 17% | 28,350 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Jamaica-Van Wyck | Sutphin Blvd-Archer Av-JFK Airport | 4:00 PM to 5:00 PM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 4,696 | 29% | 16,200 | 27% | 17,400 | 20% | 23,580 |
| 4 Av local | Atlantic Av | Union St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,675 | 37% | 12,500 | 32% | 14,500 | 24% | 19,650 |
| Nassau St | Delancey St-Essex St | Bowery | 8:15 AM to 9:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,673 | 41% | 11,480 | 37% | 12,760 | 27% | 17,292 |
| Queens Blvd local | Queens Plaza | 36 St | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 4,655 | 28% | 16,560 | 22% | 20,880 | 16% | 28,296 |
| West End: 36 St to Coney Island-Stillwell Av | 36 St | 9 Av | 5:00 PM to 6:00 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,649 | 37% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 145 St | 157 St | 4:15 PM to 5:15 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 4,649 | 33% | 13,900 | 33% | 14,300 | 25% | 18,850 |
| White Plains Rd local | Freeman St | 174 St | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,640 | 36% | 13,000 | 30% | 15,400 | 23% | 20,300 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Euclid Av | Grant Av | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,631 | 23% | 19,900 | 23% | 20,300 | 16% | 28,350 |
| Sea Beach | Fort Hamilton Pkwy | 8 Av | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 4,623 | 37% | 12,400 | 33% | 14,000 | 26% | 18,120 |
| Flushing express | Mets-Willets Point | Junction Blvd | 7:30 AM to 8:30 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) | 14.0 | 4,594 | 27% | 16,720 | 27% | 16,940 | 21% | 22,330 |
| White Plains Rd local | 174 St | West Farms Sq-E Tremont Av | 3:30 PM to 4:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 4,589 | 33% | 14,100 | 28% | 16,500 | 21% | 21,750 |
| Lexington Av local | Bleecker St | Astor Pl | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 4,557 | 23% | 19,800 | 23% | 19,800 | 17% | 26,100 |
| Jamaica express | Myrtle Av | Marcy Av | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 4,545 | 40% | 11,480 | 36% | 12,760 | 26% | 17,292 |
| White Plains Rd local | Jackson Av | 3 Av-149 St | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,538 | 34% | 13,300 | 29% | 15,400 | 22% | 20,300 |
| Brighton express | Kings Hwy | Newkirk Plaza | 7:00 AM to 8:00 AM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,537 | 42% | 10,850 | 35% | 13,050 | 25% | 18,225 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | 34 St-Hudson Yards | Times Sq-42 St | 5:00 PM to 6:00 PM | 13 ![7](/src/mta_od_data/bullets/7.svg) 13 ![7X](/src/mta_od_data/bullets/7X.svg) | 26.0 | 4,536 | 14% | 31,460 | 14% | 31,460 | 11% | 41,470 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 50 St | 7:45 AM to 8:45 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 4,516 | 42% | 10,840 | 36% | 12,600 | 28% | 16,308 |
| Brighton express | Church Av | Newkirk Plaza | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 4,511 | 42% | 10,850 | 35% | 13,050 | 25% | 18,225 |
| Culver local | 4 Av-9 St | 7 Av | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,509 | 24% | 18,950 | 21% | 21,750 | 15% | 29,715 |
| Nostrand Av | Sterling St | Winthrop St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 4,508 | 27% | 16,500 | 24% | 18,700 | 18% | 24,650 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Chambers St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 4,502 | 27% | 16,500 | 27% | 16,500 | 21% | 21,750 |
| Canarsie | Wilson Av | Halsey St | 7:30 AM to 8:30 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,500 | 24% | 18,560 | 24% | 18,560 | 18% | 25,152 |
| 4 Av local | 53 St | 45 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 4,499 | 38% | 11,970 | 31% | 14,450 | 23% | 19,497 |
| Lexington Av local | Astor Pl | Bleecker St | 5:00 PM to 6:00 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 4,498 | 24% | 18,700 | 24% | 18,700 | 18% | 24,650 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 168 St | 7:45 AM to 8:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 4,488 | 41% | 10,850 | 34% | 13,050 | 25% | 18,225 |
| Nassau St | Bowery | Canal St | 8:00 AM to 9:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,486 | 35% | 12,960 | 32% | 13,920 | 24% | 18,864 |
| 8 Av local | 81 St-Museum of Natural History | 86 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 4,485 | 34% | 13,146 | 27% | 16,576 | 19% | 23,013 |
| Eastern Pkwy local | Grand Army Plaza | Eastern Pkwy-Brooklyn Museum | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,485 | 25% | 17,600 | 23% | 19,800 | 17% | 26,100 |
| 8 Av express | 145 St | 125 St | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 4,479 | 48% | 9,280 | 40% | 11,200 | 31% | 14,496 |
| Concourse local | 145 St | 155 St | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,478 | 57% | 7,790 | 26% | 17,050 | 20% | 22,809 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Delancey St-Essex St | Broadway-Lafayette St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,476 | 52% | 8,680 | 43% | 10,440 | 32% | 14,148 |
| Canarsie | 8 Av | 6 Av | 5:00 PM to 6:00 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,454 | 24% | 18,560 | 24% | 18,560 | 18% | 25,152 |
| Queens Blvd local | Kew Gardens-Union Tpke | Briarwood | 4:45 PM to 5:45 PM | 14 ![F](/src/mta_od_data/bullets/F.svg) | 14.0 | 4,443 | 22% | 19,900 | 22% | 20,300 | 16% | 27,510 |
| Queens Blvd local | Woodhaven Blvd | Grand Av-Newtown | 7:30 AM to 8:30 AM | 10 ![M](/src/mta_od_data/bullets/M.svg) 10 ![R](/src/mta_od_data/bullets/R.svg) | 20.0 | 4,421 | 20% | 22,500 | 17% | 26,100 | 12% | 35,370 |
| Broadway-7 Av local | 18 St | 14 St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 4,404 | 22% | 19,800 | 22% | 19,800 | 17% | 26,100 |
| 8 Av local | 135 St | 125 St | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,392 | 31% | 14,296 | 24% | 18,026 | 18% | 25,038 |
| Concourse local | 155 St | 161 St-Yankee Stadium | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 4,388 | 56% | 7,790 | 26% | 17,050 | 19% | 22,809 |
| 8 Av local | 96 St | 86 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 4,367 | 31% | 14,296 | 24% | 18,026 | 17% | 25,038 |
| Sea Beach | 59 St | 8 Av | 5:00 PM to 6:00 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 4,354 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| Brighton local | Beverley Rd | Church Av | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 4,348 | 40% | 10,840 | 35% | 12,600 | 27% | 16,308 |
| 4 Av local | 36 St | 45 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,335 | 35% | 12,500 | 30% | 14,500 | 22% | 19,650 |
| Flushing: 61 St-Woodside to 34 St-Hudson Yards | Times Sq-42 St | 34 St-Hudson Yards | 8:15 AM to 9:15 AM | 14 ![7X](/src/mta_od_data/bullets/7X.svg) 13 ![7](/src/mta_od_data/bullets/7.svg) | 27.0 | 4,326 | 13% | 32,670 | 13% | 32,670 | 10% | 43,065 |
| Flushing local | 111 St | 103 St-Corona Plaza | 4:30 PM to 5:30 PM | 26 ![7](/src/mta_od_data/bullets/7.svg) | 26.0 | 4,325 | 14% | 31,460 | 14% | 31,460 | 10% | 41,470 |
| White Plains Rd local | West Farms Sq-E Tremont Av | E 180 St | 3:45 PM to 4:45 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 4,319 | 31% | 14,100 | 26% | 16,500 | 20% | 21,750 |
| White Plains Rd local | Prospect Av | Jackson Av | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,312 | 32% | 13,300 | 28% | 15,400 | 21% | 20,300 |
| Jamaica local | Gates Av | Kosciuszko St | 7:45 AM to 8:45 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,294 | 33% | 12,960 | 31% | 13,920 | 23% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 191 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 4,287 | 24% | 17,600 | 24% | 17,600 | 18% | 23,200 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 157 St | 168 St-Washington Hts | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,284 | 28% | 15,200 | 28% | 15,400 | 21% | 20,300 |
| White Plains Rd local | Intervale Av | Prospect Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,273 | 28% | 15,300 | 24% | 17,600 | 18% | 23,200 |
| Jerome Av local | Mt Eden Av | 176 St | 5:00 PM to 6:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,265 | 38% | 11,300 | 35% | 12,100 | 27% | 15,950 |
| White Plains Rd: 3 Av-149 St to 138 St-Grand Concourse | 138 St-Grand Concourse | 149 St-Hostos | 5:30 PM to 6:30 PM | 14 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 4,265 | 28% | 15,200 | 28% | 15,400 | 21% | 20,300 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 88 St | 7:00 AM to 8:00 AM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,257 | 21% | 19,900 | 21% | 20,300 | 15% | 28,350 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Grant Av | 80 St | 5:00 PM to 6:00 PM | 14 ![A](/src/mta_od_data/bullets/A.svg) | 14.0 | 4,247 | 21% | 19,900 | 21% | 20,300 | 15% | 28,350 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 168 St-Washington Hts | 181 St | 4:30 PM to 5:30 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 4,241 | 34% | 12,600 | 32% | 13,200 | 24% | 17,400 |
| Flushing local | 103 St-Corona Plaza | 111 St | 3:30 PM to 4:30 PM | 8 ![7](/src/mta_od_data/bullets/7.svg) | 8.0 | 4,232 | 51% | 8,360 | 44% | 9,680 | 33% | 12,760 |
| Eastern Pkwy local | Franklin Av-Medgar Evers College | Eastern Pkwy-Brooklyn Museum | 7:30 AM to 8:30 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![3](/src/mta_od_data/bullets/3.svg) | 16.0 | 4,223 | 28% | 15,300 | 24% | 17,600 | 18% | 23,200 |
| Canarsie | Bushwick Av-Aberdeen St | Wilson Av | 7:00 AM to 8:00 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 4,202 | 21% | 19,720 | 21% | 19,720 | 16% | 26,724 |
| 42 St Shuttle | Grand Central-42 St | Times Sq-42 St | 5:00 PM to 6:00 PM | 18 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 18.0 | 4,186 | 35% | 11,880 | 35% | 11,880 | 27% | 15,660 |
| Broadway local | 28 St | 23 St | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 4,175 | 20% | 20,500 | 17% | 24,300 | 13% | 32,334 |
| 4 Av: DeKalb Av to Atlantic Av | DeKalb Av | Atlantic Av | 4:30 PM to 5:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 4,171 | 38% | 10,850 | 32% | 13,050 | 24% | 17,685 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 71 St | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,169 | 34% | 12,400 | 30% | 14,000 | 23% | 18,120 |
| Jerome Av local | 183 St | Burnside Av | 7:15 AM to 8:15 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 4,169 | 25% | 16,500 | 25% | 16,500 | 19% | 21,750 |
| White Plains Rd local | Simpson St | Intervale Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 4,158 | 27% | 15,300 | 24% | 17,600 | 18% | 23,200 |
| Flushing local | Mets-Willets Point | 111 St | 4:45 PM to 5:45 PM | 19 ![7](/src/mta_od_data/bullets/7.svg) | 19.0 | 4,157 | 18% | 22,990 | 18% | 22,990 | 14% | 30,305 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Alabama Av | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,151 | 42% | 10,000 | 36% | 11,600 | 26% | 15,720 |
| 8 Av local | Spring St | Canal St | 8:15 AM to 9:15 AM | 14 ![E](/src/mta_od_data/bullets/E.svg) 7 ![C](/src/mta_od_data/bullets/C.svg) | 21.0 | 4,141 | 15% | 27,187 | 14% | 29,488 | 10% | 40,183 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Broadway Junction | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 4,141 | 41% | 10,000 | 36% | 11,600 | 26% | 15,720 |
| Eastern Pkwy local | Eastern Pkwy-Brooklyn Museum | Franklin Av-Medgar Evers College | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 8 ![3](/src/mta_od_data/bullets/3.svg) | 18.0 | 4,138 | 24% | 17,600 | 21% | 19,800 | 16% | 26,100 |
| Culver local | Fort Hamilton Pkwy | 15 St-Prospect Park | 8:00 AM to 9:00 AM | 11 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 19.0 | 4,136 | 22% | 18,950 | 19% | 21,750 | 14% | 29,715 |
| Jerome Av local | 176 St | Burnside Av | 4:15 PM to 5:15 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 4,130 | 37% | 11,300 | 34% | 12,100 | 26% | 15,950 |
| Canarsie | 6 Av | 8 Av | 8:15 AM to 9:15 AM | 20 ![L](/src/mta_od_data/bullets/L.svg) | 20.0 | 4,124 | 18% | 23,200 | 18% | 23,200 | 13% | 31,440 |
| Canarsie | Myrtle-Wyckoff Avs | Halsey St | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,122 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| White Plains Rd local | Bronx Park East | E 180 St | 7:15 AM to 8:15 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 4,118 | 23% | 18,000 | 21% | 19,800 | 16% | 26,100 |
| Broadway local | 23 St | 14 St-Union Sq | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 4,096 | 23% | 17,570 | 19% | 21,450 | 14% | 28,557 |
| West End: 36 St to Coney Island-Stillwell Av | 9 Av | Fort Hamilton Pkwy | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,095 | 33% | 12,400 | 29% | 14,000 | 23% | 18,120 |
| 4 Av local | Union St | 4 Av-9 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,091 | 33% | 12,500 | 28% | 14,500 | 21% | 19,650 |
| White Plains Rd express | 3 Av-149 St | E 180 St | 5:00 PM to 6:00 PM | 13 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 4,073 | 29% | 13,900 | 28% | 14,300 | 22% | 18,850 |
| Fulton St local | Lafayette Av | Hoyt-Schermerhorn Sts | 8:45 AM to 9:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 4,073 | 56% | 7,287 | 44% | 9,188 | 32% | 12,673 |
| Nostrand Av | Beverly Rd | Church Av | 7:15 AM to 8:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 4,065 | 23% | 17,600 | 21% | 19,800 | 16% | 26,100 |
| Queens Blvd local | Northern Blvd | 46 St | 7:15 AM to 8:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) 9 ![R](/src/mta_od_data/bullets/R.svg) | 18.0 | 4,060 | 21% | 19,530 | 17% | 23,490 | 13% | 31,833 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Van Siclen Av | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 4,050 | 31% | 12,960 | 29% | 13,920 | 21% | 18,864 |
| Pelham express | 3 Av-138 St | Hunts Point Av | 5:15 PM to 6:15 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 4,039 | 36% | 11,300 | 33% | 12,100 | 25% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | 62 St | 71 St | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 4,037 | 33% | 12,400 | 29% | 14,000 | 22% | 18,120 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 181 St | 191 St | 5:00 PM to 6:00 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 4,034 | 27% | 15,200 | 26% | 15,400 | 20% | 20,300 |
| Canarsie | Broadway Junction | Bushwick Av-Aberdeen St | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 4,014 | 22% | 18,560 | 22% | 18,560 | 16% | 25,152 |
| Jamaica local | Lorimer St | Hewes St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 4,013 | 46% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| Brighton local | Church Av | Beverley Rd | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 4,006 | 32% | 12,400 | 29% | 14,000 | 22% | 18,120 |
| 4 Av local | 4 Av-9 St | Prospect Av | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 4,000 | 32% | 12,500 | 28% | 14,500 | 20% | 19,650 |
| Astoria | Astoria Blvd | 30 Av | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 3,991 | 19% | 21,000 | 19% | 21,000 | 15% | 27,180 |
| 8 Av local | 103 St | 96 St | 8:00 AM to 9:00 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,988 | 28% | 14,296 | 22% | 18,026 | 16% | 25,038 |
| Sea Beach | 8 Av | Fort Hamilton Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,976 | 37% | 10,840 | 32% | 12,600 | 24% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | 168 St | 175 St | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 3,966 | 37% | 10,850 | 30% | 13,050 | 22% | 18,225 |
| Concourse local | 155 St | 145 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,963 | 49% | 8,050 | 39% | 10,150 | 28% | 14,175 |
| Brighton local | Cortelyou Rd | Beverley Rd | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,960 | 37% | 10,840 | 31% | 12,600 | 24% | 16,308 |
| Sea Beach | 18 Av | New Utrecht Av | 7:15 AM to 8:15 AM | 11 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 3,958 | 28% | 14,120 | 26% | 15,400 | 20% | 19,932 |
| 8 Av local | 86 St | 96 St | 5:15 PM to 6:15 PM | 6 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 12.0 | 3,954 | 30% | 13,146 | 24% | 16,576 | 17% | 23,013 |
| Sea Beach | New Utrecht Av | Fort Hamilton Pkwy | 7:00 AM to 8:00 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 11.0 | 3,950 | 28% | 14,120 | 26% | 15,400 | 20% | 19,932 |
| Broadway-7 Av: Chambers St to South Ferry | Chambers St | WTC Cortlandt | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,935 | 20% | 19,800 | 20% | 19,800 | 15% | 26,100 |
| Jamaica local | Myrtle Av | Flushing Av | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,929 | 45% | 8,680 | 38% | 10,440 | 28% | 14,148 |
| West End: 36 St to Coney Island-Stillwell Av | Fort Hamilton Pkwy | 50 St | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,920 | 32% | 12,400 | 28% | 14,000 | 22% | 18,120 |
| 4 Av local | Prospect Av | 25 St | 4:45 PM to 5:45 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,914 | 31% | 12,500 | 27% | 14,500 | 20% | 19,650 |
| Lenox Av: 149 St-Hostos to 135 St | 135 St | 149 St-Hostos | 5:00 PM to 6:00 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 3,904 | 39% | 10,000 | 35% | 11,000 | 27% | 14,500 |
| West End: 36 St to Coney Island-Stillwell Av | 50 St | 55 St | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,897 | 31% | 12,400 | 28% | 14,000 | 22% | 18,120 |
| Nostrand Av | Winthrop St | Church Av | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,893 | 24% | 16,500 | 21% | 18,700 | 16% | 24,650 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Cleveland St | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,892 | 34% | 11,480 | 31% | 12,760 | 23% | 17,292 |
| Pelham local | Brook Av | 3 Av-138 St | 7:45 AM to 8:45 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,862 | 44% | 8,800 | 39% | 9,900 | 30% | 13,050 |
| Jamaica local | Flushing Av | Lorimer St | 8:15 AM to 9:15 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,859 | 44% | 8,680 | 37% | 10,440 | 27% | 14,148 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 59 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,854 | 36% | 10,850 | 30% | 13,050 | 22% | 17,685 |
| 6 Av: Broadway-Lafayette St to Delancey St-Essex St | Broadway-Lafayette St | Delancey St-Essex St | 5:30 PM to 6:30 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 3,852 | 52% | 7,360 | 42% | 9,280 | 31% | 12,576 |
| Jamaica local | Hewes St | Marcy Av | 8:30 AM to 9:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,845 | 44% | 8,680 | 37% | 10,440 | 27% | 14,148 |
| Broadway local | 8 St-NYU | 14 St-Union Sq | 5:00 PM to 6:00 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,843 | 20% | 18,850 | 17% | 22,850 | 13% | 30,369 |
| 8 Av local | 96 St | 103 St | 5:15 PM to 6:15 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,829 | 27% | 14,187 | 21% | 17,888 | 15% | 24,823 |
| Queens Blvd local | Grand Av-Newtown | Woodhaven Blvd | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) 8 ![R](/src/mta_od_data/bullets/R.svg) | 16.0 | 3,826 | 23% | 16,560 | 18% | 20,880 | 14% | 28,296 |
| Pelham express | Hunts Point Av | Parkchester | 4:45 PM to 5:45 PM | 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 9.0 | 3,816 | 43% | 8,800 | 39% | 9,900 | 29% | 13,050 |
| Queens Blvd local | Briarwood | Sutphin Blvd | 4:30 PM to 5:30 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,802 | 21% | 18,050 | 20% | 18,850 | 15% | 25,545 |
| Eastern Pkwy express | Crown Hts-Utica Av | Franklin Av-Medgar Evers College | 7:00 AM to 8:00 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,799 | 26% | 14,800 | 25% | 15,400 | 19% | 20,300 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 80 St | 88 St | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,780 | 17% | 21,750 | 17% | 21,750 | 12% | 30,375 |
| 4 Av local | 59 St | 53 St | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 1 ![W](/src/mta_od_data/bullets/W.svg) | 10.0 | 3,778 | 32% | 11,970 | 26% | 14,450 | 19% | 19,497 |
| Brighton express | Newkirk Plaza | Kings Hwy | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 3,778 | 35% | 10,850 | 29% | 13,050 | 21% | 18,225 |
| West End: 36 St to Coney Island-Stillwell Av | 55 St | 62 St | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 3,776 | 35% | 10,840 | 30% | 12,600 | 23% | 16,308 |
| Queens Blvd local | 65 St | Northern Blvd | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 19.0 | 3,771 | 18% | 21,180 | 15% | 24,940 | 11% | 33,798 |
| Crosstown | 21 St | Greenpoint Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,769 | 82% | 4,600 | 65% | 5,800 | 47% | 8,100 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Jay St-MetroTech | Court St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,755 | 30% | 12,500 | 26% | 14,500 | 19% | 19,650 |
| Jamaica local | Myrtle Av | Kosciuszko St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,743 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Jamaica express | Marcy Av | Myrtle Av | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,737 | 37% | 10,000 | 32% | 11,600 | 24% | 15,720 |
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | Dyckman St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,717 | 21% | 17,600 | 21% | 17,600 | 16% | 23,200 |
| Canarsie | Atlantic Av | Broadway Junction | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,713 | 20% | 18,560 | 20% | 18,560 | 15% | 25,152 |
| Jamaica: 121 St to Broadway Junction | Broadway Junction | Alabama Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,711 | 29% | 12,960 | 27% | 13,920 | 20% | 18,864 |
| Concourse local | 161 St-Yankee Stadium | 167 St | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,711 | 48% | 7,790 | 22% | 17,050 | 16% | 22,809 |
| Jerome Av local | Fordham Rd | 183 St | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 3,708 | 22% | 16,500 | 22% | 16,500 | 17% | 21,750 |
| 8 Av local | Cathedral Pkwy (110 St) | 103 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,706 | 26% | 14,296 | 21% | 18,026 | 15% | 25,038 |
| White Plains Rd local | Pelham Pkwy | Bronx Park East | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,692 | 22% | 17,100 | 20% | 18,700 | 15% | 24,650 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| 4 Av local | 25 St | 36 St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,673 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| Fulton St local | Clinton-Washington Avs | Lafayette Av | 8:00 AM to 9:00 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,668 | 50% | 7,287 | 40% | 9,188 | 29% | 12,673 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 88 St | Rockaway Blvd | 5:15 PM to 6:15 PM | 15 ![A](/src/mta_od_data/bullets/A.svg) | 15.0 | 3,629 | 17% | 21,750 | 17% | 21,750 | 12% | 30,375 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Norwood Av | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,627 | 32% | 11,480 | 28% | 12,760 | 21% | 17,292 |
| Jamaica local | Halsey St | Gates Av | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,624 | 32% | 11,480 | 28% | 12,760 | 21% | 17,292 |
| Canarsie | Halsey St | Wilson Av | 5:00 PM to 6:00 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,618 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Broadway local | 14 St-Union Sq | 23 St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,616 | 19% | 18,850 | 16% | 22,850 | 12% | 30,369 |
| Queens Blvd local | Sutphin Blvd | Briarwood | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,615 | 20% | 18,050 | 19% | 18,850 | 14% | 25,545 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 175 St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 3,607 | 29% | 12,500 | 25% | 14,500 | 18% | 20,250 |
| Broadway local | 14 St-Union Sq | 8 St-NYU | 8:45 AM to 9:45 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 3,603 | 19% | 18,850 | 16% | 22,850 | 12% | 30,369 |
| 8 Av express | 125 St | 145 St | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 3,598 | 39% | 9,280 | 32% | 11,200 | 25% | 14,496 |
| Culver local | Church Av | Fort Hamilton Pkwy | 8:00 AM to 9:00 AM | 12 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 20.0 | 3,592 | 17% | 20,800 | 15% | 23,200 | 11% | 31,680 |
| Culver local | 7 Av | 15 St-Prospect Park | 4:30 PM to 5:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,588 | 20% | 18,375 | 17% | 21,025 | 12% | 28,702 |
| Crosstown | Clinton-Washington Avs | Classon Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,576 | 78% | 4,600 | 62% | 5,800 | 44% | 8,100 |
| Brighton local | Beverley Rd | Cortelyou Rd | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,574 | 29% | 12,400 | 26% | 14,000 | 20% | 18,120 |
| Broadway-7 Av local | Canal St | Houston St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 3,541 | 21% | 16,500 | 21% | 16,500 | 16% | 21,750 |
| Crosstown | Greenpoint Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,540 | 77% | 4,600 | 61% | 5,800 | 44% | 8,100 |
| West End: 36 St to Coney Island-Stillwell Av | 71 St | 79 St | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,521 | 28% | 12,400 | 25% | 14,000 | 19% | 18,120 |
| Pelham local | Cypress Av | Brook Av | 7:45 AM to 8:45 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,521 | 40% | 8,800 | 36% | 9,900 | 27% | 13,050 |
| Crosstown | Greenpoint Av | 21 St | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,519 | 77% | 4,600 | 61% | 5,800 | 43% | 8,100 |
| White Plains Rd local | Freeman St | Simpson St | 8:45 AM to 9:45 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 3,519 | 26% | 13,300 | 23% | 15,400 | 17% | 20,300 |
| Crosstown | Fulton St | Clinton-Washington Avs | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,506 | 76% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Canarsie | Sutter Av | Atlantic Av | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 3,496 | 19% | 18,560 | 19% | 18,560 | 14% | 25,152 |
| Crosstown | Clinton-Washington Avs | Fulton St | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,496 | 64% | 5,425 | 54% | 6,525 | 38% | 9,112 |
| 4 Av local | 45 St | 53 St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 3,475 | 32% | 10,850 | 27% | 13,050 | 20% | 17,685 |
| 8 Av local | 103 St | Cathedral Pkwy (110 St) | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,470 | 24% | 14,296 | 19% | 18,026 | 14% | 25,038 |
| Crosstown | Broadway | Metropolitan Av | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,468 | 75% | 4,600 | 60% | 5,800 | 43% | 8,100 |
| Crosstown | 21 St | Court Sq | 8:15 AM to 9:15 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,438 | 75% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Nassau St | Bowery | Delancey St-Essex St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,437 | 27% | 12,960 | 25% | 13,920 | 18% | 18,864 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,426 | 50% | 6,900 | 39% | 8,700 | 28% | 12,150 |
| Jerome Av local | Burnside Av | 183 St | 4:00 PM to 5:00 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,424 | 30% | 11,300 | 28% | 12,100 | 21% | 15,950 |
| White Plains Rd local | West Farms Sq-E Tremont Av | 174 St | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,423 | 21% | 16,400 | 18% | 18,700 | 14% | 24,650 |
| White Plains Rd local | 174 St | Freeman St | 9:00 AM to 10:00 AM | 8 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 16.0 | 3,417 | 22% | 15,200 | 19% | 17,600 | 15% | 23,200 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 47-50 Sts-Rockefeller Ctr | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 3,416 | 39% | 8,680 | 33% | 10,440 | 24% | 14,148 |
| Nostrand Av | Newkirk Av-Little Haiti | Beverly Rd | 7:15 AM to 8:15 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 3,412 | 19% | 17,600 | 17% | 19,800 | 13% | 26,100 |
| Crosstown | Court Sq | 21 St | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,407 | 74% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Nassau St | Canal St | Bowery | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,401 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Crosstown | Metropolitan Av | Nassau Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,401 | 74% | 4,600 | 59% | 5,800 | 42% | 8,100 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 191 St | Dyckman St | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 3,400 | 22% | 15,200 | 22% | 15,400 | 17% | 20,300 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 79 St | 7:00 AM to 8:00 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 3,383 | 27% | 12,400 | 24% | 14,000 | 19% | 18,120 |
| Jamaica: 121 St to Broadway Junction | Cleveland St | Norwood Av | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,374 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Jamaica: 121 St to Broadway Junction | Alabama Av | Van Siclen Av | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,370 | 29% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| Crosstown | Nassau Av | Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,361 | 73% | 4,600 | 58% | 5,800 | 41% | 8,100 |
| Jamaica local | Chauncey St | Halsey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,346 | 26% | 12,960 | 24% | 13,920 | 18% | 18,864 |
| Queens Blvd local | Sutphin Blvd | Parsons Blvd | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 3,332 | 18% | 18,050 | 18% | 18,850 | 13% | 25,545 |
| Brighton local | Newkirk Plaza | Cortelyou Rd | 7:15 AM to 8:15 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 3,331 | 31% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Crosstown | Classon Av | Clinton-Washington Avs | 8:00 AM to 9:00 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,328 | 61% | 5,425 | 51% | 6,525 | 37% | 9,112 |
| Pelham local | Longwood Av | E 149 St | 5:30 AM to 6:30 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 3,322 | 74% | 4,500 | 34% | 9,900 | 25% | 13,050 |
| Concourse local | 167 St | 170 St | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 3,320 | 43% | 7,790 | 19% | 17,050 | 15% | 22,809 |
| Canarsie | Livonia Av | Sutter Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 3,318 | 17% | 19,720 | 17% | 19,720 | 12% | 26,724 |
| 8 Av local | 145 St | 135 St | 7:30 AM to 8:30 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 3,314 | 41% | 8,050 | 33% | 10,150 | 23% | 14,175 |
| Queens Blvd local | Jackson Hts-Roosevelt Av | 65 St | 7:15 AM to 8:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 8 ![M](/src/mta_od_data/bullets/M.svg) | 18.0 | 3,306 | 17% | 19,860 | 14% | 23,780 | 10% | 32,226 |
| Sea Beach | New Utrecht Av | 18 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 3,306 | 30% | 10,840 | 26% | 12,600 | 20% | 16,308 |
| Nassau St | Canal St | Chambers St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,293 | 29% | 11,480 | 26% | 12,760 | 19% | 17,292 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Crown Hts-Utica Av | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 3,293 | 36% | 9,200 | 30% | 11,000 | 23% | 14,500 |
| Crosstown | Hoyt-Schermerhorn Sts | Fulton St | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,281 | 82% | 4,025 | 65% | 5,075 | 46% | 7,088 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | 207 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,280 | 19% | 17,600 | 19% | 17,600 | 14% | 23,200 |
| Queens Blvd local | Parsons Blvd | Sutphin Blvd | 6:45 AM to 7:45 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 3,275 | 15% | 21,750 | 15% | 21,750 | 11% | 29,475 |
| Crosstown | Myrtle-Willoughby Avs | Flushing Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,271 | 71% | 4,600 | 56% | 5,800 | 40% | 8,100 |
| Astoria | 30 Av | Astoria Blvd | 5:15 PM to 6:15 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 3,267 | 17% | 19,280 | 17% | 19,600 | 13% | 25,368 |
| Pelham local | E 143 St-St Mary's St | Cypress Av | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,263 | 82% | 4,000 | 37% | 8,800 | 28% | 11,600 |
| 4 Av: 59 St to Bay Ridge-95 St | 59 St | Bay Ridge Av | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,251 | 26% | 12,500 | 22% | 14,500 | 17% | 19,650 |
| Crosstown | Nassau Av | Greenpoint Av | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,245 | 71% | 4,600 | 56% | 5,800 | 40% | 8,100 |
| Sea Beach | 20 Av | 18 Av | 7:45 AM to 8:45 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 3,232 | 26% | 12,400 | 23% | 14,000 | 18% | 18,120 |
| Canarsie | Wilson Av | Bushwick Av-Aberdeen St | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 3,227 | 19% | 17,400 | 19% | 17,400 | 14% | 23,580 |
| White Plains Rd local | E 180 St | West Farms Sq-E Tremont Av | 9:00 AM to 10:00 AM | 9 ![2](/src/mta_od_data/bullets/2.svg) 8 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,218 | 20% | 16,400 | 17% | 18,700 | 13% | 24,650 |
| Sea Beach | Fort Hamilton Pkwy | New Utrecht Av | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 3,217 | 35% | 9,280 | 29% | 11,200 | 22% | 14,496 |
| Jamaica local | Broadway Junction | Chauncey St | 7:30 AM to 8:30 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,213 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Parkchester | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 3,211 | 28% | 11,300 | 27% | 12,100 | 20% | 15,950 |
| Pelham local | E 149 St | E 143 St-St Mary's St | 5:45 AM to 6:45 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,208 | 80% | 4,000 | 36% | 8,800 | 28% | 11,600 |
| Crosstown | Flushing Av | Broadway | 8:30 AM to 9:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 3,198 | 59% | 5,425 | 49% | 6,525 | 35% | 9,112 |
| Jamaica: 121 St to Broadway Junction | Van Siclen Av | Cleveland St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 3,192 | 28% | 11,480 | 25% | 12,760 | 18% | 17,292 |
| Jamaica local | Marcy Av | Hewes St | 5:30 PM to 6:30 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 3,190 | 50% | 6,440 | 39% | 8,120 | 29% | 11,004 |
| White Plains Rd local | Allerton Av | Pelham Pkwy | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 3,187 | 19% | 16,700 | 17% | 18,700 | 13% | 24,650 |
| Jamaica: 121 St to Broadway Junction | Norwood Av | Crescent St | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,178 | 25% | 12,960 | 23% | 13,920 | 17% | 18,864 |
| 8 Av local | 125 St | 135 St | 4:45 PM to 5:45 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,176 | 22% | 14,296 | 18% | 18,026 | 13% | 25,038 |
| Crosstown | Metropolitan Av | Broadway | 5:45 PM to 6:45 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,145 | 68% | 4,600 | 54% | 5,800 | 39% | 8,100 |
| Queens Blvd local | Woodhaven Blvd | 63 Dr-Rego Park | 10:15 PM to 11:15 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 15.0 | 3,133 | 38% | 8,250 | 14% | 21,750 | 11% | 29,475 |
| Crosstown | Classon Av | Bedford-Nostrand Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 3,130 | 78% | 4,025 | 62% | 5,075 | 44% | 7,088 |
| Fulton St local | Franklin Av | Clinton-Washington Avs | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 3,124 | 43% | 7,287 | 34% | 9,188 | 25% | 12,673 |
| Jamaica local | Kosciuszko St | Gates Av | 5:45 PM to 6:45 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 3 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 3,117 | 31% | 10,000 | 27% | 11,600 | 20% | 15,720 |
| 8 Av local | 116 St | Cathedral Pkwy (110 St) | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 3,116 | 22% | 14,187 | 17% | 17,888 | 13% | 24,823 |
| Crosstown | Flushing Av | Myrtle-Willoughby Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,095 | 67% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| 8 Av local | Cathedral Pkwy (110 St) | 116 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 3,094 | 22% | 14,296 | 17% | 18,026 | 12% | 25,038 |
| Queens Blvd local | 63 Dr-Rego Park | 67 Av | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 3,090 | 35% | 8,800 | 13% | 23,200 | 10% | 31,440 |
| Brighton local | Avenue H | Newkirk Plaza | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,087 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Jay St-MetroTech | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,084 | 25% | 12,500 | 21% | 14,500 | 16% | 19,650 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | Cypress Hills | 7:30 AM to 8:30 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 3,083 | 24% | 12,960 | 22% | 13,920 | 16% | 18,864 |
| Crosstown | Broadway | Flushing Av | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 3,078 | 67% | 4,600 | 53% | 5,800 | 38% | 8,100 |
| Jamaica local | Lorimer St | Flushing Av | 8:00 PM to 9:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 3,078 | 58% | 5,280 | 22% | 13,920 | 16% | 18,864 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,076 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| Jamaica local | Hewes St | Lorimer St | 6:15 PM to 7:15 PM | 10 ![M](/src/mta_od_data/bullets/M.svg) | 10.0 | 3,073 | 70% | 4,400 | 26% | 11,600 | 20% | 15,720 |
| Culver local | Ditmas Av | Church Av | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 3,067 | 19% | 16,200 | 18% | 17,400 | 13% | 23,580 |
| Brighton local | Newkirk Plaza | Avenue H | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,066 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Jerome Av local | 183 St | Fordham Rd | 4:45 PM to 5:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 3,059 | 27% | 11,300 | 25% | 12,100 | 19% | 15,950 |
| Flushing local | 111 St | Mets-Willets Point | 8:15 AM to 9:15 AM | 26 ![7](/src/mta_od_data/bullets/7.svg) | 26.0 | 3,054 | 10% | 31,460 | 10% | 31,460 | 7% | 41,470 |
| Pelham local | Hunts Point Av | Longwood Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,051 | 76% | 4,000 | 35% | 8,800 | 26% | 11,600 |
| Brighton local | Cortelyou Rd | Newkirk Plaza | 6:00 PM to 7:00 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 3,042 | 25% | 12,400 | 22% | 14,000 | 17% | 18,120 |
| Culver local | 15 St-Prospect Park | Fort Hamilton Pkwy | 4:30 PM to 5:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 8 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 3,040 | 18% | 17,100 | 15% | 20,300 | 11% | 27,750 |
| Broadway-7 Av local | Houston St | Canal St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 3,027 | 15% | 19,800 | 15% | 19,800 | 12% | 26,100 |
| Pelham local | 3 Av-138 St | Brook Av | 4:15 PM to 5:15 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 3,013 | 40% | 7,600 | 34% | 8,800 | 26% | 11,600 |
| White Plains Rd local | E 180 St | Bronx Park East | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 3,011 | 21% | 14,200 | 18% | 16,500 | 14% | 21,750 |
| Jamaica local | Flushing Av | Myrtle Av | 8:00 PM to 9:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![M](/src/mta_od_data/bullets/M.svg) | 12.0 | 3,000 | 57% | 5,280 | 22% | 13,920 | 16% | 18,864 |
| Nostrand Av | Church Av | Beverly Rd | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,993 | 18% | 16,500 | 16% | 18,700 | 12% | 24,650 |
| Canarsie | Bushwick Av-Aberdeen St | Broadway Junction | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,989 | 16% | 18,560 | 16% | 18,560 | 12% | 25,152 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Whitehall St-South Ferry | Court St | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,979 | 24% | 12,500 | 21% | 14,500 | 15% | 19,650 |
| Crosstown | Bedford-Nostrand Avs | Myrtle-Willoughby Avs | 5:15 PM to 6:15 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 2,978 | 74% | 4,025 | 59% | 5,075 | 42% | 7,088 |
| Broadway-7 Av local | Franklin St | Canal St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,973 | 18% | 16,500 | 18% | 16,500 | 14% | 21,750 |
| Fulton St local | Hoyt-Schermerhorn Sts | Lafayette Av | 5:00 PM to 6:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,972 | 41% | 7,287 | 32% | 9,188 | 23% | 12,673 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Dyckman St | 207 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 2,968 | 21% | 13,900 | 21% | 14,300 | 16% | 18,850 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | Bay Ridge Av | 7:15 AM to 8:15 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,962 | 27% | 10,850 | 23% | 13,050 | 17% | 17,685 |
| 6 Av: 5 Av/53 St to 47-50 Sts-Rockefeller Ctr | 47-50 Sts-Rockefeller Ctr | 5 Av/53 St | 6:15 PM to 7:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,958 | 84% | 3,520 | 32% | 9,280 | 24% | 12,576 |
| 8 Av: Inwood-207 St to 168 St | 175 St | 181 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 2,955 | 27% | 10,850 | 23% | 13,050 | 16% | 18,225 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | Crescent St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,936 | 29% | 10,000 | 25% | 11,600 | 19% | 15,720 |
| Crosstown | Bedford-Nostrand Avs | Classon Av | 7:45 AM to 8:45 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,934 | 54% | 5,425 | 45% | 6,525 | 32% | 9,112 |
| Queens Blvd local | 67 Av | Forest Hills-71 Av | 10:15 PM to 11:15 PM | 9 ![F](/src/mta_od_data/bullets/F.svg) 7 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 2,933 | 33% | 8,800 | 13% | 23,200 | 9% | 31,440 |
| 8 Av local | 125 St | 116 St | 7:30 AM to 8:30 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,932 | 21% | 14,187 | 16% | 17,888 | 12% | 24,823 |
| 4 Av local | 53 St | 59 St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 2,928 | 27% | 10,850 | 22% | 13,050 | 17% | 17,685 |
| Eastern Pkwy local | Nostrand Av | Franklin Av-Medgar Evers College | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,914 | 34% | 8,500 | 29% | 9,900 | 22% | 13,050 |
| Crosstown | Myrtle-Willoughby Avs | Bedford-Nostrand Avs | 5:30 PM to 6:30 PM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,907 | 63% | 4,600 | 50% | 5,800 | 36% | 8,100 |
| Eastern Pkwy local | Kingston Av | Nostrand Av | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,904 | 34% | 8,500 | 29% | 9,900 | 22% | 13,050 |
| Jamaica: 121 St to Broadway Junction | Crescent St | Cypress Hills | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,902 | 22% | 12,960 | 21% | 13,920 | 15% | 18,864 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Sutter Av-Rutland Rd | 7:15 AM to 8:15 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,898 | 28% | 10,300 | 24% | 12,100 | 18% | 15,950 |
| Lexington Av local | Spring St | Bleecker St | 5:15 PM to 6:15 PM | 10 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 2,891 | 15% | 19,800 | 15% | 19,800 | 11% | 26,100 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Jamaica Center-Parsons/Archer | Sutphin Blvd-Archer Av-JFK Airport | 7:00 AM to 8:00 AM | 12 ![E](/src/mta_od_data/bullets/E.svg) | 12.0 | 2,880 | 18% | 16,200 | 17% | 17,400 | 12% | 23,580 |
| Fulton St local | Nostrand Av | Franklin Av | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,876 | 39% | 7,287 | 31% | 9,188 | 23% | 12,673 |
| Fulton St local | Lafayette Av | Clinton-Washington Avs | 11:00 PM to 12:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 2,875 | 75% | 3,850 | 28% | 10,150 | 20% | 14,175 |
| Crosstown | Fulton St | Hoyt-Schermerhorn Sts | 8:00 AM to 9:00 AM | 8 ![G](/src/mta_od_data/bullets/G.svg) | 8.0 | 2,866 | 62% | 4,600 | 49% | 5,800 | 35% | 8,100 |
| Concourse local | 170 St | 174-175 Sts | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,865 | 40% | 7,240 | 18% | 15,600 | 14% | 20,784 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | 75 St-Elderts Ln | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,862 | 25% | 11,480 | 22% | 12,760 | 17% | 17,292 |
| Concourse local | 167 St | 161 St-Yankee Stadium | 7:15 AM to 8:15 AM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,862 | 36% | 8,050 | 28% | 10,150 | 20% | 14,175 |
| Sea Beach | 18 Av | 20 Av | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,859 | 26% | 10,840 | 23% | 12,600 | 18% | 16,308 |
| West End: 36 St to Coney Island-Stillwell Av | 79 St | 18 Av | 5:15 PM to 6:15 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,855 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| 8 Av local | Chambers St | Canal St | 8:15 AM to 9:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,853 | 39% | 7,287 | 31% | 9,188 | 23% | 12,673 |
| Brighton local | Avenue H | Avenue J | 6:15 PM to 7:15 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,853 | 40% | 7,200 | 20% | 14,000 | 16% | 18,120 |
| 8 Av local | 116 St | 125 St | 5:00 PM to 6:00 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) 6 ![C](/src/mta_od_data/bullets/C.svg) | 13.0 | 2,846 | 20% | 14,296 | 16% | 18,026 | 11% | 25,038 |
| Jerome Av local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 2,846 | 17% | 16,500 | 17% | 16,500 | 13% | 21,750 |
| Brighton local | Avenue J | Avenue H | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,827 | 23% | 12,400 | 20% | 14,000 | 16% | 18,120 |
| Eastern Pkwy local | Crown Hts-Utica Av | Kingston Av | 7:30 AM to 8:30 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) | 9.0 | 2,827 | 33% | 8,500 | 29% | 9,900 | 22% | 13,050 |
| White Plains Rd local | Bronx Park East | Pelham Pkwy | 5:15 PM to 6:15 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 2,819 | 20% | 14,200 | 17% | 16,500 | 13% | 21,750 |
| Concourse express | 145 St | Tremont Av | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,818 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| Broadway local | Prince St | 8 St-NYU | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,808 | 15% | 18,850 | 12% | 22,850 | 9% | 30,369 |
| Sea Beach | Bay Pkwy | 20 Av | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 2,785 | 22% | 12,400 | 20% | 14,000 | 15% | 18,120 |
| Canarsie | Broadway Junction | Atlantic Av | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,768 | 16% | 17,400 | 16% | 17,400 | 12% | 23,580 |
| Pelham local | Whitlock Av | Hunts Point Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,768 | 69% | 4,000 | 31% | 8,800 | 24% | 11,600 |
| Queens Blvd local | Parsons Blvd | 169 St | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,760 | 15% | 18,050 | 15% | 18,850 | 11% | 25,545 |
| 42 St Shuttle | Times Sq-42 St | Grand Central-42 St | 8:45 AM to 9:45 AM | 19 ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 19.0 | 2,725 | 22% | 12,540 | 22% | 12,540 | 16% | 16,530 |
| White Plains Rd local | Burke Av | Allerton Av | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,719 | 16% | 16,700 | 15% | 18,700 | 11% | 24,650 |
| Pelham local | Brook Av | Cypress Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,718 | 36% | 7,600 | 31% | 8,800 | 23% | 11,600 |
| Concourse express | Fordham Rd | Tremont Av | 7:30 AM to 8:30 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,717 | 29% | 9,280 | 24% | 11,200 | 19% | 14,496 |
| Jamaica local | Gates Av | Halsey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,714 | 24% | 11,480 | 21% | 12,760 | 16% | 17,292 |
| Canarsie | New Lots Av | Livonia Av | 7:15 AM to 8:15 AM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,713 | 15% | 18,560 | 15% | 18,560 | 11% | 25,152 |
| Queens Blvd local | 63 Dr-Rego Park | Woodhaven Blvd | 7:30 AM to 8:30 AM | 11 ![R](/src/mta_od_data/bullets/R.svg) 9 ![M](/src/mta_od_data/bullets/M.svg) | 20.0 | 2,707 | 12% | 23,030 | 10% | 26,390 | 8% | 35,763 |
| Pelham local | Elder Av | Whitlock Av | 5:15 AM to 6:15 AM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,700 | 67% | 4,000 | 31% | 8,800 | 23% | 11,600 |
| Myrtle Av | Central Av | Myrtle Av | 8:00 AM to 9:00 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 2,698 | 31% | 8,680 | 26% | 10,440 | 19% | 14,148 |
| Jamaica: 121 St to Broadway Junction | 75 St-Elderts Ln | 85 St-Forest Pkwy | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,697 | 21% | 12,960 | 19% | 13,920 | 14% | 18,864 |
| 8 Av local | Canal St | Chambers St | 6:00 PM to 7:00 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,694 | 43% | 6,246 | 34% | 7,876 | 25% | 10,863 |
| Queens Blvd local | 169 St | Parsons Blvd | 7:00 AM to 8:00 AM | 15 ![F](/src/mta_od_data/bullets/F.svg) | 15.0 | 2,683 | 12% | 21,750 | 12% | 21,750 | 9% | 29,475 |
| Canarsie | Atlantic Av | Sutter Av | 5:00 PM to 6:00 PM | 15 ![L](/src/mta_od_data/bullets/L.svg) | 15.0 | 2,672 | 15% | 17,400 | 15% | 17,400 | 11% | 23,580 |
| Concourse local | 174-175 Sts | Tremont Av | 3:15 PM to 4:15 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,671 | 37% | 7,240 | 17% | 15,600 | 13% | 20,784 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 207 St | 215 St | 5:30 PM to 6:30 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,670 | 16% | 16,500 | 16% | 16,500 | 12% | 21,750 |
| Broadway local | 8 St-NYU | Prince St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,637 | 13% | 20,500 | 11% | 24,300 | 8% | 32,334 |
| Jamaica: 121 St to Broadway Junction | Cypress Hills | 75 St-Elderts Ln | 5:30 PM to 6:30 PM | 6 ![Z](/src/mta_od_data/bullets/Z.svg) 5 ![J](/src/mta_od_data/bullets/J.svg) | 11.0 | 2,633 | 23% | 11,480 | 21% | 12,760 | 15% | 17,292 |
| Pelham local | E 143 St-St Mary's St | E 149 St | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,632 | 35% | 7,600 | 30% | 8,800 | 23% | 11,600 |
| Brighton local | Avenue U | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,617 | 21% | 12,400 | 19% | 14,000 | 14% | 18,120 |
| Culver local | Fort Hamilton Pkwy | Church Av | 4:30 PM to 5:30 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 7 ![G](/src/mta_od_data/bullets/G.svg) | 18.0 | 2,605 | 14% | 18,375 | 12% | 21,025 | 9% | 28,702 |
| White Plains Rd local | Gun Hill Rd | Burke Av | 7:00 AM to 8:00 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 2,601 | 14% | 18,000 | 13% | 19,800 | 10% | 26,100 |
| Dyre Av | Morris Park | E 180 St | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,601 | 34% | 7,600 | 30% | 8,800 | 22% | 11,600 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 85 St-Forest Pkwy | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,596 | 23% | 11,480 | 20% | 12,760 | 15% | 17,292 |
| Broadway local | Whitehall St-South Ferry | Rector St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,594 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Brighton local | Avenue J | Avenue M | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,594 | 24% | 10,840 | 21% | 12,600 | 16% | 16,308 |
| Brighton express | Sheepshead Bay | Kings Hwy | 7:15 AM to 8:15 AM | 10 ![B](/src/mta_od_data/bullets/B.svg) | 10.0 | 2,577 | 21% | 12,500 | 18% | 14,500 | 13% | 20,250 |
| Fulton St local | Kingston-Throop Avs | Nostrand Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,563 | 41% | 6,246 | 33% | 7,876 | 24% | 10,863 |
| Broadway local | Rector St | Cortlandt St | 8:00 AM to 9:00 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,562 | 13% | 19,220 | 11% | 22,900 | 8% | 30,522 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | Marble Hill-225 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 2,560 | 15% | 17,600 | 15% | 17,600 | 11% | 23,200 |
| Broadway-7 Av local | Chambers St | Franklin St | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,558 | 16% | 16,500 | 16% | 16,500 | 12% | 21,750 |
| Culver local | 18 Av | Ditmas Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,556 | 18% | 14,350 | 16% | 15,950 | 12% | 21,615 |
| Myrtle Av | Seneca Av | Myrtle-Wyckoff Avs | 7:00 AM to 8:00 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,541 | 35% | 7,360 | 27% | 9,280 | 20% | 12,576 |
| Nostrand Av | Beverly Rd | Newkirk Av-Little Haiti | 5:45 PM to 6:45 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 2,519 | 15% | 16,500 | 13% | 18,700 | 10% | 24,650 |
| Pelham local | Morrison Av-Soundview | Elder Av | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,510 | 56% | 4,500 | 25% | 9,900 | 19% | 13,050 |
| Pelham local | Cypress Av | E 143 St-St Mary's St | 3:30 PM to 4:30 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,506 | 33% | 7,600 | 28% | 8,800 | 22% | 11,600 |
| Broadway local | City Hall | Canal St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,501 | 12% | 20,130 | 10% | 24,250 | 8% | 32,181 |
| Jamaica: 121 St to Broadway Junction | 104 St | Woodhaven Blvd | 7:15 AM to 8:15 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,500 | 19% | 12,960 | 18% | 13,920 | 13% | 18,864 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | WTC Cortlandt | 5:00 PM to 6:00 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 2,499 | 15% | 16,500 | 15% | 16,500 | 11% | 21,750 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,497 | 16% | 15,200 | 16% | 15,400 | 12% | 20,300 |
| Jamaica: 121 St to Broadway Junction | 85 St-Forest Pkwy | Woodhaven Blvd | 5:15 PM to 6:15 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,491 | 19% | 12,960 | 18% | 13,920 | 13% | 18,864 |
| Canarsie | East 105 St | New Lots Av | 7:15 AM to 8:15 AM | 17 ![L](/src/mta_od_data/bullets/L.svg) | 17.0 | 2,489 | 13% | 19,720 | 13% | 19,720 | 9% | 26,724 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge Av | 77 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,488 | 20% | 12,500 | 17% | 14,500 | 13% | 19,650 |
| 8 Av local | 135 St | 145 St | 5:30 PM to 6:30 PM | 7 ![B](/src/mta_od_data/bullets/B.svg) | 7.0 | 2,478 | 31% | 8,050 | 24% | 10,150 | 17% | 14,175 |
| Eastern Pkwy local | Franklin Av-Medgar Evers College | Nostrand Av | 5:30 PM to 6:30 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,463 | 32% | 7,600 | 28% | 8,800 | 21% | 11,600 |
| Sea Beach | 20 Av | Bay Pkwy | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 2,448 | 23% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | 190 St | 181 St | 7:45 AM to 8:45 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 2,447 | 20% | 12,500 | 17% | 14,500 | 12% | 20,250 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | 18 Av | 7:30 AM to 8:30 AM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,429 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Concourse express | Tremont Av | Fordham Rd | 5:00 PM to 6:00 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,427 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Canarsie | Sutter Av | Livonia Av | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 2,423 | 13% | 18,560 | 13% | 18,560 | 10% | 25,152 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Castle Hill Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,423 | 21% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| Broadway local | Rector St | Whitehall St-South Ferry | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,401 | 14% | 17,570 | 11% | 21,450 | 8% | 28,557 |
| Broadway-7 Av local | Canal St | Franklin St | 8:30 AM to 9:30 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,396 | 12% | 19,800 | 12% | 19,800 | 9% | 26,100 |
| White Plains Rd local | Pelham Pkwy | Allerton Av | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,389 | 21% | 11,500 | 18% | 13,200 | 14% | 17,400 |
| Concourse local | Kingsbridge Rd | Fordham Rd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,379 | 16% | 14,900 | 13% | 18,500 | 10% | 24,834 |
| Jamaica local | Halsey St | Chauncey St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,372 | 21% | 11,480 | 19% | 12,760 | 14% | 17,292 |
| Eastern Pkwy local | Nostrand Av | Kingston Av | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,370 | 31% | 7,600 | 27% | 8,800 | 20% | 11,600 |
| Brighton local | Avenue M | Avenue J | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,365 | 22% | 10,840 | 19% | 12,600 | 15% | 16,308 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Crown Hts-Utica Av | Sutter Av-Rutland Rd | 5:00 PM to 6:00 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 8.0 | 2,365 | 32% | 7,400 | 27% | 8,800 | 20% | 11,600 |
| Jerome Av local | Fordham Rd | Kingsbridge Rd | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 2,362 | 21% | 11,300 | 20% | 12,100 | 15% | 15,950 |
| Broadway local | Cortlandt St | Rector St | 5:15 PM to 6:15 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,350 | 13% | 17,570 | 11% | 21,450 | 8% | 28,557 |
| Pelham local | E 149 St | Longwood Av | 4:00 PM to 5:00 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,348 | 31% | 7,600 | 27% | 8,800 | 20% | 11,600 |
| Fulton St local | Clinton-Washington Avs | Franklin Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,347 | 71% | 3,300 | 27% | 8,700 | 19% | 12,150 |
| Nassau St | Chambers St | Fulton St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,343 | 20% | 11,480 | 18% | 12,760 | 14% | 17,292 |
| 8 Av local | 50 St | 59 St-Columbus Circle | 6:30 PM to 7:30 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,337 | 67% | 3,485 | 25% | 9,188 | 18% | 12,673 |
| Concourse local | Tremont Av | 182-183 Sts | 3:30 PM to 4:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 2,329 | 16% | 14,900 | 13% | 18,500 | 9% | 24,834 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Saratoga Av | 7:00 AM to 8:00 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 2,316 | 22% | 10,300 | 19% | 12,100 | 15% | 15,950 |
| Jamaica local | Chauncey St | Broadway Junction | 5:00 PM to 6:00 PM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,309 | 20% | 11,480 | 18% | 12,760 | 13% | 17,292 |
| Nassau St | Chambers St | Canal St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 2,307 | 23% | 10,000 | 20% | 11,600 | 15% | 15,720 |
| Culver local | Avenue I | 18 Av | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,301 | 16% | 14,350 | 14% | 15,950 | 11% | 21,615 |
| Brighton local | Avenue M | Kings Hwy | 5:00 PM to 6:00 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 2,291 | 21% | 10,840 | 18% | 12,600 | 14% | 16,308 |
| Pelham: Pelham Bay Park to Parkchester | Parkchester | Castle Hill Av | 4:30 PM to 5:30 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 2,287 | 30% | 7,600 | 26% | 8,800 | 20% | 11,600 |
| Fulton St local | Franklin Av | Nostrand Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 2,282 | 69% | 3,300 | 26% | 8,700 | 19% | 12,150 |
| Myrtle Av | Knickerbocker Av | Central Av | 7:30 AM to 8:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,279 | 31% | 7,360 | 25% | 9,280 | 18% | 12,576 |
| SAS Phase 1 | 96 St | 86 St | 8:00 AM to 9:00 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 11.0 | 2,265 | 17% | 13,520 | 15% | 15,400 | 11% | 19,932 |
| Myrtle Av | Myrtle Av | Central Av | 5:45 PM to 6:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 2,254 | 31% | 7,360 | 24% | 9,280 | 18% | 12,576 |
| Pelham local | Longwood Av | Hunts Point Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 2,249 | 30% | 7,600 | 26% | 8,800 | 19% | 11,600 |
| Culver local | Bay Pkwy | Avenue I | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 2,242 | 16% | 14,350 | 14% | 15,950 | 10% | 21,615 |
| Nostrand Av | Flatbush Av-Brooklyn College | Newkirk Av-Little Haiti | 8:00 AM to 9:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) 9 ![5](/src/mta_od_data/bullets/5.svg) | 19.0 | 2,241 | 12% | 18,800 | 11% | 20,900 | 8% | 27,550 |
| Broadway local | Canal St | Prince St | 4:45 PM to 5:45 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 8 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,240 | 11% | 20,130 | 9% | 24,250 | 7% | 32,181 |
| Culver local | Avenue N | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,231 | 14% | 16,200 | 13% | 17,400 | 9% | 23,580 |
| Fulton St local | Utica Av | Kingston-Throop Avs | 6:45 AM to 7:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,216 | 30% | 7,287 | 24% | 9,188 | 17% | 12,673 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Sheepshead Bay | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) 9 ![B](/src/mta_od_data/bullets/B.svg) | 19.0 | 2,213 | 10% | 23,250 | 8% | 27,050 | 6% | 36,345 |
| Jamaica: 121 St to Broadway Junction | Woodhaven Blvd | 104 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,206 | 17% | 12,960 | 16% | 13,920 | 12% | 18,864 |
| Concourse local | 170 St | 167 St | 3:00 PM to 4:00 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 11.0 | 2,203 | 30% | 7,240 | 14% | 15,600 | 11% | 20,784 |
| Brighton local | Kings Hwy | Avenue U | 5:00 PM to 6:00 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 2,197 | 24% | 9,280 | 20% | 11,200 | 15% | 14,496 |
| Broadway local | City Hall | Cortlandt St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 2,184 | 11% | 19,220 | 10% | 22,900 | 7% | 30,522 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Hoyt-Schermerhorn Sts | Bergen St | 7:30 AM to 8:30 AM | 9 ![G](/src/mta_od_data/bullets/G.svg) | 9.0 | 2,179 | 40% | 5,425 | 33% | 6,525 | 24% | 9,112 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Briarwood | Jamaica-Van Wyck | 7:45 PM to 8:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 2,173 | 40% | 5,500 | 15% | 14,500 | 11% | 19,650 |
| Brighton local | Kings Hwy | Avenue M | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 2,164 | 17% | 12,400 | 15% | 14,000 | 12% | 18,120 |
| 8 Av local | 59 St-Columbus Circle | 50 St | 6:00 PM to 7:00 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 2,155 | 30% | 7,287 | 23% | 9,188 | 17% | 12,673 |
| Astoria | Astoria-Ditmars Blvd | Astoria Blvd | 7:45 AM to 8:45 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,150 | 10% | 21,000 | 10% | 21,000 | 8% | 27,180 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | 77 St | 7:30 AM to 8:30 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 2,145 | 17% | 12,500 | 15% | 14,500 | 11% | 19,650 |
| Lexington Av local | Bleecker St | Spring St | 8:30 AM to 9:30 AM | 10 ![6](/src/mta_od_data/bullets/6.svg) 9 ![6X](/src/mta_od_data/bullets/6X.svg) | 19.0 | 2,133 | 10% | 20,900 | 10% | 20,900 | 8% | 27,550 |
| Jamaica: 121 St to Broadway Junction | 111 St | 104 St | 7:15 AM to 8:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,132 | 19% | 11,480 | 17% | 12,760 | 12% | 17,292 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Zerega Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 2,129 | 19% | 11,300 | 18% | 12,100 | 13% | 15,950 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Jamaica-Van Wyck | Briarwood | 5:00 AM to 6:00 AM | 5 ![E](/src/mta_od_data/bullets/E.svg) | 5.0 | 2,125 | 77% | 2,750 | 29% | 7,250 | 22% | 9,825 |
| Eastern Pkwy express | Franklin Av-Medgar Evers College | Crown Hts-Utica Av | 5:45 PM to 6:45 PM | 12 ![4](/src/mta_od_data/bullets/4.svg) 2 ![5](/src/mta_od_data/bullets/5.svg) | 14.0 | 2,122 | 15% | 14,400 | 14% | 15,400 | 10% | 20,300 |
| Jamaica: 121 St to Broadway Junction | 104 St | 111 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,115 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Eastern Pkwy local | Kingston Av | Crown Hts-Utica Av | 5:00 PM to 6:00 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) | 8.0 | 2,112 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Lexington Av local | Canal St | Spring St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 8 ![6](/src/mta_od_data/bullets/6.svg) | 19.0 | 2,107 | 10% | 20,900 | 10% | 20,900 | 8% | 27,550 |
| Dyre Av | Pelham Pkwy | Morris Park | 7:15 AM to 8:15 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 2,103 | 28% | 7,600 | 24% | 8,800 | 18% | 11,600 |
| Jamaica: 121 St to Broadway Junction | 121 St | 111 St | 7:00 AM to 8:00 AM | 7 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 2,098 | 18% | 11,480 | 16% | 12,760 | 12% | 17,292 |
| Broadway-7 Av: Chambers St to South Ferry | WTC Cortlandt | Rector St | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 2,096 | 11% | 19,800 | 11% | 19,800 | 8% | 26,100 |
| Concourse local | 174-175 Sts | 170 St | 5:15 AM to 6:15 AM | 5 ![B](/src/mta_od_data/bullets/B.svg) 5 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,090 | 33% | 6,350 | 15% | 14,250 | 11% | 19,185 |
| West End: 36 St to Coney Island-Stillwell Av | 18 Av | 20 Av | 5:45 PM to 6:45 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) | 9.0 | 2,085 | 19% | 10,840 | 17% | 12,600 | 13% | 16,308 |
| Jamaica: Jamaica Center-Parsons/Archer to 121 St | Sutphin Blvd-Archer Av-JFK Airport | 121 St | 4:15 PM to 5:15 PM | 9 ![J](/src/mta_od_data/bullets/J.svg) | 9.0 | 2,083 | 24% | 8,680 | 20% | 10,440 | 15% | 14,148 |
| Queens Blvd local | 169 St | Jamaica-179 St | 4:45 PM to 5:45 PM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,082 | 12% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Broadway local | Prince St | Canal St | 5:30 PM to 6:30 PM | 9 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 15.0 | 2,078 | 12% | 17,570 | 10% | 21,450 | 7% | 28,557 |
| Jamaica: 121 St to Broadway Junction | 111 St | 121 St | 5:30 PM to 6:30 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 6 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,072 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Queens Blvd local | Jamaica-179 St | 169 St | 8:00 AM to 9:00 AM | 13 ![F](/src/mta_od_data/bullets/F.svg) | 13.0 | 2,063 | 11% | 18,050 | 11% | 18,850 | 8% | 25,545 |
| Jamaica: Jamaica Center-Parsons/Archer to 121 St | 121 St | Sutphin Blvd-Archer Av-JFK Airport | 5:15 PM to 6:15 PM | 8 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 12.0 | 2,062 | 16% | 12,960 | 15% | 13,920 | 11% | 18,864 |
| Jerome Av local | Bedford Park Blvd-Lehman College | Kingsbridge Rd | 7:00 AM to 8:00 AM | 15 ![4](/src/mta_od_data/bullets/4.svg) | 15.0 | 2,059 | 12% | 16,500 | 12% | 16,500 | 9% | 21,750 |
| Pelham local | St Lawrence Av | Morrison Av-Soundview | 5:15 AM to 6:15 AM | 9 ![6](/src/mta_od_data/bullets/6.svg) | 9.0 | 2,057 | 46% | 4,500 | 21% | 9,900 | 16% | 13,050 |
| Culver local | Church Av | Ditmas Av | 5:00 PM to 6:00 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 2,046 | 13% | 16,200 | 12% | 17,400 | 9% | 23,580 |
| Broadway local | Cortlandt St | City Hall | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 17.0 | 2,037 | 10% | 20,500 | 8% | 24,300 | 6% | 32,334 |
| White Plains Rd local | Allerton Av | Burke Av | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 2,035 | 18% | 11,500 | 15% | 13,200 | 12% | 17,400 |
| Myrtle Av | Forest Av | Seneca Av | 7:15 AM to 8:15 AM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 2,034 | 32% | 6,440 | 25% | 8,120 | 18% | 11,004 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 231 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 2,021 | 16% | 12,600 | 15% | 13,200 | 12% | 17,400 |
| Fulton St local | Ralph Av | Utica Av | 7:15 AM to 8:15 AM | 6 ![C](/src/mta_od_data/bullets/C.svg) | 6.0 | 2,011 | 32% | 6,246 | 26% | 7,876 | 19% | 10,863 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 20 Av | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 2,000 | 16% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| Broadway local | Canal St | City Hall | 5:00 PM to 6:00 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) 6 ![W](/src/mta_od_data/bullets/W.svg) | 16.0 | 1,993 | 10% | 19,220 | 9% | 22,900 | 7% | 30,522 |
| 8 Av: Inwood-207 St to 168 St | 181 St | 190 St | 5:15 PM to 6:15 PM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,992 | 16% | 12,500 | 14% | 14,500 | 10% | 20,250 |
| Myrtle Av | Myrtle-Wyckoff Avs | Seneca Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,991 | 27% | 7,360 | 21% | 9,280 | 16% | 12,576 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Rockaway Blvd | 6:45 AM to 7:45 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,987 | 18% | 10,850 | 15% | 13,050 | 11% | 18,225 |
| Myrtle Av | Myrtle-Wyckoff Avs | Knickerbocker Av | 7:30 AM to 8:30 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,978 | 27% | 7,360 | 21% | 9,280 | 16% | 12,576 |
| Concourse local | 182-183 Sts | Fordham Rd | 3:30 PM to 4:30 PM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,976 | 13% | 14,900 | 11% | 18,500 | 8% | 24,834 |
| Canarsie | Livonia Av | New Lots Av | 5:00 PM to 6:00 PM | 14 ![L](/src/mta_od_data/bullets/L.svg) | 14.0 | 1,967 | 12% | 15,920 | 12% | 16,240 | 9% | 22,008 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Sutter Av-Rutland Rd | Saratoga Av | 4:30 PM to 5:30 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,949 | 30% | 6,500 | 25% | 7,700 | 19% | 10,150 |
| Pelham local | Hunts Point Av | Whitlock Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,945 | 26% | 7,600 | 22% | 8,800 | 17% | 11,600 |
| Astoria | Astoria Blvd | Astoria-Ditmars Blvd | 5:30 PM to 6:30 PM | 7 ![N](/src/mta_od_data/bullets/N.svg) 7 ![W](/src/mta_od_data/bullets/W.svg) | 14.0 | 1,942 | 10% | 19,280 | 10% | 19,600 | 8% | 25,368 |
| Queens Blvd: Jamaica Center-Parsons/Archer to Briarwood | Sutphin Blvd-Archer Av-JFK Airport | Jamaica Center-Parsons/Archer | 3:45 PM to 4:45 PM | 10 ![E](/src/mta_od_data/bullets/E.svg) | 10.0 | 1,941 | 16% | 12,500 | 13% | 14,500 | 10% | 19,650 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | Gun Hill Rd | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,936 | 12% | 16,700 | 10% | 18,700 | 8% | 24,650 |
| Myrtle Av | Central Av | Knickerbocker Av | 4:45 PM to 5:45 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,930 | 26% | 7,360 | 21% | 9,280 | 15% | 12,576 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Sheepshead Bay | Brighton Beach | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 18.0 | 1,923 | 9% | 21,690 | 7% | 25,650 | 6% | 34,533 |
| Nassau St | Fulton St | Chambers St | 5:15 PM to 6:15 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 1,916 | 19% | 10,000 | 17% | 11,600 | 12% | 15,720 |
| Sea Beach | Kings Hwy | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,915 | 15% | 12,400 | 14% | 14,000 | 11% | 18,120 |
| Canarsie | Canarsie-Rockaway Pkwy | East 105 St | 7:00 AM to 8:00 AM | 10 ![L](/src/mta_od_data/bullets/L.svg) | 10.0 | 1,914 | 19% | 10,000 | 17% | 11,600 | 12% | 15,720 |
| Brighton express | Kings Hwy | Sheepshead Bay | 5:30 PM to 6:30 PM | 9 ![B](/src/mta_od_data/bullets/B.svg) | 9.0 | 1,912 | 18% | 10,850 | 15% | 13,050 | 10% | 18,225 |
| Concourse local | Tremont Av | 174-175 Sts | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,908 | 24% | 7,960 | 11% | 17,000 | 8% | 22,596 |
| Fulton St local | Nostrand Av | Kingston-Throop Avs | 11:00 PM to 12:00 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,907 | 58% | 3,300 | 22% | 8,700 | 16% | 12,150 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | 190 St | 7:15 AM to 8:15 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,892 | 17% | 10,850 | 14% | 13,050 | 10% | 18,225 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Westchester Sq-E Tremont Av | 7:00 AM to 8:00 AM | 12 ![6X](/src/mta_od_data/bullets/6X.svg) | 12.0 | 1,888 | 15% | 12,600 | 14% | 13,200 | 11% | 17,400 |
| Culver: Hoyt-Schermerhorn Sts to Bergen St | Bergen St | Hoyt-Schermerhorn Sts | 5:30 PM to 6:30 PM | 7 ![G](/src/mta_od_data/bullets/G.svg) | 7.0 | 1,877 | 47% | 4,025 | 37% | 5,075 | 26% | 7,088 |
| Broadway-7 Av local | Franklin St | Chambers St | 5:15 PM to 6:15 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 1,863 | 11% | 16,500 | 11% | 16,500 | 9% | 21,750 |
| Brighton local | Neck Rd | Avenue U | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,857 | 15% | 12,400 | 13% | 14,000 | 10% | 18,120 |
| 4 Av: 59 St to Bay Ridge-95 St | 77 St | 86 St | 5:30 PM to 6:30 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 1,850 | 15% | 12,500 | 13% | 14,500 | 9% | 19,650 |
| Nostrand Av | Newkirk Av-Little Haiti | Flatbush Av-Brooklyn College | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 7 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,848 | 11% | 16,500 | 10% | 18,700 | 7% | 24,650 |
| Culver local | Avenue P | Avenue N | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,844 | 13% | 14,350 | 12% | 15,950 | 9% | 21,615 |
| Fulton St local | Rockaway Av | Ralph Av | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,833 | 68% | 2,698 | 26% | 7,113 | 18% | 9,910 |
| Pelham local | Whitlock Av | Elder Av | 3:45 PM to 4:45 PM | 8 ![6](/src/mta_od_data/bullets/6.svg) | 8.0 | 1,822 | 24% | 7,600 | 21% | 8,800 | 16% | 11,600 |
| Brighton local | Avenue U | Neck Rd | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,821 | 17% | 10,840 | 14% | 12,600 | 11% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Aqueduct Racetrack | 7:00 AM to 8:00 AM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,820 | 17% | 10,850 | 14% | 13,050 | 10% | 18,225 |
| Fulton St local | Kingston-Throop Avs | Utica Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,818 | 55% | 3,300 | 21% | 8,700 | 15% | 12,150 |
| White Plains Rd local | Burke Av | Gun Hill Rd | 4:45 PM to 5:45 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 3 ![5](/src/mta_od_data/bullets/5.svg) | 12.0 | 1,816 | 16% | 11,500 | 14% | 13,200 | 10% | 17,400 |
| Culver local | Ditmas Av | 18 Av | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,812 | 11% | 16,200 | 10% | 17,400 | 8% | 23,580 |
| Broadway-7 Av: Chambers St to South Ferry | South Ferry | Rector St | 4:45 PM to 5:45 PM | 15 ![1](/src/mta_od_data/bullets/1.svg) | 15.0 | 1,805 | 11% | 16,500 | 11% | 16,500 | 8% | 21,750 |
| Myrtle Av | Knickerbocker Av | Myrtle-Wyckoff Avs | 5:45 PM to 6:45 PM | 7 ![M](/src/mta_od_data/bullets/M.svg) | 7.0 | 1,790 | 28% | 6,440 | 22% | 8,120 | 16% | 11,004 |
| Jamaica: Jamaica Center-Parsons/Archer to 121 St | Sutphin Blvd-Archer Av-JFK Airport | Jamaica Center-Parsons/Archer | 5:45 PM to 6:45 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,777 | 15% | 11,480 | 14% | 12,760 | 10% | 17,292 |
| Concourse local | Fordham Rd | Kingsbridge Rd | 5:15 PM to 6:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 7 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,770 | 10% | 17,330 | 8% | 21,350 | 6% | 28,671 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Rockaway Av | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,759 | 19% | 9,200 | 16% | 11,000 | 12% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Castle Hill Av | Zerega Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,729 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Canarsie | New Lots Av | East 105 St | 5:15 PM to 6:15 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,725 | 9% | 18,560 | 9% | 18,560 | 7% | 25,152 |
| Fulton St local | Broadway Junction | Rockaway Av | 5:00 AM to 6:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,725 | 64% | 2,698 | 24% | 7,113 | 17% | 9,910 |
| Dyre Av | E 180 St | Morris Park | 4:30 PM to 5:30 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,717 | 23% | 7,600 | 20% | 8,800 | 15% | 11,600 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK Airport | Aqueduct-N Conduit Av | 7:15 AM to 8:15 AM | 11 ![A](/src/mta_od_data/bullets/A.svg) | 11.0 | 1,715 | 12% | 14,350 | 11% | 15,950 | 8% | 22,275 |
| Culver local | Avenue I | Bay Pkwy | 5:15 PM to 6:15 PM | 11 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 13.0 | 1,700 | 9% | 18,050 | 9% | 18,850 | 7% | 25,545 |
| Broadway: Canal St to Prince St | Prince St | Canal St | 11:45 PM to 12:45 AM | 5 ![Q](/src/mta_od_data/bullets/Q.svg) | 5.0 | 1,687 | 47% | 3,600 | 24% | 7,000 | 19% | 9,060 |
| Myrtle Av | Seneca Av | Forest Av | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,685 | 23% | 7,360 | 18% | 9,280 | 13% | 12,576 |
| Jerome Av local | Kingsbridge Rd | Bedford Park Blvd-Lehman College | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 1,668 | 15% | 11,300 | 14% | 12,100 | 10% | 15,950 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | Rockaway Blvd | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,647 | 29% | 5,750 | 23% | 7,250 | 16% | 10,125 |
| Concourse local | 182-183 Sts | Tremont Av | 3:00 PM to 4:00 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 4 ![B](/src/mta_od_data/bullets/B.svg) | 12.0 | 1,640 | 21% | 7,960 | 10% | 17,000 | 7% | 22,596 |
| Pelham local | Parkchester | St Lawrence Av | 3:00 PM to 4:00 PM | 18 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 1,631 | 18% | 9,000 | 8% | 19,800 | 6% | 26,100 |
| Sea Beach | Bay Pkwy | Kings Hwy | 5:15 PM to 6:15 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 1,619 | 17% | 9,280 | 14% | 11,200 | 11% | 14,496 |
| Culver local | 18 Av | Avenue I | 5:30 PM to 6:30 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,611 | 10% | 16,200 | 9% | 17,400 | 7% | 23,580 |
| SAS Phase 1 | 86 St | 96 St | 5:45 PM to 6:45 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) 1 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,606 | 13% | 11,960 | 11% | 14,000 | 9% | 18,120 |
| Culver local | Bay Pkwy | Avenue N | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,605 | 10% | 16,200 | 9% | 17,400 | 7% | 23,580 |
| Myrtle Av | Fresh Pond Rd | Forest Av | 7:15 AM to 8:15 AM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,586 | 22% | 7,360 | 17% | 9,280 | 13% | 12,576 |
| West End: 36 St to Coney Island-Stillwell Av | 20 Av | Bay Pkwy | 5:30 PM to 6:30 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,572 | 13% | 12,400 | 11% | 14,000 | 9% | 18,120 |
| Fulton St local | Liberty Av | Broadway Junction | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,571 | 71% | 2,200 | 27% | 5,800 | 19% | 8,100 |
| Concourse local | Bedford Park Blvd | Kingsbridge Rd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,559 | 10% | 14,900 | 8% | 18,500 | 6% | 24,834 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Rockaway Blvd | Aqueduct Racetrack | 4:45 PM to 5:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,559 | 17% | 9,200 | 13% | 11,600 | 10% | 16,200 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct Racetrack | Aqueduct-N Conduit Av | 4:45 PM to 5:45 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,559 | 17% | 9,200 | 13% | 11,600 | 10% | 16,200 |
| Jerome Av local | Mosholu Pkwy | Bedford Park Blvd-Lehman College | 7:00 AM to 8:00 AM | 12 ![4](/src/mta_od_data/bullets/4.svg) | 12.0 | 1,555 | 12% | 12,600 | 12% | 13,200 | 9% | 17,400 |
| 8 Av: Canal St to World Trade Center | World Trade Center | Canal St | 5:00 PM to 6:00 PM | 14 ![E](/src/mta_od_data/bullets/E.svg) | 14.0 | 1,553 | 8% | 19,900 | 8% | 20,300 | 6% | 27,510 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 219 St | 7:00 AM to 8:00 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 1,545 | 9% | 16,700 | 8% | 18,700 | 6% | 24,650 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Saratoga Av | Rockaway Av | 4:45 PM to 5:45 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,541 | 24% | 6,500 | 20% | 7,700 | 15% | 10,150 |
| Fulton St local | Utica Av | Ralph Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,532 | 46% | 3,300 | 18% | 8,700 | 13% | 12,150 |
| Pelham: Pelham Bay Park to Parkchester | Zerega Av | Westchester Sq-E Tremont Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,532 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Culver express | 7 Av | Jay St-MetroTech | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,523 | 66% | 2,300 | 53% | 2,900 | 39% | 3,930 |
| Fulton St local | Van Siclen Av | Liberty Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 1,517 | 69% | 2,200 | 26% | 5,800 | 19% | 8,100 |
| Dyre Av | Gun Hill Rd | Pelham Pkwy | 7:30 AM to 8:30 AM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 1,516 | 20% | 7,600 | 17% | 8,800 | 13% | 11,600 |
| Queens Blvd local | 67 Av | 63 Dr-Rego Park | 10:45 PM to 11:45 PM | 7 ![F](/src/mta_od_data/bullets/F.svg) 6 ![E](/src/mta_od_data/bullets/E.svg) | 13.0 | 1,506 | 21% | 7,150 | 8% | 18,850 | 6% | 25,545 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Howard Beach-JFK Airport | 7:00 AM to 8:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,498 | 12% | 12,500 | 10% | 14,500 | 7% | 20,250 |
| 8 Av: Inwood-207 St to 168 St | 190 St | Dyckman St | 5:30 PM to 6:30 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,497 | 14% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | 231 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 1,492 | 8% | 17,600 | 8% | 17,600 | 6% | 23,200 |
| 8 Av: Canal St to World Trade Center | Canal St | World Trade Center | 8:00 AM to 9:00 AM | 16 ![E](/src/mta_od_data/bullets/E.svg) | 16.0 | 1,481 | 6% | 23,200 | 6% | 23,200 | 5% | 31,440 |
| Broadway-7 Av: Chambers St to South Ferry | Rector St | South Ferry | 8:15 AM to 9:15 AM | 18 ![1](/src/mta_od_data/bullets/1.svg) | 18.0 | 1,472 | 7% | 19,800 | 7% | 19,800 | 6% | 26,100 |
| Culver local | Kings Hwy | Avenue P | 7:15 AM to 8:15 AM | 9 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 11.0 | 1,461 | 10% | 14,350 | 9% | 15,950 | 7% | 21,615 |
| Fulton St local | Shepherd Av | Van Siclen Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,456 | 54% | 2,698 | 20% | 7,113 | 15% | 9,910 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Middletown Rd | 7:00 AM to 8:00 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 1,449 | 13% | 11,300 | 12% | 12,100 | 9% | 15,950 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Junius St | 7:00 AM to 8:00 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,441 | 16% | 9,200 | 13% | 11,000 | 10% | 14,500 |
| Dyre Av | Morris Park | Pelham Pkwy | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,437 | 22% | 6,500 | 19% | 7,700 | 14% | 10,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | Brighton Beach | 7:15 AM to 8:15 AM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,435 | 12% | 12,400 | 10% | 14,000 | 8% | 18,120 |
| Fulton St local | Ralph Av | Rockaway Av | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,430 | 43% | 3,300 | 16% | 8,700 | 12% | 12,150 |
| Brighton local | Neck Rd | Sheepshead Bay | 3:30 PM to 4:30 PM | 8 ![Q](/src/mta_od_data/bullets/Q.svg) | 8.0 | 1,427 | 15% | 9,280 | 13% | 11,200 | 10% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Aqueduct-N Conduit Av | Howard Beach-JFK Airport | 5:15 PM to 6:15 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,423 | 13% | 10,850 | 11% | 13,050 | 8% | 18,225 |
| Canarsie | East 105 St | Canarsie-Rockaway Pkwy | 5:30 PM to 6:30 PM | 16 ![L](/src/mta_od_data/bullets/L.svg) | 16.0 | 1,400 | 8% | 18,560 | 8% | 18,560 | 6% | 25,152 |
| Queens Blvd local | Forest Hills-71 Av | 67 Av | 10:45 PM to 11:45 PM | 6 ![E](/src/mta_od_data/bullets/E.svg) 6 ![F](/src/mta_od_data/bullets/F.svg) | 12.0 | 1,393 | 21% | 6,600 | 8% | 17,400 | 6% | 23,580 |
| Broadway: Canal St to Prince St | Canal St | Prince St | 5:00 AM to 6:00 AM | 4 ![Q](/src/mta_od_data/bullets/Q.svg) | 4.0 | 1,391 | 48% | 2,880 | 25% | 5,600 | 19% | 7,248 |
| Concourse local | Fordham Rd | 182-183 Sts | 3:15 PM to 4:15 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) 5 ![B](/src/mta_od_data/bullets/B.svg) | 13.0 | 1,389 | 16% | 8,510 | 8% | 18,450 | 6% | 24,621 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | 104 St | 7:00 AM to 8:00 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,387 | 24% | 5,750 | 19% | 7,250 | 14% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Gun Hill Rd | 219 St | 5:30 PM to 6:30 PM | 10 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,370 | 9% | 14,500 | 8% | 16,500 | 6% | 21,750 |
| Culver local | Avenue N | Avenue P | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,366 | 8% | 16,200 | 8% | 17,400 | 6% | 23,580 |
| 8 Av local | 155 St | 145 St | 7:45 AM to 8:45 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,351 | 19% | 7,287 | 15% | 9,188 | 11% | 12,673 |
| Fulton St local | Euclid Av | Shepherd Av | 4:45 AM to 5:45 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 1 ![C](/src/mta_od_data/bullets/C.svg) | 5.0 | 1,348 | 50% | 2,698 | 19% | 7,113 | 14% | 9,910 |
| Fulton St local | Rockaway Av | Broadway Junction | 11:15 PM to 12:15 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,332 | 40% | 3,300 | 15% | 8,700 | 11% | 12,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Rockaway Av | Junius St | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,322 | 20% | 6,500 | 17% | 7,700 | 13% | 10,150 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Rockaway Blvd | 104 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,317 | 19% | 6,900 | 15% | 8,700 | 11% | 12,150 |
| Lexington Av local | Spring St | Canal St | 5:15 PM to 6:15 PM | 16 ![6](/src/mta_od_data/bullets/6.svg) | 16.0 | 1,312 | 7% | 17,600 | 7% | 17,600 | 6% | 23,200 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Broad Channel | 6:30 AM to 7:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,299 | 19% | 6,900 | 15% | 8,700 | 11% | 12,150 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Brighton Beach | Ocean Pkwy | 5:45 PM to 6:45 PM | 10 ![Q](/src/mta_od_data/bullets/Q.svg) | 10.0 | 1,297 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Pelham local | Elder Av | Morrison Av-Soundview | 7:45 AM to 8:45 AM | 14 ![6](/src/mta_od_data/bullets/6.svg) | 14.0 | 1,277 | 8% | 15,200 | 8% | 15,400 | 6% | 20,300 |
| Pelham local | St Lawrence Av | Parkchester | 8:00 AM to 9:00 AM | 15 ![6](/src/mta_od_data/bullets/6.svg) | 15.0 | 1,266 | 8% | 16,500 | 8% | 16,500 | 6% | 21,750 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | 225 St | 6:45 AM to 7:45 AM | 12 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 18.0 | 1,242 | 7% | 18,000 | 6% | 19,800 | 5% | 26,100 |
| 8 Av local | 145 St | 135 St | 4:30 PM to 5:30 PM | 6 ![C](/src/mta_od_data/bullets/C.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 1,236 | 13% | 9,696 | 10% | 12,226 | 7% | 16,938 |
| Pelham: Pelham Bay Park to Parkchester | Westchester Sq-E Tremont Av | Middletown Rd | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,222 | 16% | 7,600 | 14% | 8,800 | 11% | 11,600 |
| Concourse local | Kingsbridge Rd | Bedford Park Blvd | 5:30 PM to 6:30 PM | 9 ![D](/src/mta_od_data/bullets/D.svg) 6 ![B](/src/mta_od_data/bullets/B.svg) | 15.0 | 1,221 | 7% | 17,740 | 6% | 21,300 | 4% | 28,458 |
| Sea Beach | Avenue U | Kings Hwy | 7:30 AM to 8:30 AM | 10 ![N](/src/mta_od_data/bullets/N.svg) | 10.0 | 1,219 | 10% | 12,400 | 9% | 14,000 | 7% | 18,120 |
| Jerome Av local | Bedford Park Blvd-Lehman College | Mosholu Pkwy | 4:30 PM to 5:30 PM | 10 ![4](/src/mta_od_data/bullets/4.svg) | 10.0 | 1,218 | 12% | 10,000 | 11% | 11,000 | 8% | 14,500 |
| Brighton local | Sheepshead Bay | Neck Rd | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,211 | 11% | 10,840 | 10% | 12,600 | 7% | 16,308 |
| Sea Beach | Kings Hwy | Avenue U | 4:45 PM to 5:45 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 1,201 | 11% | 10,840 | 10% | 12,600 | 7% | 16,308 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | Ocean Pkwy | W 8 St-NY Aquarium | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,179 | 11% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Culver express | Church Av | 7 Av | 7:00 AM to 8:00 AM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 1,178 | 51% | 2,300 | 41% | 2,900 | 30% | 3,930 |
| Fulton St local | Liberty Av | Van Siclen Av | 11:15 PM to 12:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,175 | 31% | 3,850 | 12% | 10,150 | 8% | 14,175 |
| Pelham local | Morrison Av-Soundview | St Lawrence Av | 7:45 AM to 8:45 AM | 13 ![6](/src/mta_od_data/bullets/6.svg) | 13.0 | 1,174 | 8% | 13,900 | 8% | 14,300 | 6% | 18,850 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 219 St | 225 St | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 1,166 | 8% | 14,200 | 7% | 16,500 | 5% | 21,750 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Kings Hwy | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,163 | 7% | 16,200 | 7% | 17,400 | 5% | 23,580 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 231 St | 238 St | 4:45 PM to 5:45 PM | 12 ![1](/src/mta_od_data/bullets/1.svg) | 12.0 | 1,153 | 9% | 12,600 | 9% | 13,200 | 7% | 17,400 |
| Myrtle Av | Forest Av | Fresh Pond Rd | 5:00 PM to 6:00 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 1,151 | 16% | 7,360 | 12% | 9,280 | 9% | 12,576 |
| Brighton: Sheepshead Bay to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Ocean Pkwy | 7:45 AM to 8:45 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 1,135 | 10% | 10,840 | 9% | 12,600 | 7% | 16,308 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 67 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 1,128 | 14% | 8,050 | 11% | 10,150 | 8% | 14,175 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Howard Beach-JFK Airport | Broad Channel | 5:00 PM to 6:00 PM | 8 ![A](/src/mta_od_data/bullets/A.svg) | 8.0 | 1,127 | 12% | 9,200 | 10% | 11,600 | 7% | 16,200 |
| Dyre Av | Pelham Pkwy | Gun Hill Rd | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 1,119 | 17% | 6,500 | 15% | 7,700 | 11% | 10,150 |
| 8 Av local | 163 St-Amsterdam Av | 155 St | 7:15 AM to 8:15 AM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 1,115 | 15% | 7,287 | 12% | 9,188 | 9% | 12,673 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay Pkwy | 7:15 AM to 8:15 AM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 1,112 | 9% | 12,400 | 8% | 14,000 | 6% | 18,120 |
| Culver local | Avenue P | Kings Hwy | 5:15 PM to 6:15 PM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 1,096 | 7% | 16,200 | 6% | 17,400 | 5% | 23,580 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 104 St | 111 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,096 | 16% | 6,900 | 13% | 8,700 | 9% | 12,150 |
| 8 Av local | 135 St | 145 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,095 | 40% | 2,750 | 15% | 7,250 | 11% | 10,125 |
| Fulton St local | Broadway Junction | Liberty Av | 11:30 PM to 12:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 1,077 | 33% | 3,300 | 12% | 8,700 | 9% | 12,150 |
| Nassau St | Fulton St | Broad St | 8:15 AM to 9:15 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,074 | 9% | 11,480 | 8% | 12,760 | 6% | 17,292 |
| 8 Av: Inwood-207 St to 168 St | Inwood-207 St | Dyckman St | 8:00 AM to 9:00 AM | 10 ![A](/src/mta_od_data/bullets/A.svg) | 10.0 | 1,040 | 8% | 12,500 | 7% | 14,500 | 5% | 20,250 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | Ozone Park-Lefferts Blvd | 111 St | 6:45 AM to 7:45 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 1,030 | 18% | 5,750 | 14% | 7,250 | 10% | 10,125 |
| Nassau St | Broad St | Fulton St | 5:00 PM to 6:00 PM | 6 ![J](/src/mta_od_data/bullets/J.svg) 5 ![Z](/src/mta_od_data/bullets/Z.svg) | 11.0 | 1,029 | 9% | 11,480 | 8% | 12,760 | 6% | 17,292 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Junius St | Pennsylvania Av | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 1,026 | 16% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | Pennsylvania Av | 7:00 AM to 8:00 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 10.0 | 1,012 | 11% | 9,200 | 9% | 11,000 | 7% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Middletown Rd | Buhre Av | 4:45 PM to 5:45 PM | 8 ![6X](/src/mta_od_data/bullets/6X.svg) | 8.0 | 1,003 | 13% | 7,600 | 11% | 8,800 | 9% | 11,600 |
| Culver express | Jay St-MetroTech | 7 Av | 5:00 PM to 6:00 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 998 | 43% | 2,300 | 34% | 2,900 | 25% | 3,930 |
| 8 Av local | 155 St | 163 St-Amsterdam Av | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 986 | 36% | 2,750 | 14% | 7,250 | 10% | 10,125 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Broad Channel | Beach 67 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 985 | 14% | 6,900 | 11% | 8,700 | 8% | 12,150 |
| Fulton St local | Van Siclen Av | Shepherd Av | 11:30 PM to 12:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 983 | 30% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| Queens Blvd express | Parsons Blvd | Kew Gardens-Union Tpke | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 980 | 28% | 3,450 | 23% | 4,350 | 17% | 5,895 |
| Dyre Av | Baychester Av | Gun Hill Rd | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 974 | 15% | 6,500 | 13% | 7,700 | 10% | 10,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Avenue U | 7:00 AM to 8:00 AM | 10 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 12.0 | 964 | 6% | 16,200 | 6% | 17,400 | 4% | 23,580 |
| Jamaica: Jamaica Center-Parsons/Archer to 121 St | Jamaica Center-Parsons/Archer | Sutphin Blvd-Archer Av-JFK Airport | 7:00 AM to 8:00 AM | 6 ![J](/src/mta_od_data/bullets/J.svg) 4 ![Z](/src/mta_od_data/bullets/Z.svg) | 10.0 | 957 | 10% | 10,000 | 8% | 11,600 | 6% | 15,720 |
| Fulton St local | Shepherd Av | Euclid Av | 11:30 PM to 12:30 AM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 930 | 28% | 3,300 | 11% | 8,700 | 8% | 12,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 225 St | 233 St | 5:30 PM to 6:30 PM | 9 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 15.0 | 917 | 6% | 14,200 | 6% | 16,500 | 4% | 21,750 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 8:00 AM to 9:00 AM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 909 | 8% | 10,840 | 7% | 12,600 | 6% | 16,308 |
| Fulton St: Euclid Av to Ozone Park-Lefferts Blvd | 111 St | Ozone Park-Lefferts Blvd | 5:15 PM to 6:15 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 903 | 13% | 6,900 | 10% | 8,700 | 7% | 12,150 |
| Brighton: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 5:15 PM to 6:15 PM | 9 ![Q](/src/mta_od_data/bullets/Q.svg) | 9.0 | 894 | 8% | 10,840 | 7% | 12,600 | 5% | 16,308 |
| 8 Av: Inwood-207 St to 168 St | Dyckman St | Inwood-207 St | 5:45 PM to 6:45 PM | 9 ![A](/src/mta_od_data/bullets/A.svg) | 9.0 | 887 | 8% | 10,850 | 7% | 13,050 | 5% | 18,225 |
| 8 Av local | 163 St-Amsterdam Av | 168 St | 11:30 PM to 12:30 AM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 878 | 32% | 2,750 | 12% | 7,250 | 9% | 10,125 |
| West End: 36 St to Coney Island-Stillwell Av | Bay Pkwy | 25 Av | 5:30 PM to 6:30 PM | 10 ![D](/src/mta_od_data/bullets/D.svg) | 10.0 | 874 | 7% | 12,400 | 6% | 14,000 | 5% | 18,120 |
| 8 Av local | 145 St | 155 St | 11:30 PM to 12:30 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) | 4.0 | 868 | 39% | 2,200 | 15% | 5,800 | 11% | 8,100 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 60 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 845 | 11% | 8,050 | 8% | 10,150 | 6% | 14,175 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | 233 St | 7:15 AM to 8:15 AM | 11 ![2](/src/mta_od_data/bullets/2.svg) 6 ![5](/src/mta_od_data/bullets/5.svg) | 17.0 | 842 | 5% | 16,700 | 5% | 18,700 | 3% | 24,650 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Norwood-205 St | Bedford Park Blvd | 7:00 AM to 8:00 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 836 | 10% | 8,000 | 9% | 9,800 | 7% | 12,684 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Van Cortlandt Park-242 St | 238 St | 7:00 AM to 8:00 AM | 10 ![1](/src/mta_od_data/bullets/1.svg) | 10.0 | 822 | 8% | 10,000 | 7% | 11,000 | 6% | 14,500 |
| Pelham: Pelham Bay Park to Parkchester | Pelham Bay Park | Buhre Av | 7:15 AM to 8:15 AM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 822 | 7% | 11,300 | 7% | 12,100 | 5% | 15,950 |
| Lexington Av local | Brooklyn Bridge-City Hall | Canal St | 5:00 PM to 6:00 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) 7 ![6](/src/mta_od_data/bullets/6.svg) | 18.0 | 818 | 4% | 19,800 | 4% | 19,800 | 3% | 26,100 |
| 8 Av local | 168 St | 163 St-Amsterdam Av | 3:45 PM to 4:45 PM | 7 ![C](/src/mta_od_data/bullets/C.svg) | 7.0 | 799 | 11% | 7,287 | 9% | 9,188 | 6% | 12,673 |
| Jerome Av local | Woodlawn | Mosholu Pkwy | 7:30 AM to 8:30 AM | 13 ![4](/src/mta_od_data/bullets/4.svg) | 13.0 | 797 | 6% | 13,900 | 6% | 14,300 | 4% | 18,850 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 67 St | Beach 60 St | 5:30 PM to 6:30 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 794 | 12% | 6,900 | 9% | 8,700 | 7% | 12,150 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Kings Hwy | Avenue U | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 793 | 10% | 8,050 | 8% | 10,150 | 6% | 13,755 |
| Sea Beach | Avenue U | 86 St | 5:15 PM to 6:15 PM | 9 ![N](/src/mta_od_data/bullets/N.svg) | 9.0 | 786 | 7% | 10,840 | 6% | 12,600 | 5% | 16,308 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | 135 St | 7:15 AM to 8:15 AM | 11 ![3](/src/mta_od_data/bullets/3.svg) | 11.0 | 784 | 7% | 11,300 | 6% | 12,100 | 5% | 15,950 |
| Culver express | 7 Av | Church Av | 5:15 PM to 6:15 PM | 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 2.0 | 781 | 34% | 2,300 | 27% | 2,900 | 20% | 3,930 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 44 St | 7:00 AM to 8:00 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 773 | 10% | 8,050 | 8% | 10,150 | 5% | 14,175 |
| 4 Av: 59 St to Bay Ridge-95 St | Bay Ridge-95 St | 86 St | 7:00 AM to 8:00 AM | 9 ![R](/src/mta_od_data/bullets/R.svg) | 9.0 | 754 | 7% | 10,850 | 6% | 13,050 | 4% | 17,685 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | Avenue X | 7:00 AM to 8:00 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 9.0 | 735 | 7% | 10,850 | 6% | 13,050 | 4% | 17,685 |
| Sea Beach | 86 St | Avenue U | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 721 | 8% | 9,280 | 6% | 11,200 | 5% | 14,496 |
| Queens Blvd express | Jamaica-179 St | Parsons Blvd | 7:00 AM to 8:00 AM | 3 ![E](/src/mta_od_data/bullets/E.svg) | 3.0 | 698 | 20% | 3,450 | 16% | 4,350 | 12% | 5,895 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Pennsylvania Av | Van Siclen Av | 4:15 PM to 5:15 PM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 693 | 11% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Dyre Av | Gun Hill Rd | Baychester Av | 5:15 PM to 6:15 PM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 691 | 11% | 6,500 | 9% | 7,700 | 7% | 10,150 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Beach 36 St | 7:15 AM to 8:15 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 683 | 8% | 8,050 | 7% | 10,150 | 5% | 14,175 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | New Lots Av | Van Siclen Av | 6:45 AM to 7:45 AM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![2](/src/mta_od_data/bullets/2.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) 1 ![5](/src/mta_od_data/bullets/5.svg) | 11.0 | 680 | 7% | 10,300 | 6% | 12,100 | 4% | 15,950 |
| Jerome Av local | Mosholu Pkwy | Woodlawn | 3:45 PM to 4:45 PM | 11 ![4](/src/mta_od_data/bullets/4.svg) | 11.0 | 672 | 6% | 11,300 | 6% | 12,100 | 4% | 15,950 |
| 4 Av: 59 St to Bay Ridge-95 St | 86 St | Bay Ridge-95 St | 5:15 PM to 6:15 PM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 650 | 5% | 12,500 | 4% | 14,500 | 3% | 19,650 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 238 St | Van Cortlandt Park-242 St | 5:00 PM to 6:00 PM | 13 ![1](/src/mta_od_data/bullets/1.svg) | 13.0 | 630 | 5% | 13,900 | 4% | 14,300 | 3% | 18,850 |
| Concourse: Norwood-205 St to Bedford Park Blvd | Bedford Park Blvd | Norwood-205 St | 4:30 PM to 5:30 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 625 | 7% | 9,280 | 6% | 11,200 | 4% | 14,496 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue U | Avenue X | 4:45 PM to 5:45 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 623 | 9% | 6,900 | 7% | 8,700 | 5% | 11,790 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 60 St | Beach 44 St | 5:15 PM to 6:15 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 617 | 11% | 5,750 | 9% | 7,250 | 6% | 10,125 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | W 8 St-NY Aquarium | Neptune Av | 7:30 AM to 8:30 AM | 7 ![F](/src/mta_od_data/bullets/F.svg) 1 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 604 | 7% | 9,200 | 5% | 11,600 | 4% | 15,720 |
| Dyre Av | Eastchester-Dyre Av | Baychester Av | 6:45 AM to 7:45 AM | 7 ![5](/src/mta_od_data/bullets/5.svg) | 7.0 | 601 | 9% | 6,500 | 8% | 7,700 | 6% | 10,150 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | 233 St | Nereid Av | 5:15 PM to 6:15 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) 5 ![5](/src/mta_od_data/bullets/5.svg) | 13.0 | 599 | 5% | 12,100 | 4% | 14,300 | 3% | 18,850 |
| Pelham: Pelham Bay Park to Parkchester | Buhre Av | Pelham Bay Park | 5:30 PM to 6:30 PM | 11 ![6X](/src/mta_od_data/bullets/6X.svg) | 11.0 | 578 | 5% | 11,300 | 5% | 12,100 | 4% | 15,950 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | 25 Av | 7:45 AM to 8:45 AM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 570 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Sea Beach | 86 St | Coney Island-Stillwell Av | 4:45 PM to 5:45 PM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 560 | 6% | 9,280 | 5% | 11,200 | 4% | 14,496 |
| Queens Blvd express | Kew Gardens-Union Tpke | Parsons Blvd | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 557 | 24% | 2,300 | 19% | 2,900 | 14% | 3,930 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Far Rockaway-Mott Av | Beach 25 St | 6:45 AM to 7:45 AM | 7 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 548 | 7% | 8,050 | 5% | 10,150 | 4% | 14,175 |
| Franklin Av Shuttle | Park Pl | Botanic Garden | 3:30 PM to 4:30 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 543 | 32% | 1,680 | 26% | 2,100 | 20% | 2,718 |
| Lexington Av local | Canal St | Brooklyn Bridge-City Hall | 6:15 PM to 7:15 PM | 17 ![6](/src/mta_od_data/bullets/6.svg) | 17.0 | 537 | 6% | 8,500 | 3% | 18,700 | 2% | 24,650 |
| Myrtle Av | Middle Village-Metropolitan Av | Fresh Pond Rd | 7:30 AM to 8:30 AM | 9 ![M](/src/mta_od_data/bullets/M.svg) | 9.0 | 536 | 6% | 8,680 | 5% | 10,440 | 4% | 14,148 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 44 St | Beach 36 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 528 | 8% | 6,900 | 6% | 8,700 | 4% | 12,150 |
| Lenox Av: Harlem-148 St to 96 St | 135 St | 145 St | 5:00 PM to 6:00 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 515 | 6% | 8,800 | 5% | 9,900 | 4% | 13,050 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | Coney Island-Stillwell Av | W 8 St-NY Aquarium | 7:00 AM to 8:00 AM | 6 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 8.0 | 499 | 5% | 9,200 | 4% | 11,600 | 3% | 15,720 |
| Franklin Av Shuttle | Franklin Av | Park Pl | 5:00 PM to 6:00 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 493 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Wakefield-241 St | Nereid Av | 7:00 AM to 8:00 AM | 10 ![2](/src/mta_od_data/bullets/2.svg) | 10.0 | 492 | 5% | 10,000 | 4% | 11,000 | 3% | 14,500 |
| Franklin Av Shuttle | Botanic Garden | Prospect Park | 7:45 AM to 8:45 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 487 | 29% | 1,680 | 23% | 2,100 | 18% | 2,718 |
| Eastern Pkwy: Crown Hts-Utica Av to New Lots Av | Van Siclen Av | New Lots Av | 5:15 PM to 6:15 PM | 8 ![3](/src/mta_od_data/bullets/3.svg) 1 ![4](/src/mta_od_data/bullets/4.svg) | 9.0 | 482 | 6% | 8,500 | 5% | 9,900 | 4% | 13,050 |
| Sea Beach | Coney Island-Stillwell Av | 86 St | 8:00 AM to 9:00 AM | 8 ![N](/src/mta_od_data/bullets/N.svg) | 8.0 | 482 | 5% | 9,280 | 4% | 11,200 | 3% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 36 St | Beach 25 St | 5:45 PM to 6:45 PM | 6 ![A](/src/mta_od_data/bullets/A.svg) | 6.0 | 467 | 7% | 6,900 | 5% | 8,700 | 4% | 12,150 |
| West End: 36 St to Coney Island-Stillwell Av | 25 Av | Bay 50 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 467 | 6% | 8,000 | 5% | 9,800 | 4% | 12,684 |
| Franklin Av Shuttle | Botanic Garden | Park Pl | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 448 | 27% | 1,680 | 21% | 2,100 | 16% | 2,718 |
| Myrtle Av | Fresh Pond Rd | Middle Village-Metropolitan Av | 5:15 PM to 6:15 PM | 8 ![M](/src/mta_od_data/bullets/M.svg) | 8.0 | 442 | 6% | 7,360 | 5% | 9,280 | 4% | 12,576 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Avenue X | Neptune Av | 4:30 PM to 5:30 PM | 6 ![F](/src/mta_od_data/bullets/F.svg) | 6.0 | 442 | 6% | 6,900 | 5% | 8,700 | 4% | 11,790 |
| Dyre Av | Baychester Av | Eastchester-Dyre Av | 4:45 PM to 5:45 PM | 8 ![5](/src/mta_od_data/bullets/5.svg) | 8.0 | 439 | 6% | 7,600 | 5% | 8,800 | 4% | 11,600 |
| Queens Blvd express | Parsons Blvd | Jamaica-179 St | 5:15 PM to 6:15 PM | 2 ![E](/src/mta_od_data/bullets/E.svg) | 2.0 | 434 | 19% | 2,300 | 15% | 2,900 | 11% | 3,930 |
| West End: 36 St to Coney Island-Stillwell Av | Coney Island-Stillwell Av | Bay 50 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 405 | 5% | 8,000 | 4% | 9,800 | 3% | 12,684 |
| Culver: Kings Hwy to W 8 St-NY Aquarium | Neptune Av | W 8 St-NY Aquarium | 5:30 PM to 6:30 PM | 5 ![F](/src/mta_od_data/bullets/F.svg) 2 ![FX](/src/mta_od_data/bullets/FX.svg) | 7.0 | 387 | 5% | 8,050 | 4% | 10,150 | 3% | 13,755 |
| Lenox Av: Harlem-148 St to 96 St | Harlem-148 St | 145 St | 7:15 AM to 8:15 AM | 7 ![3](/src/mta_od_data/bullets/3.svg) | 7.0 | 386 | 6% | 6,500 | 5% | 7,700 | 4% | 10,150 |
| Franklin Av Shuttle | Park Pl | Franklin Av | 5:15 PM to 6:15 PM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 381 | 23% | 1,680 | 18% | 2,100 | 14% | 2,718 |
| Franklin Av Shuttle | Prospect Park | Botanic Garden | 7:30 AM to 8:30 AM | 6 ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 6.0 | 365 | 22% | 1,680 | 17% | 2,100 | 13% | 2,718 |
| West End: 36 St to Coney Island-Stillwell Av | Bay 50 St | Coney Island-Stillwell Av | 2:45 PM to 3:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 359 | 6% | 5,760 | 3% | 11,200 | 2% | 14,496 |
| Rockaway: Rockaway Blvd to Far Rockaway-Mott Av | Beach 25 St | Far Rockaway-Mott Av | 4:00 PM to 5:00 PM | 5 ![A](/src/mta_od_data/bullets/A.svg) | 5.0 | 356 | 6% | 5,750 | 5% | 7,250 | 4% | 10,125 |
| White Plains Rd: Wakefield-241 St to Gun Hill Rd | Nereid Av | Wakefield-241 St | 4:30 PM to 5:30 PM | 8 ![2](/src/mta_od_data/bullets/2.svg) | 8.0 | 333 | 4% | 7,600 | 4% | 8,800 | 3% | 11,600 |
| Culver: W 8 St-NY Aquarium to Coney Island-Stillwell Av | W 8 St-NY Aquarium | Coney Island-Stillwell Av | 3:00 PM to 4:00 PM | 8 ![F](/src/mta_od_data/bullets/F.svg) | 8.0 | 276 | 6% | 4,400 | 2% | 11,600 | 2% | 15,720 |
| Lenox Av: Harlem-148 St to 96 St | 145 St | Harlem-148 St | 4:45 PM to 5:45 PM | 9 ![3](/src/mta_od_data/bullets/3.svg) | 9.0 | 266 | 3% | 8,800 | 3% | 9,900 | 2% | 13,050 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Broad Channel | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 241 | 4% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Broad Channel | Beach 90 St | 5:00 PM to 6:00 PM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 229 | 4% | 5,750 | 3% | 7,250 | 2% | 10,005 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 90 St | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 148 | 3% | 5,750 | 2% | 7,250 | 1% | 10,005 |
| Jerome Av express | 167 St | Burnside Av | 10:00 AM to 11:00 AM | 5 ![4](/src/mta_od_data/bullets/4.svg) | 5.0 | 146 | 6% | 2,500 | 3% | 5,500 | 2% | 7,250 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 90 St | Beach 98 St | 5:45 PM to 6:45 PM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 123 | 2% | 6,325 | 2% | 7,975 | 1% | 11,048 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Beach 98 St | 7:00 AM to 8:00 AM | 4 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 7.0 | 109 | 2% | 6,325 | 1% | 7,975 | 1% | 11,048 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 98 St | Beach 105 St | 5:30 PM to 6:30 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 72 | 1% | 5,175 | 1% | 6,525 | 1% | 9,022 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Rockaway Park-Beach 116 St | Beach 105 St | 7:15 AM to 8:15 AM | 4 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) 3 ![A](/src/mta_od_data/bullets/A.svg) | 7.0 | 68 | 1% | 5,750 | 1% | 7,250 | 1% | 10,005 |
| White Plains Rd express | E 180 St | Gun Hill Rd | 9:15 AM to 10:15 AM | 2 ![5](/src/mta_od_data/bullets/5.svg) | 2.0 | 62 | 6% | 1,000 | 3% | 2,200 | 2% | 2,900 |
| Rockaway: Broad Channel to Rockaway Park-Beach 116 St | Beach 105 St | Rockaway Park-Beach 116 St | 5:45 PM to 6:45 PM | 3 ![A](/src/mta_od_data/bullets/A.svg) 3 ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6.0 | 50 | 1% | 5,175 | 1% | 6,525 | 1% | 9,022 |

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
<summary><h2>Into Manhattan</h2></summary>

<details>
<summary>Table</summary>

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
| Concourse express | Tremont Av | 145 St | 7:15 AM to 8:15 AM | 7 ![D](/src/mta_od_data/bullets/D.svg) | 7.0 | 3,718 | 46% | 8,000 | 38% | 9,800 | 29% | 12,684 |
| Broadway: Whitehall St-South Ferry to DeKalb Av | Court St | Whitehall St-South Ferry | 8:15 AM to 9:15 AM | 10 ![R](/src/mta_od_data/bullets/R.svg) | 10.0 | 3,675 | 29% | 12,500 | 25% | 14,500 | 19% | 19,650 |
| Concourse local | 161 St-Yankee Stadium | 155 St | 7:15 AM to 8:15 AM | 6 ![B](/src/mta_od_data/bullets/B.svg) | 6.0 | 3,426 | 50% | 6,900 | 39% | 8,700 | 28% | 12,150 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | Marble Hill-225 St | 215 St | 7:15 AM to 8:15 AM | 16 ![1](/src/mta_od_data/bullets/1.svg) | 16.0 | 3,076 | 17% | 17,600 | 17% | 17,600 | 13% | 23,200 |
| **All, in its busiest hour** | | | 8:00 AM to 9:00 AM | | 334.0 | 181,913 | 44% | 415,886 | 43% | 422,596 | 32% | 564,991 |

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
| Concourse express | 145 St | Tremont Av | 4:45 PM to 5:45 PM | 8 ![D](/src/mta_od_data/bullets/D.svg) | 8.0 | 2,818 | 30% | 9,280 | 25% | 11,200 | 19% | 14,496 |
| Broadway-7 Av: Van Cortlandt Park-242 St to 96 St | 215 St | Marble Hill-225 St | 5:15 PM to 6:15 PM | 14 ![1](/src/mta_od_data/bullets/1.svg) | 14.0 | 2,497 | 16% | 15,200 | 16% | 15,400 | 12% | 20,300 |
| **All, in its busiest hour** | | | 5:15 PM to 6:15 PM | | 314.0 | 164,115 | 42% | 389,716 | 41% | 396,906 | 31% | 530,218 |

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
