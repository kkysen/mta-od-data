# Riders through junctions

Riders on trains through the junctions deinterlining is about, and on the routes through DeKalb Av, on an average weekday (238 weekdays, 2026-01 to 2026-11, as `assign-range` routes them). Everyone on a train over the junction's tracks counts, once each, whether or not they get on or off nearby.

The OD data is of paid riders. `With evaders` divides them by 1 less the MTA's fare evasion rate in each date's quarter, or 2026 Q3's, the latest published, in those after it.

Produced by `mta-od-data analyze junctions --markdown-out src/mta_od_data/analyze/junctions.md`.

## Through each junction

<details open>
<summary>The table</summary>

| Junction | Riders | With evaders |
| --- | ---: | ---: |
| 36 St, Queens (E,F,M,R) | 360,929 | 403,631 |
| DeKalb Av (B,D,N,Q) | 270,219 | 302,194 |
| Nostrand Av (2,3,4,5) | 145,781 | 163,030 |

</details>

By month, without evaders:

<details open>
<summary>The table</summary>

| Month | Weekdays | 36 St, Queens (E,F,M,R) | DeKalb Av (B,D,N,Q) | Nostrand Av (2,3,4,5) |
| --- | ---: | ---: | ---: | ---: |
| 2026-01 | 22 | 326,485 | 240,315 | 134,218 |
| 2026-02 | 20 | 337,184 | 247,794 | 142,611 |
| 2026-03 | 22 | 372,769 | 273,040 | 154,840 |
| 2026-04 | 22 | 372,788 | 274,965 | 148,097 |
| 2026-05 | 21 | 378,005 | 280,319 | 150,256 |
| 2026-06 | 22 | 370,267 | 282,527 | 148,011 |
| 2026-07 | 23 | 349,220 | 263,962 | 135,627 |
| 2026-08 | 21 | 347,242 | 261,192 | 135,215 |
| 2026-09 | 22 | 370,267 | 279,338 | 150,759 |
| 2026-10 | 22 | 385,854 | 293,856 | 158,546 |
| 2026-11 | 21 | 358,558 | 273,549 | 145,281 |

</details>

## On the routes through DeKalb Av

Anywhere on them, not only through the junction. Riders on more than one of them count once in the first row.

<details open>
<summary>The table</summary>

| On | Riders | With evaders |
| --- | ---: | ---: |
| B, D, N, or Q | 1,034,733 | 1,157,148 |
| B | 228,731 | 255,788 |
| D | 285,465 | 319,240 |
| N | 262,441 | 293,488 |
| Q | 327,960 | 366,757 |

</details>

By month, without evaders:

<details open>
<summary>The table</summary>

| Month | Weekdays | B, D, N, or Q | B | D | N | Q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-01 | 22 | 937,322 | 203,767 | 253,190 | 242,469 | 304,050 |
| 2026-02 | 20 | 972,780 | 212,204 | 266,056 | 250,141 | 313,139 |
| 2026-03 | 22 | 1,061,229 | 236,336 | 290,756 | 270,647 | 338,216 |
| 2026-04 | 22 | 1,063,622 | 239,224 | 290,944 | 270,589 | 337,413 |
| 2026-05 | 21 | 1,079,554 | 241,068 | 298,775 | 271,556 | 341,820 |
| 2026-06 | 22 | 1,080,517 | 237,546 | 298,593 | 274,460 | 341,461 |
| 2026-07 | 23 | 996,432 | 218,622 | 275,600 | 255,430 | 312,738 |
| 2026-08 | 21 | 969,685 | 214,169 | 272,857 | 243,928 | 303,598 |
| 2026-09 | 22 | 1,050,225 | 231,482 | 293,216 | 262,641 | 331,278 |
| 2026-10 | 22 | 1,122,144 | 249,636 | 309,482 | 281,799 | 353,857 |
| 2026-11 | 21 | 1,044,175 | 230,940 | 289,546 | 261,939 | 328,898 |

</details>
