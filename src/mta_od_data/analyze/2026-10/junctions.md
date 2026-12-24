# Riders Through Junctions

Riders on trains through the deinterlining junctions, and on the routes through DeKalb Junction, on an average weekday (2026-10 to 2026-10). Everyone on a train counts, wherever they get on or off. [How to read this](#how-to-read-this).

## Through Each Junction

<details open>
<summary>Table</summary>

| Junction | Riders | With evaders |
| --- | ---: | ---: |
| 36 St Junction, Queens (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 385,854 | 432,571 |
| DeKalb Junction (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 293,856 | 329,435 |
| Nostrand Junction (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 158,546 | 177,743 |

</details>

## On the Routes Through DeKalb Junction

These count riders anywhere on these routes, not only those going through the junction. A rider who uses more than one of the routes counts once in the first row.

<details open>
<summary>Table</summary>

| On | Riders | With evaders |
| --- | ---: | ---: |
| ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) | 1,122,144 | 1,258,009 |
| ![B](/src/mta_od_data/bullets/B.svg) | 249,636 | 279,861 |
| ![D](/src/mta_od_data/bullets/D.svg) | 309,482 | 346,953 |
| ![N](/src/mta_od_data/bullets/N.svg) | 281,799 | 315,919 |
| ![Q](/src/mta_od_data/bullets/Q.svg) | 353,856 | 396,700 |

</details>

## How to Read This

- **Through a junction**: on a train that runs over one of its tracks. Each rider counts once per junction.
- **`Riders`**: paid riders only, as the OD (origin-destination) data counts them.
- **`With evaders`**: `Riders` divided by 1 minus the MTA's fare evasion rate for each date's quarter. Dates after 2026 Q3, the latest quarter published, use its rate.

Routed by `assign-range` over 22 weekdays.

Produced by `mta-od-data analyze junctions --month 2026-10 --markdown-out src/mta_od_data/analyze/2026-10/junctions.md`.
