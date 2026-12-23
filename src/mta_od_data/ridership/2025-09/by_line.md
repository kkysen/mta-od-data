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
| Lexington Av | 982,465 | 1,312,023 | 5:00 PM | 108,351 |
| 8 Av | 861,550 | 1,159,218 | 5:00 PM | 92,002 |
| Broadway-7 Av | 838,360 | 1,131,743 | 5:00 PM | 97,915 |
| Broadway | 794,120 | 1,036,511 | 5:00 PM | 82,597 |
| 6 Av | 764,944 | 1,001,442 | 5:00 PM | 85,973 |
| Queens Blvd | 527,034 | 671,264 | 5:00 PM | 56,377 |
| Flushing | 525,364 | 602,892 | 5:00 PM | 51,204 |
| Lexington Av express | 511,535 | 688,825 | 5:00 PM | 51,142 |
| Lexington Av local | 507,090 | 662,710 | 8:00 AM | 48,768 |
| 8 Av local | 459,946 | 595,868 | 5:00 PM | 43,351 |
| Queens Blvd west | 454,100 | 584,591 | 5:00 PM | 44,678 |
| Canarsie | 400,158 | 452,340 | 5:00 PM | 37,954 |
| Broadway-7 Av local | 400,143 | 529,498 | 5:00 PM | 38,942 |
| Broadway local | 398,267 | 522,265 | 5:00 PM | 38,518 |
| Broadway-7 Av express | 383,997 | 529,258 | 5:00 PM | 39,168 |
| 8 Av express | 362,314 | 503,911 | 5:00 PM | 37,836 |
| Broadway express | 340,785 | 439,122 | 5:00 PM | 36,117 |
| 6 Av local | 339,045 | 442,023 | 5:00 PM | 35,798 |
| 53 St | 334,907 | 437,535 | 5:00 PM | 34,169 |
| Eastern Pkwy | 311,387 | 416,384 | 8:00 AM | 35,564 |
| 63 St | 302,713 | 390,824 | 5:00 PM | 31,484 |
| Manhattan Bridge | 301,074 | 383,762 | 5:00 PM | 29,789 |
| Queens Blvd express | 299,575 | 379,866 | 5:00 PM | 29,947 |
| Queens Blvd local | 292,226 | 389,972 | 7:00 AM | 24,642 |
| Queens Blvd west express | 290,008 | 367,291 | 5:00 PM | 28,911 |
| 4 Av | 289,409 | 352,331 | 8:00 AM | 30,757 |
| Flushing local | 269,886 | 300,961 | 5:00 PM | 22,037 |
| Fulton St | 266,016 | 363,777 | 5:00 PM | 25,315 |
| 6 Av express | 260,792 | 350,182 | 5:00 PM | 28,117 |
| Brighton | 240,317 | 320,557 | 8:00 AM | 24,118 |
| Queens Blvd west local | 199,401 | 264,672 | 8:00 AM | 16,373 |
| Jamaica | 197,008 | 264,958 | 8:00 AM | 19,045 |
| Queens Blvd east | 192,702 | 253,113 | 7:00 AM | 17,201 |
| White Plains Rd | 172,614 | 257,575 | 7:00 AM | 19,724 |
| Jerome Av | 168,474 | 238,857 | 7:00 AM | 13,842 |
| Jerome Av local | 168,465 | 238,843 | 7:00 AM | 13,842 |
| Culver | 163,798 | 206,513 | 8:00 AM | 16,962 |
| SAS Phase 1 | 155,806 | 202,185 | 8:00 AM | 16,612 |
| Eastern Pkwy express | 154,633 | 207,253 | 8:00 AM | 15,700 |
| Culver local | 154,174 | 194,906 | 8:00 AM | 16,061 |
| 4 Av express | 151,252 | 182,686 | 8:00 AM | 15,140 |
| Eastern Pkwy local | 149,666 | 199,527 | 8:00 AM | 13,600 |
| Upper Culver | 148,288 | 186,536 | 8:00 AM | 15,373 |
| Upper Culver local | 145,995 | 183,452 | 8:00 AM | 15,373 |
| Fulton St express | 142,498 | 202,638 | 5:00 PM | 14,327 |
| Crosstown | 140,786 | 163,233 | 5:00 PM | 12,947 |
| 4 Av local | 137,443 | 168,581 | 8:00 AM | 11,727 |
| Lenox Av | 132,396 | 194,628 | 8:00 AM | 11,961 |
| Pelham | 132,255 | 192,126 | 7:00 AM | 14,531 |
| White Plains Rd local | 127,321 | 191,398 | 7:00 AM | 11,825 |
| Concourse | 120,009 | 188,691 | 7:00 AM | 10,656 |
| Jamaica local | 118,868 | 159,458 | 8:00 AM | 11,742 |
| Brighton local | 115,635 | 152,718 | 8:00 AM | 10,523 |
| Concourse local | 113,470 | 177,543 | 7:00 AM | 9,029 |
| Astoria | 104,899 | 122,659 | 8:00 AM | 10,818 |
| Fulton St local | 98,479 | 130,630 | 5:00 PM | 7,579 |
| Nostrand Av | 86,753 | 111,669 | 8:00 AM | 8,411 |
| West End | 85,321 | 111,388 | 7:00 AM | 8,613 |
| Pelham local | 84,106 | 120,448 | 7:00 AM | 7,296 |
| Sea Beach | 82,472 | 90,472 | 7:00 AM | 7,880 |
| Brighton express | 70,681 | 98,018 | 8:00 AM | 7,681 |
| Nassau St | 66,530 | 92,495 | 5:00 PM | 6,292 |
| Hillside Av | 60,434 | 84,031 | 7:00 AM | 5,973 |
| 42 St Shuttle | 58,583 | 78,683 | 5:00 PM | 6,823 |
| Hillside Av local | 58,334 | 80,985 | 5:00 PM | 5,024 |
| Myrtle Av | 50,117 | 63,010 | 8:00 AM | 4,526 |
| Flushing express | 45,814 | 51,344 | 5:00 PM | 7,993 |
| Lower Culver | 42,284 | 57,402 | 7:00 AM | 4,515 |
| Lower Culver local | 39,166 | 53,376 | 7:00 AM | 4,219 |
| Pelham express | 36,922 | 55,552 | 7:00 AM | 5,532 |
| Rockaway | 29,331 | 52,320 | 5:00 PM | 2,808 |
| Jamaica express | 28,640 | 39,185 | 8:00 AM | 4,434 |
| Dyre Av | 26,911 | 40,735 | 7:00 AM | 3,101 |
| White Plains Rd express | 22,236 | 33,061 | 7:00 AM | 5,075 |
| Far Rockaway branch | 17,237 | 35,445 | 7:00 AM | 1,689 |
| Lefferts branch | 17,210 | 26,170 | 7:00 AM | 1,832 |
| Concourse express | 15,423 | 25,897 | 8:00 AM | 3,307 |
| Franklin Av Shuttle | 14,308 | 19,052 | 8:00 AM | 1,244 |
| Rockaway Park branch | 3,712 | 7,336 | 5:00 PM | 337 |
| Culver express | 2,654 | 3,558 | 7:00 AM | 1,559 |
| Upper Culver express | 2,654 | 3,558 | 7:00 AM | 1,559 |
| Hillside Av express | 2,322 | 3,344 | 7:00 AM | 982 |
| Jerome Av express | 406 | 600 | 10:00 AM | 144 |

</details>

## Charts

### Riders by line

<details>
<summary>The chart</summary>

![Riders by line](by_line-riders.svg)

</details>
