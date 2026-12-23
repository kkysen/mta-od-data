# Ridership by route

Average weekday riders with fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Sep 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.

Produced by `mta-od-data ridership --by route --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_route.md`.

## Table

<details open>
<summary>The table</summary>

| Route | Sep 2025 | 2019 | Route-km | Per Route-km, Sep 2025 | Trips | Train-km | Per Train-km, Sep 2025 | Per Car\*-km, Sep 2025 | Peak Hour | Riders in Peak Hour, Sep 2025 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 6 | 572,099 | 760,824 | 24.1 | 23,742 | 552 | 12,495 | 45.8 | 5.39 | 8:00 AM | 55,485 |
| 6L | 432,242 | 571,367 | 24.1 | 17,938 | 439 | 9,772 | 44.2 | 5.20 | 8:00 AM | 37,972 |
| 6X | 147,066 | 199,685 | 24.1 | 6,103 | 113 | 2,723 | 54.0 | 6.35 | 8:00 AM | 17,513 |
| F | 534,465 | 680,240 | 42.5 | 12,566 | 392 | 16,125 | 33.1 | 3.31 | 5:00 PM | 53,872 |
| FL | 527,534 | 671,256 | 42.5 | 12,403 | 388 | 15,951 | 33.1 | 3.31 | 5:00 PM | 50,678 |
| FX | 7,231 | 9,385 | 42.2 | 171 | 4 | 174 | 41.5 | 4.15 | 5:00 PM | 3,194 |
| 1 | 528,425 | 698,958 | 23.5 | 22,470 | 462 | 10,750 | 49.2 | 5.78 | 5:00 PM | 53,647 |
| 7 | 525,364 | 602,892 | 15.8 | 33,183 | 642 | 10,243 | 51.3 | 5.49 | 5:00 PM | 51,204 |
| 7L | 426,300 | 489,742 | 15.8 | 26,926 | 535 | 8,552 | 49.8 | 5.33 | 5:00 PM | 34,149 |
| 7X | 103,742 | 118,825 | 15.8 | 6,557 | 107 | 1,691 | 61.4 | 6.56 | 5:00 PM | 17,054 |
| A | 445,751 | 617,160 | 53.5 | 8,336 | 375 | 15,585 | 28.6 | 2.86 | 5:00 PM | 46,974 |
| 4 | 437,973 | 602,994 | 25.1 | 17,417 | 370 | 12,097 | 36.2 | 4.26 | 5:00 PM | 39,296 |
| E | 423,933 | 541,029 | 25.4 | 16,695 | 410 | 10,252 | 41.4 | 4.14 | 5:00 PM | 42,428 |
| L | 400,158 | 452,340 | 16.3 | 24,558 | 546 | 8,760 | 45.7 | 5.71 | 5:00 PM | 37,954 |
| R | 388,623 | 508,883 | 34.8 | 11,180 | 303 | 9,449 | 41.1 | 4.11 | 5:00 PM | 40,087 |
| Q | 382,631 | 500,225 | 27.9 | 13,721 | 315 | 8,772 | 43.6 | 4.36 | 5:00 PM | 37,035 |
| 2 | 374,230 | 525,115 | 32.1 | 11,676 | 324 | 13,264 | 28.2 | 3.32 | 5:00 PM | 35,326 |
| 5 | 315,275 | 431,867 | 38.8 | 8,132 | 329 | 10,471 | 30.1 | 3.54 | 8:00 AM | 33,950 |
| D | 312,262 | 430,312 | 40.3 | 7,754 | 296 | 12,133 | 25.7 | 2.57 | 8:00 AM | 28,083 |
| N | 304,547 | 365,056 | 34.4 | 8,865 | 285 | 9,327 | 32.7 | 3.27 | 5:00 PM | 28,475 |
| B | 261,279 | 350,824 | 37.6 | 6,941 | 220 | 7,566 | 34.5 | 3.45 | 5:00 PM | 30,587 |
| C | 258,515 | 335,435 | 29.9 | 8,643 | 222 | 6,635 | 39.0 | 3.90 | 6:00 PM | 21,360 |
| 3 | 257,902 | 356,690 | 29.2 | 8,825 | 294 | 7,776 | 33.2 | 3.90 | 8:00 AM | 27,834 |
| M | 240,337 | 319,738 | 29.0 | 8,285 | 292 | 6,952 | 34.6 | 4.32 | 8:00 AM | 23,913 |
| J | 161,260 | 218,331 | 21.4 | 7,535 | 285 | 6,025 | 26.8 | 3.35 | 4:00 PM | 12,713 |
| G | 159,544 | 186,795 | 16.4 | 9,721 | 298 | 5,037 | 31.7 | 6.34 | 5:00 PM | 14,391 |
| W | 154,613 | 199,443 | 15.6 | 9,907 | 187 | 2,996 | 51.6 | 5.16 | 5:00 PM | 15,432 |
| GS | 58,583 | 78,683 | 0.7 | 83,933 | 508 | 355 | 165.2 | 32.40 | 5:00 PM | 6,823 |
| FS | 14,308 | 19,052 | 2.2 | 6,550 | 238 | 520 | 27.5 | 11.01 | 8:00 AM | 1,244 |
| Z | 11,119 | 15,110 | 21.4 | 520 | 12 | 257 | 43.3 | 5.41 | 5:00 PM | 4,372 |
| H | 3,264 | 6,450 | 4.5 | 719 | 168 | 763 | 4.3 | 0.86 | 4:00 PM | 285 |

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
