# Ridership by Trip on Fridays

[Highest](../by_trip.md) | [Weekday](../weekday/by_trip.md) | [Monday](../monday/by_trip.md) | [Tuesday](../tuesday/by_trip.md) | [Wednesday](../wednesday/by_trip.md) | [Thursday](../thursday/by_trip.md) | **Friday** | [Weekend](../weekend/by_trip.md) | [Saturday](../saturday/by_trip.md) | [Sunday](../sunday/by_trip.md)

This report lists the most crowded trains of each route: those with the most riders on board at once.
Riders, including fare evaders, are for an average Friday, based on 5 Fridays, all counted as 2026-10-16, as `raptor assign-range` routes them.
A train's load is the number of riders on board between two stops, averaged over the days the train runs. It's counted as the same train on different dates if it has the same route, direction, first stop, departure time from that stop, and list of stops.
A train is only listed if it is fullest on its route's usual track, between two stops that at least a tenth of the route's trains stop at. For example, an R to 96 St that is fullest on Second Av is left out, but an E to Jamaica-179 St that is fullest on Queens Blvd is listed.

- Train: when the train leaves its first stop, and its first and last stops.
- Peak Load: the riders on board where the train is fullest.
- Peak Between: the two stops the train is between when it is fullest.
- Leaving At: when it leaves the first of those two stops.
- Days Run: the number of days the train ran, among the days that are averaged.

Produced by `mta-od-data ridership --by trip --month 2026-10 --each-day --markdown-out src/mta_od_data/ridership/2026-10/by_trip.md`.

## Table

<details>
<summary>Table</summary>

| Route | Train | Peak Load, Oct 2026 | Train Length (ft) | Peak per Car\* | Peak Between | Leaving At | Days Run |
| --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:32 AM Jamaica-179 St to Coney Island-Stillwell Av | 1,557 | 600 | 156 | Jackson Hts-Roosevelt Av to Queens Plaza | 8:52 AM | 5 |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:34 AM Jamaica Center to World Trade Center | 1,272 | 600 | 127 | Jackson Hts-Roosevelt Av to Queens Plaza | 7:51 AM | 5 |
| ![7](/src/mta_od_data/bullets/7.svg) | 2:51 PM 34 St-Hudson Yards to Flushing-Main St | 1,182 | 561 | 126 | 74 St-Broadway to 82 St-Jackson Hts | 3:17 PM | 5 |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:45 PM 8 Av to Canarsie-Rockaway Pkwy | 1,102 | 480 | 138 | 14 St-Union Sq to 3 Av | 5:48 PM | 5 |
| ![7X](/src/mta_od_data/bullets/7X.svg) | 4:38 PM 34 St-Hudson Yards to Flushing-Main St | 1,089 | 561 | 116 | 33 St-Rawson St to 40 St-Lowery St | 4:56 PM | 5 |
| ![4](/src/mta_od_data/bullets/4.svg) | 5:35 PM Woodlawn to Crown Hts-Utica Av | 1,072 | 510 | 126 | Grand Central-42 St to 14 St-Union Sq | 6:12 PM | 5 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:37 PM 96 St to Coney Island-Stillwell Av | 1,033 | 600 | 103 | 34 St-Herald Sq to 14 St-Union Sq | 5:51 PM | 5 |
| ![A](/src/mta_od_data/bullets/A.svg) | 7:44 AM Inwood-207 St to Far Rockaway-Mott Av | 1,031 | 600 | 103 | 125 St to 59 St-Columbus Circle | 8:01 AM | 5 |
| ![W](/src/mta_od_data/bullets/W.svg) | 4:20 PM Whitehall St-South Ferry to Astoria-Ditmars Blvd | 1,030 | 600 | 103 | Lexington Av/59 St to Queensboro Plaza | 4:50 PM | 5 |
| ![2](/src/mta_od_data/bullets/2.svg) | 4:42 PM Flatbush Av to Wakefield-241 St | 987 | 510 | 116 | Times Sq-42 St to 72 St | 5:26 PM | 5 |
| ![5](/src/mta_od_data/bullets/5.svg) | 2:39 PM Flatbush Av to Eastchester-Dyre Av | 968 | 510 | 114 | 14 St-Union Sq to Grand Central-42 St | 3:14 PM | 5 |
| ![N](/src/mta_od_data/bullets/N.svg) | 8:05 AM Coney Island-Stillwell Av to Astoria-Ditmars Blvd | 955 | 600 | 95 | 36 St to Atlantic Av | 8:30 AM | 5 |
| ![D](/src/mta_od_data/bullets/D.svg) | 4:55 PM Norwood-205 St to Coney Island-Stillwell Av | 930 | 600 | 93 | Atlantic Av to 36 St | 5:59 PM | 5 |
| ![B](/src/mta_od_data/bullets/B.svg) | 8:40 AM Brighton Beach to Bedford Park Blvd | 877 | 600 | 88 | 7 Av to Atlantic Av | 8:58 AM | 5 |
| ![FX](/src/mta_od_data/bullets/FX.svg) | 4:58 PM Jamaica-179 St to Coney Island-Stillwell Av | 822 | 600 | 82 | Broadway-Lafayette St to 2 Av | 5:43 PM | 5 |
| ![6X](/src/mta_od_data/bullets/6X.svg) | 8:46 AM Pelham Bay Park to Brooklyn Bridge-City Hall | 813 | 510 | 96 | 3 Av-138 St to 125 St | 9:11 AM | 5 |
| ![3](/src/mta_od_data/bullets/3.svg) | 3:59 PM New Lots Av to Harlem-148 St | 808 | 510 | 95 | Times Sq-42 St to 72 St | 4:49 PM | 5 |
| ![1](/src/mta_od_data/bullets/1.svg) | 10:14 PM Van Cortlandt Park-242 St to South Ferry | 801 | 510 | 94 | 50 St to Times Sq-42 St | 10:51 PM | 5 |
| ![6](/src/mta_od_data/bullets/6.svg) | 6:26 AM Brooklyn Bridge-City Hall to Pelham Bay Park | 756 | 510 | 89 | 51 St to 59 St | 6:41 AM | 5 |
| ![R](/src/mta_od_data/bullets/R.svg) | 7:09 AM Forest Hills-71 Av to Bay Ridge-95 St | 714 | 600 | 71 | Queens Plaza to Lexington Av/59 St | 7:30 AM | 5 |
| ![M](/src/mta_od_data/bullets/M.svg) | 4:56 PM Middle Village-Metropolitan Av to Forest Hills-71 Av | 694 | 480 | 87 | Lexington Av/63 St to Roosevelt Island | 5:42 PM | 5 |
| ![J](/src/mta_od_data/bullets/J.svg) | 11:52 PM Broad St to Jamaica Center | 685 | 480 | 86 | Delancey St-Essex St to Marcy Av | 12:00 AM | 5 |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:38 PM Church Av to Court Sq | 582 | 300 | 116 | Broadway to Metropolitan Av | 6:04 PM | 5 |
| ![C](/src/mta_od_data/bullets/C.svg) | 4:13 PM 168 St to Euclid Av | 567 | 600 | 57 | Jay St-MetroTech to Hoyt-Schermerhorn Sts | 5:00 PM | 5 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:20 AM Jamaica Center to Broad St | 494 | 480 | 62 | Van Siclen Av to Alabama Av | 7:39 AM | 5 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 3:53 PM Grand Central-42 St to Times Sq-42 St | 363 | 306 | 71 | Grand Central-42 St to Times Sq-42 St | 3:53 PM | 5 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 4:01 PM Franklin Av to Prospect Park | 121 | 150 | 48 | Park Pl to Botanic Garden | 4:03 PM | 5 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6:20 AM Rockaway Park-Beach 116 St to Broad Channel | 52 | 300 | 10 | Beach 90 St to Broad Channel | 6:26 AM | 5 |

\* A car here means 60 ft of train, about the length of one B Division car. This lets routes with different train lengths be compared. Train lengths are in `train_lengths.json5`.

</details>

## Charts

### Each Route's Most Crowded Train

<details open>
<summary>Chart</summary>

![Each Route's Most Crowded Train](by_trip-peak-load.svg)

</details>

### Each Route's Most Crowded Train, per Car\*

<details open>
<summary>Chart</summary>

![Each Route's Most Crowded Train, per Car\*](by_trip-peak-per-car.svg)

</details>
