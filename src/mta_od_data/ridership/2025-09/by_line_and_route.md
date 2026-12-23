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
| 4 Av | R | 149,498 | 185,013 | 8:00 AM | 15,633 |
| 4 Av | N | 96,562 | 110,014 | 7:00 AM | 8,383 |
| 4 Av | D | 78,825 | 101,723 | 8:00 AM | 6,926 |
| 4 Av | W | 1,922 | 2,344 | 7:00 AM | 1,080 |
| 4 Av express | N | 85,772 | 97,728 | 7:00 AM | 8,329 |
| 4 Av express | D | 66,401 | 85,981 | 8:00 AM | 6,926 |
| 4 Av local | R | 114,644 | 141,408 | 8:00 AM | 11,758 |
| 4 Av local | N | 12,335 | 13,980 | 5:00 AM | 2,050 |
| 4 Av local | D | 10,700 | 13,536 | 5:00 AM | 1,918 |
| 4 Av local | W | 1,267 | 1,502 | 7:00 AM | 601 |
| 42 St Shuttle | GS | 50,582 | 67,847 | 5:00 PM | 5,793 |
| 53 St | E | 269,555 | 349,701 | 5:00 PM | 28,419 |
| 53 St | M | 60,524 | 81,796 | 8:00 AM | 5,928 |
| 6 Av | F | 353,487 | 448,035 | 5:00 PM | 36,404 |
| 6 Av | FL | 348,408 | 441,493 | 5:00 PM | 33,769 |
| 6 Av | D | 187,881 | 255,949 | 5:00 PM | 18,164 |
| 6 Av | B | 159,387 | 208,422 | 5:00 PM | 18,530 |
| 6 Av | M | 121,394 | 164,689 | 5:00 PM | 12,594 |
| 6 Av | FX | 5,079 | 6,542 | 5:00 PM | 2,634 |
| 6 Av express | D | 140,613 | 191,910 | 8:00 AM | 13,878 |
| 6 Av express | B | 119,664 | 157,732 | 5:00 PM | 14,410 |
| 6 Av local | F | 242,999 | 311,129 | 5:00 PM | 25,213 |
| 6 Av local | FL | 239,685 | 306,811 | 5:00 PM | 23,179 |
| 6 Av local | M | 94,736 | 129,368 | 5:00 PM | 10,445 |
| 6 Av local | FX | 3,314 | 4,318 | 5:00 PM | 2,034 |
| 63 St | F | 199,910 | 255,645 | 5:00 PM | 19,089 |
| 63 St | FL | 198,668 | 254,041 | 5:00 PM | 18,609 |
| 63 St | Q | 108,959 | 142,436 | 8:00 AM | 11,332 |
| 63 St | N | 4,441 | 5,778 | 4:00 PM | 1,605 |
| 63 St | FX | 1,268 | 1,643 | 8:00 AM | 485 |
| 63 St | R | 484 | 630 | 7:00 AM | 484 |
| 8 Av | A | 356,128 | 490,341 | 5:00 PM | 39,377 |
| 8 Av | C | 205,354 | 265,386 | 6:00 PM | 17,419 |
| 8 Av | E | 188,063 | 245,943 | 5:00 PM | 19,811 |
| 8 Av | D | 89,419 | 133,140 | 8:00 AM | 7,416 |
| 8 Av | B | 79,770 | 103,665 | 5:00 PM | 10,148 |
| 8 Av express | A | 276,812 | 376,912 | 5:00 PM | 31,565 |
| 8 Av express | D | 89,419 | 133,140 | 8:00 AM | 7,416 |
| 8 Av local | E | 187,173 | 244,541 | 5:00 PM | 19,691 |
| 8 Av local | C | 171,769 | 219,699 | 6:00 PM | 15,259 |
| 8 Av local | B | 79,770 | 103,665 | 5:00 PM | 10,148 |
| 8 Av local | A | 23,034 | 30,279 | 11:00 PM | 10,812 |
| Astoria | N | 56,826 | 66,066 | 5:00 PM | 5,803 |
| Astoria | W | 48,073 | 56,593 | 8:00 AM | 5,800 |
| Brighton | Q | 162,900 | 213,980 | 8:00 AM | 14,337 |
| Brighton | B | 91,577 | 124,764 | 8:00 AM | 9,761 |
| Brighton express | B | 70,677 | 98,013 | 8:00 AM | 7,681 |
| Brighton local | Q | 115,629 | 152,710 | 8:00 AM | 10,523 |
| Broadway | R | 233,035 | 314,799 | 5:00 PM | 24,396 |
| Broadway | Q | 231,730 | 305,472 | 5:00 PM | 23,381 |
| Broadway | N | 202,615 | 251,155 | 5:00 PM | 19,666 |
| Broadway | W | 138,451 | 181,102 | 5:00 PM | 14,067 |
| Broadway express | Q | 226,180 | 298,210 | 5:00 PM | 23,381 |
| Broadway express | N | 111,173 | 136,619 | 5:00 PM | 12,421 |
| Broadway local | R | 150,717 | 205,825 | 5:00 PM | 15,799 |
| Broadway local | N | 119,632 | 147,291 | 5:00 PM | 10,852 |
| Broadway local | W | 114,721 | 152,188 | 5:00 PM | 11,507 |
| Broadway local | Q | 11,378 | 14,669 | 12:00 AM | 4,077 |
| Broadway-7 Av | 1 | 528,703 | 699,333 | 5:00 PM | 53,714 |
| Broadway-7 Av | 2 | 244,181 | 337,084 | 5:00 PM | 23,923 |
| Broadway-7 Av | 3 | 189,264 | 260,921 | 8:00 AM | 20,854 |
| Broadway-7 Av express | 2 | 215,558 | 297,716 | 5:00 PM | 21,301 |
| Broadway-7 Av express | 3 | 167,556 | 230,459 | 8:00 AM | 18,628 |
| Broadway-7 Av local | 1 | 393,568 | 520,471 | 5:00 PM | 38,995 |
| Broadway-7 Av local | 2 | 6,957 | 9,551 | 1:00 AM | 2,089 |
| Canarsie | L | 398,952 | 450,747 | 5:00 PM | 37,836 |
| Concourse | D | 82,883 | 132,307 | 3:00 PM | 6,685 |
| Concourse | B | 37,604 | 57,378 | 7:00 AM | 5,724 |
| Concourse express | D | 15,392 | 25,838 | 8:00 AM | 3,308 |
| Concourse express | B | 31 | 58 | 9:00 AM | 31 |
| Concourse local | D | 75,372 | 119,602 | 3:00 PM | 6,667 |
| Concourse local | B | 37,603 | 57,375 | 7:00 AM | 5,724 |
| Crosstown | G | 140,622 | 163,053 | 5:00 PM | 12,923 |
| Culver | F | 120,859 | 155,721 | 8:00 AM | 12,748 |
| Culver | FL | 118,229 | 152,198 | 8:00 AM | 12,748 |
| Culver | G | 49,098 | 58,100 | 8:00 AM | 4,285 |
| Culver | FX | 2,909 | 3,892 | 7:00 AM | 1,757 |
| Culver express | F | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Culver express | FX | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Culver local | F | 116,845 | 150,523 | 8:00 AM | 12,482 |
| Culver local | FL | 115,175 | 148,255 | 8:00 AM | 12,482 |
| Culver local | G | 40,211 | 47,772 | 8:00 AM | 3,651 |
| Culver local | FX | 1,691 | 2,295 | 7:00 AM | 1,055 |
| Dyre Av | 5 | 26,911 | 40,735 | 7:00 AM | 3,101 |
| Eastern Pkwy | 3 | 99,553 | 136,809 | 8:00 AM | 10,291 |
| Eastern Pkwy | 2 | 91,859 | 120,006 | 8:00 AM | 9,427 |
| Eastern Pkwy | 4 | 84,215 | 114,318 | 7:00 AM | 7,655 |
| Eastern Pkwy | 5 | 79,617 | 104,985 | 8:00 AM | 8,630 |
| Eastern Pkwy express | 4 | 81,067 | 110,073 | 7:00 AM | 7,624 |
| Eastern Pkwy express | 5 | 74,442 | 98,224 | 8:00 AM | 8,528 |
| Eastern Pkwy local | 3 | 73,782 | 100,779 | 8:00 AM | 7,132 |
| Eastern Pkwy local | 2 | 69,087 | 89,597 | 8:00 AM | 6,447 |
| Eastern Pkwy local | 4 | 7,550 | 10,273 | 5:00 AM | 2,008 |
| Eastern Pkwy local | 5 | 192 | 274 | 5:00 AM | 174 |
| Far Rockaway branch | A | 17,237 | 35,445 | 7:00 AM | 1,689 |
| Flushing | 7 | 545,591 | 630,443 | 5:00 PM | 53,735 |
| Flushing | 7L | 442,721 | 512,151 | 5:00 PM | 36,077 |
| Flushing | 7X | 107,485 | 123,888 | 5:00 PM | 17,659 |
| Flushing express | 7 | 45,926 | 51,455 | 5:00 PM | 8,021 |
| Flushing express | 7X | 45,926 | 51,455 | 5:00 PM | 8,021 |
| Flushing local | 7 | 270,256 | 301,367 | 5:00 PM | 22,203 |
| Flushing local | 7L | 249,106 | 277,661 | 7:00 AM | 18,413 |
| Flushing local | 7X | 22,002 | 24,674 | 5:00 PM | 5,597 |
| Franklin Av Shuttle | FS | 14,292 | 19,033 | 8:00 AM | 1,243 |
| Fulton St | A | 180,010 | 252,939 | 5:00 PM | 16,452 |
| Fulton St | C | 96,851 | 126,457 | 5:00 PM | 8,840 |
| Fulton St express | A | 142,472 | 202,608 | 5:00 PM | 14,327 |
| Fulton St local | C | 83,434 | 109,867 | 5:00 PM | 7,578 |
| Fulton St local | A | 15,037 | 20,755 | 11:00 PM | 3,880 |
| Hillside Av | F | 58,162 | 80,745 | 5:00 PM | 5,024 |
| Hillside Av | FL | 57,789 | 80,245 | 7:00 AM | 4,991 |
| Hillside Av | E | 2,494 | 3,584 | 7:00 AM | 982 |
| Hillside Av | FX | 373 | 501 | 8:00 AM | 153 |
| Hillside Av express | E | 2,322 | 3,345 | 7:00 AM | 982 |
| Hillside Av local | F | 58,162 | 80,745 | 5:00 PM | 5,024 |
| Hillside Av local | FL | 57,789 | 80,245 | 7:00 AM | 4,991 |
| Hillside Av local | FX | 373 | 501 | 8:00 AM | 153 |
| Hillside Av local | E | 171 | 239 | 8:00 PM | 171 |
| Jamaica | J | 136,391 | 184,228 | 4:00 PM | 10,723 |
| Jamaica | M | 58,571 | 78,296 | 8:00 AM | 6,146 |
| Jamaica | Z | 9,574 | 12,949 | 5:00 PM | 3,509 |
| Jamaica express | J | 24,373 | 33,348 | 9:00 AM | 3,210 |
| Jamaica express | Z | 4,272 | 5,843 | 8:00 AM | 1,982 |
| Jamaica local | J | 69,690 | 94,357 | 4:00 PM | 5,344 |
| Jamaica local | M | 51,341 | 68,120 | 8:00 AM | 5,357 |
| Jamaica local | Z | 4,558 | 6,251 | 8:00 AM | 1,628 |
| Jerome Av | 4 | 168,652 | 239,085 | 7:00 AM | 13,846 |
| Jerome Av express | 4 | 408 | 602 | 10:00 AM | 146 |
| Jerome Av local | 4 | 168,643 | 239,071 | 7:00 AM | 13,846 |
| Lefferts branch | A | 17,210 | 26,170 | 7:00 AM | 1,832 |
| Lenox Av | 2 | 98,593 | 145,046 | 8:00 AM | 8,676 |
| Lenox Av | 3 | 33,530 | 49,361 | 8:00 AM | 3,216 |
| Lexington Av | 6 | 500,928 | 654,570 | 8:00 AM | 48,787 |
| Lexington Av | 6L | 377,473 | 491,063 | 8:00 AM | 33,468 |
| Lexington Av | 4 | 357,953 | 487,513 | 5:00 PM | 33,301 |
| Lexington Av | 5 | 257,219 | 350,965 | 8:00 AM | 28,637 |
| Lexington Av | 6X | 124,070 | 164,294 | 8:00 AM | 15,319 |
| Lexington Av express | 4 | 297,993 | 400,330 | 5:00 PM | 27,516 |
| Lexington Av express | 5 | 221,542 | 298,400 | 8:00 AM | 24,622 |
| Lexington Av local | 6 | 500,928 | 654,570 | 8:00 AM | 48,787 |
| Lexington Av local | 6L | 377,473 | 491,063 | 8:00 AM | 33,468 |
| Lexington Av local | 6X | 124,070 | 164,294 | 8:00 AM | 15,319 |
| Lexington Av local | 4 | 7,330 | 9,759 | 5:00 AM | 1,523 |
| Lower Culver | F | 42,265 | 57,379 | 7:00 AM | 4,515 |
| Lower Culver | FL | 40,524 | 55,019 | 8:00 AM | 4,192 |
| Lower Culver | FX | 1,742 | 2,360 | 7:00 AM | 1,090 |
| Lower Culver local | F | 39,161 | 53,370 | 7:00 AM | 4,220 |
| Lower Culver local | FL | 37,469 | 51,075 | 8:00 AM | 3,926 |
| Lower Culver local | FX | 1,691 | 2,295 | 7:00 AM | 1,055 |
| Manhattan Bridge | Q | 108,893 | 142,185 | 8:00 AM | 11,254 |
| Manhattan Bridge | N | 71,715 | 84,656 | 5:00 PM | 7,370 |
| Manhattan Bridge | D | 60,917 | 78,136 | 5:00 PM | 5,529 |
| Manhattan Bridge | B | 58,838 | 78,023 | 5:00 PM | 6,480 |
| Myrtle Av | M | 50,111 | 63,003 | 8:00 AM | 4,526 |
| Nassau St | J | 61,687 | 85,646 | 4:00 PM | 4,605 |
| Nassau St | Z | 4,823 | 6,807 | 8:00 AM | 2,584 |
| Nostrand Av | 5 | 46,516 | 59,977 | 7:00 AM | 5,356 |
| Nostrand Av | 2 | 41,859 | 53,880 | 8:00 AM | 3,617 |
| Pelham | 6 | 132,255 | 192,126 | 7:00 AM | 14,528 |
| Pelham | 6L | 94,310 | 134,869 | 7:00 AM | 8,239 |
| Pelham | 6X | 42,003 | 63,050 | 7:00 AM | 6,289 |
| Pelham express | 6 | 36,926 | 55,556 | 7:00 AM | 5,536 |
| Pelham express | 6X | 36,926 | 55,556 | 7:00 AM | 5,536 |
| Pelham local | 6 | 84,110 | 120,455 | 7:00 AM | 7,293 |
| Pelham local | 6L | 84,110 | 120,455 | 7:00 AM | 7,293 |
| Queens Blvd | E | 243,597 | 301,747 | 5:00 PM | 22,140 |
| Queens Blvd | F | 195,279 | 251,550 | 5:00 PM | 18,109 |
| Queens Blvd | FL | 194,220 | 250,193 | 5:00 PM | 17,826 |
| Queens Blvd | R | 86,079 | 115,042 | 5:00 PM | 8,854 |
| Queens Blvd | M | 83,098 | 111,609 | 8:00 AM | 8,231 |
| Queens Blvd | FX | 1,059 | 1,357 | 8:00 AM | 463 |
| Queens Blvd east | E | 110,735 | 140,092 | 7:00 AM | 9,872 |
| Queens Blvd east | F | 85,628 | 118,017 | 8:00 AM | 8,035 |
| Queens Blvd east | FL | 85,042 | 117,231 | 8:00 AM | 7,785 |
| Queens Blvd east | FX | 586 | 786 | 8:00 AM | 250 |
| Queens Blvd express | E | 216,406 | 267,549 | 5:00 PM | 21,459 |
| Queens Blvd express | F | 83,665 | 113,374 | 5:00 PM | 8,288 |
| Queens Blvd express | FL | 83,119 | 112,660 | 5:00 PM | 8,104 |
| Queens Blvd express | FX | 546 | 714 | 8:00 AM | 249 |
| Queens Blvd local | F | 98,479 | 134,372 | 8:00 AM | 8,262 |
| Queens Blvd local | FL | 97,871 | 133,558 | 8:00 AM | 8,000 |
| Queens Blvd local | R | 86,079 | 115,042 | 5:00 PM | 8,854 |
| Queens Blvd local | M | 83,098 | 111,609 | 8:00 AM | 8,231 |
| Queens Blvd local | E | 33,956 | 42,232 | 10:00 PM | 4,933 |
| Queens Blvd local | FX | 608 | 815 | 8:00 AM | 262 |
| Queens Blvd west | E | 221,955 | 273,616 | 5:00 PM | 20,423 |
| Queens Blvd west | F | 98,714 | 132,697 | 5:00 PM | 8,288 |
| Queens Blvd west | FL | 98,168 | 131,983 | 5:00 PM | 8,104 |
| Queens Blvd west | R | 86,079 | 115,042 | 5:00 PM | 8,854 |
| Queens Blvd west | M | 83,098 | 111,609 | 8:00 AM | 8,231 |
| Queens Blvd west | FX | 546 | 714 | 8:00 AM | 249 |
| Queens Blvd west express | E | 206,814 | 254,939 | 5:00 PM | 20,423 |
| Queens Blvd west express | F | 83,665 | 113,374 | 5:00 PM | 8,288 |
| Queens Blvd west express | FL | 83,119 | 112,660 | 5:00 PM | 8,104 |
| Queens Blvd west express | FX | 546 | 714 | 8:00 AM | 249 |
| Queens Blvd west local | R | 86,079 | 115,042 | 5:00 PM | 8,854 |
| Queens Blvd west local | M | 83,098 | 111,609 | 8:00 AM | 8,231 |
| Queens Blvd west local | E | 15,223 | 18,792 | 10:00 PM | 3,942 |
| Queens Blvd west local | F | 15,072 | 19,356 | 10:00 PM | 4,602 |
| Queens Blvd west local | FL | 15,072 | 19,356 | 10:00 PM | 4,602 |
| Rockaway | A | 29,252 | 52,113 | 7:00 AM | 2,611 |
| Rockaway | H | 3,264 | 6,450 | 4:00 PM | 285 |
| Rockaway Park branch | H | 3,264 | 6,450 | 4:00 PM | 285 |
| Rockaway Park branch | A | 448 | 886 | 7:00 AM | 154 |
| SAS Phase 1 | Q | 148,550 | 192,808 | 8:00 AM | 15,636 |
| SAS Phase 1 | N | 6,061 | 7,850 | 4:00 PM | 2,865 |
| SAS Phase 1 | R | 822 | 1,054 | 7:00 AM | 822 |
| Sea Beach | N | 81,927 | 89,883 | 7:00 AM | 7,579 |
| Sea Beach | W | 539 | 581 | 7:00 AM | 300 |
| Upper Culver | F | 109,697 | 140,630 | 8:00 AM | 11,795 |
| Upper Culver | FL | 107,321 | 137,441 | 8:00 AM | 11,795 |
| Upper Culver | G | 40,211 | 47,772 | 8:00 AM | 3,651 |
| Upper Culver | FX | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Upper Culver express | F | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Upper Culver express | FX | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Upper Culver local | F | 107,321 | 137,441 | 8:00 AM | 11,795 |
| Upper Culver local | FL | 107,321 | 137,441 | 8:00 AM | 11,795 |
| Upper Culver local | G | 40,211 | 47,772 | 8:00 AM | 3,651 |
| West End | D | 85,252 | 111,300 | 7:00 AM | 8,614 |
| West End | W | 72 | 92 | 10:00 AM | 49 |
| West End | R | 36 | 46 | 9:00 AM | 36 |
| White Plains Rd | 2 | 103,503 | 158,207 | 7:00 AM | 9,803 |
| White Plains Rd | 5 | 82,525 | 119,933 | 7:00 AM | 9,898 |
| White Plains Rd express | 5 | 22,315 | 33,171 | 7:00 AM | 5,098 |
| White Plains Rd local | 2 | 88,559 | 135,284 | 7:00 AM | 8,554 |
| White Plains Rd local | 5 | 40,581 | 59,056 | 3:00 PM | 4,944 |

</details>

## Charts

### Riders by line and route

<details>
<summary>The chart</summary>

![Riders by line and route](by_line_and_route-riders.svg)

</details>
