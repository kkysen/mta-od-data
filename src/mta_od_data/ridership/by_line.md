# Ridership by line

Average weekday riders with fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Aug-Dec 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.

Produced by `mta-od-data ridership --by line --markdown-out src/mta_od_data/ridership/by_line.md`.

## Table

<details open>
<summary>The table</summary>

| Line | Aug-Dec 2025 | 2019 | Peak Hour | Riders in Peak Hour, Aug-Dec 2025 |
| --- | ---: | ---: | --- | ---: |
| Lexington Av | 938,837 | 1,254,762 | 5:00 PM | 102,204 |
| 8 Av | 826,851 | 1,114,037 | 5:00 PM | 86,744 |
| Broadway-7 Av | 818,982 | 1,107,098 | 5:00 PM | 94,659 |
| Broadway | 784,130 | 1,025,159 | 5:00 PM | 81,161 |
| 6 Av | 760,282 | 997,659 | 5:00 PM | 84,394 |
| Queens Blvd | 503,146 | 642,307 | 5:00 PM | 53,828 |
| Flushing | 498,454 | 573,820 | 5:00 PM | 48,649 |
| Lexington Av local | 490,047 | 640,977 | 5:00 PM | 46,163 |
| Lexington Av express | 483,445 | 651,901 | 5:00 PM | 47,635 |
| Queens Blvd west | 444,085 | 571,336 | 5:00 PM | 44,355 |
| 8 Av local | 434,902 | 563,482 | 5:00 PM | 41,253 |
| Broadway local | 401,649 | 527,257 | 5:00 PM | 38,729 |
| Broadway-7 Av local | 396,389 | 525,605 | 5:00 PM | 38,164 |
| Canarsie | 382,339 | 432,556 | 5:00 PM | 36,029 |
| Broadway-7 Av express | 372,481 | 513,878 | 5:00 PM | 37,663 |
| 8 Av express | 353,960 | 492,974 | 5:00 PM | 35,458 |
| 53 St | 341,772 | 447,314 | 5:00 PM | 34,759 |
| 6 Av local | 337,656 | 441,567 | 5:00 PM | 35,140 |
| Broadway express | 332,332 | 429,191 | 5:00 PM | 35,078 |
| Queens Blvd express | 297,102 | 376,761 | 5:00 PM | 29,621 |
| Eastern Pkwy | 296,926 | 397,561 | 8:00 AM | 32,947 |
| Manhattan Bridge | 290,739 | 371,053 | 5:00 PM | 28,678 |
| Queens Blvd west express | 287,712 | 364,424 | 5:00 PM | 28,592 |
| Queens Blvd local | 283,827 | 378,741 | 8:00 AM | 23,482 |
| 4 Av | 280,491 | 341,775 | 8:00 AM | 28,957 |
| 63 St | 272,294 | 352,531 | 5:00 PM | 27,714 |
| 6 Av express | 258,912 | 348,210 | 5:00 PM | 27,442 |
| Fulton St | 251,029 | 343,718 | 5:00 PM | 24,167 |
| Flushing local | 250,726 | 281,315 | 5:00 PM | 20,848 |
| Brighton | 227,548 | 304,171 | 8:00 AM | 22,444 |
| Queens Blvd west local | 196,131 | 260,208 | 5:00 PM | 15,763 |
| Jamaica | 188,614 | 254,105 | 8:00 AM | 17,862 |
| Queens Blvd east | 184,199 | 242,236 | 5:00 PM | 16,311 |
| White Plains Rd | 163,885 | 244,808 | 7:00 AM | 17,773 |
| Jerome Av | 156,193 | 222,328 | 4:00 PM | 12,796 |
| Jerome Av local | 156,185 | 222,315 | 4:00 PM | 12,796 |
| Culver | 155,578 | 196,316 | 8:00 AM | 15,688 |
| SAS Phase 1 | 148,702 | 193,352 | 5:00 PM | 15,328 |
| Eastern Pkwy express | 147,660 | 198,241 | 8:00 AM | 14,557 |
| 4 Av express | 146,656 | 177,344 | 8:00 AM | 14,204 |
| Culver local | 146,535 | 185,413 | 8:00 AM | 14,858 |
| Eastern Pkwy local | 143,706 | 191,944 | 8:00 AM | 12,575 |
| Upper Culver | 140,944 | 177,457 | 8:00 AM | 14,183 |
| Upper Culver local | 138,883 | 174,683 | 8:00 AM | 14,183 |
| Fulton St express | 136,114 | 193,631 | 5:00 PM | 13,666 |
| 4 Av local | 134,170 | 164,696 | 5:00 PM | 11,239 |
| Crosstown | 132,675 | 154,042 | 5:00 PM | 12,294 |
| Lenox Av | 128,537 | 189,128 | 8:00 AM | 11,340 |
| Pelham | 126,272 | 183,651 | 7:00 AM | 13,393 |
| White Plains Rd local | 120,607 | 181,475 | 7:00 AM | 10,561 |
| Jamaica local | 113,725 | 152,677 | 8:00 AM | 11,009 |
| Concourse | 112,842 | 178,564 | 4:00 PM | 9,831 |
| Brighton local | 108,126 | 143,268 | 8:00 AM | 9,744 |
| Concourse local | 106,517 | 167,779 | 3:00 PM | 8,316 |
| Astoria | 101,023 | 118,222 | 8:00 AM | 10,039 |
| Fulton St local | 91,634 | 121,776 | 5:00 PM | 6,960 |
| Nostrand Av | 82,120 | 105,809 | 8:00 AM | 7,867 |
| West End | 81,874 | 106,985 | 7:00 AM | 7,850 |
| Pelham local | 80,699 | 115,703 | 7:00 AM | 6,528 |
| Sea Beach | 78,956 | 86,715 | 5:00 PM | 7,327 |
| Brighton express | 66,525 | 92,445 | 8:00 AM | 7,134 |
| Nassau St | 63,788 | 88,693 | 5:00 PM | 6,015 |
| 42 St Shuttle | 58,478 | 78,584 | 5:00 PM | 6,677 |
| Hillside Av | 57,653 | 80,236 | 7:00 AM | 5,526 |
| Hillside Av local | 55,670 | 77,366 | 5:00 PM | 4,801 |
| Myrtle Av | 47,961 | 60,373 | 8:00 AM | 4,215 |
| Flushing express | 41,287 | 46,639 | 5:00 PM | 7,089 |
| Lower Culver | 39,689 | 53,985 | 7:00 AM | 4,121 |
| Lower Culver local | 36,789 | 50,235 | 7:00 AM | 3,858 |
| Pelham express | 36,423 | 54,723 | 7:00 AM | 5,315 |
| Rockaway | 27,467 | 49,200 | 7:00 AM | 2,583 |
| Jamaica express | 26,954 | 36,916 | 8:00 AM | 4,076 |
| Dyre Av | 25,099 | 37,996 | 7:00 AM | 2,769 |
| White Plains Rd express | 20,600 | 30,617 | 7:00 AM | 4,609 |
| Far Rockaway branch | 16,535 | 34,093 | 7:00 AM | 1,570 |
| Lefferts branch | 16,087 | 24,484 | 7:00 AM | 1,668 |
| Concourse express | 14,746 | 24,774 | 7:00 AM | 3,207 |
| Franklin Av Shuttle | 13,210 | 17,611 | 8:00 AM | 1,166 |
| Rockaway Park branch | 3,201 | 6,265 | 7:00 AM | 297 |
| Culver express | 2,358 | 3,163 | 7:00 AM | 1,383 |
| Upper Culver express | 2,358 | 3,163 | 7:00 AM | 1,383 |
| Hillside Av express | 2,173 | 3,126 | 7:00 AM | 910 |
| Jerome Av express | 386 | 570 | 10:00 AM | 141 |

</details>

## Charts

### Riders by line

<details>
<summary>The chart</summary>

![Riders by line](by_line-riders.svg)

</details>
