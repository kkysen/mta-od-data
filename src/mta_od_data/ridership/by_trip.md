# Ridership by trip

Average weekday riders with fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22 (as `raptor assign-range` routes them).
A train's load is its riders on board between two stops, averaged over the weekdays it runs: a train is the same on any date with the same route, direction, first stop, and departure from it.

Produced by `mta-od-data ridership --by trip --markdown-out src/mta_od_data/ridership/by_trip.md`.

## Table

<details>
<summary>The table</summary>

| Route | Train | Peak Load, Aug-Dec 2025 | Train Length (ft) | Peak per Car\* | Peak Between | Leaving At | Weekdays Run |
| --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ![F](/src/mta_od_data/bullets/F.svg) | 8:43 AM Jamaica-179 St to Coney Island-Stillwell Av | 1,515 | 600 | 152 | Roosevelt Island to Lexington Av/63 St | 9:10 AM | 80 |
| ![E](/src/mta_od_data/bullets/E.svg) | 8:27 AM Jamaica Center-Parsons/Archer to World Trade Center | 1,318 | 600 | 132 | Court Sq-23 St to Lexington Av/53 St | 8:51 AM | 103 |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:40 PM 8 Av to Canarsie-Rockaway Pkwy | 1,228 | 480 | 154 | 14 St-Union Sq to 3 Av | 5:44 PM | 60 |
| ![4](/src/mta_od_data/bullets/4.svg) | 4:58 PM Woodlawn to New Lots Av | 1,224 | 510 | 144 | Grand Central-42 St to 14 St-Union Sq | 5:37 PM | 103 |
| ![7](/src/mta_od_data/bullets/7.svg) | 7:24 AM Flushing-Main St to 34 St-Hudson Yards | 1,193 | 561 | 128 | 82 St-Jackson Hts to 74 St-Broadway | 7:35 AM | 103 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 8:08 AM Coney Island-Stillwell Av to 96 St | 1,119 | 600 | 112 | DeKalb Av to Canal St | 8:44 AM | 103 |
| ![5](/src/mta_od_data/bullets/5.svg) | 8:00 AM Flatbush Av-Brooklyn College to Eastchester-Dyre Av | 1,075 | 510 | 126 | 14 St-Union Sq to Grand Central-42 St | 8:39 AM | 103 |
| ![A](/src/mta_od_data/bullets/A.svg) | 7:29 AM Inwood-207 St to Far Rockaway-Mott Av | 1,073 | 600 | 107 | 125 St to 59 St-Columbus Circle | 7:47 AM | 60 |
| ![N](/src/mta_od_data/bullets/N.svg) | 8:17 AM Coney Island-Stillwell Av to 96 St | 1,036 | 600 | 104 | Atlantic Av to Canal St | 8:51 AM | 103 |
| ![B](/src/mta_od_data/bullets/B.svg) | 5:18 PM Bedford Park Blvd to Brighton Beach | 1,024 | 600 | 102 | 34 St-Herald Sq to W 4 St-Wash Sq | 6:02 PM | 43 |
| ![W](/src/mta_od_data/bullets/W.svg) | 8:50 AM Astoria-Ditmars Blvd to Whitehall St-South Ferry | 984 | 600 | 98 | Queensboro Plaza to Lexington Av/59 St | 9:01 AM | 103 |
| ![FX](/src/mta_od_data/bullets/FX.svg) | 4:58 PM Jamaica-179 St to Coney Island-Stillwell Av | 957 | 600 | 96 | Broadway-Lafayette St to 2 Av | 5:45 PM | 80 |
| ![D](/src/mta_od_data/bullets/D.svg) | 3:57 PM Norwood-205 St to Coney Island-Stillwell Av | 943 | 600 | 94 | Atlantic Av to 36 St | 4:57 PM | 43 |
| ![3](/src/mta_od_data/bullets/3.svg) | 8:01 AM 145 St to New Lots Av | 938 | 510 | 110 | 34 St-Penn Station to 14 St | 8:21 AM | 60 |
| ![C](/src/mta_od_data/bullets/C.svg) | 8:24 AM Euclid Av to 168 St | 926 | 600 | 93 | High St to Fulton St | 8:51 AM | 60 |
| ![6X](/src/mta_od_data/bullets/6X.svg) | 8:46 AM Pelham Bay Park to Brooklyn Bridge-City Hall | 874 | 510 | 103 | 3 Av-138 St to 125 St | 9:11 AM | 103 |
| ![2](/src/mta_od_data/bullets/2.svg) | 5:29 PM Flatbush Av-Brooklyn College to Wakefield-241 St | 853 | 510 | 100 | Times Sq-42 St to 72 St | 6:17 PM | 103 |
| ![7X](/src/mta_od_data/bullets/7X.svg) | 4:56 PM 34 St-Hudson Yards to Flushing-Main St | 837 | 561 | 89 | 74 St-Broadway to Junction Blvd | 5:23 PM | 103 |
| ![6](/src/mta_od_data/bullets/6.svg) | 8:20 AM Parkchester to Brooklyn Bridge-City Hall | 836 | 510 | 98 | 77 St to 68 St-Hunter College | 8:49 AM | 60 |
| ![1](/src/mta_od_data/bullets/1.svg) | 7:19 AM South Ferry to Van Cortlandt Park-242 St | 834 | 510 | 98 | Times Sq-42 St to 50 St | 7:36 AM | 103 |
| ![M](/src/mta_od_data/bullets/M.svg) | 3:52 PM Middle Village-Metropolitan Av to Forest Hills-71 Av | 805 | 480 | 101 | Lexington Av/63 St to Roosevelt Island | 4:40 PM | 23 |
| ![R](/src/mta_od_data/bullets/R.svg) | 8:04 AM Bay Ridge-95 St to Forest Hills-71 Av | 763 | 600 | 76 | Atlantic Av to DeKalb Av | 8:26 AM | 103 |
| ![J](/src/mta_od_data/bullets/J.svg) | 8:22 AM Jamaica Center-Parsons/Archer to Broad St | 692 | 480 | 86 | Marcy Av to Delancey St-Essex St | 8:59 AM | 80 |
| ![G](/src/mta_od_data/bullets/G.svg) | 8:06 AM Church Av to Court Sq | 535 | 300 | 107 | Greenpoint Av to 21 St | 8:38 AM | 103 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 7:52 AM Jamaica Center-Parsons/Archer to Broad St | 504 | 480 | 63 | Marcy Av to Delancey St-Essex St | 8:24 AM | 80 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 5:54 PM Grand Central-42 St to Times Sq-42 St | 405 | 306 | 79 | Grand Central-42 St to Times Sq-42 St | 5:54 PM | 103 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 4:41 PM Franklin Av to Prospect Park | 102 | 150 | 41 | Park Pl to Botanic Garden | 4:43 PM | 103 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 6:21 AM Rockaway Park-Beach 116 St to Broad Channel | 55 | 300 | 11 | Beach 90 St to Broad Channel | 6:26 AM | 60 |

\* A car is 60 ft of train, about one B Division car's length, so routes with different train lengths compare (`train_lengths.json5`).

</details>

## Charts

### Each route's most crowded train

<details open>
<summary>The chart</summary>

![Each route's most crowded train](by_trip-peak-load.svg)

</details>

### Each route's most crowded train, per car\*

<details open>
<summary>The chart</summary>

![Each route's most crowded train, per car\*](by_trip-peak-per-car.svg)

</details>
