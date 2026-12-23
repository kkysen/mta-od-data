# Ridership by line

Average weekday riders with fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Sep 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.

Produced by `mta-od-data ridership --by line --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_line.md`.

## Table

<details open>
<summary>The table</summary>

| Line | Sep 2025 | 2019 | Peak Hour | Riders in Peak Hour, Sep 2025 |
| --- | ---: | ---: | --- | ---: |
| Lexington Av | 982,088 | 1,311,531 | 5:00 PM | 108,364 |
| 8 Av | 861,550 | 1,159,275 | 5:00 PM | 91,985 |
| Broadway-7 Av | 837,959 | 1,131,176 | 5:00 PM | 97,884 |
| Broadway | 796,050 | 1,039,044 | 5:00 PM | 82,715 |
| 6 Av | 767,017 | 1,004,065 | 5:00 PM | 86,313 |
| Queens Blvd | 527,151 | 671,394 | 5:00 PM | 56,418 |
| Flushing | 515,971 | 591,518 | 5:00 PM | 57,225 |
| Lexington Av express | 511,362 | 688,608 | 5:00 PM | 51,175 |
| Lexington Av local | 506,844 | 662,383 | 8:00 AM | 48,755 |
| 8 Av local | 459,889 | 595,817 | 5:00 PM | 43,364 |
| Queens Blvd west | 454,146 | 584,645 | 5:00 PM | 44,692 |
| Canarsie | 400,272 | 452,471 | 5:00 PM | 37,955 |
| Broadway-7 Av local | 399,908 | 529,181 | 5:00 PM | 38,920 |
| Broadway local | 398,584 | 522,722 | 5:00 PM | 38,576 |
| Broadway-7 Av express | 383,769 | 528,923 | 5:00 PM | 39,168 |
| 8 Av express | 362,331 | 503,970 | 5:00 PM | 37,808 |
| Broadway express | 342,120 | 440,855 | 5:00 PM | 36,174 |
| 6 Av local | 340,919 | 444,407 | 5:00 PM | 36,182 |
| 53 St | 335,251 | 437,982 | 5:00 PM | 34,180 |
| Eastern Pkwy | 311,349 | 416,328 | 8:00 AM | 35,531 |
| 63 St | 302,672 | 390,748 | 5:00 PM | 31,130 |
| Manhattan Bridge | 301,129 | 383,829 | 5:00 PM | 29,749 |
| Queens Blvd express | 299,623 | 379,926 | 5:00 PM | 29,964 |
| Queens Blvd local | 292,220 | 389,961 | 7:00 AM | 24,639 |
| Queens Blvd west express | 290,056 | 367,351 | 5:00 PM | 28,927 |
| 4 Av | 289,631 | 352,604 | 8:00 AM | 30,787 |
| Fulton St | 265,946 | 363,689 | 5:00 PM | 25,309 |
| 6 Av express | 260,921 | 350,337 | 5:00 PM | 28,101 |
| Brighton | 239,519 | 319,552 | 8:00 AM | 24,072 |
| Flushing local | 236,914 | 262,567 | 7:00 AM | 17,286 |
| Queens Blvd west local | 199,405 | 264,675 | 8:00 AM | 16,373 |
| Jamaica | 196,938 | 264,867 | 8:00 AM | 19,011 |
| Queens Blvd east | 192,707 | 253,118 | 7:00 AM | 17,200 |
| White Plains Rd | 172,612 | 257,573 | 7:00 AM | 19,724 |
| Jerome Av | 168,401 | 238,745 | 7:00 AM | 13,837 |
| Culver | 163,792 | 206,501 | 8:00 AM | 16,958 |
| SAS Phase 1 | 155,060 | 201,274 | 8:00 AM | 16,572 |
| Culver local | 154,170 | 194,896 | 8:00 AM | 16,057 |
| Eastern Pkwy express | 154,157 | 206,681 | 8:00 AM | 15,596 |
| 4 Av express | 151,417 | 182,873 | 8:00 AM | 15,164 |
| Eastern Pkwy local | 150,009 | 199,931 | 8:00 AM | 13,683 |
| Upper Culver | 148,284 | 186,527 | 8:00 AM | 15,369 |
| Upper Culver local | 145,990 | 183,443 | 8:00 AM | 15,369 |
| Fulton St express | 142,477 | 202,609 | 5:00 PM | 14,325 |
| Crosstown | 140,767 | 163,212 | 5:00 PM | 12,947 |
| 4 Av local | 137,435 | 168,568 | 8:00 AM | 11,718 |
| Lenox Av | 132,396 | 194,627 | 8:00 AM | 11,960 |
| Pelham | 132,255 | 192,126 | 7:00 AM | 14,531 |
| Concourse | 120,021 | 188,705 | 7:00 AM | 10,657 |
| Jamaica local | 118,795 | 159,360 | 8:00 AM | 11,709 |
| Brighton local | 115,714 | 152,843 | 8:00 AM | 10,535 |
| Concourse local | 113,477 | 177,550 | 7:00 AM | 9,029 |
| White Plains Rd local | 113,116 | 167,866 | 3:00 PM | 10,231 |
| Astoria | 104,899 | 122,659 | 8:00 AM | 10,818 |
| Fulton St local | 98,452 | 130,593 | 5:00 PM | 7,575 |
| Nostrand Av | 86,753 | 111,669 | 8:00 AM | 8,405 |
| West End | 85,312 | 111,377 | 7:00 AM | 8,613 |
| Pelham local | 84,106 | 120,448 | 7:00 AM | 7,296 |
| Sea Beach | 82,499 | 90,504 | 7:00 AM | 7,879 |
| Brighton express | 70,502 | 97,766 | 8:00 AM | 7,650 |
| Nassau St | 66,528 | 92,492 | 5:00 PM | 6,291 |
| Hillside Av | 60,434 | 84,031 | 7:00 AM | 5,973 |
| 42 St Shuttle | 58,497 | 78,582 | 5:00 PM | 6,794 |
| Hillside Av local | 58,334 | 80,985 | 5:00 PM | 5,027 |
| Myrtle Av | 50,109 | 63,000 | 8:00 AM | 4,526 |
| Lower Culver | 42,279 | 57,396 | 7:00 AM | 4,515 |
| Flushing express | 39,522 | 44,942 | 5:00 PM | 6,721 |
| Lower Culver local | 39,161 | 53,371 | 7:00 AM | 4,219 |
| Pelham express | 36,922 | 55,552 | 7:00 AM | 5,532 |
| Rockaway | 29,331 | 52,320 | 5:00 PM | 2,808 |
| Jamaica express | 28,633 | 39,176 | 8:00 AM | 4,432 |
| Dyre Av | 26,911 | 40,735 | 7:00 AM | 3,101 |
| White Plains Rd express | 22,232 | 33,055 | 7:00 AM | 5,075 |
| Far Rockaway branch | 17,237 | 35,445 | 7:00 AM | 1,689 |
| Lefferts branch | 17,210 | 26,170 | 7:00 AM | 1,832 |
| Concourse express | 15,431 | 25,909 | 8:00 AM | 3,308 |
| Franklin Av Shuttle | 14,357 | 19,122 | 8:00 AM | 1,249 |
| Rockaway Park branch | 3,712 | 7,336 | 5:00 PM | 337 |
| Culver express | 2,654 | 3,558 | 7:00 AM | 1,560 |
| Upper Culver express | 2,654 | 3,558 | 7:00 AM | 1,560 |
| Hillside Av express | 2,322 | 3,345 | 7:00 AM | 982 |

</details>

## Charts

### Riders by line

<details>
<summary>The chart</summary>

![Riders by line](by_line-riders.svg)

</details>
