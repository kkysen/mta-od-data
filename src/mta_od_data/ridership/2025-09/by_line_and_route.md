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
| 4 Av | R | 149,023 | 184,378 | 8:00 AM | 15,617 |
| 4 Av | N | 96,644 | 110,100 | 7:00 AM | 8,382 |
| 4 Av | D | 78,767 | 101,645 | 8:00 AM | 6,944 |
| 4 Av | W | 1,883 | 2,292 | 7:00 AM | 1,045 |
| 4 Av express | N | 85,865 | 97,828 | 7:00 AM | 8,328 |
| 4 Av express | D | 66,445 | 86,028 | 8:00 AM | 6,944 |
| 4 Av local | R | 114,005 | 140,587 | 8:00 AM | 11,727 |
| 4 Av local | N | 12,312 | 13,952 | 5:00 AM | 2,025 |
| 4 Av local | D | 10,580 | 13,388 | 5:00 AM | 1,905 |
| 4 Av local | W | 1,226 | 1,447 | 7:00 AM | 565 |
| 42 St Shuttle | GS | 58,583 | 78,683 | 5:00 PM | 6,823 |
| 53 St | E | 273,961 | 355,220 | 5:00 PM | 28,886 |
| 53 St | M | 61,400 | 82,953 | 8:00 AM | 6,005 |
| 6 Av | F | 354,552 | 449,259 | 5:00 PM | 36,505 |
| 6 Av | FL | 349,467 | 442,713 | 5:00 PM | 33,852 |
| 6 Av | D | 188,637 | 256,849 | 5:00 PM | 18,213 |
| 6 Av | B | 159,871 | 209,007 | 5:00 PM | 18,600 |
| 6 Av | M | 122,110 | 165,625 | 5:00 PM | 12,655 |
| 6 Av | FX | 5,085 | 6,546 | 5:00 PM | 2,653 |
| 6 Av express | D | 141,051 | 192,386 | 8:00 AM | 13,913 |
| 6 Av express | B | 119,741 | 157,796 | 5:00 PM | 14,445 |
| 6 Av local | F | 243,853 | 312,069 | 5:00 PM | 25,300 |
| 6 Av local | FL | 240,538 | 307,754 | 5:00 PM | 23,252 |
| 6 Av local | M | 95,320 | 130,128 | 5:00 PM | 10,498 |
| 6 Av local | FX | 3,315 | 4,315 | 5:00 PM | 2,048 |
| 63 St | F | 201,713 | 257,772 | 5:00 PM | 19,315 |
| 63 St | FL | 200,459 | 256,152 | 5:00 PM | 18,825 |
| 63 St | Q | 109,373 | 142,968 | 8:00 AM | 11,343 |
| 63 St | N | 4,449 | 5,787 | 4:00 PM | 1,608 |
| 63 St | FX | 1,280 | 1,658 | 5:00 PM | 490 |
| 63 St | R | 484 | 631 | 7:00 AM | 484 |
| 8 Av | A | 356,491 | 490,837 | 5:00 PM | 39,419 |
| 8 Av | C | 205,442 | 265,533 | 6:00 PM | 17,428 |
| 8 Av | E | 189,081 | 247,318 | 5:00 PM | 19,920 |
| 8 Av | D | 89,786 | 133,638 | 8:00 AM | 7,428 |
| 8 Av | B | 79,938 | 103,892 | 5:00 PM | 10,195 |
| 8 Av express | A | 277,112 | 377,315 | 5:00 PM | 31,609 |
| 8 Av express | D | 89,786 | 133,638 | 8:00 AM | 7,428 |
| 8 Av local | E | 188,191 | 245,915 | 5:00 PM | 19,801 |
| 8 Av local | C | 171,903 | 219,885 | 6:00 PM | 15,271 |
| 8 Av local | B | 79,938 | 103,892 | 5:00 PM | 10,195 |
| 8 Av local | A | 23,162 | 30,444 | 11:00 PM | 10,821 |
| Astoria | N | 56,830 | 66,068 | 5:00 PM | 5,802 |
| Astoria | W | 48,069 | 56,591 | 8:00 AM | 5,811 |
| Brighton | Q | 163,046 | 214,147 | 8:00 AM | 14,350 |
| Brighton | B | 91,656 | 124,858 | 8:00 AM | 9,768 |
| Brighton express | B | 70,681 | 98,018 | 8:00 AM | 7,681 |
| Brighton local | Q | 115,635 | 152,718 | 8:00 AM | 10,523 |
| Broadway | R | 234,436 | 316,539 | 5:00 PM | 24,532 |
| Broadway | Q | 233,407 | 307,589 | 5:00 PM | 23,561 |
| Broadway | N | 207,716 | 257,540 | 5:00 PM | 20,057 |
| Broadway | W | 141,564 | 185,015 | 5:00 PM | 14,447 |
| Broadway express | Q | 227,817 | 300,274 | 5:00 PM | 23,561 |
| Broadway express | N | 112,967 | 138,848 | 4:00 PM | 12,579 |
| Broadway local | R | 151,447 | 206,794 | 5:00 PM | 15,882 |
| Broadway local | N | 121,975 | 150,237 | 5:00 PM | 11,002 |
| Broadway local | W | 115,819 | 153,613 | 5:00 PM | 11,634 |
| Broadway local | Q | 11,482 | 14,801 | 12:00 AM | 4,107 |
| Broadway-7 Av | 1 | 528,425 | 698,958 | 5:00 PM | 53,647 |
| Broadway-7 Av | 2 | 245,171 | 338,385 | 5:00 PM | 24,007 |
| Broadway-7 Av | 3 | 189,283 | 260,880 | 8:00 AM | 20,824 |
| Broadway-7 Av express | 2 | 216,485 | 298,931 | 5:00 PM | 21,377 |
| Broadway-7 Av express | 3 | 167,534 | 230,360 | 8:00 AM | 18,597 |
| Broadway-7 Av local | 1 | 393,256 | 520,048 | 5:00 PM | 38,942 |
| Broadway-7 Av local | 2 | 6,989 | 9,591 | 1:00 AM | 2,092 |
| Canarsie | L | 400,158 | 452,340 | 5:00 PM | 37,954 |
| Concourse | D | 83,330 | 132,900 | 3:00 PM | 6,734 |
| Concourse | B | 37,827 | 57,677 | 7:00 AM | 5,748 |
| Concourse express | D | 15,392 | 25,839 | 8:00 AM | 3,307 |
| Concourse express | B | 31 | 58 | 9:00 AM | 31 |
| Concourse local | D | 75,819 | 120,196 | 3:00 PM | 6,716 |
| Concourse local | B | 37,826 | 57,675 | 7:00 AM | 5,748 |
| Crosstown | G | 140,786 | 163,233 | 5:00 PM | 12,947 |
| Culver | F | 120,710 | 155,605 | 8:00 AM | 12,748 |
| Culver | FL | 118,072 | 152,073 | 8:00 AM | 12,748 |
| Culver | G | 48,417 | 57,283 | 8:00 AM | 4,214 |
| Culver | FX | 2,911 | 3,895 | 7:00 AM | 1,759 |
| Culver express | F | 2,654 | 3,558 | 7:00 AM | 1,559 |
| Culver express | FX | 2,654 | 3,558 | 7:00 AM | 1,559 |
| Culver local | F | 116,677 | 150,383 | 8:00 AM | 12,481 |
| Culver local | FL | 115,005 | 148,112 | 8:00 AM | 12,481 |
| Culver local | G | 39,524 | 46,949 | 8:00 AM | 3,580 |
| Culver local | FX | 1,688 | 2,290 | 7:00 AM | 1,056 |
| Dyre Av | 5 | 26,911 | 40,735 | 7:00 AM | 3,101 |
| Eastern Pkwy | 3 | 99,696 | 136,988 | 8:00 AM | 10,310 |
| Eastern Pkwy | 2 | 92,054 | 120,240 | 8:00 AM | 9,449 |
| Eastern Pkwy | 4 | 83,861 | 113,914 | 7:00 AM | 7,624 |
| Eastern Pkwy | 5 | 79,218 | 104,522 | 8:00 AM | 8,613 |
| Eastern Pkwy express | 4 | 80,678 | 109,621 | 7:00 AM | 7,594 |
| Eastern Pkwy express | 5 | 74,039 | 97,758 | 8:00 AM | 8,508 |
| Eastern Pkwy local | 3 | 73,820 | 100,817 | 8:00 AM | 7,133 |
| Eastern Pkwy local | 2 | 69,225 | 89,749 | 8:00 AM | 6,466 |
| Eastern Pkwy local | 4 | 7,512 | 10,230 | 5:00 AM | 1,997 |
| Eastern Pkwy local | 5 | 192 | 274 | 5:00 AM | 174 |
| Far Rockaway branch | A | 17,237 | 35,445 | 7:00 AM | 1,689 |
| Flushing | 7 | 525,364 | 602,892 | 5:00 PM | 51,204 |
| Flushing | 7L | 426,300 | 489,742 | 5:00 PM | 34,149 |
| Flushing | 7X | 103,742 | 118,825 | 5:00 PM | 17,054 |
| Flushing express | 7 | 45,814 | 51,344 | 5:00 PM | 7,993 |
| Flushing express | 7X | 45,814 | 51,344 | 5:00 PM | 7,993 |
| Flushing local | 7 | 269,886 | 300,961 | 5:00 PM | 22,037 |
| Flushing local | 7L | 249,240 | 277,817 | 7:00 AM | 18,334 |
| Flushing local | 7X | 21,478 | 24,090 | 5:00 PM | 5,442 |
| Franklin Av Shuttle | FS | 14,308 | 19,052 | 8:00 AM | 1,244 |
| Fulton St | A | 180,202 | 253,173 | 5:00 PM | 16,462 |
| Fulton St | C | 96,936 | 126,560 | 5:00 PM | 8,853 |
| Fulton St express | A | 142,498 | 202,638 | 5:00 PM | 14,327 |
| Fulton St local | C | 83,440 | 109,873 | 5:00 PM | 7,579 |
| Fulton St local | A | 15,040 | 20,758 | 11:00 PM | 3,881 |
| Hillside Av | F | 58,162 | 80,746 | 5:00 PM | 5,024 |
| Hillside Av | FL | 57,789 | 80,245 | 7:00 AM | 4,991 |
| Hillside Av | E | 2,493 | 3,584 | 7:00 AM | 982 |
| Hillside Av | FX | 373 | 501 | 8:00 AM | 153 |
| Hillside Av express | E | 2,322 | 3,344 | 7:00 AM | 982 |
| Hillside Av local | F | 58,162 | 80,746 | 5:00 PM | 5,024 |
| Hillside Av local | FL | 57,789 | 80,245 | 7:00 AM | 4,991 |
| Hillside Av local | FX | 373 | 501 | 8:00 AM | 153 |
| Hillside Av local | E | 171 | 239 | 8:00 PM | 171 |
| Jamaica | J | 136,389 | 184,227 | 4:00 PM | 10,723 |
| Jamaica | M | 58,592 | 78,320 | 8:00 AM | 6,148 |
| Jamaica | Z | 9,576 | 12,951 | 5:00 PM | 3,509 |
| Jamaica express | J | 24,368 | 33,343 | 9:00 AM | 3,210 |
| Jamaica express | Z | 4,271 | 5,842 | 8:00 AM | 1,981 |
| Jamaica local | J | 69,687 | 94,355 | 4:00 PM | 5,344 |
| Jamaica local | M | 51,362 | 68,144 | 8:00 AM | 5,358 |
| Jamaica local | Z | 4,557 | 6,251 | 8:00 AM | 1,628 |
| Jerome Av | 4 | 168,474 | 238,857 | 7:00 AM | 13,842 |
| Jerome Av express | 4 | 406 | 600 | 10:00 AM | 144 |
| Jerome Av local | 4 | 168,465 | 238,843 | 7:00 AM | 13,842 |
| Lefferts branch | A | 17,210 | 26,170 | 7:00 AM | 1,832 |
| Lenox Av | 2 | 99,720 | 146,607 | 8:00 AM | 8,744 |
| Lenox Av | 3 | 33,512 | 49,336 | 8:00 AM | 3,216 |
| Lexington Av | 6 | 500,239 | 653,613 | 8:00 AM | 48,768 |
| Lexington Av | 6L | 376,712 | 489,996 | 8:00 AM | 33,536 |
| Lexington Av | 4 | 353,472 | 482,004 | 5:00 PM | 33,072 |
| Lexington Av | 5 | 253,997 | 347,032 | 8:00 AM | 28,390 |
| Lexington Av | 6X | 124,145 | 164,407 | 8:00 AM | 15,231 |
| Lexington Av express | 4 | 293,425 | 394,650 | 5:00 PM | 27,283 |
| Lexington Av express | 5 | 218,142 | 294,214 | 8:00 AM | 24,366 |
| Lexington Av local | 6 | 500,239 | 653,613 | 8:00 AM | 48,768 |
| Lexington Av local | 6L | 376,712 | 489,996 | 8:00 AM | 33,536 |
| Lexington Av local | 6X | 124,145 | 164,407 | 8:00 AM | 15,231 |
| Lexington Av local | 4 | 7,120 | 9,499 | 5:00 AM | 1,465 |
| Lower Culver | F | 42,284 | 57,402 | 7:00 AM | 4,515 |
| Lower Culver | FL | 40,545 | 55,046 | 8:00 AM | 4,193 |
| Lower Culver | FX | 1,739 | 2,356 | 7:00 AM | 1,091 |
| Lower Culver local | F | 39,166 | 53,376 | 7:00 AM | 4,219 |
| Lower Culver local | FL | 37,478 | 51,086 | 8:00 AM | 3,927 |
| Lower Culver local | FX | 1,688 | 2,290 | 7:00 AM | 1,056 |
| Manhattan Bridge | Q | 109,026 | 142,311 | 8:00 AM | 11,265 |
| Manhattan Bridge | N | 71,927 | 84,872 | 5:00 PM | 7,394 |
| Manhattan Bridge | D | 61,145 | 78,390 | 5:00 PM | 5,540 |
| Manhattan Bridge | B | 58,978 | 78,190 | 5:00 PM | 6,490 |
| Myrtle Av | M | 50,117 | 63,010 | 8:00 AM | 4,526 |
| Nassau St | J | 61,708 | 85,689 | 4:00 PM | 4,607 |
| Nassau St | Z | 4,822 | 6,806 | 8:00 AM | 2,583 |
| Nostrand Av | 5 | 46,466 | 59,923 | 7:00 AM | 5,351 |
| Nostrand Av | 2 | 41,911 | 53,936 | 8:00 AM | 3,626 |
| Pelham | 6 | 132,255 | 192,126 | 7:00 AM | 14,531 |
| Pelham | 6L | 94,308 | 134,865 | 7:00 AM | 8,246 |
| Pelham | 6X | 42,001 | 63,048 | 7:00 AM | 6,286 |
| Pelham express | 6 | 36,922 | 55,552 | 7:00 AM | 5,532 |
| Pelham express | 6X | 36,922 | 55,552 | 7:00 AM | 5,532 |
| Pelham local | 6 | 84,106 | 120,448 | 7:00 AM | 7,296 |
| Pelham local | 6L | 84,106 | 120,448 | 7:00 AM | 7,296 |
| Queens Blvd | E | 245,643 | 304,125 | 5:00 PM | 22,338 |
| Queens Blvd | F | 196,651 | 253,103 | 5:00 PM | 18,272 |
| Queens Blvd | FL | 195,591 | 251,744 | 5:00 PM | 17,989 |
| Queens Blvd | R | 86,137 | 115,105 | 5:00 PM | 8,853 |
| Queens Blvd | M | 83,105 | 111,620 | 8:00 AM | 8,232 |
| Queens Blvd | FX | 1,060 | 1,358 | 8:00 AM | 464 |
| Queens Blvd east | E | 110,708 | 140,059 | 7:00 AM | 9,872 |
| Queens Blvd east | F | 85,652 | 118,047 | 8:00 AM | 8,036 |
| Queens Blvd east | FL | 85,066 | 117,261 | 8:00 AM | 7,786 |
| Queens Blvd east | FX | 586 | 786 | 8:00 AM | 250 |
| Queens Blvd express | E | 218,376 | 269,840 | 5:00 PM | 21,655 |
| Queens Blvd express | F | 83,711 | 113,428 | 5:00 PM | 8,292 |
| Queens Blvd express | FL | 83,165 | 112,714 | 5:00 PM | 8,108 |
| Queens Blvd express | FX | 546 | 714 | 8:00 AM | 249 |
| Queens Blvd local | F | 98,531 | 134,431 | 8:00 AM | 8,263 |
| Queens Blvd local | FL | 97,923 | 133,617 | 8:00 AM | 8,000 |
| Queens Blvd local | R | 86,137 | 115,105 | 5:00 PM | 8,853 |
| Queens Blvd local | M | 83,105 | 111,620 | 8:00 AM | 8,232 |
| Queens Blvd local | E | 34,019 | 42,302 | 10:00 PM | 4,947 |
| Queens Blvd local | FX | 608 | 815 | 8:00 AM | 262 |
| Queens Blvd west | E | 223,991 | 275,981 | 5:00 PM | 20,619 |
| Queens Blvd west | F | 98,789 | 132,782 | 5:00 PM | 8,292 |
| Queens Blvd west | FL | 98,243 | 132,068 | 5:00 PM | 8,108 |
| Queens Blvd west | R | 86,137 | 115,105 | 5:00 PM | 8,853 |
| Queens Blvd west | M | 83,105 | 111,620 | 8:00 AM | 8,232 |
| Queens Blvd west | FX | 546 | 714 | 8:00 AM | 249 |
| Queens Blvd west express | E | 208,785 | 257,230 | 5:00 PM | 20,619 |
| Queens Blvd west express | F | 83,711 | 113,428 | 5:00 PM | 8,292 |
| Queens Blvd west express | FL | 83,165 | 112,714 | 5:00 PM | 8,108 |
| Queens Blvd west express | FX | 546 | 714 | 8:00 AM | 249 |
| Queens Blvd west local | R | 86,137 | 115,105 | 5:00 PM | 8,853 |
| Queens Blvd west local | M | 83,105 | 111,620 | 8:00 AM | 8,232 |
| Queens Blvd west local | E | 15,289 | 18,867 | 10:00 PM | 3,956 |
| Queens Blvd west local | F | 15,101 | 19,386 | 10:00 PM | 4,620 |
| Queens Blvd west local | FL | 15,101 | 19,386 | 10:00 PM | 4,620 |
| Rockaway | A | 29,252 | 52,113 | 7:00 AM | 2,611 |
| Rockaway | H | 3,264 | 6,450 | 4:00 PM | 285 |
| Rockaway Park branch | H | 3,264 | 6,450 | 4:00 PM | 285 |
| Rockaway Park branch | A | 448 | 885 | 7:00 AM | 154 |
| SAS Phase 1 | Q | 148,966 | 193,347 | 8:00 AM | 15,647 |
| SAS Phase 1 | N | 6,069 | 7,860 | 4:00 PM | 2,868 |
| SAS Phase 1 | R | 823 | 1,054 | 7:00 AM | 823 |
| Sea Beach | N | 81,934 | 89,892 | 7:00 AM | 7,580 |
| Sea Beach | W | 539 | 581 | 7:00 AM | 300 |
| Upper Culver | F | 109,502 | 140,455 | 8:00 AM | 11,793 |
| Upper Culver | FL | 107,120 | 137,258 | 8:00 AM | 11,793 |
| Upper Culver | G | 39,524 | 46,949 | 8:00 AM | 3,580 |
| Upper Culver | FX | 2,654 | 3,558 | 7:00 AM | 1,559 |
| Upper Culver express | F | 2,654 | 3,558 | 7:00 AM | 1,559 |
| Upper Culver express | FX | 2,654 | 3,558 | 7:00 AM | 1,559 |
| Upper Culver local | F | 107,120 | 137,258 | 8:00 AM | 11,793 |
| Upper Culver local | FL | 107,120 | 137,258 | 8:00 AM | 11,793 |
| Upper Culver local | G | 39,524 | 46,949 | 8:00 AM | 3,580 |
| West End | D | 85,251 | 111,299 | 7:00 AM | 8,613 |
| West End | W | 72 | 92 | 10:00 AM | 49 |
| West End | R | 37 | 46 | 9:00 AM | 37 |
| White Plains Rd | 2 | 103,971 | 158,848 | 7:00 AM | 9,844 |
| White Plains Rd | 5 | 82,186 | 119,456 | 7:00 AM | 9,880 |
| White Plains Rd express | 5 | 22,236 | 33,061 | 7:00 AM | 5,075 |
| White Plains Rd local | 2 | 88,879 | 135,717 | 7:00 AM | 8,572 |
| White Plains Rd local | 5 | 40,297 | 58,668 | 3:00 PM | 4,919 |

</details>

## Charts

### Riders by line and route

<details>
<summary>The chart</summary>

![Riders by line and route](by_line_and_route-riders.svg)

</details>
