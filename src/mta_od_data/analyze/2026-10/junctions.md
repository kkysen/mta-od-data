# Riders through junctions

Riders on trains through the junctions deinterlining is about, and on the routes through DeKalb Av, on an average weekday (22 weekdays, 2026-10 to 2026-10, as `assign-range` routes them). Everyone on a train over the junction's tracks counts, once each, whether or not they get on or off nearby.

The OD data is of paid riders. `With evaders` divides them by 1 less the MTA's fare evasion rate in each date's quarter, or 2026 Q3's, the latest published, in those after it.

Produced by `mta-od-data analyze junctions --month 2026-10 --markdown-out src/mta_od_data/analyze/2026-10/junctions.md`.

## Through each junction

| Junction | Riders | With evaders |
| --- | ---: | ---: |
| 36 St, Queens (E,F,M,R) | 388,226 | 435,231 |
| DeKalb Av (B,D,N,Q) | 294,314 | 329,948 |
| Nostrand Av (2,3,4,5) | 158,509 | 177,700 |

## On the routes through DeKalb Av

Anywhere on them, not only through the junction. Riders on more than one of them count once in the first row.

| On | Riders | With evaders |
| --- | ---: | ---: |
| B, D, N, or Q | 1,128,643 | 1,265,295 |
| B | 250,106 | 280,388 |
| D | 310,124 | 347,673 |
| N | 286,152 | 320,798 |
| Q | 355,165 | 398,167 |
