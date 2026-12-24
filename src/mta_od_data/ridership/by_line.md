# Ridership by Line

This report counts the ridership of each line, a stretch of track.
Line ridership is everyone on a train over any part of the line's track, including riders just passing through.
A rider's trip counts once for each line, even if it rides it twice.
A line with express tracks also has separate rows for its `local` and `express` tracks.

The figures are averages per weekday, including fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22.
The MTA's origin-destination (OD) data estimates how many riders travel between each pair of stations, and `mta-od-data raptor assign-range` works out which trains they take.
The Aug-Dec 2025 column shows the riders in the OD data for these dates, without scaling.
The 2019 column scales the OD data for these dates to match the station entries counted in 2019.

- Peak Hour: the hour with the most riders joining the line, by the Aug-Dec 2025 figures. It is labeled with the time it starts. Riders join a line by getting on a train there, or by already being on board when the train enters the line's track.
- Riders in Peak Hour: the riders who join in that hour.

Produced by `mta-od-data ridership --by line --markdown-out src/mta_od_data/ridership/by_line.md`.

## Table

<details>
<summary>Table</summary>

| Line | Aug-Dec 2025 | 2019 | Peak Hour | Riders in Peak Hour, Aug-Dec 2025 |
| --- | ---: | ---: | --- | ---: |
| Lexington Av | 947,966 | 1,266,197 | 5:00 PM | 103,090 |
| 8 Av | 825,213 | 1,111,774 | 5:00 PM | 86,531 |
| Broadway-7 Av | 818,264 | 1,106,244 | 5:00 PM | 94,658 |
| Broadway | 773,545 | 1,011,811 | 5:00 PM | 80,141 |
| 6 Av | 757,630 | 994,433 | 5:00 PM | 84,113 |
| Flushing | 517,961 | 600,431 | 5:00 PM | 51,040 |
| Queens Blvd | 499,972 | 638,637 | 5:00 PM | 53,495 |
| Lexington Av express | 491,021 | 661,329 | 5:00 PM | 48,381 |
| Lexington Av local | 490,945 | 642,199 | 5:00 PM | 46,320 |
| Queens Blvd west | 441,850 | 568,731 | 5:00 PM | 44,141 |
| 8 Av local | 433,625 | 561,751 | 5:00 PM | 41,111 |
| Broadway local | 397,473 | 521,869 | 5:00 PM | 38,386 |
| Broadway-7 Av local | 396,666 | 525,980 | 5:00 PM | 38,217 |
| Canarsie | 381,183 | 431,024 | 5:00 PM | 35,914 |
| Broadway-7 Av express | 371,628 | 512,827 | 5:00 PM | 37,611 |
| 8 Av express | 353,345 | 492,137 | 5:00 PM | 35,397 |
| 53 St | 336,489 | 440,612 | 5:00 PM | 34,194 |
| 6 Av local | 336,186 | 439,809 | 5:00 PM | 34,997 |
| Broadway express | 329,095 | 425,114 | 5:00 PM | 34,792 |
| Eastern Pkwy | 297,157 | 397,791 | 8:00 AM | 32,951 |
| Queens Blvd express | 295,064 | 374,378 | 5:00 PM | 29,408 |
| Manhattan Bridge | 290,130 | 370,412 | 5:00 PM | 28,634 |
| Queens Blvd west express | 285,673 | 362,041 | 5:00 PM | 28,379 |
| Queens Blvd local | 283,647 | 378,536 | 8:00 AM | 23,476 |
| 4 Av | 281,081 | 342,572 | 8:00 AM | 28,954 |
| 63 St | 270,638 | 350,514 | 5:00 PM | 27,485 |
| 6 Av express | 258,424 | 347,688 | 5:00 PM | 27,408 |
| Flushing local | 251,041 | 281,670 | 5:00 PM | 20,999 |
| Fulton St | 250,786 | 343,425 | 5:00 PM | 24,140 |
| Brighton | 227,340 | 303,927 | 8:00 AM | 22,424 |
| Queens Blvd west local | 195,969 | 260,023 | 5:00 PM | 15,761 |
| Jamaica | 188,598 | 254,084 | 8:00 AM | 17,859 |
| Queens Blvd east | 184,196 | 242,233 | 5:00 PM | 16,311 |
| White Plains Rd | 163,744 | 244,621 | 7:00 AM | 17,753 |
| Culver | 156,394 | 197,236 | 8:00 AM | 15,755 |
| Jerome Av | 156,260 | 222,409 | 4:00 PM | 12,780 |
| Jerome Av local | 156,251 | 222,396 | 4:00 PM | 12,780 |
| Eastern Pkwy express | 148,387 | 199,089 | 8:00 AM | 14,600 |
| SAS Phase 1 | 148,352 | 192,892 | 5:00 PM | 15,278 |
| Culver local | 147,367 | 186,354 | 8:00 AM | 14,926 |
| 4 Av express | 146,512 | 177,186 | 8:00 AM | 14,185 |
| Eastern Pkwy local | 143,591 | 191,826 | 8:00 AM | 12,558 |
| Upper Culver | 141,800 | 178,429 | 8:00 AM | 14,252 |
| Upper Culver local | 139,741 | 175,659 | 8:00 AM | 14,252 |
| Fulton St express | 136,095 | 193,611 | 5:00 PM | 13,666 |
| 4 Av local | 135,022 | 165,785 | 5:00 PM | 11,370 |
| Crosstown | 132,532 | 153,881 | 5:00 PM | 12,272 |
| Lenox Av | 127,466 | 187,643 | 8:00 AM | 11,274 |
| Pelham | 126,272 | 183,651 | 7:00 AM | 13,391 |
| White Plains Rd local | 120,572 | 181,429 | 7:00 AM | 10,555 |
| Jamaica local | 113,709 | 152,656 | 8:00 AM | 11,005 |
| Concourse | 112,306 | 177,844 | 4:00 PM | 9,803 |
| Brighton local | 108,121 | 143,263 | 8:00 AM | 9,743 |
| Concourse local | 105,980 | 167,058 | 3:00 PM | 8,265 |
| Astoria | 101,023 | 118,222 | 8:00 AM | 10,039 |
| Fulton St local | 91,626 | 121,767 | 5:00 PM | 6,959 |
| Nostrand Av | 82,120 | 105,809 | 8:00 AM | 7,864 |
| West End | 81,873 | 106,983 | 7:00 AM | 7,850 |
| Pelham local | 80,706 | 115,713 | 7:00 AM | 6,526 |
| Sea Beach | 78,954 | 86,711 | 5:00 PM | 7,328 |
| Brighton express | 66,519 | 92,436 | 8:00 AM | 7,134 |
| Nassau St | 63,765 | 88,649 | 5:00 PM | 6,012 |
| Hillside Av | 57,653 | 80,236 | 7:00 AM | 5,526 |
| Hillside Av local | 55,670 | 77,366 | 5:00 PM | 4,801 |
| 42 St Shuttle | 50,989 | 68,435 | 5:00 PM | 5,733 |
| Myrtle Av | 47,955 | 60,366 | 8:00 AM | 4,214 |
| Flushing express | 41,382 | 46,733 | 5:00 PM | 7,108 |
| Lower Culver | 39,669 | 53,959 | 7:00 AM | 4,120 |
| Lower Culver local | 36,780 | 50,224 | 7:00 AM | 3,859 |
| Pelham express | 36,419 | 54,716 | 7:00 AM | 5,318 |
| Rockaway | 27,467 | 49,200 | 7:00 AM | 2,583 |
| Jamaica express | 26,960 | 36,922 | 8:00 AM | 4,077 |
| Dyre Av | 25,099 | 37,996 | 7:00 AM | 2,769 |
| White Plains Rd express | 20,674 | 30,721 | 7:00 AM | 4,630 |
| Far Rockaway branch | 16,535 | 34,093 | 7:00 AM | 1,570 |
| Lefferts branch | 16,087 | 24,484 | 7:00 AM | 1,668 |
| Concourse express | 14,747 | 24,775 | 7:00 AM | 3,208 |
| Franklin Av Shuttle | 13,195 | 17,593 | 8:00 AM | 1,165 |
| Rockaway Park branch | 3,201 | 6,265 | 7:00 AM | 297 |
| Culver express | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Upper Culver express | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Hillside Av express | 2,173 | 3,127 | 7:00 AM | 910 |
| Jerome Av express | 387 | 572 | 10:00 AM | 142 |

</details>

## Charts

### Riders by Line

<details open>
<summary>Chart</summary>

![Riders by Line](by_line-riders.svg)

</details>
