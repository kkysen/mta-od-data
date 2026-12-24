# Ridership by route

Average weekday riders with fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Aug-Dec 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.

Produced by `mta-od-data ridership --by route --markdown-out src/mta_od_data/ridership/by_route.md`.

## Table

<details>
<summary>The table</summary>

| Route | Aug-Dec 2025 | 2019 | Route-km | Per Route-km, Aug-Dec 2025 | Trips | Train-km | Per Train-km, Aug-Dec 2025 | Per Car\*-km, Aug-Dec 2025 | Peak Hour | Riders in Peak Hour, Aug-Dec 2025 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 6 | 552,579 | 735,359 | 24.1 | 22,932 | 552 | 12,495 | 44.2 | 5.20 | 5:00 PM | 52,786 |
| 6L | 418,735 | 553,893 | 24.1 | 17,378 | 439 | 9,772 | 42.9 | 5.04 | 5:00 PM | 36,081 |
| 6X | 141,439 | 192,212 | 24.1 | 5,870 | 113 | 2,723 | 51.9 | 6.11 | 5:00 PM | 16,705 |
| 1 | 519,231 | 688,297 | 23.5 | 22,079 | 462 | 10,750 | 48.3 | 5.68 | 5:00 PM | 52,240 |
| 7 | 517,961 | 600,431 | 16.0 | 32,390 | 642 | 10,307 | 50.3 | 5.37 | 5:00 PM | 51,040 |
| 7L | 422,186 | 489,990 | 16.0 | 26,400 | 535 | 8,598 | 49.1 | 5.25 | 5:00 PM | 34,909 |
| 7X | 100,022 | 115,586 | 16.0 | 6,258 | 107 | 1,709 | 58.5 | 6.26 | 5:00 PM | 16,131 |
| F | 516,368 | 660,588 | 44.8 | 11,516 | 392 | 16,278 | 31.7 | 3.17 | 5:00 PM | 51,328 |
| FL | 509,982 | 652,255 | 44.8 | 11,373 | 388 | 16,104 | 31.7 | 3.17 | 5:00 PM | 48,464 |
| FX | 6,623 | 8,651 | 42.4 | 156 | 4 | 174 | 38.1 | 3.81 | 5:00 PM | 2,864 |
| A | 431,426 | 597,274 | 53.5 | 8,068 | 377 | 15,662 | 27.5 | 2.75 | 5:00 PM | 44,124 |
| 4 | 416,979 | 574,362 | 25.1 | 16,582 | 370 | 12,098 | 34.5 | 4.06 | 5:00 PM | 36,944 |
| E | 400,802 | 513,113 | 25.4 | 15,784 | 410 | 10,252 | 39.1 | 3.91 | 5:00 PM | 40,076 |
| R | 383,108 | 502,353 | 34.8 | 11,022 | 303 | 9,453 | 40.5 | 4.05 | 5:00 PM | 39,946 |
| L | 381,183 | 431,024 | 16.3 | 23,394 | 549 | 8,809 | 43.3 | 5.41 | 5:00 PM | 35,914 |
| Q | 366,778 | 480,654 | 28.1 | 13,057 | 315 | 8,839 | 41.5 | 4.15 | 5:00 PM | 35,508 |
| 2 | 358,512 | 503,561 | 32.1 | 11,186 | 324 | 13,264 | 27.0 | 3.18 | 5:00 PM | 33,609 |
| D | 305,410 | 421,643 | 40.5 | 7,538 | 296 | 12,154 | 25.1 | 2.51 | 5:00 PM | 26,151 |
| 5 | 301,784 | 413,286 | 38.8 | 7,784 | 329 | 10,481 | 28.8 | 3.39 | 5:00 PM | 31,447 |
| N | 293,054 | 351,997 | 34.4 | 8,531 | 285 | 9,328 | 31.4 | 3.14 | 5:00 PM | 27,411 |
| B | 251,612 | 337,967 | 37.9 | 6,634 | 220 | 7,628 | 33.0 | 3.30 | 5:00 PM | 28,769 |
| 3 | 249,355 | 345,206 | 29.2 | 8,533 | 294 | 7,782 | 32.0 | 3.77 | 8:00 AM | 25,669 |
| M | 241,769 | 320,020 | 29.1 | 8,298 | 293 | 7,017 | 34.5 | 4.31 | 5:00 PM | 22,868 |
| C | 236,125 | 306,496 | 29.9 | 7,894 | 222 | 6,636 | 35.6 | 3.56 | 5:00 PM | 19,444 |
| J | 154,655 | 209,730 | 21.4 | 7,226 | 285 | 6,025 | 25.7 | 3.21 | 4:00 PM | 12,428 |
| W | 151,195 | 195,612 | 15.6 | 9,688 | 187 | 2,997 | 50.5 | 5.05 | 5:00 PM | 14,970 |
| G | 150,709 | 176,732 | 16.5 | 9,122 | 298 | 5,037 | 29.9 | 5.98 | 5:00 PM | 13,878 |
| GS | 50,989 | 68,435 | 0.7 | 73,052 | 508 | 355 | 143.8 | 28.20 | 5:00 PM | 5,733 |
| FS | 13,195 | 17,593 | 2.2 | 6,040 | 238 | 520 | 25.4 | 10.15 | 8:00 AM | 1,165 |
| Z | 10,425 | 14,190 | 21.4 | 487 | 12 | 257 | 40.6 | 5.07 | 5:00 PM | 4,160 |
| H | 2,777 | 5,432 | 4.5 | 612 | 168 | 763 | 3.6 | 0.73 | 4:00 PM | 242 |

\* A car is 60 ft of train, about one B Division car's length, so routes with different train lengths compare (`train_lengths.json5`).

</details>

## Charts

### Riders by route

<details open>
<summary>The chart</summary>

![Riders by route](by_route-riders.svg)

</details>

### Riders per route-km

<details open>
<summary>The chart</summary>

![Riders per route-km](by_route-per-route-km.svg)

</details>

### Riders per train-km

<details open>
<summary>The chart</summary>

![Riders per train-km](by_route-per-train-km.svg)

</details>

### Riders per car\*-km

<details open>
<summary>The chart</summary>

![Riders per car\*-km](by_route-per-car-km.svg)

</details>
