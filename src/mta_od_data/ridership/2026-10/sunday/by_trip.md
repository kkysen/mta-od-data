# Ridership by Trip on Sundays

[Highest](../by_trip.md) | [Weekday](../weekday/by_trip.md) | [Monday](../monday/by_trip.md) | [Tuesday](../tuesday/by_trip.md) | [Wednesday](../wednesday/by_trip.md) | [Thursday](../thursday/by_trip.md) | [Friday](../friday/by_trip.md) | [Weekend](../weekend/by_trip.md) | [Saturday](../saturday/by_trip.md) | **Sunday**

This report lists the most crowded trains of each route: those with the most riders on board at once.
Riders, including fare evaders, are for an average Sunday, based on 4 Sundays, all counted as 2026-10-18, as `raptor assign-range` routes them.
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
| ![F](/src/mta_od_data/bullets/F.svg) | 5:15 PM Jamaica-179 St to Coney Island-Stillwell Av | 1,089 | 600 | 109 | Broadway-Lafayette St to 2 Av | 6:00 PM | 4 |
| ![E](/src/mta_od_data/bullets/E.svg) | 5:33 PM World Trade Center to Jamaica Center | 1,027 | 600 | 103 | Lexington Av/53 St to Court Sq-23 St | 5:51 PM | 4 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 5:13 PM 96 St to Coney Island-Stillwell Av | 929 | 600 | 93 | 34 St-Herald Sq to 14 St-Union Sq | 5:26 PM | 4 |
| ![A](/src/mta_od_data/bullets/A.svg) | 3:59 PM Inwood-207 St to Ozone Park-Lefferts Blvd | 831 | 600 | 83 | 34 St-Penn Station to 14 St | 4:26 PM | 4 |
| ![D](/src/mta_od_data/bullets/D.svg) | 4:00 PM Coney Island-Stillwell Av to Norwood-205 St | 806 | 600 | 81 | 47-50 Sts-Rockefeller Ctr to 7 Av | 4:57 PM | 4 |
| ![N](/src/mta_od_data/bullets/N.svg) | 4:12 PM Astoria-Ditmars Blvd to Coney Island-Stillwell Av | 751 | 600 | 75 | 34 St-Herald Sq to 28 St | 4:35 PM | 4 |
| ![7](/src/mta_od_data/bullets/7.svg) | 10:40 PM 34 St-Hudson Yards to Flushing-Main St | 737 | 561 | 79 | Queensboro Plaza to 33 St-Rawson St | 10:55 PM | 4 |
| ![C](/src/mta_od_data/bullets/C.svg) | 5:42 PM 168 St to Euclid Av | 735 | 600 | 74 | 50 St to 42 St-PABT | 6:02 PM | 4 |
| ![R](/src/mta_od_data/bullets/R.svg) | 5:18 PM Bay Ridge-95 St to Forest Hills-71 Av | 712 | 600 | 71 | 34 St-Herald Sq to Times Sq-42 St | 6:08 PM | 4 |
| ![2](/src/mta_od_data/bullets/2.svg) | 4:21 PM Flatbush Av to Wakefield-241 St | 703 | 510 | 83 | Times Sq-42 St to 72 St | 5:01 PM | 4 |
| ![1](/src/mta_od_data/bullets/1.svg) | 5:41 PM Van Cortlandt Park-242 St to South Ferry | 702 | 510 | 83 | 50 St to Times Sq-42 St | 6:17 PM | 4 |
| ![6](/src/mta_od_data/bullets/6.svg) | 12:45 PM Pelham Bay Park to Brooklyn Bridge-City Hall | 624 | 510 | 73 | 51 St to Grand Central-42 St | 1:30 PM | 4 |
| ![3](/src/mta_od_data/bullets/3.svg) | 5:23 PM Harlem-148 St to New Lots Av | 607 | 510 | 71 | Times Sq-42 St to 34 St-Penn Station | 5:42 PM | 4 |
| ![L](/src/mta_od_data/bullets/L.svg) | 5:52 PM 8 Av to Canarsie-Rockaway Pkwy | 591 | 480 | 74 | 14 St-Union Sq to 3 Av | 5:55 PM | 4 |
| ![4](/src/mta_od_data/bullets/4.svg) | 6:10 PM Woodlawn to Crown Hts-Utica Av | 586 | 510 | 69 | Grand Central-42 St to 14 St-Union Sq | 6:44 PM | 4 |
| ![5](/src/mta_od_data/bullets/5.svg) | 10:26 AM Eastchester-Dyre Av to Bowling Green | 436 | 510 | 51 | Grand Central-42 St to 14 St-Union Sq | 11:08 AM | 4 |
| ![J](/src/mta_od_data/bullets/J.svg) | 6:34 PM Broad St to Jamaica Center | 333 | 480 | 42 | Delancey St-Essex St to Marcy Av | 6:42 PM | 4 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 4:25 PM Grand Central-42 St to Times Sq-42 St | 295 | 306 | 58 | Grand Central-42 St to Times Sq-42 St | 4:25 PM | 4 |
| ![M](/src/mta_od_data/bullets/M.svg) | 6:06 PM Delancey St-Essex St to Middle Village-Metropolitan Av | 244 | 480 | 31 | Delancey St-Essex St to Marcy Av | 6:06 PM | 4 |
| ![G](/src/mta_od_data/bullets/G.svg) | 1:09 PM Church Av to Court Sq | 237 | 300 | 47 | Broadway to Metropolitan Av | 1:35 PM | 4 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 2:31 PM Franklin Av to Prospect Park | 105 | 150 | 42 | Park Pl to Botanic Garden | 2:33 PM | 4 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 8:43 AM Rockaway Park-Beach 116 St to Broad Channel | 33 | 300 | 7 | Beach 90 St to Broad Channel | 8:48 AM | 4 |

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
