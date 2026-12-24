# Ridership by Route

This report counts the riders on each route.
A rider's trip counts once for each route, even if it rides it twice.
A route with an express variant (![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![7](/src/mta_od_data/bullets/7.svg) ![F](/src/mta_od_data/bullets/F.svg)) has three rows: for example, `5` counts all its riders, `5L` those on local trains, and `5X` those on express trains.
The Staten Island Railway isn't included, as the OD data only covers the subway.

The figures are averages per weekday, including fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22.
The MTA's origin-destination (OD) data estimates how many riders travel between each pair of stations, and `mta-od-data raptor assign-range` works out which trains they take.
The Sep 2025 column shows the riders in the OD data for these dates, without scaling.
The 2019 column scales the OD data for these dates to match the station entries counted in 2019.

- Route-km: the length of track the route normally runs on weekdays. Track used by fewer than 10% of its weekday trips doesn't count, and track that local and express trains share counts once.
- Trips: the trains run per weekday, counting both directions.
- Train-km: the distance all those trips cover, rare ones included.
- Per Route-km, Per Train-km, and Per Car\*-km: the Sep 2025 riders divided by Route-km, by Train-km, and by car-km. Car-km is Train-km times the number of cars in the train.
- Peak Hour: the hour with the most riders getting on the route's trains, by the Sep 2025 figures. It is labeled with the time it starts.
- Riders in Peak Hour: the riders getting on in that hour.

Produced by `mta-od-data ridership --by route --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_route.md`.

## Table

<details>
<summary>Table</summary>

| Route | Sep 2025 | 2019 | Route-km | Per Route-km, Sep 2025 | Trips | Train-km | Per Train-km, Sep 2025 | Per Car\*-km, Sep 2025 | Peak Hour | Riders in Peak Hour, Sep 2025 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| ![6](/src/mta_od_data/bullets/6.svg) | 573,176 | 762,326 | 24.1 | 23,787 | 552 | 12,495 | 45.9 | 5.40 | 8:00 AM | 55,578 |
| ![6 local](/src/mta_od_data/bullets/6L.svg) | 433,199 | 572,694 | 24.1 | 17,978 | 439 | 9,772 | 44.3 | 5.22 | 8:00 AM | 37,920 |
| ![6X](/src/mta_od_data/bullets/6X.svg) | 147,174 | 199,842 | 24.1 | 6,108 | 113 | 2,723 | 54.1 | 6.36 | 8:00 AM | 17,657 |
| ![7](/src/mta_od_data/bullets/7.svg) | 545,591 | 630,443 | 15.8 | 34,461 | 642 | 10,243 | 53.3 | 5.70 | 5:00 PM | 53,735 |
| ![7 local](/src/mta_od_data/bullets/7L.svg) | 442,721 | 512,151 | 15.8 | 27,963 | 535 | 8,552 | 51.8 | 5.54 | 5:00 PM | 36,077 |
| ![7X](/src/mta_od_data/bullets/7X.svg) | 107,485 | 123,888 | 15.8 | 6,793 | 107 | 1,691 | 63.6 | 6.80 | 5:00 PM | 17,659 |
| ![F](/src/mta_od_data/bullets/F.svg) | 532,542 | 677,987 | 42.5 | 12,520 | 392 | 16,125 | 33.0 | 3.30 | 5:00 PM | 53,618 |
| ![F local](/src/mta_od_data/bullets/FL.svg) | 525,621 | 669,014 | 42.5 | 12,358 | 388 | 15,951 | 33.0 | 3.30 | 5:00 PM | 50,441 |
| ![FX](/src/mta_od_data/bullets/FX.svg) | 7,224 | 9,380 | 42.2 | 171 | 4 | 174 | 41.4 | 4.14 | 5:00 PM | 3,177 |
| ![1](/src/mta_od_data/bullets/1.svg) | 528,703 | 699,333 | 23.5 | 22,482 | 462 | 10,750 | 49.2 | 5.79 | 5:00 PM | 53,714 |
| ![A](/src/mta_od_data/bullets/A.svg) | 445,183 | 616,410 | 53.5 | 8,326 | 375 | 15,585 | 28.6 | 2.86 | 5:00 PM | 46,921 |
| ![4](/src/mta_od_data/bullets/4.svg) | 441,896 | 607,729 | 25.1 | 17,573 | 370 | 12,097 | 36.5 | 4.30 | 5:00 PM | 39,501 |
| ![E](/src/mta_od_data/bullets/E.svg) | 419,583 | 535,597 | 25.4 | 16,523 | 410 | 10,252 | 40.9 | 4.09 | 5:00 PM | 41,973 |
| ![L](/src/mta_od_data/bullets/L.svg) | 398,952 | 450,747 | 16.3 | 24,484 | 546 | 8,760 | 45.5 | 5.69 | 5:00 PM | 37,836 |
| ![R](/src/mta_od_data/bullets/R.svg) | 388,054 | 508,134 | 34.8 | 11,164 | 303 | 9,449 | 41.1 | 4.11 | 5:00 PM | 40,064 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 380,928 | 498,069 | 27.9 | 13,660 | 315 | 8,772 | 43.4 | 4.34 | 5:00 PM | 36,849 |
| ![2](/src/mta_od_data/bullets/2.svg) | 373,107 | 523,635 | 32.1 | 11,641 | 324 | 13,264 | 28.1 | 3.31 | 5:00 PM | 35,227 |
| ![5](/src/mta_od_data/bullets/5.svg) | 318,235 | 435,448 | 38.8 | 8,209 | 329 | 10,471 | 30.4 | 3.58 | 8:00 AM | 34,172 |
| ![D](/src/mta_od_data/bullets/D.svg) | 311,491 | 429,365 | 40.3 | 7,734 | 296 | 12,133 | 25.7 | 2.57 | 8:00 AM | 28,005 |
| ![N](/src/mta_od_data/bullets/N.svg) | 299,617 | 358,872 | 34.4 | 8,722 | 285 | 9,327 | 32.1 | 3.21 | 5:00 PM | 28,057 |
| ![B](/src/mta_od_data/bullets/B.svg) | 260,670 | 350,075 | 37.6 | 6,925 | 220 | 7,566 | 34.5 | 3.45 | 5:00 PM | 30,486 |
| ![C](/src/mta_od_data/bullets/C.svg) | 258,300 | 335,141 | 29.9 | 8,636 | 222 | 6,635 | 38.9 | 3.89 | 6:00 PM | 21,331 |
| ![3](/src/mta_od_data/bullets/3.svg) | 257,918 | 356,776 | 29.2 | 8,826 | 294 | 7,776 | 33.2 | 3.90 | 8:00 AM | 27,869 |
| ![M](/src/mta_od_data/bullets/M.svg) | 239,405 | 318,534 | 29.0 | 8,253 | 292 | 6,952 | 34.4 | 4.30 | 8:00 AM | 23,835 |
| ![J](/src/mta_od_data/bullets/J.svg) | 161,196 | 218,239 | 21.4 | 7,532 | 285 | 6,025 | 26.8 | 3.34 | 4:00 PM | 12,709 |
| ![G](/src/mta_od_data/bullets/G.svg) | 159,676 | 187,011 | 16.4 | 9,729 | 298 | 5,037 | 31.7 | 6.34 | 5:00 PM | 14,451 |
| ![W](/src/mta_od_data/bullets/W.svg) | 151,610 | 195,663 | 15.6 | 9,715 | 187 | 2,996 | 50.6 | 5.06 | 5:00 PM | 15,055 |
| ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 50,582 | 67,847 | 0.7 | 72,470 | 508 | 355 | 142.7 | 27.97 | 5:00 PM | 5,793 |
| ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 14,292 | 19,033 | 2.2 | 6,542 | 238 | 520 | 27.5 | 11.00 | 8:00 AM | 1,243 |
| ![Z](/src/mta_od_data/bullets/Z.svg) | 11,117 | 15,107 | 21.4 | 519 | 12 | 257 | 43.3 | 5.41 | 5:00 PM | 4,372 |
| ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3,264 | 6,450 | 4.5 | 719 | 168 | 763 | 4.3 | 0.86 | 4:00 PM | 285 |

\* A car here means 60 ft of train, about the length of one B Division car. This lets routes with different train lengths be compared. Train lengths are in `train_lengths.json5`.

</details>

## Charts

### Riders by Route

<details open>
<summary>Chart</summary>

![Riders by Route](by_route-riders.svg)

</details>

### Riders per Route-km

<details open>
<summary>Chart</summary>

![Riders per Route-km](by_route-per-route-km.svg)

</details>

### Riders per Train-km

<details open>
<summary>Chart</summary>

![Riders per Train-km](by_route-per-train-km.svg)

</details>

### Riders per Car\*-km

<details open>
<summary>Chart</summary>

![Riders per Car\*-km](by_route-per-car-km.svg)

</details>
