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
| 6 | 551,249 | 733,517 | 24.1 | 22,877 | 552 | 12,495 | 44.1 | 5.19 | 5:00 PM | 52,620 |
| 6L | 417,566 | 552,276 | 24.1 | 17,329 | 439 | 9,772 | 42.7 | 5.03 | 5:00 PM | 35,944 |
| 6X | 141,296 | 192,012 | 24.1 | 5,864 | 113 | 2,723 | 51.9 | 6.10 | 5:00 PM | 16,677 |
| F | 518,760 | 663,457 | 44.8 | 11,569 | 392 | 16,278 | 31.9 | 3.19 | 5:00 PM | 51,570 |
| FL | 512,409 | 655,170 | 44.8 | 11,427 | 388 | 16,104 | 31.8 | 3.18 | 5:00 PM | 48,698 |
| FX | 6,585 | 8,601 | 42.4 | 155 | 4 | 174 | 37.8 | 3.78 | 5:00 PM | 2,872 |
| 1 | 518,609 | 687,452 | 23.5 | 22,053 | 462 | 10,750 | 48.2 | 5.68 | 5:00 PM | 52,147 |
| 7 | 498,304 | 573,604 | 16.0 | 31,160 | 642 | 10,307 | 48.3 | 5.17 | 5:00 PM | 48,669 |
| 7L | 406,126 | 468,060 | 16.0 | 25,396 | 535 | 8,598 | 47.2 | 5.05 | 5:00 PM | 33,051 |
| 7X | 96,480 | 110,756 | 16.0 | 6,036 | 107 | 1,709 | 56.5 | 6.04 | 5:00 PM | 15,618 |
| A | 431,764 | 597,746 | 53.5 | 8,075 | 377 | 15,662 | 27.6 | 2.76 | 5:00 PM | 44,153 |
| 4 | 412,957 | 569,473 | 25.1 | 16,422 | 370 | 12,098 | 34.1 | 4.02 | 5:00 PM | 36,812 |
| E | 404,691 | 518,017 | 25.4 | 15,937 | 410 | 10,252 | 39.5 | 3.95 | 5:00 PM | 40,522 |
| R | 383,913 | 503,458 | 34.8 | 11,045 | 303 | 9,453 | 40.6 | 4.06 | 5:00 PM | 39,972 |
| L | 382,440 | 432,670 | 16.3 | 23,471 | 549 | 8,809 | 43.4 | 5.43 | 5:00 PM | 36,030 |
| Q | 368,669 | 483,109 | 28.1 | 13,125 | 315 | 8,839 | 41.7 | 4.17 | 5:00 PM | 35,638 |
| 2 | 359,584 | 504,944 | 32.1 | 11,219 | 324 | 13,264 | 27.1 | 3.19 | 5:00 PM | 33,730 |
| D | 307,212 | 423,945 | 40.5 | 7,582 | 296 | 12,154 | 25.3 | 2.53 | 5:00 PM | 26,218 |
| N | 298,759 | 359,204 | 34.4 | 8,697 | 285 | 9,328 | 32.0 | 3.20 | 5:00 PM | 27,862 |
| 5 | 298,625 | 409,435 | 38.8 | 7,703 | 329 | 10,481 | 28.5 | 3.35 | 5:00 PM | 30,920 |
| B | 251,461 | 337,704 | 37.9 | 6,630 | 220 | 7,628 | 33.0 | 3.30 | 5:00 PM | 28,816 |
| 3 | 249,413 | 345,188 | 29.2 | 8,535 | 294 | 7,782 | 32.1 | 3.77 | 8:00 AM | 25,637 |
| M | 242,916 | 321,523 | 29.1 | 8,337 | 293 | 7,017 | 34.6 | 4.33 | 5:00 PM | 22,975 |
| C | 236,218 | 306,652 | 29.9 | 7,897 | 222 | 6,636 | 35.6 | 3.56 | 5:00 PM | 19,452 |
| J | 154,699 | 209,798 | 21.4 | 7,228 | 285 | 6,025 | 25.7 | 3.21 | 4:00 PM | 12,430 |
| W | 154,244 | 199,460 | 15.6 | 9,883 | 187 | 2,997 | 51.5 | 5.15 | 5:00 PM | 15,383 |
| G | 150,551 | 176,489 | 16.5 | 9,112 | 298 | 5,037 | 29.9 | 5.98 | 5:00 PM | 13,822 |
| GS | 58,396 | 78,487 | 0.7 | 83,664 | 508 | 355 | 164.7 | 32.29 | 5:00 PM | 6,651 |
| FS | 13,252 | 17,672 | 2.2 | 6,066 | 238 | 520 | 25.5 | 10.20 | 8:00 AM | 1,170 |
| Z | 10,427 | 14,192 | 21.4 | 487 | 12 | 257 | 40.6 | 5.07 | 5:00 PM | 4,161 |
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
