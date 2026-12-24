# Ridership by line and route

Average weekday riders with fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Aug-Dec 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.

Produced by `mta-od-data ridership --by line --by route --markdown-out src/mta_od_data/ridership/by_line_and_route.md`.

## Table

<details>
<summary>The table</summary>

| Line | Route | Aug-Dec 2025 | 2019 | Peak Hour | Riders in Peak Hour, Aug-Dec 2025 |
| --- | --- | ---: | ---: | --- | ---: |
| 4 Av | R | 145,863 | 180,597 | 8:00 AM | 14,769 |
| 4 Av | N | 92,617 | 105,584 | 8:00 AM | 7,578 |
| 4 Av | D | 77,095 | 99,495 | 5:00 PM | 6,781 |
| 4 Av | W | 1,643 | 1,991 | 7:00 AM | 838 |
| 4 Av express | N | 81,988 | 93,458 | 8:00 AM | 7,578 |
| 4 Av express | D | 65,710 | 85,043 | 5:00 PM | 6,781 |
| 4 Av local | R | 112,819 | 139,265 | 5:00 PM | 11,346 |
| 4 Av local | N | 12,128 | 13,776 | 5:00 AM | 1,991 |
| 4 Av local | D | 9,606 | 12,176 | 5:00 AM | 1,855 |
| 4 Av local | W | 1,159 | 1,374 | 7:00 AM | 505 |
| 42 St Shuttle | GS | 50,989 | 68,435 | 5:00 PM | 5,733 |
| 53 St | E | 252,946 | 329,283 | 5:00 PM | 26,244 |
| 53 St | M | 45,919 | 62,196 | 8:00 AM | 4,360 |
| 53 St | F | 38,198 | 49,923 | 5:00 PM | 4,024 |
| 53 St | FL | 37,928 | 49,567 | 5:00 PM | 3,951 |
| 53 St | FX | 270 | 355 | 8:00 AM | 104 |
| 6 Av | F | 349,439 | 445,177 | 5:00 PM | 35,643 |
| 6 Av | FL | 344,780 | 439,129 | 5:00 PM | 33,304 |
| 6 Av | D | 189,066 | 258,081 | 5:00 PM | 18,057 |
| 6 Av | B | 155,858 | 203,924 | 5:00 PM | 17,818 |
| 6 Av | M | 122,938 | 165,740 | 5:00 PM | 12,594 |
| 6 Av | FX | 4,659 | 6,048 | 5:00 PM | 2,339 |
| 6 Av express | D | 141,600 | 193,568 | 5:00 PM | 13,793 |
| 6 Av express | B | 116,824 | 154,120 | 5:00 PM | 13,615 |
| 6 Av local | F | 240,797 | 310,465 | 5:00 PM | 24,666 |
| 6 Av local | FL | 237,700 | 306,383 | 5:00 PM | 22,848 |
| 6 Av local | M | 95,584 | 129,603 | 5:00 PM | 10,331 |
| 6 Av local | FX | 3,097 | 4,082 | 5:00 PM | 1,818 |
| 63 St | F | 154,658 | 198,071 | 5:00 PM | 14,293 |
| 63 St | FL | 153,726 | 196,864 | 5:00 PM | 13,936 |
| 63 St | Q | 104,428 | 136,757 | 8:00 AM | 10,346 |
| 63 St | M | 17,937 | 23,230 | 5:00 PM | 1,679 |
| 63 St | N | 4,252 | 5,546 | 4:00 PM | 1,527 |
| 63 St | FX | 951 | 1,234 | 8:00 AM | 362 |
| 63 St | R | 464 | 606 | 7:00 AM | 464 |
| 8 Av | A | 347,278 | 478,256 | 5:00 PM | 36,646 |
| 8 Av | C | 186,371 | 240,865 | 6:00 PM | 15,246 |
| 8 Av | E | 185,744 | 243,250 | 5:00 PM | 19,532 |
| 8 Av | D | 86,216 | 129,040 | 4:00 PM | 6,493 |
| 8 Av | B | 75,616 | 97,879 | 5:00 PM | 9,173 |
| 8 Av express | A | 271,615 | 369,998 | 5:00 PM | 29,156 |
| 8 Av express | D | 86,216 | 129,040 | 4:00 PM | 6,493 |
| 8 Av local | E | 184,849 | 241,836 | 5:00 PM | 19,422 |
| 8 Av local | C | 154,694 | 197,711 | 6:00 PM | 13,044 |
| 8 Av local | B | 75,616 | 97,879 | 5:00 PM | 9,173 |
| 8 Av local | A | 21,510 | 28,310 | 11:00 PM | 9,938 |
| Astoria | N | 54,840 | 63,816 | 5:00 PM | 5,582 |
| Astoria | W | 46,184 | 54,406 | 8:00 AM | 5,377 |
| Brighton | Q | 154,001 | 202,810 | 8:00 AM | 13,287 |
| Brighton | B | 86,907 | 118,556 | 8:00 AM | 9,137 |
| Brighton express | B | 66,519 | 92,436 | 8:00 AM | 7,134 |
| Brighton local | Q | 108,121 | 143,263 | 8:00 AM | 9,743 |
| Broadway | R | 230,727 | 311,930 | 5:00 PM | 24,228 |
| Broadway | Q | 225,574 | 297,996 | 5:00 PM | 22,553 |
| Broadway | N | 200,573 | 249,134 | 5:00 PM | 19,337 |
| Broadway | W | 138,800 | 181,846 | 5:00 PM | 14,023 |
| Broadway express | Q | 220,012 | 290,700 | 5:00 PM | 22,553 |
| Broadway express | N | 109,083 | 134,414 | 4:00 PM | 12,514 |
| Broadway local | R | 151,897 | 207,496 | 5:00 PM | 15,934 |
| Broadway local | N | 120,205 | 148,202 | 5:00 PM | 10,844 |
| Broadway local | W | 116,381 | 154,550 | 5:00 PM | 11,609 |
| Broadway local | Q | 11,385 | 14,719 | 12:00 AM | 4,151 |
| Broadway-7 Av | 1 | 519,231 | 688,297 | 5:00 PM | 52,240 |
| Broadway-7 Av | 2 | 236,333 | 326,587 | 5:00 PM | 22,827 |
| Broadway-7 Av | 3 | 183,102 | 252,616 | 5:00 PM | 19,591 |
| Broadway-7 Av express | 2 | 209,068 | 289,067 | 5:00 PM | 20,373 |
| Broadway-7 Av express | 3 | 162,581 | 223,793 | 5:00 PM | 17,238 |
| Broadway-7 Av local | 1 | 390,049 | 516,861 | 5:00 PM | 38,217 |
| Broadway-7 Av local | 2 | 6,722 | 9,266 | 1:00 AM | 2,048 |
| Canarsie | L | 381,183 | 431,024 | 5:00 PM | 35,914 |
| Concourse | D | 79,273 | 127,219 | 3:00 PM | 6,134 |
| Concourse | B | 34,206 | 52,544 | 5:00 PM | 4,909 |
| Concourse express | D | 14,703 | 24,695 | 7:00 AM | 3,208 |
| Concourse express | B | 43 | 80 | 9:00 AM | 43 |
| Concourse local | D | 71,942 | 114,828 | 3:00 PM | 6,117 |
| Concourse local | B | 34,205 | 52,541 | 5:00 PM | 4,909 |
| Crosstown | G | 132,532 | 153,881 | 5:00 PM | 12,272 |
| Culver | F | 114,595 | 147,816 | 8:00 AM | 11,720 |
| Culver | FL | 112,214 | 144,626 | 8:00 AM | 11,720 |
| Culver | G | 46,853 | 55,471 | 5:00 PM | 4,181 |
| Culver | FX | 2,600 | 3,482 | 7:00 AM | 1,567 |
| Culver express | F | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Culver express | FX | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Culver local | F | 110,898 | 143,022 | 8:00 AM | 11,468 |
| Culver local | FL | 109,371 | 140,951 | 8:00 AM | 11,468 |
| Culver local | G | 38,364 | 45,600 | 8:00 AM | 3,459 |
| Culver local | FX | 1,545 | 2,096 | 7:00 AM | 967 |
| Dyre Av | 5 | 25,099 | 37,996 | 7:00 AM | 2,769 |
| Eastern Pkwy | 3 | 95,445 | 131,338 | 8:00 AM | 9,584 |
| Eastern Pkwy | 2 | 87,005 | 113,711 | 8:00 AM | 8,656 |
| Eastern Pkwy | 4 | 81,372 | 110,696 | 7:00 AM | 7,011 |
| Eastern Pkwy | 5 | 75,343 | 99,478 | 8:00 AM | 7,989 |
| Eastern Pkwy express | 4 | 77,844 | 105,900 | 7:00 AM | 6,987 |
| Eastern Pkwy express | 5 | 70,623 | 93,309 | 8:00 AM | 7,879 |
| Eastern Pkwy local | 3 | 70,847 | 96,945 | 8:00 AM | 6,642 |
| Eastern Pkwy local | 2 | 65,607 | 85,147 | 5:00 PM | 5,978 |
| Eastern Pkwy local | 4 | 8,100 | 11,115 | 5:00 AM | 1,893 |
| Eastern Pkwy local | 5 | 177 | 253 | 5:00 AM | 162 |
| Far Rockaway branch | A | 16,535 | 34,093 | 7:00 AM | 1,570 |
| Flushing | 7 | 517,961 | 600,431 | 5:00 PM | 51,040 |
| Flushing | 7L | 422,186 | 489,990 | 5:00 PM | 34,909 |
| Flushing | 7X | 100,022 | 115,586 | 5:00 PM | 16,131 |
| Flushing express | 7 | 41,382 | 46,733 | 5:00 PM | 7,108 |
| Flushing express | 7X | 41,382 | 46,733 | 5:00 PM | 7,108 |
| Flushing local | 7 | 251,041 | 281,670 | 5:00 PM | 20,999 |
| Flushing local | 7L | 232,204 | 260,308 | 4:00 PM | 17,269 |
| Flushing local | 7X | 19,628 | 22,264 | 5:00 PM | 4,961 |
| Franklin Av Shuttle | FS | 13,195 | 17,593 | 8:00 AM | 1,165 |
| Fulton St | A | 172,567 | 242,463 | 5:00 PM | 16,159 |
| Fulton St | C | 88,907 | 116,292 | 5:00 PM | 7,981 |
| Fulton St express | A | 136,095 | 193,611 | 5:00 PM | 13,666 |
| Fulton St local | C | 77,400 | 102,065 | 5:00 PM | 6,959 |
| Fulton St local | A | 14,226 | 19,702 | 11:00 PM | 3,821 |
| Hillside Av | F | 55,512 | 77,145 | 5:00 PM | 4,801 |
| Hillside Av | FL | 55,148 | 76,655 | 5:00 PM | 4,731 |
| Hillside Av | E | 2,331 | 3,347 | 7:00 AM | 910 |
| Hillside Av | FX | 365 | 490 | 8:00 AM | 151 |
| Hillside Av express | E | 2,173 | 3,127 | 7:00 AM | 910 |
| Hillside Av local | F | 55,512 | 77,145 | 5:00 PM | 4,801 |
| Hillside Av local | FL | 55,148 | 76,655 | 5:00 PM | 4,731 |
| Hillside Av local | FX | 365 | 490 | 8:00 AM | 151 |
| Hillside Av local | E | 158 | 220 | 8:00 PM | 158 |
| Jamaica | J | 130,589 | 176,749 | 4:00 PM | 10,449 |
| Jamaica | M | 56,270 | 75,272 | 8:00 AM | 5,694 |
| Jamaica | Z | 8,967 | 12,151 | 5:00 PM | 3,357 |
| Jamaica express | J | 22,994 | 31,489 | 9:00 AM | 3,025 |
| Jamaica express | Z | 3,965 | 5,433 | 8:00 AM | 1,824 |
| Jamaica local | J | 66,841 | 90,588 | 4:00 PM | 5,168 |
| Jamaica local | M | 49,090 | 65,153 | 8:00 AM | 5,002 |
| Jamaica local | Z | 4,248 | 5,838 | 8:00 AM | 1,523 |
| Jerome Av | 4 | 156,260 | 222,409 | 4:00 PM | 12,780 |
| Jerome Av express | 4 | 387 | 572 | 10:00 AM | 142 |
| Jerome Av local | 4 | 156,251 | 222,396 | 4:00 PM | 12,780 |
| Lefferts branch | A | 16,087 | 24,484 | 7:00 AM | 1,668 |
| Lenox Av | 2 | 95,461 | 140,593 | 8:00 AM | 8,277 |
| Lenox Av | 3 | 32,748 | 48,226 | 8:00 AM | 2,997 |
| Lexington Av | 6 | 483,939 | 632,889 | 5:00 PM | 46,320 |
| Lexington Av | 6L | 365,241 | 475,504 | 5:00 PM | 31,994 |
| Lexington Av | 4 | 337,511 | 460,355 | 5:00 PM | 31,021 |
| Lexington Av | 5 | 244,779 | 334,325 | 8:00 AM | 25,982 |
| Lexington Av | 6X | 119,273 | 158,124 | 5:00 PM | 14,326 |
| Lexington Av express | 4 | 280,060 | 376,799 | 5:00 PM | 25,660 |
| Lexington Av express | 5 | 210,983 | 284,556 | 5:00 PM | 22,720 |
| Lexington Av local | 6 | 483,939 | 632,889 | 5:00 PM | 46,320 |
| Lexington Av local | 6L | 365,241 | 475,504 | 5:00 PM | 31,994 |
| Lexington Av local | 6X | 119,273 | 158,124 | 5:00 PM | 14,326 |
| Lexington Av local | 4 | 7,258 | 9,686 | 5:00 AM | 1,521 |
| Lower Culver | F | 39,669 | 53,959 | 7:00 AM | 4,120 |
| Lower Culver | FL | 38,078 | 51,804 | 8:00 AM | 3,947 |
| Lower Culver | FX | 1,591 | 2,155 | 7:00 AM | 996 |
| Lower Culver local | F | 36,780 | 50,224 | 7:00 AM | 3,859 |
| Lower Culver local | FL | 35,235 | 48,129 | 8:00 AM | 3,694 |
| Lower Culver local | FX | 1,545 | 2,096 | 7:00 AM | 967 |
| Manhattan Bridge | Q | 103,526 | 135,420 | 8:00 AM | 10,279 |
| Manhattan Bridge | N | 69,832 | 82,570 | 5:00 PM | 7,202 |
| Manhattan Bridge | D | 60,072 | 77,133 | 5:00 PM | 5,434 |
| Manhattan Bridge | B | 56,701 | 75,289 | 5:00 PM | 6,200 |
| Myrtle Av | M | 47,955 | 60,366 | 8:00 AM | 4,214 |
| Nassau St | J | 59,235 | 82,255 | 4:00 PM | 4,519 |
| Nassau St | Z | 4,531 | 6,395 | 8:00 AM | 2,401 |
| Nostrand Av | 5 | 43,841 | 56,578 | 7:00 AM | 4,852 |
| Nostrand Av | 2 | 39,798 | 51,280 | 8:00 AM | 3,389 |
| Pelham | 6 | 126,272 | 183,651 | 7:00 AM | 13,391 |
| Pelham | 6L | 90,162 | 129,097 | 7:00 AM | 7,364 |
| Pelham | 6X | 40,943 | 61,414 | 7:00 AM | 6,026 |
| Pelham express | 6 | 36,419 | 54,716 | 7:00 AM | 5,318 |
| Pelham express | 6X | 36,373 | 54,641 | 7:00 AM | 5,318 |
| Pelham express | 6L | 47 | 75 | 9:00 PM | 35 |
| Pelham local | 6 | 80,706 | 115,713 | 7:00 AM | 6,526 |
| Pelham local | 6L | 80,706 | 115,713 | 7:00 AM | 6,526 |
| Queens Blvd | E | 226,280 | 280,873 | 5:00 PM | 20,585 |
| Queens Blvd | F | 188,014 | 242,898 | 5:00 PM | 17,104 |
| Queens Blvd | FL | 186,973 | 241,561 | 5:00 PM | 16,836 |
| Queens Blvd | M | 84,107 | 112,495 | 8:00 AM | 8,048 |
| Queens Blvd | R | 82,899 | 110,967 | 5:00 PM | 8,626 |
| Queens Blvd | FX | 1,041 | 1,337 | 8:00 AM | 441 |
| Queens Blvd east | E | 105,178 | 133,094 | 7:00 AM | 9,222 |
| Queens Blvd east | F | 82,060 | 113,287 | 8:00 AM | 7,570 |
| Queens Blvd east | FL | 81,496 | 112,528 | 8:00 AM | 7,329 |
| Queens Blvd east | FX | 565 | 758 | 8:00 AM | 241 |
| Queens Blvd express | E | 199,830 | 247,480 | 5:00 PM | 19,938 |
| Queens Blvd express | F | 97,135 | 129,479 | 5:00 PM | 9,470 |
| Queens Blvd express | FL | 96,515 | 128,675 | 5:00 PM | 9,279 |
| Queens Blvd express | FX | 620 | 803 | 8:00 AM | 265 |
| Queens Blvd local | F | 94,443 | 129,111 | 8:00 AM | 7,793 |
| Queens Blvd local | FL | 93,857 | 128,323 | 8:00 AM | 7,539 |
| Queens Blvd local | M | 83,630 | 111,782 | 8:00 AM | 7,985 |
| Queens Blvd local | R | 82,899 | 110,967 | 5:00 PM | 8,626 |
| Queens Blvd local | E | 32,773 | 40,884 | 10:00 PM | 4,800 |
| Queens Blvd local | FX | 586 | 787 | 8:00 AM | 254 |
| Queens Blvd west | E | 205,391 | 253,702 | 5:00 PM | 18,910 |
| Queens Blvd west | F | 111,784 | 148,396 | 5:00 PM | 9,470 |
| Queens Blvd west | FL | 111,164 | 147,592 | 5:00 PM | 9,279 |
| Queens Blvd west | M | 83,630 | 111,782 | 8:00 AM | 7,985 |
| Queens Blvd west | R | 82,899 | 110,967 | 5:00 PM | 8,626 |
| Queens Blvd west | FX | 620 | 803 | 8:00 AM | 265 |
| Queens Blvd west express | E | 190,415 | 235,108 | 5:00 PM | 18,910 |
| Queens Blvd west express | F | 97,135 | 129,479 | 5:00 PM | 9,470 |
| Queens Blvd west express | FL | 96,515 | 128,675 | 5:00 PM | 9,279 |
| Queens Blvd west express | FX | 620 | 803 | 8:00 AM | 265 |
| Queens Blvd west local | M | 83,630 | 111,782 | 8:00 AM | 7,985 |
| Queens Blvd west local | R | 82,899 | 110,967 | 5:00 PM | 8,626 |
| Queens Blvd west local | E | 15,046 | 18,692 | 10:00 PM | 3,853 |
| Queens Blvd west local | F | 14,672 | 18,948 | 10:00 PM | 4,425 |
| Queens Blvd west local | FL | 14,672 | 18,948 | 10:00 PM | 4,425 |
| Rockaway | A | 27,390 | 48,997 | 7:00 AM | 2,436 |
| Rockaway | H | 2,777 | 5,432 | 4:00 PM | 242 |
| Rockaway Park branch | H | 2,777 | 5,432 | 4:00 PM | 242 |
| Rockaway Park branch | A | 424 | 834 | 7:00 AM | 150 |
| SAS Phase 1 | Q | 141,856 | 184,482 | 8:00 AM | 14,298 |
| SAS Phase 1 | N | 5,765 | 7,481 | 4:00 PM | 2,753 |
| SAS Phase 1 | R | 783 | 1,005 | 7:00 AM | 783 |
| Sea Beach | N | 78,452 | 86,170 | 5:00 PM | 7,328 |
| Sea Beach | W | 502 | 542 | 7:00 AM | 285 |
| Upper Culver | F | 104,121 | 133,632 | 8:00 AM | 10,793 |
| Upper Culver | FL | 101,982 | 130,759 | 8:00 AM | 10,793 |
| Upper Culver | G | 38,364 | 45,600 | 8:00 AM | 3,459 |
| Upper Culver | FX | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Upper Culver express | F | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Upper Culver express | FX | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Upper Culver local | F | 101,982 | 130,759 | 8:00 AM | 10,793 |
| Upper Culver local | FL | 101,982 | 130,759 | 8:00 AM | 10,793 |
| Upper Culver local | G | 38,364 | 45,600 | 8:00 AM | 3,459 |
| West End | D | 81,801 | 106,892 | 7:00 AM | 7,850 |
| West End | W | 69 | 88 | 10:00 AM | 43 |
| West End | R | 33 | 42 | 9:00 AM | 33 |
| White Plains Rd | 2 | 98,647 | 150,943 | 7:00 AM | 8,793 |
| White Plains Rd | 5 | 77,743 | 113,042 | 7:00 AM | 8,960 |
| White Plains Rd express | 5 | 20,674 | 30,721 | 7:00 AM | 4,630 |
| White Plains Rd local | 2 | 84,088 | 128,593 | 7:00 AM | 7,648 |
| White Plains Rd local | 5 | 38,248 | 55,681 | 3:00 PM | 4,568 |

</details>

## Charts

### Riders by line and route

<details open>
<summary>The chart</summary>

![Riders by line and route](by_line_and_route-riders.svg)

</details>
