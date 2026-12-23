# Riders through junctions

Riders on trains through the junctions deinterlining is about, and on the routes through DeKalb Av, on an average weekday (238 weekdays, 2026-01 to 2026-11, as `assign-range` routes them). Everyone on a train over the junction's tracks counts, once each, whether or not they get on or off nearby.

The OD data is of paid riders. `With evaders` divides them by 1 less the MTA's fare evasion rate in each date's quarter, or 2026 Q3's, the latest published, in those after it.

Produced by `mta-od-data analyze junctions --markdown-out src/mta_od_data/analyze/junctions.md`.

## Through each junction

| Junction | Riders | With evaders |
| --- | ---: | ---: |
| 36 St, Queens (E,F,M,R) | 364,122 | 407,202 |
| DeKalb Av (B,D,N,Q) | 271,155 | 303,240 |
| Nostrand Av (2,3,4,5) | 145,764 | 163,011 |

By month, without evaders:

| Month | Weekdays | 36 St, Queens (E,F,M,R) | DeKalb Av (B,D,N,Q) | Nostrand Av (2,3,4,5) |
| --- | ---: | ---: | ---: | ---: |
| 2026-01 | 22 | 329,704 | 241,211 | 134,202 |
| 2026-02 | 20 | 340,574 | 248,723 | 142,593 |
| 2026-03 | 22 | 376,528 | 274,024 | 154,809 |
| 2026-04 | 22 | 376,534 | 275,944 | 148,066 |
| 2026-05 | 21 | 381,537 | 281,259 | 150,235 |
| 2026-06 | 22 | 373,107 | 283,483 | 147,998 |
| 2026-07 | 23 | 351,931 | 264,867 | 135,616 |
| 2026-08 | 21 | 350,150 | 262,121 | 135,203 |
| 2026-09 | 22 | 373,420 | 280,270 | 150,741 |
| 2026-10 | 22 | 388,840 | 294,801 | 158,532 |
| 2026-11 | 21 | 361,469 | 274,444 | 145,282 |

## On the routes through DeKalb Av

Anywhere on them, not only through the junction. Riders on more than one of them count once in the first row.

| On | Riders | With evaders |
| --- | ---: | ---: |
| B, D, N, or Q | 1,044,382 | 1,167,939 |
| B | 231,872 | 259,302 |
| D | 287,925 | 321,990 |
| N | 267,212 | 298,823 |
| Q | 328,716 | 367,602 |

By month, without evaders:

| Month | Weekdays | B, D, N, or Q | B | D | N | Q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-01 | 22 | 945,749 | 205,607 | 256,053 | 246,508 | 304,919 |
| 2026-02 | 20 | 981,571 | 214,106 | 269,109 | 254,323 | 314,050 |
| 2026-03 | 22 | 1,070,919 | 238,392 | 294,141 | 275,295 | 339,199 |
| 2026-04 | 22 | 1,073,612 | 241,394 | 294,482 | 275,285 | 338,405 |
| 2026-05 | 21 | 1,089,509 | 244,327 | 301,425 | 276,357 | 342,617 |
| 2026-06 | 22 | 1,090,656 | 241,529 | 300,607 | 279,557 | 342,148 |
| 2026-07 | 23 | 1,005,949 | 222,379 | 277,432 | 260,248 | 313,384 |
| 2026-08 | 21 | 979,198 | 217,843 | 274,735 | 248,718 | 304,221 |
| 2026-09 | 22 | 1,060,494 | 235,416 | 295,326 | 267,799 | 331,941 |
| 2026-10 | 22 | 1,132,613 | 253,694 | 311,598 | 287,144 | 354,541 |
| 2026-11 | 21 | 1,053,473 | 234,782 | 291,192 | 266,795 | 329,359 |
