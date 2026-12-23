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
| Lexington Av | 938,432 | 1,254,235 | 5:00 PM | 102,219 |
| 8 Av | 826,872 | 1,114,131 | 5:00 PM | 86,732 |
| Broadway-7 Av | 818,519 | 1,106,440 | 5:00 PM | 94,619 |
| Broadway | 786,148 | 1,027,801 | 5:00 PM | 81,279 |
| 6 Av | 762,296 | 1,000,220 | 5:00 PM | 84,642 |
| Queens Blvd | 503,272 | 642,448 | 5:00 PM | 53,864 |
| Lexington Av local | 489,773 | 640,615 | 5:00 PM | 46,156 |
| Flushing | 489,423 | 562,883 | 5:00 PM | 54,194 |
| Lexington Av express | 483,267 | 651,679 | 5:00 PM | 47,663 |
| Queens Blvd west | 444,158 | 571,420 | 5:00 PM | 44,370 |
| 8 Av local | 434,825 | 563,414 | 5:00 PM | 41,266 |
| Broadway local | 402,044 | 527,815 | 5:00 PM | 38,789 |
| Broadway-7 Av local | 396,145 | 525,275 | 5:00 PM | 38,145 |
| Canarsie | 382,440 | 432,670 | 5:00 PM | 36,030 |
| Broadway-7 Av express | 372,209 | 513,475 | 5:00 PM | 37,653 |
| 8 Av express | 354,031 | 493,108 | 5:00 PM | 35,436 |
| 53 St | 342,103 | 447,736 | 5:00 PM | 34,778 |
| 6 Av local | 339,241 | 443,585 | 5:00 PM | 35,388 |
| Broadway express | 333,738 | 431,011 | 5:00 PM | 35,134 |
| Queens Blvd express | 297,177 | 376,846 | 5:00 PM | 29,641 |
| Eastern Pkwy | 296,896 | 397,513 | 8:00 AM | 32,911 |
| Manhattan Bridge | 290,821 | 371,152 | 5:00 PM | 28,665 |
| Queens Blvd west express | 287,786 | 364,509 | 5:00 PM | 28,613 |
| Queens Blvd local | 283,823 | 378,734 | 8:00 AM | 23,481 |
| 4 Av | 280,714 | 342,051 | 8:00 AM | 28,969 |
| 63 St | 272,268 | 352,483 | 5:00 PM | 27,452 |
| 6 Av express | 259,297 | 348,703 | 5:00 PM | 27,474 |
| Fulton St | 250,964 | 343,637 | 5:00 PM | 24,162 |
| Brighton | 226,744 | 303,148 | 8:00 AM | 22,411 |
| Flushing local | 220,723 | 246,101 | 4:00 PM | 16,284 |
| Queens Blvd west local | 196,134 | 260,210 | 5:00 PM | 15,758 |
| Jamaica | 188,547 | 254,017 | 8:00 AM | 17,834 |
| Queens Blvd east | 184,205 | 242,243 | 5:00 PM | 16,313 |
| White Plains Rd | 163,884 | 244,806 | 7:00 AM | 17,773 |
| Jerome Av | 156,116 | 222,210 | 4:00 PM | 12,793 |
| Culver | 155,571 | 196,304 | 8:00 AM | 15,683 |
| SAS Phase 1 | 148,087 | 192,597 | 8:00 AM | 15,164 |
| Eastern Pkwy express | 147,225 | 197,722 | 8:00 AM | 14,475 |
| 4 Av express | 146,795 | 177,502 | 8:00 AM | 14,215 |
| Culver local | 146,529 | 185,404 | 8:00 AM | 14,854 |
| Eastern Pkwy local | 144,034 | 192,331 | 8:00 AM | 12,640 |
| Upper Culver | 140,939 | 177,448 | 8:00 AM | 14,179 |
| Upper Culver local | 138,878 | 174,674 | 8:00 AM | 14,179 |
| Fulton St express | 136,091 | 193,600 | 5:00 PM | 13,665 |
| 4 Av local | 134,168 | 164,689 | 5:00 PM | 11,233 |
| Crosstown | 132,650 | 154,012 | 5:00 PM | 12,294 |
| Lenox Av | 128,537 | 189,128 | 8:00 AM | 11,340 |
| Pelham | 126,272 | 183,651 | 7:00 AM | 13,393 |
| Jamaica local | 113,656 | 152,584 | 8:00 AM | 10,982 |
| Concourse | 112,853 | 178,577 | 4:00 PM | 9,831 |
| Brighton local | 108,207 | 143,395 | 8:00 AM | 9,755 |
| White Plains Rd local | 107,434 | 159,628 | 3:00 PM | 9,495 |
| Concourse local | 106,524 | 167,786 | 3:00 PM | 8,318 |
| Astoria | 101,023 | 118,222 | 8:00 AM | 10,039 |
| Fulton St local | 91,609 | 121,744 | 5:00 PM | 6,956 |
| Nostrand Av | 82,120 | 105,809 | 8:00 AM | 7,863 |
| West End | 81,862 | 106,971 | 7:00 AM | 7,848 |
| Pelham local | 80,699 | 115,703 | 7:00 AM | 6,528 |
| Sea Beach | 78,983 | 86,746 | 5:00 PM | 7,333 |
| Brighton express | 66,348 | 92,194 | 8:00 AM | 7,113 |
| Nassau St | 63,785 | 88,691 | 5:00 PM | 6,013 |
| 42 St Shuttle | 58,396 | 78,487 | 5:00 PM | 6,651 |
| Hillside Av | 57,653 | 80,236 | 7:00 AM | 5,526 |
| Hillside Av local | 55,670 | 77,365 | 5:00 PM | 4,804 |
| Myrtle Av | 47,952 | 60,363 | 8:00 AM | 4,215 |
| Lower Culver | 39,684 | 53,978 | 7:00 AM | 4,120 |
| Lower Culver local | 36,784 | 50,229 | 7:00 AM | 3,858 |
| Pelham express | 36,423 | 54,723 | 7:00 AM | 5,315 |
| Flushing express | 35,267 | 40,507 | 5:00 PM | 5,895 |
| Rockaway | 27,467 | 49,200 | 7:00 AM | 2,583 |
| Jamaica express | 26,949 | 36,908 | 8:00 AM | 4,075 |
| Dyre Av | 25,099 | 37,996 | 7:00 AM | 2,769 |
| White Plains Rd express | 20,596 | 30,611 | 7:00 AM | 4,609 |
| Far Rockaway branch | 16,535 | 34,093 | 7:00 AM | 1,570 |
| Lefferts branch | 16,087 | 24,484 | 7:00 AM | 1,668 |
| Concourse express | 14,752 | 24,784 | 7:00 AM | 3,207 |
| Franklin Av Shuttle | 13,252 | 17,672 | 8:00 AM | 1,170 |
| Rockaway Park branch | 3,201 | 6,265 | 7:00 AM | 297 |
| Culver express | 2,357 | 3,162 | 7:00 AM | 1,384 |
| Upper Culver express | 2,357 | 3,162 | 7:00 AM | 1,384 |
| Hillside Av express | 2,173 | 3,127 | 7:00 AM | 910 |

</details>

## Charts

### Riders by line

<details>
<summary>The chart</summary>

![Riders by line](by_line-riders.svg)

</details>
