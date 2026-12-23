# Riders through junctions

Riders on trains through the junctions deinterlining is about, and on the routes through DeKalb Av, on an average weekday (238 weekdays, 2026-01 to 2026-11, as `assign-range` routes them). Everyone on a train over the junction's tracks counts, once each, whether or not they get on or off nearby.

The OD data is of paid riders. `With evaders` divides them by 1 less the MTA's fare evasion rate in each date's quarter, or 2026 Q3's, the latest published, in those after it.

Produced by `mta-od-data analyze junctions --markdown-out src/mta_od_data/analyze/junctions.md`.

## Through each junction

| Junction | Riders | With evaders |
| --- | ---: | ---: |
| 36 St, Queens (E,F,M,R) | 363,565 | 406,579 |
| DeKalb Av (B,D,N,Q) | 270,765 | 302,804 |
| Nostrand Av (2,3,4,5) | 145,763 | 163,011 |

By month, without evaders:

| Month | Weekdays | 36 St, Queens (E,F,M,R) | DeKalb Av (B,D,N,Q) | Nostrand Av (2,3,4,5) |
| --- | ---: | ---: | ---: | ---: |
| 2026-01 | 22 | 329,146 | 240,829 | 134,203 |
| 2026-02 | 20 | 339,999 | 248,328 | 142,595 |
| 2026-03 | 22 | 375,894 | 273,585 | 154,813 |
| 2026-04 | 22 | 375,890 | 275,498 | 148,071 |
| 2026-05 | 21 | 380,884 | 280,875 | 150,236 |
| 2026-06 | 22 | 372,623 | 283,091 | 147,996 |
| 2026-07 | 23 | 351,463 | 264,497 | 135,614 |
| 2026-08 | 21 | 349,631 | 261,755 | 135,200 |
| 2026-09 | 22 | 372,864 | 279,898 | 150,738 |
| 2026-10 | 22 | 388,326 | 294,400 | 158,528 |
| 2026-11 | 21 | 360,936 | 274,108 | 145,277 |

## On the routes through DeKalb Av

Anywhere on them, not only through the junction. Riders on more than one of them count once in the first row.

| On | Riders | With evaders |
| --- | ---: | ---: |
| B, D, N, or Q | 1,041,856 | 1,165,114 |
| B | 228,938 | 256,020 |
| D | 286,933 | 320,882 |
| N | 267,747 | 299,422 |
| Q | 329,186 | 368,128 |

By month, without evaders:

| Month | Weekdays | B, D, N, or Q | B | D | N | Q |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-01 | 22 | 943,834 | 203,672 | 254,702 | 247,159 | 305,460 |
| 2026-02 | 20 | 979,520 | 212,134 | 267,631 | 254,991 | 314,588 |
| 2026-03 | 22 | 1,068,641 | 236,223 | 292,509 | 276,022 | 339,790 |
| 2026-04 | 22 | 1,071,293 | 239,164 | 292,858 | 276,020 | 339,018 |
| 2026-05 | 21 | 1,086,892 | 241,275 | 300,353 | 276,964 | 343,105 |
| 2026-06 | 22 | 1,087,809 | 237,936 | 299,972 | 279,998 | 342,539 |
| 2026-07 | 23 | 1,003,262 | 218,984 | 276,866 | 260,645 | 313,748 |
| 2026-08 | 21 | 976,582 | 214,543 | 274,198 | 249,105 | 304,587 |
| 2026-09 | 22 | 1,057,565 | 231,899 | 294,603 | 268,201 | 332,333 |
| 2026-10 | 22 | 1,129,600 | 250,022 | 310,831 | 287,580 | 354,946 |
| 2026-11 | 21 | 1,051,001 | 231,408 | 290,646 | 267,244 | 329,849 |
