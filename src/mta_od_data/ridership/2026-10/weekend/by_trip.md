# Ridership by Trip on Weekend Days

[Highest](../by_trip.md) | [Weekday](../weekday/by_trip.md) | [Monday](../monday/by_trip.md) | [Tuesday](../tuesday/by_trip.md) | [Wednesday](../wednesday/by_trip.md) | [Thursday](../thursday/by_trip.md) | [Friday](../friday/by_trip.md) | **Weekend** | [Saturday](../saturday/by_trip.md) | [Sunday](../sunday/by_trip.md)

This report lists the most crowded trains of each route: those with the most riders on board at once.
Riders, including fare evaders, are for an average weekend day, based on 9 weekend days from 2026-10-17 to 2026-10-18, as `raptor assign-range` routes them.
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
| ![F](/src/mta_od_data/bullets/F.svg) | 5:48 PM Coney Island-Stillwell Av to Jamaica-179 St | 1,456 | 600 | 146 | 2 Av to Broadway-Lafayette St | 6:29 PM | 5 |
| ![C](/src/mta_od_data/bullets/C.svg) | 4:32 PM 168 St to Euclid Av | 1,104 | 600 | 110 | 42 St-PABT to 34 St-Penn Station | 4:54 PM | 5 |
| ![R](/src/mta_od_data/bullets/R.svg) | 5:55 PM Bay Ridge-95 St to Forest Hills-71 Av | 1,065 | 600 | 106 | 34 St-Herald Sq to Times Sq-42 St | 6:45 PM | 5 |
| ![E](/src/mta_od_data/bullets/E.svg) | 5:33 PM World Trade Center to Jamaica Center | 1,027 | 600 | 103 | Lexington Av/53 St to Court Sq-23 St | 5:51 PM | 4 |
| ![2](/src/mta_od_data/bullets/2.svg) | 5:51 PM Wakefield-241 St to Flatbush Av | 1,016 | 510 | 120 | Times Sq-42 St to 34 St-Penn Station | 6:41 PM | 5 |
| ![3](/src/mta_od_data/bullets/3.svg) | 7:34 PM Harlem-148 St to New Lots Av | 948 | 510 | 112 | Times Sq-42 St to 34 St-Penn Station | 7:53 PM | 5 |
| ![7](/src/mta_od_data/bullets/7.svg) | 10:45 PM 34 St-Hudson Yards to Flushing-Main St | 938 | 561 | 100 | 5 Av to Grand Central-42 St | 10:50 PM | 5 |
| ![A](/src/mta_od_data/bullets/A.svg) | 10:42 PM Inwood-207 St to Ozone Park-Lefferts Blvd | 911 | 600 | 91 | 34 St-Penn Station to 23 St | 11:14 PM | 5 |
| ![N](/src/mta_od_data/bullets/N.svg) | 4:12 PM Astoria-Ditmars Blvd to Coney Island-Stillwell Av | 899 | 600 | 90 | 34 St-Herald Sq to 28 St | 4:35 PM | 9 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 4:01 PM 96 St to Coney Island-Stillwell Av | 891 | 600 | 89 | 34 St-Herald Sq to 14 St-Union Sq | 4:14 PM | 9 |
| ![L](/src/mta_od_data/bullets/L.svg) | 6:02 PM 8 Av to Canarsie-Rockaway Pkwy | 868 | 480 | 109 | 14 St-Union Sq to 3 Av | 6:05 PM | 5 |
| ![D](/src/mta_od_data/bullets/D.svg) | 4:27 PM Norwood-205 St to Coney Island-Stillwell Av | 846 | 600 | 85 | 42 St-Bryant Pk to 34 St-Herald Sq | 5:06 PM | 5 |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:33 PM Van Cortlandt Park-242 St to South Ferry | 737 | 510 | 87 | 50 St to Times Sq-42 St | 6:09 PM | 5 |
| ![6](/src/mta_od_data/bullets/6.svg) | 1:37 PM Pelham Bay Park to Brooklyn Bridge-City Hall | 710 | 510 | 84 | Grand Central-42 St to 33 St | 2:24 PM | 5 |
| ![4](/src/mta_od_data/bullets/4.svg) | 6:44 PM Crown Hts-Utica Av to Woodlawn | 707 | 510 | 83 | 14 St-Union Sq to Grand Central-42 St | 7:07 PM | 5 |
| ![J](/src/mta_od_data/bullets/J.svg) | 11:37 PM Broad St to Jamaica Center | 674 | 480 | 84 | Delancey St-Essex St to Marcy Av | 11:45 PM | 5 |
| ![5](/src/mta_od_data/bullets/5.svg) | 5:54 PM Eastchester-Dyre Av to Bowling Green | 597 | 510 | 70 | Grand Central-42 St to 14 St-Union Sq | 6:36 PM | 5 |
| ![G](/src/mta_od_data/bullets/G.svg) | 6:45 PM Church Av to Court Sq | 343 | 300 | 69 | Hoyt-Schermerhorn Sts to Fulton St | 6:59 PM | 5 |
| ![M](/src/mta_od_data/bullets/M.svg) | 9:42 PM Delancey St-Essex St to Middle Village-Metropolitan Av | 256 | 480 | 32 | Delancey St-Essex St to Marcy Av | 9:42 PM | 5 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 12:25 PM Grand Central-42 St to Times Sq-42 St | 243 | 306 | 48 | Grand Central-42 St to Times Sq-42 St | 12:25 PM | 9 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 4:41 PM Prospect Park to Franklin Av | 99 | 150 | 39 | Botanic Garden to Park Pl | 4:44 PM | 9 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3:30 PM Rockaway Park-Beach 116 St to Broad Channel | 38 | 300 | 8 | Beach 90 St to Broad Channel | 3:35 PM | 5 |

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
