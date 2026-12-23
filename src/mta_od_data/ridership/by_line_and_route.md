# Ridership by line and route

Average weekday riders with fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Aug-Dec 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.

Produced by `mta-od-data ridership --by line --by route --markdown-out src/mta_od_data/ridership/by_line_and_route.md`.

## Table

<details open>
<summary>The table</summary>

| Line | Route | Aug-Dec 2025 | 2019 | Peak Hour | Riders in Peak Hour, Aug-Dec 2025 |
| --- | --- | ---: | ---: | --- | ---: |
| 4 Av | R | 145,340 | 179,903 | 8:00 AM | 14,753 |
| 4 Av | N | 92,703 | 105,676 | 8:00 AM | 7,582 |
| 4 Av | D | 77,064 | 99,448 | 5:00 PM | 6,791 |
| 4 Av | W | 1,609 | 1,944 | 7:00 AM | 809 |
| 4 Av express | N | 82,081 | 93,559 | 8:00 AM | 7,582 |
| 4 Av express | D | 65,762 | 85,100 | 5:00 PM | 6,791 |
| 4 Av local | R | 112,122 | 138,372 | 5:00 PM | 11,216 |
| 4 Av local | N | 12,111 | 13,754 | 5:00 AM | 1,969 |
| 4 Av local | D | 9,505 | 12,049 | 5:00 AM | 1,842 |
| 4 Av local | W | 1,122 | 1,325 | 7:00 AM | 475 |
| 42 St Shuttle | GS | 58,478 | 78,584 | 5:00 PM | 6,677 |
| 53 St | E | 256,936 | 334,321 | 5:00 PM | 26,680 |
| 53 St | M | 46,600 | 63,098 | 8:00 AM | 4,415 |
| 53 St | F | 38,811 | 50,686 | 5:00 PM | 4,091 |
| 53 St | FL | 38,536 | 50,324 | 5:00 PM | 4,017 |
| 53 St | FX | 275 | 362 | 8:00 AM | 107 |
| 6 Av | F | 350,676 | 446,653 | 5:00 PM | 35,771 |
| 6 Av | FL | 346,008 | 440,594 | 5:00 PM | 33,417 |
| 6 Av | D | 189,784 | 258,947 | 5:00 PM | 18,094 |
| 6 Av | B | 156,342 | 204,512 | 5:00 PM | 17,884 |
| 6 Av | M | 123,557 | 166,540 | 5:00 PM | 12,645 |
| 6 Av | FX | 4,668 | 6,059 | 5:00 PM | 2,354 |
| 6 Av express | D | 141,997 | 194,006 | 5:00 PM | 13,801 |
| 6 Av express | B | 116,915 | 154,204 | 5:00 PM | 13,641 |
| 6 Av local | F | 241,789 | 311,609 | 5:00 PM | 24,768 |
| 6 Av local | FL | 238,686 | 307,523 | 5:00 PM | 22,938 |
| 6 Av local | M | 96,062 | 130,217 | 5:00 PM | 10,372 |
| 6 Av local | FX | 3,102 | 4,087 | 5:00 PM | 1,830 |
| 63 St | F | 156,005 | 199,668 | 5:00 PM | 14,462 |
| 63 St | FL | 155,064 | 198,450 | 5:00 PM | 14,099 |
| 63 St | Q | 104,775 | 137,209 | 5:00 PM | 10,377 |
| 63 St | M | 18,008 | 23,323 | 5:00 PM | 1,686 |
| 63 St | N | 4,259 | 5,553 | 4:00 PM | 1,530 |
| 63 St | FX | 960 | 1,246 | 5:00 PM | 364 |
| 63 St | R | 464 | 606 | 7:00 AM | 464 |
| 8 Av | A | 347,597 | 478,698 | 5:00 PM | 36,697 |
| 8 Av | E | 186,742 | 244,602 | 5:00 PM | 19,638 |
| 8 Av | C | 186,433 | 240,974 | 6:00 PM | 15,244 |
| 8 Av | D | 86,550 | 129,497 | 4:00 PM | 6,509 |
| 8 Av | B | 75,748 | 98,057 | 5:00 PM | 9,209 |
| 8 Av express | A | 271,910 | 370,399 | 5:00 PM | 29,203 |
| 8 Av express | D | 86,550 | 129,497 | 4:00 PM | 6,509 |
| 8 Av local | E | 185,847 | 243,189 | 5:00 PM | 19,528 |
| 8 Av local | C | 154,780 | 197,832 | 6:00 PM | 13,044 |
| 8 Av local | B | 75,748 | 98,057 | 5:00 PM | 9,209 |
| 8 Av local | A | 21,584 | 28,406 | 11:00 PM | 9,946 |
| Astoria | N | 54,846 | 63,821 | 5:00 PM | 5,581 |
| Astoria | W | 46,178 | 54,401 | 8:00 AM | 5,386 |
| Brighton | Q | 154,132 | 202,960 | 8:00 AM | 13,299 |
| Brighton | B | 86,994 | 118,661 | 8:00 AM | 9,145 |
| Brighton express | B | 66,525 | 92,445 | 8:00 AM | 7,134 |
| Brighton local | Q | 108,126 | 143,268 | 8:00 AM | 9,744 |
| Broadway | R | 232,166 | 313,730 | 5:00 PM | 24,384 |
| Broadway | Q | 227,149 | 299,992 | 5:00 PM | 22,710 |
| Broadway | N | 205,410 | 255,229 | 5:00 PM | 19,697 |
| Broadway | W | 141,759 | 185,581 | 5:00 PM | 14,370 |
| Broadway express | Q | 221,548 | 292,642 | 5:00 PM | 22,710 |
| Broadway express | N | 110,784 | 136,549 | 4:00 PM | 12,676 |
| Broadway local | R | 152,645 | 208,493 | 5:00 PM | 16,021 |
| Broadway local | N | 122,461 | 151,071 | 5:00 PM | 10,987 |
| Broadway local | W | 117,481 | 155,983 | 5:00 PM | 11,722 |
| Broadway local | Q | 11,488 | 14,849 | 12:00 AM | 4,180 |
| Broadway-7 Av | 1 | 518,958 | 687,931 | 5:00 PM | 52,177 |
| Broadway-7 Av | 2 | 237,285 | 327,842 | 5:00 PM | 22,904 |
| Broadway-7 Av | 3 | 183,110 | 252,560 | 5:00 PM | 19,578 |
| Broadway-7 Av express | 2 | 209,956 | 290,232 | 5:00 PM | 20,442 |
| Broadway-7 Av express | 3 | 162,547 | 223,678 | 5:00 PM | 17,221 |
| Broadway-7 Av local | 1 | 389,736 | 516,440 | 5:00 PM | 38,164 |
| Broadway-7 Av local | 2 | 6,758 | 9,312 | 1:00 AM | 2,052 |
| Canarsie | L | 382,339 | 432,556 | 5:00 PM | 36,029 |
| Concourse | D | 79,630 | 127,698 | 3:00 PM | 6,178 |
| Concourse | B | 34,385 | 52,784 | 5:00 PM | 4,934 |
| Concourse express | D | 14,703 | 24,694 | 7:00 AM | 3,207 |
| Concourse express | B | 43 | 80 | 9:00 AM | 43 |
| Concourse local | D | 72,300 | 115,309 | 3:00 PM | 6,161 |
| Concourse local | B | 34,383 | 52,780 | 5:00 PM | 4,934 |
| Crosstown | G | 132,675 | 154,042 | 5:00 PM | 12,294 |
| Culver | F | 114,439 | 147,692 | 8:00 AM | 11,719 |
| Culver | FL | 112,052 | 144,494 | 8:00 AM | 11,719 |
| Culver | G | 46,210 | 54,696 | 5:00 PM | 4,077 |
| Culver | FX | 2,602 | 3,484 | 7:00 AM | 1,568 |
| Culver express | F | 2,358 | 3,163 | 7:00 AM | 1,383 |
| Culver express | FX | 2,358 | 3,163 | 7:00 AM | 1,383 |
| Culver local | F | 110,725 | 142,877 | 8:00 AM | 11,466 |
| Culver local | FL | 109,197 | 140,804 | 8:00 AM | 11,466 |
| Culver local | G | 37,712 | 44,814 | 8:00 AM | 3,392 |
| Culver local | FX | 1,543 | 2,092 | 7:00 AM | 968 |
| Dyre Av | 5 | 25,099 | 37,996 | 7:00 AM | 2,769 |
| Eastern Pkwy | 3 | 95,574 | 131,499 | 8:00 AM | 9,600 |
| Eastern Pkwy | 2 | 87,183 | 113,925 | 8:00 AM | 8,676 |
| Eastern Pkwy | 4 | 81,046 | 110,321 | 7:00 AM | 6,990 |
| Eastern Pkwy | 5 | 74,984 | 99,060 | 8:00 AM | 7,974 |
| Eastern Pkwy express | 4 | 77,480 | 105,473 | 7:00 AM | 6,966 |
| Eastern Pkwy express | 5 | 70,260 | 92,888 | 8:00 AM | 7,860 |
| Eastern Pkwy local | 3 | 70,886 | 96,983 | 8:00 AM | 6,644 |
| Eastern Pkwy local | 2 | 65,735 | 85,287 | 5:00 PM | 5,994 |
| Eastern Pkwy local | 4 | 8,064 | 11,074 | 5:00 AM | 1,882 |
| Eastern Pkwy local | 5 | 177 | 253 | 5:00 AM | 162 |
| Far Rockaway branch | A | 16,535 | 34,093 | 7:00 AM | 1,570 |
| Flushing | 7 | 498,454 | 573,820 | 5:00 PM | 48,649 |
| Flushing | 7L | 406,275 | 468,266 | 5:00 PM | 33,047 |
| Flushing | 7X | 96,481 | 110,767 | 5:00 PM | 15,602 |
| Flushing express | 7 | 41,287 | 46,639 | 5:00 PM | 7,089 |
| Flushing express | 7X | 41,287 | 46,639 | 5:00 PM | 7,089 |
| Flushing local | 7 | 250,726 | 281,315 | 5:00 PM | 20,848 |
| Flushing local | 7L | 232,300 | 260,417 | 4:00 PM | 17,238 |
| Flushing local | 7X | 19,201 | 21,780 | 5:00 PM | 4,822 |
| Franklin Av Shuttle | FS | 13,210 | 17,611 | 8:00 AM | 1,166 |
| Fulton St | A | 172,739 | 242,671 | 5:00 PM | 16,172 |
| Fulton St | C | 88,981 | 116,381 | 5:00 PM | 7,995 |
| Fulton St express | A | 136,114 | 193,631 | 5:00 PM | 13,666 |
| Fulton St local | C | 77,406 | 102,073 | 5:00 PM | 6,960 |
| Fulton St local | A | 14,229 | 19,705 | 11:00 PM | 3,822 |
| Hillside Av | F | 55,512 | 77,146 | 5:00 PM | 4,801 |
| Hillside Av | FL | 55,148 | 76,656 | 5:00 PM | 4,731 |
| Hillside Av | E | 2,330 | 3,346 | 7:00 AM | 910 |
| Hillside Av | FX | 365 | 490 | 8:00 AM | 151 |
| Hillside Av express | E | 2,173 | 3,126 | 7:00 AM | 910 |
| Hillside Av local | F | 55,512 | 77,146 | 5:00 PM | 4,801 |
| Hillside Av local | FL | 55,148 | 76,656 | 5:00 PM | 4,731 |
| Hillside Av local | FX | 365 | 490 | 8:00 AM | 151 |
| Hillside Av local | E | 158 | 220 | 8:00 PM | 158 |
| Jamaica | J | 130,587 | 176,747 | 4:00 PM | 10,449 |
| Jamaica | M | 56,295 | 75,301 | 8:00 AM | 5,697 |
| Jamaica | Z | 8,968 | 12,153 | 5:00 PM | 3,357 |
| Jamaica express | J | 22,989 | 31,483 | 9:00 AM | 3,025 |
| Jamaica express | Z | 3,965 | 5,433 | 8:00 AM | 1,823 |
| Jamaica local | J | 66,840 | 90,589 | 4:00 PM | 5,168 |
| Jamaica local | M | 49,115 | 65,183 | 8:00 AM | 5,006 |
| Jamaica local | Z | 4,248 | 5,838 | 8:00 AM | 1,523 |
| Jerome Av | 4 | 156,193 | 222,328 | 4:00 PM | 12,796 |
| Jerome Av express | 4 | 386 | 570 | 10:00 AM | 141 |
| Jerome Av local | 4 | 156,185 | 222,315 | 4:00 PM | 12,796 |
| Lefferts branch | A | 16,087 | 24,484 | 7:00 AM | 1,668 |
| Lenox Av | 2 | 96,552 | 142,106 | 8:00 AM | 8,345 |
| Lenox Av | 3 | 32,734 | 48,206 | 8:00 AM | 2,995 |
| Lexington Av | 6 | 483,246 | 631,924 | 5:00 PM | 46,163 |
| Lexington Av | 6L | 364,427 | 474,361 | 5:00 PM | 31,861 |
| Lexington Av | 4 | 333,279 | 455,131 | 5:00 PM | 30,817 |
| Lexington Av | 5 | 241,694 | 330,534 | 8:00 AM | 25,731 |
| Lexington Av | 6X | 119,398 | 158,305 | 5:00 PM | 14,302 |
| Lexington Av express | 4 | 275,742 | 371,409 | 5:00 PM | 25,454 |
| Lexington Av express | 5 | 207,725 | 280,519 | 5:00 PM | 22,180 |
| Lexington Av local | 6 | 483,246 | 631,924 | 5:00 PM | 46,163 |
| Lexington Av local | 6L | 364,427 | 474,361 | 5:00 PM | 31,861 |
| Lexington Av local | 6X | 119,398 | 158,305 | 5:00 PM | 14,302 |
| Lexington Av local | 4 | 7,053 | 9,430 | 5:00 AM | 1,463 |
| Lower Culver | F | 39,689 | 53,985 | 7:00 AM | 4,121 |
| Lower Culver | FL | 38,101 | 51,833 | 8:00 AM | 3,947 |
| Lower Culver | FX | 1,588 | 2,151 | 7:00 AM | 997 |
| Lower Culver local | F | 36,789 | 50,235 | 7:00 AM | 3,858 |
| Lower Culver local | FL | 35,246 | 48,143 | 8:00 AM | 3,695 |
| Lower Culver local | FX | 1,543 | 2,092 | 7:00 AM | 968 |
| Manhattan Bridge | Q | 103,616 | 135,497 | 8:00 AM | 10,289 |
| Manhattan Bridge | N | 70,017 | 82,753 | 5:00 PM | 7,221 |
| Manhattan Bridge | D | 60,267 | 77,350 | 5:00 PM | 5,445 |
| Manhattan Bridge | B | 56,839 | 75,454 | 5:00 PM | 6,209 |
| Myrtle Av | M | 47,961 | 60,373 | 8:00 AM | 4,215 |
| Nassau St | J | 59,257 | 82,299 | 4:00 PM | 4,522 |
| Nassau St | Z | 4,531 | 6,394 | 8:00 AM | 2,400 |
| Nostrand Av | 5 | 43,796 | 56,530 | 7:00 AM | 4,848 |
| Nostrand Av | 2 | 39,844 | 51,330 | 8:00 AM | 3,397 |
| Pelham | 6 | 126,272 | 183,651 | 7:00 AM | 13,393 |
| Pelham | 6L | 90,154 | 129,086 | 7:00 AM | 7,368 |
| Pelham | 6X | 40,950 | 61,425 | 7:00 AM | 6,024 |
| Pelham express | 6 | 36,423 | 54,723 | 7:00 AM | 5,315 |
| Pelham express | 6X | 36,377 | 54,647 | 7:00 AM | 5,315 |
| Pelham express | 6L | 47 | 76 | 9:00 PM | 35 |
| Pelham local | 6 | 80,699 | 115,703 | 7:00 AM | 6,528 |
| Pelham local | 6L | 80,699 | 115,703 | 7:00 AM | 6,528 |
| Queens Blvd | E | 228,029 | 282,918 | 5:00 PM | 20,764 |
| Queens Blvd | F | 189,354 | 244,425 | 5:00 PM | 17,257 |
| Queens Blvd | FL | 188,311 | 243,087 | 5:00 PM | 16,989 |
| Queens Blvd | M | 84,120 | 112,512 | 8:00 AM | 8,051 |
| Queens Blvd | R | 82,956 | 111,031 | 5:00 PM | 8,625 |
| Queens Blvd | FX | 1,042 | 1,339 | 8:00 AM | 442 |
| Queens Blvd east | E | 105,159 | 133,072 | 7:00 AM | 9,223 |
| Queens Blvd east | F | 82,080 | 113,311 | 8:00 AM | 7,571 |
| Queens Blvd east | FL | 81,515 | 112,552 | 8:00 AM | 7,330 |
| Queens Blvd east | FX | 565 | 758 | 8:00 AM | 241 |
| Queens Blvd express | E | 201,501 | 249,438 | 5:00 PM | 20,115 |
| Queens Blvd express | F | 97,501 | 129,903 | 5:00 PM | 9,505 |
| Queens Blvd express | FL | 96,881 | 129,099 | 5:00 PM | 9,314 |
| Queens Blvd express | FX | 620 | 804 | 8:00 AM | 265 |
| Queens Blvd local | F | 94,488 | 129,161 | 8:00 AM | 7,794 |
| Queens Blvd local | FL | 93,901 | 128,374 | 8:00 AM | 7,540 |
| Queens Blvd local | M | 83,643 | 111,799 | 8:00 AM | 7,988 |
| Queens Blvd local | R | 82,956 | 111,031 | 5:00 PM | 8,625 |
| Queens Blvd local | E | 32,840 | 40,960 | 10:00 PM | 4,815 |
| Queens Blvd local | FX | 586 | 787 | 8:00 AM | 254 |
| Queens Blvd west | E | 207,132 | 255,738 | 5:00 PM | 19,087 |
| Queens Blvd west | F | 112,176 | 148,847 | 5:00 PM | 9,505 |
| Queens Blvd west | FL | 111,555 | 148,043 | 5:00 PM | 9,314 |
| Queens Blvd west | M | 83,643 | 111,799 | 8:00 AM | 7,988 |
| Queens Blvd west | R | 82,956 | 111,031 | 5:00 PM | 8,625 |
| Queens Blvd west | FX | 620 | 804 | 8:00 AM | 265 |
| Queens Blvd west express | E | 192,087 | 237,066 | 5:00 PM | 19,087 |
| Queens Blvd west express | F | 97,501 | 129,903 | 5:00 PM | 9,505 |
| Queens Blvd west express | FL | 96,881 | 129,099 | 5:00 PM | 9,314 |
| Queens Blvd west express | FX | 620 | 804 | 8:00 AM | 265 |
| Queens Blvd west local | M | 83,643 | 111,799 | 8:00 AM | 7,988 |
| Queens Blvd west local | R | 82,956 | 111,031 | 5:00 PM | 8,625 |
| Queens Blvd west local | E | 15,116 | 18,771 | 10:00 PM | 3,868 |
| Queens Blvd west local | F | 14,697 | 18,975 | 10:00 PM | 4,438 |
| Queens Blvd west local | FL | 14,697 | 18,975 | 10:00 PM | 4,438 |
| Rockaway | A | 27,390 | 48,997 | 7:00 AM | 2,436 |
| Rockaway | H | 2,777 | 5,432 | 4:00 PM | 242 |
| Rockaway Park branch | H | 2,777 | 5,432 | 4:00 PM | 242 |
| Rockaway Park branch | A | 424 | 834 | 7:00 AM | 149 |
| SAS Phase 1 | Q | 142,199 | 184,934 | 8:00 AM | 14,307 |
| SAS Phase 1 | N | 5,772 | 7,490 | 4:00 PM | 2,755 |
| SAS Phase 1 | R | 784 | 1,006 | 7:00 AM | 784 |
| Sea Beach | N | 78,455 | 86,175 | 5:00 PM | 7,327 |
| Sea Beach | W | 502 | 542 | 7:00 AM | 285 |
| Upper Culver | F | 103,924 | 133,454 | 8:00 AM | 10,790 |
| Upper Culver | FL | 101,780 | 130,575 | 8:00 AM | 10,790 |
| Upper Culver | G | 37,712 | 44,814 | 8:00 AM | 3,392 |
| Upper Culver | FX | 2,358 | 3,163 | 7:00 AM | 1,383 |
| Upper Culver express | F | 2,358 | 3,163 | 7:00 AM | 1,383 |
| Upper Culver express | FX | 2,358 | 3,163 | 7:00 AM | 1,383 |
| Upper Culver local | F | 101,780 | 130,575 | 8:00 AM | 10,790 |
| Upper Culver local | FL | 101,780 | 130,575 | 8:00 AM | 10,790 |
| Upper Culver local | G | 37,712 | 44,814 | 8:00 AM | 3,392 |
| West End | D | 81,802 | 106,892 | 7:00 AM | 7,850 |
| West End | W | 69 | 88 | 10:00 AM | 43 |
| West End | R | 33 | 42 | 9:00 AM | 33 |
| White Plains Rd | 2 | 99,103 | 151,568 | 7:00 AM | 8,831 |
| White Plains Rd | 5 | 77,408 | 112,569 | 7:00 AM | 8,942 |
| White Plains Rd express | 5 | 20,600 | 30,617 | 7:00 AM | 4,609 |
| White Plains Rd local | 2 | 84,398 | 129,013 | 7:00 AM | 7,665 |
| White Plains Rd local | 5 | 37,970 | 55,301 | 3:00 PM | 4,543 |

</details>

## Charts

### Riders by line and route

<details>
<summary>The chart</summary>

![Riders by line and route](by_line_and_route-riders.svg)

</details>
