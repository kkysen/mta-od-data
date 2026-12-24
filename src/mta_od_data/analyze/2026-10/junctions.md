# Riders through junctions

Riders on trains through the junctions deinterlining is about, and on the routes through DeKalb Av, on an average weekday (22 weekdays, 2026-10 to 2026-10, as `assign-range` routes them). Everyone on a train over the junction's tracks counts, once each, whether or not they get on or off nearby.

The OD data is of paid riders. `With evaders` divides them by 1 less the MTA's fare evasion rate in each date's quarter, or 2026 Q3's, the latest published, in those after it.

Produced by `mta-od-data analyze junctions --month 2026-10 --markdown-out src/mta_od_data/analyze/2026-10/junctions.md`.

## Through each junction

<details open>
<summary>The table</summary>

| Junction | Riders | With evaders |
| --- | ---: | ---: |
| 36 St, Queens (E,F,M,R) | 385,854 | 432,571 |
| DeKalb Av (B,D,N,Q) | 293,856 | 329,435 |
| Nostrand Av (2,3,4,5) | 158,546 | 177,743 |

</details>

## On the routes through DeKalb Av

Anywhere on them, not only through the junction. Riders on more than one of them count once in the first row.

<details open>
<summary>The table</summary>

| On | Riders | With evaders |
| --- | ---: | ---: |
| B, D, N, or Q | 1,122,144 | 1,258,009 |
| B | 249,636 | 279,861 |
| D | 309,482 | 346,953 |
| N | 281,799 | 315,919 |
| Q | 353,857 | 396,700 |

</details>
