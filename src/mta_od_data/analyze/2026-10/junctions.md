# Riders through junctions

Riders on trains through the junctions deinterlining is about, and on the routes through DeKalb Av, on an average weekday (22 weekdays, 2026-10 to 2026-10, as `assign-range` routes them). Everyone on a train over the junction's tracks counts, once each, whether or not they get on or off nearby.

The OD data is of paid riders. `With evaders` divides them by 1 less the MTA's fare evasion rate in each date's quarter, or 2026 Q3's, the latest published, in those after it.

Produced by `mta-od-data analyze junctions --month 2026-10 --markdown-out src/mta_od_data/analyze/2026-10/junctions.md`.

## Through each junction

<details open>
<summary>The table</summary>

| Junction | Riders | With evaders |
| --- | ---: | ---: |
| 36 St, Queens (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 385,854 | 432,571 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 293,856 | 329,435 |
| Nostrand Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 158,546 | 177,743 |

</details>

## On the routes through DeKalb Av

Anywhere on them, not only through the junction. Riders on more than one of them count once in the first row.

<details open>
<summary>The table</summary>

| On | Riders | With evaders |
| --- | ---: | ---: |
| ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 1,122,144 | 1,258,009 |
| ![B](/src/mta_od_data/bullets/B.svg) | 249,636 | 279,861 |
| ![D](/src/mta_od_data/bullets/D.svg) | 309,482 | 346,953 |
| ![N](/src/mta_od_data/bullets/N.svg) | 281,799 | 315,919 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 353,857 | 396,700 |

</details>
