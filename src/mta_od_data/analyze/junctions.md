# Riders through junctions

Riders on trains through the junctions deinterlining is about, and on the routes through DeKalb Av, on an average weekday (238 weekdays, 2026-01 to 2026-11, as `assign-range` routes them). Everyone on a train over the junction's tracks counts, once each, whether or not they get on or off nearby.

The OD data is of paid riders. `With evaders` divides them by 1 less the MTA's fare evasion rate in each date's quarter, or 2026 Q3's, the latest published, in those after it.

Produced by `mta-od-data analyze junctions --markdown-out src/mta_od_data/analyze/junctions.md`.

## Through each junction

| Junction | Riders | With evaders |
| --- | ---: | ---: |
| 36 St, Queens (E,F,M,R) | 363,442 | 406,442 |
| DeKalb Av (B,D,N,Q) | 270,672 | 302,700 |
| Nostrand Av (2,3,4,5) | 145,747 | 162,992 |

By month, without evaders:

| Month | Weekdays | 36 St, Queens (E,F,M,R) | DeKalb Av (B,D,N,Q) | Nostrand Av (2,3,4,5) |
| --- | ---: | ---: | ---: | ---: |
| 2026-01 | 22 | 329,011 | 240,707 | 134,187 |
| 2026-02 | 20 | 339,860 | 248,203 | 142,579 |
| 2026-03 | 22 | 375,739 | 273,504 | 154,800 |
| 2026-04 | 22 | 375,737 | 275,422 | 148,059 |
| 2026-05 | 21 | 380,741 | 280,791 | 150,221 |
| 2026-06 | 22 | 372,520 | 283,003 | 147,977 |
| 2026-07 | 23 | 351,365 | 264,414 | 135,596 |
| 2026-08 | 21 | 349,531 | 261,673 | 135,182 |
| 2026-09 | 22 | 372,766 | 279,812 | 150,722 |
| 2026-10 | 22 | 388,226 | 294,314 | 158,509 |
| 2026-11 | 21 | 360,806 | 273,994 | 145,256 |

## On the routes through DeKalb Av

Anywhere on them, not only through the junction. Riders on more than one of them count once in the first row.

| On | Riders | With evaders |
| --- | ---: | ---: |
| B, D, N, or Q | 1,040,958 | 1,164,109 |
| B | 229,224 | 256,340 |
| D | 286,135 | 319,990 |
| N | 266,531 | 298,062 |
| Q | 329,196 | 368,140 |

By month, without evaders:

| Month | Weekdays | B, D, N, or Q | B | D | N | Q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-01 | 22 | 942,901 | 204,247 | 253,691 | 246,190 | 305,176 |
| 2026-02 | 20 | 978,551 | 212,712 | 266,571 | 253,977 | 314,307 |
| 2026-03 | 22 | 1,067,625 | 236,899 | 291,332 | 274,911 | 339,492 |
| 2026-04 | 22 | 1,070,226 | 239,829 | 291,636 | 274,882 | 338,737 |
| 2026-05 | 21 | 1,085,930 | 241,578 | 299,516 | 275,700 | 343,095 |
| 2026-06 | 22 | 1,086,981 | 238,022 | 299,368 | 278,678 | 342,727 |
| 2026-07 | 23 | 1,002,478 | 219,050 | 276,310 | 259,403 | 313,924 |
| 2026-08 | 21 | 975,802 | 214,614 | 273,663 | 247,882 | 304,760 |
| 2026-09 | 22 | 1,056,699 | 231,965 | 293,983 | 266,886 | 332,517 |
| 2026-10 | 22 | 1,128,643 | 250,106 | 310,124 | 286,152 | 355,165 |
| 2026-11 | 21 | 1,050,279 | 231,401 | 290,187 | 265,907 | 330,163 |
