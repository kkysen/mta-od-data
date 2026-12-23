# Ridership by line and route

Average weekday riders with fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Sep 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.

Produced by `mta-od-data ridership --by line --by route --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_line_and_route.md`.

## Table

<details open>
<summary>The table</summary>

| Line | Route | Sep 2025 | 2019 | Peak Hour | Riders in Peak Hour, Sep 2025 |
| --- | --- | ---: | ---: | --- | ---: |
| 4 Av | R | 149,082 | 184,468 | 8:00 AM | 15,624 |
| 4 Av | N | 96,892 | 110,397 | 7:00 AM | 8,402 |
| 4 Av | D | 78,776 | 101,640 | 8:00 AM | 6,905 |
| 4 Av | W | 1,880 | 2,288 | 7:00 AM | 1,034 |
| 4 Av express | N | 86,048 | 98,049 | 7:00 AM | 8,348 |
| 4 Av express | D | 66,417 | 85,983 | 8:00 AM | 6,905 |
| 4 Av local | R | 113,913 | 140,483 | 8:00 AM | 11,718 |
| 4 Av local | N | 12,370 | 14,019 | 5:00 AM | 2,041 |
| 4 Av local | D | 10,604 | 13,410 | 5:00 AM | 1,904 |
| 4 Av local | W | 1,224 | 1,443 | 7:00 AM | 557 |
| 42 St Shuttle | GS | 58,497 | 78,582 | 5:00 PM | 6,794 |
| 53 St | E | 274,090 | 355,389 | 5:00 PM | 28,905 |
| 53 St | M | 61,614 | 83,230 | 8:00 AM | 6,002 |
| 6 Av | F | 355,732 | 450,704 | 5:00 PM | 36,835 |
| 6 Av | FL | 350,734 | 444,269 | 5:00 PM | 34,187 |
| 6 Av | D | 189,519 | 258,001 | 5:00 PM | 18,218 |
| 6 Av | B | 159,073 | 207,954 | 5:00 PM | 18,559 |
| 6 Av | M | 122,724 | 166,455 | 5:00 PM | 12,702 |
| 6 Av | FX | 4,998 | 6,435 | 5:00 PM | 2,648 |
| 6 Av express | D | 141,893 | 193,494 | 8:00 AM | 13,855 |
| 6 Av express | B | 119,028 | 156,843 | 5:00 PM | 14,425 |
| 6 Av local | F | 245,081 | 313,579 | 5:00 PM | 25,635 |
| 6 Av local | FL | 241,850 | 309,371 | 5:00 PM | 23,588 |
| 6 Av local | M | 95,967 | 131,003 | 5:00 PM | 10,546 |
| 6 Av local | FX | 3,231 | 4,208 | 5:00 PM | 2,047 |
| 63 St | F | 201,755 | 257,808 | 5:00 PM | 19,257 |
| 63 St | FL | 200,511 | 256,200 | 5:00 PM | 18,772 |
| 63 St | Q | 108,744 | 142,193 | 8:00 AM | 11,300 |
| 63 St | N | 4,298 | 5,607 | 4:00 PM | 1,473 |
| 63 St | FX | 1,270 | 1,646 | 5:00 PM | 486 |
| 63 St | R | 485 | 631 | 7:00 AM | 485 |
| 8 Av | A | 356,320 | 490,630 | 5:00 PM | 39,383 |
| 8 Av | C | 205,443 | 265,552 | 6:00 PM | 17,423 |
| 8 Av | E | 189,057 | 247,303 | 5:00 PM | 19,924 |
| 8 Av | D | 89,952 | 133,877 | 8:00 AM | 7,444 |
| 8 Av | B | 79,936 | 103,875 | 5:00 PM | 10,199 |
| 8 Av express | A | 276,931 | 377,094 | 5:00 PM | 31,575 |
| 8 Av express | D | 89,952 | 133,877 | 8:00 AM | 7,444 |
| 8 Av local | E | 188,170 | 245,903 | 5:00 PM | 19,805 |
| 8 Av local | C | 171,910 | 219,909 | 6:00 PM | 15,266 |
| 8 Av local | B | 79,936 | 103,875 | 5:00 PM | 10,199 |
| 8 Av local | A | 23,121 | 30,394 | 11:00 PM | 10,777 |
| Astoria | N | 56,835 | 66,074 | 5:00 PM | 5,803 |
| Astoria | W | 48,064 | 56,585 | 8:00 AM | 5,807 |
| Brighton | Q | 162,874 | 213,966 | 8:00 AM | 14,377 |
| Brighton | B | 90,925 | 123,899 | 8:00 AM | 9,695 |
| Brighton express | B | 70,502 | 97,766 | 8:00 AM | 7,650 |
| Brighton local | Q | 115,714 | 152,843 | 8:00 AM | 10,535 |
| Broadway | R | 234,703 | 316,924 | 5:00 PM | 24,522 |
| Broadway | Q | 233,879 | 308,250 | 5:00 PM | 23,545 |
| Broadway | N | 208,672 | 258,738 | 5:00 PM | 20,116 |
| Broadway | W | 141,686 | 185,160 | 5:00 PM | 14,532 |
| Broadway express | Q | 228,100 | 300,688 | 5:00 PM | 23,545 |
| Broadway express | N | 114,021 | 140,167 | 4:00 PM | 12,637 |
| Broadway local | R | 151,785 | 207,261 | 5:00 PM | 15,864 |
| Broadway local | N | 121,724 | 149,940 | 5:00 PM | 10,992 |
| Broadway local | W | 115,943 | 153,759 | 5:00 PM | 11,720 |
| Broadway local | Q | 11,565 | 14,909 | 12:00 AM | 4,052 |
| Broadway-7 Av | 1 | 528,096 | 698,507 | 5:00 PM | 53,614 |
| Broadway-7 Av | 2 | 245,063 | 338,230 | 5:00 PM | 23,997 |
| Broadway-7 Av | 3 | 189,218 | 260,782 | 8:00 AM | 20,837 |
| Broadway-7 Av express | 2 | 216,344 | 298,727 | 5:00 PM | 21,360 |
| Broadway-7 Av express | 3 | 167,447 | 230,229 | 8:00 AM | 18,610 |
| Broadway-7 Av local | 1 | 393,019 | 519,728 | 5:00 PM | 38,920 |
| Broadway-7 Av local | 2 | 6,990 | 9,593 | 1:00 AM | 2,092 |
| Canarsie | L | 400,272 | 452,471 | 5:00 PM | 37,955 |
| Concourse | D | 83,361 | 132,949 | 3:00 PM | 6,735 |
| Concourse | B | 37,808 | 57,644 | 7:00 AM | 5,748 |
| Concourse express | D | 15,400 | 25,852 | 8:00 AM | 3,308 |
| Concourse express | B | 31 | 57 | 9:00 AM | 31 |
| Concourse local | D | 75,846 | 120,237 | 3:00 PM | 6,717 |
| Concourse local | B | 37,807 | 57,641 | 7:00 AM | 5,748 |
| Crosstown | G | 140,767 | 163,212 | 5:00 PM | 12,947 |
| Culver | F | 120,679 | 155,567 | 8:00 AM | 12,745 |
| Culver | FL | 118,042 | 152,035 | 8:00 AM | 12,745 |
| Culver | G | 48,439 | 57,307 | 8:00 AM | 4,213 |
| Culver | FX | 2,910 | 3,894 | 7:00 AM | 1,759 |
| Culver express | F | 2,654 | 3,558 | 7:00 AM | 1,560 |
| Culver express | FX | 2,654 | 3,558 | 7:00 AM | 1,560 |
| Culver local | F | 116,647 | 150,346 | 8:00 AM | 12,478 |
| Culver local | FL | 114,974 | 148,076 | 8:00 AM | 12,478 |
| Culver local | G | 39,548 | 46,975 | 8:00 AM | 3,579 |
| Culver local | FX | 1,688 | 2,291 | 7:00 AM | 1,056 |
| Dyre Av | 5 | 26,911 | 40,735 | 7:00 AM | 3,101 |
| Eastern Pkwy | 3 | 99,918 | 137,257 | 8:00 AM | 10,305 |
| Eastern Pkwy | 2 | 92,164 | 120,368 | 8:00 AM | 9,512 |
| Eastern Pkwy | 4 | 83,688 | 113,706 | 7:00 AM | 7,596 |
| Eastern Pkwy | 5 | 78,879 | 104,106 | 8:00 AM | 8,549 |
| Eastern Pkwy express | 4 | 80,541 | 109,464 | 7:00 AM | 7,565 |
| Eastern Pkwy express | 5 | 73,701 | 97,343 | 8:00 AM | 8,432 |
| Eastern Pkwy local | 3 | 74,096 | 101,159 | 8:00 AM | 7,128 |
| Eastern Pkwy local | 2 | 69,334 | 89,870 | 8:00 AM | 6,555 |
| Eastern Pkwy local | 4 | 7,481 | 10,188 | 5:00 AM | 2,011 |
| Eastern Pkwy local | 5 | 192 | 274 | 5:00 AM | 174 |
| Far Rockaway branch | A | 17,237 | 35,445 | 7:00 AM | 1,689 |
| Flushing | 7 | 515,971 | 591,518 | 5:00 PM | 57,225 |
| Flushing | 7L | 420,140 | 481,726 | 5:00 PM | 37,610 |
| Flushing | 7X | 99,155 | 113,677 | 5:00 PM | 19,615 |
| Flushing express | 7 | 39,522 | 44,942 | 5:00 PM | 6,721 |
| Flushing express | 7X | 39,522 | 44,942 | 5:00 PM | 6,721 |
| Flushing local | 7 | 236,914 | 262,567 | 7:00 AM | 17,286 |
| Flushing local | 7L | 236,914 | 262,567 | 7:00 AM | 17,286 |
| Franklin Av Shuttle | FS | 14,357 | 19,122 | 8:00 AM | 1,249 |
| Fulton St | A | 180,158 | 253,113 | 5:00 PM | 16,459 |
| Fulton St | C | 96,909 | 126,530 | 5:00 PM | 8,851 |
| Fulton St express | A | 142,477 | 202,609 | 5:00 PM | 14,325 |
| Fulton St local | C | 83,430 | 109,862 | 5:00 PM | 7,575 |
| Fulton St local | A | 15,023 | 20,733 | 11:00 PM | 3,880 |
| Hillside Av | F | 58,163 | 80,746 | 5:00 PM | 5,027 |
| Hillside Av | FL | 57,789 | 80,246 | 7:00 AM | 4,990 |
| Hillside Av | E | 2,493 | 3,584 | 7:00 AM | 982 |
| Hillside Av | FX | 373 | 500 | 8:00 AM | 153 |
| Hillside Av express | E | 2,322 | 3,345 | 7:00 AM | 982 |
| Hillside Av local | F | 58,163 | 80,746 | 5:00 PM | 5,027 |
| Hillside Av local | FL | 57,789 | 80,246 | 7:00 AM | 4,990 |
| Hillside Av local | FX | 373 | 500 | 8:00 AM | 153 |
| Hillside Av local | E | 171 | 239 | 8:00 PM | 171 |
| Jamaica | J | 136,373 | 184,207 | 4:00 PM | 10,720 |
| Jamaica | M | 58,532 | 78,240 | 8:00 AM | 6,116 |
| Jamaica | Z | 9,575 | 12,950 | 5:00 PM | 3,509 |
| Jamaica express | J | 24,362 | 33,335 | 9:00 AM | 3,210 |
| Jamaica express | Z | 4,271 | 5,842 | 8:00 AM | 1,981 |
| Jamaica local | J | 69,670 | 94,331 | 4:00 PM | 5,343 |
| Jamaica local | M | 51,301 | 68,062 | 8:00 AM | 5,326 |
| Jamaica local | Z | 4,557 | 6,250 | 8:00 AM | 1,628 |
| Jerome Av | 4 | 168,401 | 238,745 | 7:00 AM | 13,837 |
| Lefferts branch | A | 17,210 | 26,170 | 7:00 AM | 1,832 |
| Lenox Av | 2 | 99,720 | 146,607 | 8:00 AM | 8,744 |
| Lenox Av | 3 | 33,512 | 49,336 | 8:00 AM | 3,216 |
| Lexington Av | 6 | 499,995 | 653,289 | 8:00 AM | 48,755 |
| Lexington Av | 6L | 376,541 | 489,768 | 8:00 AM | 33,524 |
| Lexington Av | 4 | 353,299 | 481,777 | 5:00 PM | 33,090 |
| Lexington Av | 5 | 253,975 | 347,008 | 8:00 AM | 28,398 |
| Lexington Av | 6X | 124,072 | 164,311 | 8:00 AM | 15,232 |
| Lexington Av express | 4 | 293,268 | 394,448 | 5:00 PM | 27,308 |
| Lexington Av express | 5 | 218,126 | 294,199 | 8:00 AM | 24,374 |
| Lexington Av local | 6 | 499,995 | 653,289 | 8:00 AM | 48,755 |
| Lexington Av local | 6L | 376,541 | 489,768 | 8:00 AM | 33,524 |
| Lexington Av local | 6X | 124,072 | 164,311 | 8:00 AM | 15,232 |
| Lexington Av local | 4 | 7,118 | 9,496 | 5:00 AM | 1,465 |
| Lower Culver | F | 42,279 | 57,396 | 7:00 AM | 4,515 |
| Lower Culver | FL | 40,540 | 55,040 | 8:00 AM | 4,193 |
| Lower Culver | FX | 1,739 | 2,356 | 7:00 AM | 1,091 |
| Lower Culver local | F | 39,161 | 53,371 | 7:00 AM | 4,219 |
| Lower Culver local | FL | 37,473 | 51,080 | 8:00 AM | 3,926 |
| Lower Culver local | FX | 1,688 | 2,291 | 7:00 AM | 1,056 |
| Manhattan Bridge | Q | 109,115 | 142,458 | 8:00 AM | 11,347 |
| Manhattan Bridge | N | 72,611 | 85,733 | 5:00 PM | 7,445 |
| Manhattan Bridge | D | 61,144 | 78,386 | 5:00 PM | 5,545 |
| Manhattan Bridge | B | 58,259 | 77,253 | 5:00 PM | 6,399 |
| Myrtle Av | M | 50,109 | 63,000 | 8:00 AM | 4,526 |
| Nassau St | J | 61,706 | 85,686 | 4:00 PM | 4,605 |
| Nassau St | Z | 4,822 | 6,806 | 8:00 AM | 2,582 |
| Nostrand Av | 5 | 46,286 | 59,711 | 7:00 AM | 5,327 |
| Nostrand Av | 2 | 42,061 | 54,110 | 8:00 AM | 3,654 |
| Pelham | 6 | 132,255 | 192,126 | 7:00 AM | 14,531 |
| Pelham | 6L | 94,308 | 134,866 | 7:00 AM | 8,246 |
| Pelham | 6X | 42,000 | 63,048 | 7:00 AM | 6,286 |
| Pelham express | 6 | 36,922 | 55,552 | 7:00 AM | 5,532 |
| Pelham express | 6X | 36,922 | 55,552 | 7:00 AM | 5,532 |
| Pelham local | 6 | 84,106 | 120,448 | 7:00 AM | 7,296 |
| Pelham local | 6L | 84,106 | 120,448 | 7:00 AM | 7,296 |
| Queens Blvd | E | 245,673 | 304,162 | 5:00 PM | 22,359 |
| Queens Blvd | F | 196,687 | 253,123 | 5:00 PM | 18,294 |
| Queens Blvd | FL | 195,631 | 251,769 | 5:00 PM | 18,011 |
| Queens Blvd | R | 86,061 | 114,996 | 5:00 PM | 8,847 |
| Queens Blvd | M | 83,175 | 111,723 | 8:00 AM | 8,230 |
| Queens Blvd | FX | 1,056 | 1,354 | 8:00 AM | 460 |
| Queens Blvd east | E | 110,715 | 140,068 | 7:00 AM | 9,870 |
| Queens Blvd east | F | 85,651 | 118,043 | 8:00 AM | 8,034 |
| Queens Blvd east | FL | 85,065 | 117,258 | 8:00 AM | 7,785 |
| Queens Blvd east | FX | 586 | 785 | 8:00 AM | 249 |
| Queens Blvd express | E | 218,437 | 269,919 | 5:00 PM | 21,677 |
| Queens Blvd express | F | 83,699 | 113,409 | 5:00 PM | 8,286 |
| Queens Blvd express | FL | 83,155 | 112,697 | 5:00 PM | 8,103 |
| Queens Blvd express | FX | 544 | 712 | 8:00 AM | 248 |
| Queens Blvd local | F | 98,563 | 134,473 | 8:00 AM | 8,261 |
| Queens Blvd local | FL | 97,956 | 133,659 | 8:00 AM | 8,000 |
| Queens Blvd local | R | 86,061 | 114,996 | 5:00 PM | 8,847 |
| Queens Blvd local | M | 83,175 | 111,723 | 8:00 AM | 8,230 |
| Queens Blvd local | E | 33,985 | 42,255 | 10:00 PM | 4,936 |
| Queens Blvd local | FX | 607 | 814 | 8:00 AM | 262 |
| Queens Blvd west | E | 224,024 | 276,022 | 5:00 PM | 20,641 |
| Queens Blvd west | F | 98,812 | 132,810 | 5:00 PM | 8,286 |
| Queens Blvd west | FL | 98,268 | 132,098 | 5:00 PM | 8,103 |
| Queens Blvd west | R | 86,061 | 114,996 | 5:00 PM | 8,847 |
| Queens Blvd west | M | 83,175 | 111,723 | 8:00 AM | 8,230 |
| Queens Blvd west | FX | 544 | 712 | 8:00 AM | 248 |
| Queens Blvd west express | E | 208,845 | 257,309 | 5:00 PM | 20,641 |
| Queens Blvd west express | F | 83,699 | 113,409 | 5:00 PM | 8,286 |
| Queens Blvd west express | FL | 83,155 | 112,697 | 5:00 PM | 8,103 |
| Queens Blvd west express | FX | 544 | 712 | 8:00 AM | 248 |
| Queens Blvd west local | R | 86,061 | 114,996 | 5:00 PM | 8,847 |
| Queens Blvd west local | M | 83,175 | 111,723 | 8:00 AM | 8,230 |
| Queens Blvd west local | E | 15,262 | 18,829 | 10:00 PM | 3,945 |
| Queens Blvd west local | F | 15,136 | 19,433 | 10:00 PM | 4,658 |
| Queens Blvd west local | FL | 15,136 | 19,433 | 10:00 PM | 4,658 |
| Rockaway | A | 29,252 | 52,113 | 7:00 AM | 2,611 |
| Rockaway | H | 3,264 | 6,450 | 4:00 PM | 285 |
| Rockaway Park branch | H | 3,264 | 6,450 | 4:00 PM | 285 |
| Rockaway Park branch | A | 448 | 885 | 7:00 AM | 154 |
| SAS Phase 1 | Q | 148,370 | 192,613 | 8:00 AM | 15,606 |
| SAS Phase 1 | N | 5,919 | 7,682 | 4:00 PM | 2,733 |
| SAS Phase 1 | R | 823 | 1,055 | 7:00 AM | 823 |
| Sea Beach | N | 81,970 | 89,933 | 7:00 AM | 7,588 |
| Sea Beach | W | 530 | 571 | 7:00 AM | 291 |
| Upper Culver | F | 109,474 | 140,420 | 8:00 AM | 11,790 |
| Upper Culver | FL | 107,091 | 137,223 | 8:00 AM | 11,790 |
| Upper Culver | G | 39,548 | 46,975 | 8:00 AM | 3,579 |
| Upper Culver | FX | 2,654 | 3,558 | 7:00 AM | 1,560 |
| Upper Culver express | F | 2,654 | 3,558 | 7:00 AM | 1,560 |
| Upper Culver express | FX | 2,654 | 3,558 | 7:00 AM | 1,560 |
| Upper Culver local | F | 107,091 | 137,223 | 8:00 AM | 11,790 |
| Upper Culver local | FL | 107,091 | 137,223 | 8:00 AM | 11,790 |
| Upper Culver local | G | 39,548 | 46,975 | 8:00 AM | 3,579 |
| West End | D | 85,243 | 111,289 | 7:00 AM | 8,613 |
| West End | W | 72 | 92 | 10:00 AM | 50 |
| West End | R | 37 | 46 | 9:00 AM | 37 |
| White Plains Rd | 2 | 103,971 | 158,848 | 7:00 AM | 9,844 |
| White Plains Rd | 5 | 82,182 | 119,451 | 7:00 AM | 9,880 |
| White Plains Rd express | 5 | 22,232 | 33,055 | 7:00 AM | 5,075 |
| White Plains Rd local | 2 | 78,523 | 118,624 | 7:00 AM | 7,161 |
| White Plains Rd local | 5 | 34,899 | 49,771 | 3:00 PM | 4,919 |

</details>

## Charts

### Riders by line and route

<details>
<summary>The chart</summary>

![Riders by line and route](by_line_and_route-riders.svg)

</details>
