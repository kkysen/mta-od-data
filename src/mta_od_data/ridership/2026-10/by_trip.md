# Ridership by Trip

**Highest** | [Weekday](weekday/by_trip.md) | [Monday](monday/by_trip.md) | [Tuesday](tuesday/by_trip.md) | [Wednesday](wednesday/by_trip.md) | [Thursday](thursday/by_trip.md) | [Friday](friday/by_trip.md) | [Weekend](weekend/by_trip.md) | [Saturday](saturday/by_trip.md) | [Sunday](sunday/by_trip.md)

This report lists the most crowded trains of each route: those with the most riders on board at once.
Riders, including fare evaders, are averaged over 22 weekdays, 5 Saturdays, and 4 Sundays from 2026-10-15 to 2026-10-21, as `raptor assign-range` routes them. For each route, the highest of its weekday, Saturday, and Sunday averages is shown.
A train's load is the number of riders on board between two stops, averaged over the days the train runs. It's counted as the same train on different dates if it has the same route, direction, first stop, departure time from that stop, and list of stops.
A train is only listed if it is fullest on its route's usual track, between two stops that at least a tenth of the route's trains stop at. For example, an R to 96 St that is fullest on Second Av is left out, but an E to Jamaica-179 St that is fullest on Queens Blvd is listed.

- Train: when the train leaves its first stop, and its first and last stops.
- Peak Load: the riders on board where the train is fullest.
- Peak Between: the two stops the train is between when it is fullest.
- Leaving At: when it leaves the first of those two stops.
- Day: the kind of day with that highest average.
- Days Run: the number of days the train ran, among the days that are averaged.

Produced by `mta-od-data ridership --by trip --month 2026-10 --each-day --markdown-out src/mta_od_data/ridership/2026-10/by_trip.md`.

## Table

<details>
<summary>Table</summary>

| Route | Train | Peak Load, Oct 2026 | Train Length (ft) | Peak per Car\* | Peak Between | Day | Leaving At | Days Run |
| --- | --- | ---: | ---: | ---: | --- | --- | --- | ---: |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:32 AM Jamaica-179 St to Coney Island-Stillwell Av | 1,828 | 600 | 183 | Jackson Hts-Roosevelt Av to Queens Plaza | Weekday | 8:52 AM | 22 |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:45 PM 8 Av to Canarsie-Rockaway Pkwy | 1,387 | 480 | 173 | 14 St-Union Sq to 3 Av | Weekday | 5:48 PM | 22 |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:50 AM Jamaica-179 St to World Trade Center | 1,371 | 600 | 137 | Court Sq-23 St to Lexington Av/53 St | Weekday | 8:14 AM | 22 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:37 PM 96 St to Coney Island-Stillwell Av | 1,273 | 600 | 127 | 34 St-Herald Sq to 14 St-Union Sq | Weekday | 5:51 PM | 22 |
| ![4](/src/mta_od_data/bullets/4.svg) | 5:35 PM Woodlawn to Crown Hts-Utica Av | 1,244 | 510 | 146 | Grand Central-42 St to 14 St-Union Sq | Weekday | 6:12 PM | 22 |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:10 AM Wakefield-241 St to Flatbush Av | 1,206 | 510 | 142 | 72 St to Times Sq-42 St | Weekday | 9:02 AM | 22 |
| ![A](/src/mta_od_data/bullets/A.svg) | 8:30 AM Ozone Park-Lefferts Blvd to Inwood-207 St | 1,194 | 600 | 119 | High St to Fulton St | Weekday | 9:03 AM | 22 |
| ![5](/src/mta_od_data/bullets/5.svg) | 5:07 PM Eastchester-Dyre Av to Flatbush Av | 1,172 | 510 | 138 | Grand Central-42 St to 14 St-Union Sq | Weekday | 5:53 PM | 22 |
| ![7](/src/mta_od_data/bullets/7.svg) | 4:04 PM 34 St-Hudson Yards to Flushing-Main St | 1,141 | 561 | 122 | 74 St-Broadway to 82 St-Jackson Hts | Weekday | 4:30 PM | 22 |
| ![B](/src/mta_od_data/bullets/B.svg) | 8:40 AM Brighton Beach to Bedford Park Blvd | 1,141 | 600 | 114 | 7 Av to Atlantic Av | Weekday | 8:58 AM | 22 |
| ![N](/src/mta_od_data/bullets/N.svg) | 8:05 AM Coney Island-Stillwell Av to Astoria-Ditmars Blvd | 1,136 | 600 | 114 | Atlantic Av to Canal St | Weekday | 8:36 AM | 22 |
| ![C](/src/mta_od_data/bullets/C.svg) | 4:32 PM 168 St to Euclid Av | 1,104 | 600 | 110 | 42 St-PABT to 34 St-Penn Station | Saturday | 4:54 PM | 5 |
| ![W](/src/mta_od_data/bullets/W.svg) | 5:36 PM Whitehall St-South Ferry to Astoria-Ditmars Blvd | 1,103 | 600 | 110 | Lexington Av/59 St to Queensboro Plaza | Weekday | 6:07 PM | 22 |
| ![D](/src/mta_od_data/bullets/D.svg) | 4:55 PM Norwood-205 St to Coney Island-Stillwell Av | 1,082 | 600 | 108 | Atlantic Av to 36 St | Weekday | 5:59 PM | 22 |
| ![7X](/src/mta_od_data/bullets/7X.svg) | 4:38 PM 34 St-Hudson Yards to Flushing-Main St | 1,074 | 561 | 115 | 33 St-Rawson St to 40 St-Lowery St | Weekday | 4:56 PM | 22 |
| ![R](/src/mta_od_data/bullets/R.svg) | 5:55 PM Bay Ridge-95 St to Forest Hills-71 Av | 1,065 | 600 | 106 | 34 St-Herald Sq to Times Sq-42 St | Saturday | 6:45 PM | 5 |
| ![FX](/src/mta_od_data/bullets/FX.svg) | 4:58 PM Jamaica-179 St to Coney Island-Stillwell Av | 968 | 600 | 97 | Broadway-Lafayette St to 2 Av | Weekday | 5:43 PM | 22 |
| ![3](/src/mta_od_data/bullets/3.svg) | 7:34 PM Harlem-148 St to New Lots Av | 948 | 510 | 112 | Times Sq-42 St to 34 St-Penn Station | Saturday | 7:53 PM | 5 |
| ![6X](/src/mta_od_data/bullets/6X.svg) | 8:46 AM Pelham Bay Park to Brooklyn Bridge-City Hall | 910 | 510 | 107 | 3 Av-138 St to 125 St | Weekday | 9:11 AM | 22 |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:03 PM South Ferry to Van Cortlandt Park-242 St | 882 | 510 | 104 | 96 St to 103 St | Weekday | 5:34 PM | 22 |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:17 AM Parkchester to Brooklyn Bridge-City Hall | 827 | 510 | 97 | 77 St to 68 St-Hunter College | Weekday | 8:49 AM | 22 |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:03 AM Middle Village-Metropolitan Av to Forest Hills-71 Av | 826 | 480 | 103 | Marcy Av to Delancey St-Essex St | Weekday | 8:22 AM | 22 |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:21 AM Jamaica Center to Broad St | 745 | 480 | 93 | Marcy Av to Delancey St-Essex St | Weekday | 8:59 AM | 22 |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:28 PM Church Av to Court Sq | 629 | 300 | 126 | Hoyt-Schermerhorn Sts to Fulton St | Weekday | 5:44 PM | 22 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:20 AM Jamaica Center to Broad St | 521 | 480 | 65 | Van Siclen Av to Alabama Av | Weekday | 7:39 AM | 22 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:41 PM Grand Central-42 St to Times Sq-42 St | 407 | 306 | 80 | Grand Central-42 St to Times Sq-42 St | Weekday | 5:41 PM | 22 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 8:41 AM Franklin Av to Prospect Park | 120 | 150 | 48 | Park Pl to Botanic Garden | Weekday | 8:43 AM | 22 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6:20 AM Rockaway Park-Beach 116 St to Broad Channel | 58 | 300 | 12 | Beach 90 St to Broad Channel | Weekday | 6:26 AM | 22 |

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
