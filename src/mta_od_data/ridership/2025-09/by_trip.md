# Ridership by Trip

This report lists the most crowded trains of each route: those with the most riders on board at once.
Riders, including fare evaders, are averaged over 22 weekdays, 4 Saturdays, and 4 Sundays from 2025-09-16 to 2025-09-22, as `raptor assign-range` routes them. For each route, the highest of its weekday, Saturday, and Sunday averages is shown.
A train's load is the number of riders on board between two stops, averaged over the days the train runs. It's counted as the same train on different dates if it has the same route, direction, first stop, departure time from that stop, and list of stops.
A train is only listed if it is fullest on its route's usual track, between two stops that at least a tenth of the route's trains stop at. For example, an R to 96 St that is fullest on Second Av is left out, but an E to Jamaica-179 St that is fullest on Queens Blvd is listed.

- Train: when the train leaves its first stop, and its first and last stops.
- Peak Load: the riders on board where the train is fullest.
- Peak Between: the two stops the train is between when it is fullest.
- Leaving At: when it leaves the first of those two stops.
- Day: the kind of day with that highest average.
- Days Run: the number of days the train ran, among the days that are averaged.

Produced by `mta-od-data ridership --by trip --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_trip.md`.

## Table

<details>
<summary>Table</summary>

| Route | Train | Peak Load, Sep 2025 | Train Length (ft) | Peak per Car\* | Peak Between | Day | Leaving At | Days Run |
| --- | --- | ---: | ---: | ---: | --- | --- | --- | ---: |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:43 AM Jamaica-179 St to Coney Island-Stillwell Av | 1,607 | 600 | 161 | Roosevelt Island to Lexington Av/63 St | Weekday | 9:10 AM | 22 |
| ![E](/src/mta_od_data/bullets/E.svg) | 8:27 AM Jamaica Center to World Trade Center | 1,491 | 600 | 149 | Court Sq-23 St to Lexington Av/53 St | Weekday | 8:51 AM | 22 |
| ![4](/src/mta_od_data/bullets/4.svg) | 4:58 PM Woodlawn to New Lots Av | 1,323 | 510 | 156 | Grand Central-42 St to 14 St-Union Sq | Weekday | 5:37 PM | 22 |
| ![5](/src/mta_od_data/bullets/5.svg) | 8:00 AM Flatbush Av to Eastchester-Dyre Av | 1,287 | 510 | 151 | 14 St-Union Sq to Grand Central-42 St | Weekday | 8:39 AM | 22 |
| ![7](/src/mta_od_data/bullets/7.svg) | 7:24 AM Flushing-Main St to 34 St-Hudson Yards | 1,284 | 561 | 137 | 82 St-Jackson Hts to 74 St-Broadway | Weekday | 7:35 AM | 22 |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:40 PM 8 Av to Canarsie-Rockaway Pkwy | 1,262 | 480 | 158 | 14 St-Union Sq to 3 Av | Weekday | 5:44 PM | 22 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 8:08 AM Coney Island-Stillwell Av to 96 St | 1,241 | 600 | 124 | DeKalb Av to Canal St | Weekday | 8:44 AM | 22 |
| ![A](/src/mta_od_data/bullets/A.svg) | 7:29 AM Inwood-207 St to Far Rockaway-Mott Av | 1,159 | 600 | 116 | 125 St to 59 St-Columbus Circle | Weekday | 7:47 AM | 22 |
| ![B](/src/mta_od_data/bullets/B.svg) | 5:07 PM Bedford Park Blvd to Brighton Beach | 1,149 | 600 | 115 | 42 St-Bryant Pk to 34 St-Herald Sq | Weekday | 5:46 PM | 22 |
| ![D](/src/mta_od_data/bullets/D.svg) | 7:43 AM Norwood-205 St to Coney Island-Stillwell Av | 1,116 | 600 | 112 | 7 Av to 47-50 Sts-Rockefeller Ctr | Weekday | 8:17 AM | 22 |
| ![N](/src/mta_od_data/bullets/N.svg) | 8:17 AM Coney Island-Stillwell Av to 96 St | 1,114 | 600 | 111 | Atlantic Av to Canal St | Weekday | 8:51 AM | 22 |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:50 AM Astoria-Ditmars Blvd to Whitehall St-South Ferry | 1,069 | 600 | 107 | Queensboro Plaza to Lexington Av/59 St | Weekday | 9:01 AM | 22 |
| ![FX](/src/mta_od_data/bullets/FX.svg) | 4:58 PM Jamaica-179 St to Coney Island-Stillwell Av | 1,033 | 600 | 103 | Broadway-Lafayette St to 2 Av | Weekday | 5:45 PM | 22 |
| ![C](/src/mta_od_data/bullets/C.svg) | 4:32 PM 168 St to Euclid Av | 992 | 600 | 99 | 42 St-PABT to 34 St-Penn Station | Saturday | 4:54 PM | 4 |
| ![3](/src/mta_od_data/bullets/3.svg) | 8:01 AM 145 St to New Lots Av | 979 | 510 | 115 | 34 St-Penn Station to 14 St | Weekday | 8:21 AM | 22 |
| ![1](/src/mta_od_data/bullets/1.svg) | 7:19 AM South Ferry to Van Cortlandt Park-242 St | 933 | 510 | 110 | Times Sq-42 St to 50 St | Weekday | 7:36 AM | 22 |
| ![7X](/src/mta_od_data/bullets/7X.svg) | 4:56 PM 34 St-Hudson Yards to Flushing-Main St | 921 | 561 | 99 | 74 St-Broadway to Junction Blvd | Weekday | 5:23 PM | 22 |
| ![6X](/src/mta_od_data/bullets/6X.svg) | 8:46 AM Pelham Bay Park to Brooklyn Bridge-City Hall | 916 | 510 | 108 | 3 Av-138 St to 125 St | Weekday | 9:11 AM | 22 |
| ![2](/src/mta_od_data/bullets/2.svg) | 7:29 AM Wakefield-241 St to Flatbush Av | 915 | 510 | 108 | 72 St to Times Sq-42 St | Weekday | 8:22 AM | 22 |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:20 AM Parkchester to Brooklyn Bridge-City Hall | 888 | 510 | 104 | 77 St to 68 St-Hunter College | Weekday | 8:49 AM | 22 |
| ![R](/src/mta_od_data/bullets/R.svg) | 5:55 PM Bay Ridge-95 St to Forest Hills-71 Av | 884 | 600 | 88 | 34 St-Herald Sq to Times Sq-42 St | Saturday | 6:45 PM | 4 |
| ![M](/src/mta_od_data/bullets/M.svg) | 9:23 AM Forest Hills-71 Av to Middle Village-Metropolitan Av | 805 | 480 | 101 | Court Sq-23 St to Lexington Av/53 St | Weekday | 9:45 AM | 22 |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:22 AM Jamaica Center to Broad St | 732 | 480 | 92 | Marcy Av to Delancey St-Essex St | Weekday | 8:59 AM | 22 |
| ![G](/src/mta_od_data/bullets/G.svg) | 5:47 PM Church Av to Court Sq | 580 | 300 | 116 | Hoyt-Schermerhorn Sts to Fulton St | Weekday | 6:03 PM | 22 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:52 AM Jamaica Center to Broad St | 530 | 480 | 66 | Marcy Av to Delancey St-Essex St | Weekday | 8:24 AM | 22 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:54 PM Grand Central-42 St to Times Sq-42 St | 397 | 306 | 78 | Grand Central-42 St to Times Sq-42 St | Weekday | 5:54 PM | 22 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 8:31 AM Franklin Av to Prospect Park | 131 | 150 | 53 | Park Pl to Botanic Garden | Weekday | 8:33 AM | 22 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 5:23 PM Rockaway Park-Beach 116 St to Broad Channel | 69 | 300 | 14 | Beach 90 St to Broad Channel | Sunday | 5:28 PM | 4 |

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
