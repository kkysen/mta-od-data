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
| 6 | 571,854 | 760,498 | 24.1 | 23,732 | 552 | 12,495 | 45.8 | 5.38 | 8:00 AM | 55,473 |
| 6L | 432,071 | 571,138 | 24.1 | 17,931 | 439 | 9,772 | 44.2 | 5.20 | 8:00 AM | 37,959 |
| 6X | 146,992 | 199,587 | 24.1 | 6,100 | 113 | 2,723 | 54.0 | 6.35 | 8:00 AM | 17,514 |
| F | 534,816 | 680,680 | 42.5 | 12,574 | 392 | 16,125 | 33.2 | 3.32 | 5:00 PM | 53,905 |
| FL | 527,972 | 671,808 | 42.5 | 12,413 | 388 | 15,951 | 33.1 | 3.31 | 5:00 PM | 50,717 |
| FX | 7,143 | 9,273 | 42.2 | 169 | 4 | 174 | 41.0 | 4.10 | 5:00 PM | 3,188 |
| 1 | 528,096 | 698,507 | 23.5 | 22,456 | 462 | 10,750 | 49.1 | 5.78 | 5:00 PM | 53,614 |
| 7 | 525,246 | 602,718 | 15.8 | 33,176 | 642 | 10,243 | 51.3 | 5.48 | 5:00 PM | 51,226 |
| 7L | 426,181 | 489,574 | 15.8 | 26,918 | 535 | 8,552 | 49.8 | 5.33 | 5:00 PM | 34,155 |
| 7X | 103,743 | 118,818 | 15.8 | 6,557 | 107 | 1,691 | 61.4 | 6.56 | 5:00 PM | 17,071 |
| A | 445,551 | 616,914 | 53.5 | 8,333 | 375 | 15,585 | 28.6 | 2.86 | 5:00 PM | 46,937 |
| 4 | 437,637 | 602,573 | 25.1 | 17,404 | 370 | 12,097 | 36.2 | 4.26 | 5:00 PM | 39,341 |
| E | 423,901 | 540,991 | 25.4 | 16,693 | 410 | 10,252 | 41.3 | 4.13 | 5:00 PM | 42,437 |
| L | 400,272 | 452,471 | 16.3 | 24,565 | 546 | 8,760 | 45.7 | 5.71 | 5:00 PM | 37,955 |
| R | 388,900 | 509,288 | 34.8 | 11,188 | 303 | 9,449 | 41.2 | 4.12 | 5:00 PM | 40,078 |
| Q | 382,905 | 500,638 | 27.9 | 13,731 | 315 | 8,772 | 43.7 | 4.37 | 5:00 PM | 37,025 |
| 2 | 374,188 | 525,035 | 32.1 | 11,675 | 324 | 13,264 | 28.2 | 3.32 | 5:00 PM | 35,346 |
| 5 | 314,935 | 431,452 | 38.8 | 8,123 | 329 | 10,471 | 30.1 | 3.54 | 8:00 AM | 33,893 |
| D | 313,213 | 431,544 | 40.3 | 7,777 | 296 | 12,133 | 25.8 | 2.58 | 8:00 AM | 28,073 |
| N | 305,559 | 366,328 | 34.4 | 8,895 | 285 | 9,327 | 32.8 | 3.28 | 5:00 PM | 28,530 |
| B | 260,467 | 349,741 | 37.6 | 6,920 | 220 | 7,566 | 34.4 | 3.44 | 5:00 PM | 30,524 |
| C | 258,493 | 335,430 | 29.9 | 8,642 | 222 | 6,635 | 39.0 | 3.90 | 6:00 PM | 21,354 |
| 3 | 258,064 | 356,872 | 29.2 | 8,831 | 294 | 7,776 | 33.2 | 3.90 | 8:00 AM | 27,843 |
| M | 240,807 | 320,370 | 29.0 | 8,301 | 292 | 6,952 | 34.6 | 4.33 | 8:00 AM | 23,879 |
| J | 161,250 | 218,319 | 21.4 | 7,534 | 285 | 6,025 | 26.8 | 3.35 | 4:00 PM | 12,711 |
| G | 159,530 | 186,779 | 16.4 | 9,720 | 298 | 5,037 | 31.7 | 6.33 | 5:00 PM | 14,393 |
| W | 154,736 | 199,588 | 15.6 | 9,915 | 187 | 2,996 | 51.6 | 5.16 | 5:00 PM | 15,519 |
| GS | 58,497 | 78,582 | 0.7 | 83,810 | 508 | 355 | 165.0 | 32.35 | 5:00 PM | 6,794 |
| FS | 14,357 | 19,122 | 2.2 | 6,572 | 238 | 520 | 27.6 | 11.05 | 8:00 AM | 1,249 |
| Z | 11,118 | 15,108 | 21.4 | 519 | 12 | 257 | 43.3 | 5.41 | 5:00 PM | 4,372 |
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
