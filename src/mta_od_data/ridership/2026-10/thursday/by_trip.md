# Ridership by Trip on Thursdays

[Highest](../by_trip.md) | [Weekday](../weekday/by_trip.md) | [Monday](../monday/by_trip.md) | [Tuesday](../tuesday/by_trip.md) | [Wednesday](../wednesday/by_trip.md) | **Thursday** | [Friday](../friday/by_trip.md) | [Weekend](../weekend/by_trip.md) | [Saturday](../saturday/by_trip.md) | [Sunday](../sunday/by_trip.md)

This report lists the most crowded trains of each route: those with the most riders on board at once.
Riders, including fare evaders, are for an average Thursday, based on 5 Thursdays, all counted as 2026-10-15, as `raptor assign-range` routes them.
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
| ![F](/src/mta_od_data/bullets/F.svg) | 8:32 AM Jamaica-179 St to Coney Island-Stillwell Av | 1,980 | 600 | 198 | Court Sq-23 St to Lexington Av/53 St | 8:59 AM | 5 |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:45 PM 8 Av to Canarsie-Rockaway Pkwy | 1,511 | 480 | 189 | 14 St-Union Sq to 3 Av | 5:48 PM | 5 |
| ![E](/src/mta_od_data/bullets/E.svg) | 7:50 AM Jamaica-179 St to World Trade Center | 1,469 | 600 | 147 | Court Sq-23 St to Lexington Av/53 St | 8:14 AM | 5 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:37 PM 96 St to Coney Island-Stillwell Av | 1,375 | 600 | 137 | 34 St-Herald Sq to 14 St-Union Sq | 5:51 PM | 5 |
| ![4](/src/mta_od_data/bullets/4.svg) | 5:35 PM Woodlawn to Crown Hts-Utica Av | 1,328 | 510 | 156 | Grand Central-42 St to 14 St-Union Sq | 6:12 PM | 5 |
| ![2](/src/mta_od_data/bullets/2.svg) | 8:10 AM Wakefield-241 St to Flatbush Av | 1,316 | 510 | 155 | 72 St to Times Sq-42 St | 9:02 AM | 5 |
| ![A](/src/mta_od_data/bullets/A.svg) | 8:30 AM Ozone Park-Lefferts Blvd to Inwood-207 St | 1,291 | 600 | 129 | High St to Fulton St | 9:03 AM | 5 |
| ![5](/src/mta_od_data/bullets/5.svg) | 5:07 PM Eastchester-Dyre Av to Flatbush Av | 1,262 | 510 | 149 | Grand Central-42 St to 14 St-Union Sq | 5:53 PM | 5 |
| ![B](/src/mta_od_data/bullets/B.svg) | 8:40 AM Brighton Beach to Bedford Park Blvd | 1,231 | 600 | 123 | 7 Av to Atlantic Av | 8:58 AM | 5 |
| ![N](/src/mta_od_data/bullets/N.svg) | 8:05 AM Coney Island-Stillwell Av to Astoria-Ditmars Blvd | 1,229 | 600 | 123 | Atlantic Av to Canal St | 8:36 AM | 5 |
| ![7](/src/mta_od_data/bullets/7.svg) | 7:24 AM Flushing-Main St to 34 St-Hudson Yards | 1,178 | 561 | 126 | 82 St-Jackson Hts to 74 St-Broadway | 7:35 AM | 5 |
| ![W](/src/mta_od_data/bullets/W.svg) | 5:36 PM Whitehall St-South Ferry to Astoria-Ditmars Blvd | 1,149 | 600 | 115 | Lexington Av/59 St to Queensboro Plaza | 6:07 PM | 5 |
| ![D](/src/mta_od_data/bullets/D.svg) | 4:55 PM Norwood-205 St to Coney Island-Stillwell Av | 1,128 | 600 | 113 | Atlantic Av to 36 St | 5:59 PM | 5 |
| ![7X](/src/mta_od_data/bullets/7X.svg) | 5:12 PM 34 St-Hudson Yards to Flushing-Main St | 1,064 | 561 | 114 | Queensboro Plaza to 33 St-Rawson St | 5:28 PM | 5 |
| ![FX](/src/mta_od_data/bullets/FX.svg) | 4:58 PM Jamaica-179 St to Coney Island-Stillwell Av | 1,046 | 600 | 105 | Broadway-Lafayette St to 2 Av | 5:43 PM | 5 |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:12 PM New Lots Av to Harlem-148 St | 1,021 | 510 | 120 | 14 St to 34 St-Penn Station | 5:59 PM | 5 |
| ![6X](/src/mta_od_data/bullets/6X.svg) | 8:46 AM Pelham Bay Park to Brooklyn Bridge-City Hall | 951 | 510 | 112 | 3 Av-138 St to 125 St | 9:11 AM | 5 |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:03 PM South Ferry to Van Cortlandt Park-242 St | 932 | 510 | 110 | 96 St to 103 St | 5:34 PM | 5 |
| ![M](/src/mta_od_data/bullets/M.svg) | 8:03 AM Middle Village-Metropolitan Av to Forest Hills-71 Av | 906 | 480 | 113 | Marcy Av to Delancey St-Essex St | 8:22 AM | 5 |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:17 AM Parkchester to Brooklyn Bridge-City Hall | 895 | 510 | 105 | 77 St to 68 St-Hunter College | 8:49 AM | 5 |
| ![C](/src/mta_od_data/bullets/C.svg) | 8:29 AM Euclid Av to 168 St | 847 | 600 | 85 | Hoyt-Schermerhorn Sts to Jay St-MetroTech | 8:52 AM | 5 |
| ![R](/src/mta_od_data/bullets/R.svg) | 5:31 PM Forest Hills-71 Av to Bay Ridge-95 St | 832 | 600 | 83 | Atlantic Av to Union St | 6:37 PM | 5 |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:21 AM Jamaica Center to Broad St | 816 | 480 | 102 | Marcy Av to Delancey St-Essex St | 8:59 AM | 5 |
| ![G](/src/mta_od_data/bullets/G.svg) | 8:06 AM Church Av to Court Sq | 683 | 300 | 137 | Greenpoint Av to 21 St | 8:38 AM | 5 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:20 AM Jamaica Center to Broad St | 531 | 480 | 66 | Van Siclen Av to Alabama Av | 7:39 AM | 5 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:41 PM Grand Central-42 St to Times Sq-42 St | 455 | 306 | 89 | Grand Central-42 St to Times Sq-42 St | 5:41 PM | 5 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 8:41 AM Franklin Av to Prospect Park | 131 | 150 | 52 | Park Pl to Botanic Garden | 8:43 AM | 5 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6:20 AM Rockaway Park-Beach 116 St to Broad Channel | 62 | 300 | 12 | Beach 90 St to Broad Channel | 6:26 AM | 5 |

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
