# Ridership by route

Average weekday riders with fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Aug-Dec 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.

Produced by `mta-od-data ridership --by route --markdown-out src/mta_od_data/ridership/by_route.md`.

## Table

<details open>
<summary>The table</summary>

| Route | Aug-Dec 2025 | 2019 | Route-km | Per Route-km, Aug-Dec 2025 | Trips | Train-km | Per Train-km, Aug-Dec 2025 | Per Car\*-km, Aug-Dec 2025 | Peak Hour | Riders in Peak Hour, Aug-Dec 2025 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 6 | 551,520 | 733,876 | 24.1 | 22,888 | 552 | 12,495 | 44.1 | 5.19 | 5:00 PM | 52,627 |
| 6L | 417,751 | 552,522 | 24.1 | 17,337 | 439 | 9,772 | 42.8 | 5.03 | 5:00 PM | 35,938 |
| 6X | 141,382 | 192,125 | 24.1 | 5,867 | 113 | 2,723 | 51.9 | 6.11 | 5:00 PM | 16,689 |
| 1 | 518,958 | 687,931 | 23.5 | 22,067 | 462 | 10,750 | 48.3 | 5.68 | 5:00 PM | 52,177 |
| F | 518,463 | 663,094 | 44.8 | 11,562 | 392 | 16,278 | 31.8 | 3.18 | 5:00 PM | 51,575 |
| FL | 512,063 | 654,745 | 44.8 | 11,420 | 388 | 16,104 | 31.8 | 3.18 | 5:00 PM | 48,698 |
| FX | 6,634 | 8,662 | 42.4 | 156 | 4 | 174 | 38.1 | 3.81 | 5:00 PM | 2,877 |
| 7 | 498,454 | 573,820 | 16.0 | 31,170 | 642 | 10,307 | 48.4 | 5.17 | 5:00 PM | 48,649 |
| 7L | 406,275 | 468,266 | 16.0 | 25,406 | 535 | 8,598 | 47.3 | 5.05 | 5:00 PM | 33,047 |
| 7X | 96,481 | 110,767 | 16.0 | 6,036 | 107 | 1,709 | 56.5 | 6.04 | 5:00 PM | 15,602 |
| A | 431,926 | 597,941 | 53.5 | 8,078 | 377 | 15,662 | 27.6 | 2.76 | 5:00 PM | 44,187 |
| 4 | 413,268 | 569,865 | 25.1 | 16,435 | 370 | 12,098 | 34.2 | 4.02 | 5:00 PM | 36,766 |
| E | 404,732 | 518,058 | 25.4 | 15,938 | 410 | 10,252 | 39.5 | 3.95 | 5:00 PM | 40,499 |
| R | 383,652 | 503,079 | 34.8 | 11,037 | 303 | 9,453 | 40.6 | 4.06 | 5:00 PM | 39,959 |
| L | 382,339 | 432,556 | 16.3 | 23,465 | 549 | 8,809 | 43.4 | 5.43 | 5:00 PM | 36,029 |
| Q | 368,366 | 482,672 | 28.1 | 13,114 | 315 | 8,839 | 41.7 | 4.17 | 5:00 PM | 35,669 |
| 2 | 359,600 | 504,999 | 32.1 | 11,220 | 324 | 13,264 | 27.1 | 3.19 | 5:00 PM | 33,701 |
| D | 306,116 | 422,518 | 40.5 | 7,555 | 296 | 12,154 | 25.2 | 2.52 | 5:00 PM | 26,187 |
| 5 | 298,951 | 409,832 | 38.8 | 7,711 | 329 | 10,481 | 28.5 | 3.36 | 5:00 PM | 30,964 |
| N | 297,735 | 357,908 | 34.4 | 8,667 | 285 | 9,328 | 31.9 | 3.19 | 5:00 PM | 27,793 |
| B | 252,209 | 338,702 | 37.9 | 6,650 | 220 | 7,628 | 33.1 | 3.31 | 5:00 PM | 28,859 |
| 3 | 249,330 | 345,109 | 29.2 | 8,532 | 294 | 7,782 | 32.0 | 3.77 | 8:00 AM | 25,630 |
| M | 242,547 | 321,020 | 29.1 | 8,324 | 293 | 7,017 | 34.6 | 4.32 | 5:00 PM | 22,947 |
| C | 236,291 | 306,726 | 29.9 | 7,899 | 222 | 6,636 | 35.6 | 3.56 | 5:00 PM | 19,463 |
| J | 154,716 | 209,820 | 21.4 | 7,229 | 285 | 6,025 | 25.7 | 3.21 | 4:00 PM | 12,433 |
| W | 154,051 | 199,220 | 15.6 | 9,871 | 187 | 2,997 | 51.4 | 5.14 | 5:00 PM | 15,315 |
| G | 150,573 | 176,516 | 16.5 | 9,114 | 298 | 5,037 | 29.9 | 5.98 | 5:00 PM | 13,822 |
| GS | 58,478 | 78,584 | 0.7 | 83,782 | 508 | 355 | 164.9 | 32.34 | 5:00 PM | 6,677 |
| FS | 13,210 | 17,611 | 2.2 | 6,047 | 238 | 520 | 25.4 | 10.16 | 8:00 AM | 1,166 |
| Z | 10,427 | 14,193 | 21.4 | 487 | 12 | 257 | 40.6 | 5.08 | 5:00 PM | 4,161 |
| H | 2,777 | 5,432 | 4.5 | 612 | 168 | 763 | 3.6 | 0.73 | 4:00 PM | 242 |

\* A car is 60 ft of train, about one B Division car's length, so routes with different train lengths compare (`train_lengths.json5`).

</details>

## Charts

### Riders by route

<details>
<summary>The chart</summary>

![Riders by route](by_route-riders.svg)

</details>

### Riders per route-km

<details>
<summary>The chart</summary>

![Riders per route-km](by_route-per-route-km.svg)

</details>

### Riders per train-km

<details>
<summary>The chart</summary>

![Riders per train-km](by_route-per-train-km.svg)

</details>

### Riders per car\*-km

<details>
<summary>The chart</summary>

![Riders per car\*-km](by_route-per-car-km.svg)

</details>
