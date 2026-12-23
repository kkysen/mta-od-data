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
| 4 Av | R | 145,417 | 180,012 | 8:00 AM | 14,754 |
| 4 Av | N | 92,920 | 105,933 | 8:00 AM | 7,629 |
| 4 Av | D | 77,064 | 99,439 | 5:00 PM | 6,789 |
| 4 Av | W | 1,606 | 1,940 | 7:00 AM | 799 |
| 4 Av express | N | 82,244 | 93,752 | 8:00 AM | 7,629 |
| 4 Av express | D | 65,727 | 85,053 | 5:00 PM | 6,789 |
| 4 Av local | R | 112,050 | 138,290 | 5:00 PM | 11,209 |
| 4 Av local | N | 12,159 | 13,812 | 5:00 AM | 1,984 |
| 4 Av local | D | 9,524 | 12,067 | 5:00 AM | 1,841 |
| 4 Av local | W | 1,121 | 1,322 | 7:00 AM | 466 |
| 42 St Shuttle | GS | 58,396 | 78,487 | 5:00 PM | 6,651 |
| 53 St | E | 257,055 | 334,482 | 5:00 PM | 26,702 |
| 53 St | M | 46,754 | 63,297 | 8:00 AM | 4,413 |
| 53 St | F | 38,870 | 50,747 | 5:00 PM | 4,093 |
| 53 St | FL | 38,595 | 50,385 | 5:00 PM | 4,019 |
| 53 St | FX | 275 | 362 | 8:00 AM | 107 |
| 6 Av | F | 351,673 | 447,868 | 5:00 PM | 35,984 |
| 6 Av | FL | 347,052 | 441,870 | 5:00 PM | 33,635 |
| 6 Av | D | 190,836 | 260,328 | 5:00 PM | 18,125 |
| 6 Av | B | 155,612 | 203,545 | 5:00 PM | 17,862 |
| 6 Av | M | 124,058 | 167,224 | 5:00 PM | 12,672 |
| 6 Av | FX | 4,621 | 5,998 | 5:00 PM | 2,349 |
| 6 Av express | D | 143,014 | 195,349 | 5:00 PM | 13,832 |
| 6 Av express | B | 116,283 | 153,354 | 5:00 PM | 13,642 |
| 6 Av local | F | 242,830 | 312,886 | 5:00 PM | 24,984 |
| 6 Av local | FL | 239,774 | 308,857 | 5:00 PM | 23,157 |
| 6 Av local | M | 96,606 | 130,959 | 5:00 PM | 10,404 |
| 6 Av local | FX | 3,057 | 4,029 | 5:00 PM | 1,828 |
| 63 St | F | 156,041 | 199,701 | 5:00 PM | 14,416 |
| 63 St | FL | 155,106 | 198,491 | 5:00 PM | 14,055 |
| 63 St | Q | 104,256 | 136,568 | 8:00 AM | 10,323 |
| 63 St | M | 18,007 | 23,325 | 5:00 PM | 1,684 |
| 63 St | N | 4,143 | 5,416 | 4:00 PM | 1,423 |
| 63 St | FX | 953 | 1,238 | 5:00 PM | 361 |
| 63 St | R | 465 | 607 | 7:00 AM | 465 |
| 8 Av | A | 347,461 | 478,537 | 5:00 PM | 36,665 |
| 8 Av | E | 186,735 | 244,617 | 5:00 PM | 19,658 |
| 8 Av | C | 186,377 | 240,917 | 6:00 PM | 15,240 |
| 8 Av | D | 86,739 | 129,765 | 4:00 PM | 6,514 |
| 8 Av | B | 75,759 | 98,060 | 5:00 PM | 9,211 |
| 8 Av express | A | 271,770 | 370,235 | 5:00 PM | 29,173 |
| 8 Av express | D | 86,739 | 129,765 | 4:00 PM | 6,514 |
| 8 Av local | E | 185,840 | 243,205 | 5:00 PM | 19,548 |
| 8 Av local | C | 154,727 | 197,779 | 6:00 PM | 13,040 |
| 8 Av local | B | 75,759 | 98,060 | 5:00 PM | 9,211 |
| 8 Av local | A | 21,550 | 28,365 | 11:00 PM | 9,914 |
| Astoria | N | 54,846 | 63,821 | 5:00 PM | 5,582 |
| Astoria | W | 46,178 | 54,401 | 8:00 AM | 5,384 |
| Brighton | Q | 153,941 | 202,746 | 8:00 AM | 13,325 |
| Brighton | B | 86,277 | 117,720 | 8:00 AM | 9,086 |
| Brighton express | B | 66,348 | 92,194 | 8:00 AM | 7,113 |
| Brighton local | Q | 108,207 | 143,395 | 8:00 AM | 9,755 |
| Broadway | R | 232,403 | 314,073 | 5:00 PM | 24,394 |
| Broadway | Q | 227,676 | 300,713 | 5:00 PM | 22,685 |
| Broadway | N | 206,383 | 256,454 | 5:00 PM | 19,763 |
| Broadway | W | 141,953 | 185,822 | 5:00 PM | 14,438 |
| Broadway express | Q | 221,878 | 293,108 | 5:00 PM | 22,685 |
| Broadway express | N | 111,860 | 137,903 | 4:00 PM | 12,821 |
| Broadway local | R | 152,946 | 208,911 | 5:00 PM | 16,022 |
| Broadway local | N | 122,252 | 150,824 | 5:00 PM | 10,978 |
| Broadway local | W | 117,675 | 156,224 | 5:00 PM | 11,789 |
| Broadway local | Q | 11,579 | 14,969 | 12:00 AM | 4,124 |
| Broadway-7 Av | 1 | 518,609 | 687,452 | 5:00 PM | 52,147 |
| Broadway-7 Av | 2 | 237,152 | 327,648 | 5:00 PM | 22,888 |
| Broadway-7 Av | 3 | 183,015 | 252,419 | 5:00 PM | 19,584 |
| Broadway-7 Av express | 2 | 209,797 | 289,998 | 5:00 PM | 20,422 |
| Broadway-7 Av express | 3 | 162,434 | 223,509 | 5:00 PM | 17,231 |
| Broadway-7 Av local | 1 | 389,490 | 516,108 | 5:00 PM | 38,145 |
| Broadway-7 Av local | 2 | 6,761 | 9,315 | 1:00 AM | 2,052 |
| Canarsie | L | 382,440 | 432,670 | 5:00 PM | 36,030 |
| Concourse | D | 79,661 | 127,746 | 3:00 PM | 6,178 |
| Concourse | B | 34,365 | 52,750 | 5:00 PM | 4,930 |
| Concourse express | D | 14,709 | 24,705 | 7:00 AM | 3,207 |
| Concourse express | B | 43 | 80 | 9:00 AM | 43 |
| Concourse local | D | 72,327 | 115,350 | 3:00 PM | 6,162 |
| Concourse local | B | 34,364 | 52,747 | 5:00 PM | 4,930 |
| Crosstown | G | 132,650 | 154,012 | 5:00 PM | 12,294 |
| Culver | F | 114,410 | 147,658 | 8:00 AM | 11,715 |
| Culver | FL | 112,024 | 144,460 | 8:00 AM | 11,715 |
| Culver | G | 46,229 | 54,716 | 5:00 PM | 4,079 |
| Culver | FX | 2,601 | 3,483 | 7:00 AM | 1,568 |
| Culver express | F | 2,357 | 3,162 | 7:00 AM | 1,384 |
| Culver express | FX | 2,357 | 3,162 | 7:00 AM | 1,384 |
| Culver local | F | 110,698 | 142,844 | 8:00 AM | 11,462 |
| Culver local | FL | 109,169 | 140,770 | 8:00 AM | 11,462 |
| Culver local | G | 37,733 | 44,837 | 8:00 AM | 3,392 |
| Culver local | FX | 1,543 | 2,092 | 7:00 AM | 968 |
| Dyre Av | 5 | 25,099 | 37,996 | 7:00 AM | 2,769 |
| Eastern Pkwy | 3 | 95,742 | 131,702 | 8:00 AM | 9,598 |
| Eastern Pkwy | 2 | 87,336 | 114,109 | 8:00 AM | 8,717 |
| Eastern Pkwy | 4 | 80,896 | 110,141 | 7:00 AM | 6,964 |
| Eastern Pkwy | 5 | 74,662 | 98,666 | 8:00 AM | 7,928 |
| Eastern Pkwy express | 4 | 77,365 | 105,347 | 7:00 AM | 6,939 |
| Eastern Pkwy express | 5 | 69,940 | 92,495 | 8:00 AM | 7,808 |
| Eastern Pkwy local | 3 | 71,105 | 97,255 | 8:00 AM | 6,643 |
| Eastern Pkwy local | 2 | 65,888 | 85,467 | 5:00 PM | 6,011 |
| Eastern Pkwy local | 4 | 8,037 | 11,035 | 5:00 AM | 1,896 |
| Eastern Pkwy local | 5 | 177 | 253 | 5:00 AM | 162 |
| Far Rockaway branch | A | 16,535 | 34,093 | 7:00 AM | 1,570 |
| Flushing | 7 | 489,423 | 562,883 | 5:00 PM | 54,194 |
| Flushing | 7L | 400,392 | 460,621 | 5:00 PM | 36,417 |
| Flushing | 7X | 92,097 | 105,849 | 5:00 PM | 17,777 |
| Flushing express | 7 | 35,267 | 40,507 | 5:00 PM | 5,895 |
| Flushing express | 7X | 35,267 | 40,507 | 5:00 PM | 5,895 |
| Flushing local | 7 | 220,723 | 246,101 | 4:00 PM | 16,284 |
| Flushing local | 7L | 220,723 | 246,101 | 4:00 PM | 16,284 |
| Franklin Av Shuttle | FS | 13,252 | 17,672 | 8:00 AM | 1,170 |
| Fulton St | A | 172,696 | 242,614 | 5:00 PM | 16,169 |
| Fulton St | C | 88,958 | 116,355 | 5:00 PM | 7,993 |
| Fulton St express | A | 136,091 | 193,600 | 5:00 PM | 13,665 |
| Fulton St local | C | 77,394 | 102,058 | 5:00 PM | 6,956 |
| Fulton St local | A | 14,216 | 19,686 | 11:00 PM | 3,821 |
| Hillside Av | F | 55,512 | 77,146 | 5:00 PM | 4,804 |
| Hillside Av | FL | 55,148 | 76,656 | 5:00 PM | 4,734 |
| Hillside Av | E | 2,331 | 3,347 | 7:00 AM | 910 |
| Hillside Av | FX | 365 | 490 | 8:00 AM | 151 |
| Hillside Av express | E | 2,173 | 3,127 | 7:00 AM | 910 |
| Hillside Av local | F | 55,512 | 77,146 | 5:00 PM | 4,804 |
| Hillside Av local | FL | 55,148 | 76,656 | 5:00 PM | 4,734 |
| Hillside Av local | FX | 365 | 490 | 8:00 AM | 151 |
| Hillside Av local | E | 158 | 220 | 8:00 PM | 158 |
| Jamaica | J | 130,566 | 176,720 | 4:00 PM | 10,447 |
| Jamaica | M | 56,242 | 75,232 | 8:00 AM | 5,671 |
| Jamaica | Z | 8,967 | 12,151 | 5:00 PM | 3,358 |
| Jamaica express | J | 22,984 | 31,476 | 9:00 AM | 3,025 |
| Jamaica express | Z | 3,964 | 5,432 | 8:00 AM | 1,823 |
| Jamaica local | J | 66,820 | 90,560 | 4:00 PM | 5,167 |
| Jamaica local | M | 49,061 | 65,111 | 8:00 AM | 4,980 |
| Jamaica local | Z | 4,247 | 5,836 | 8:00 AM | 1,523 |
| Jerome Av | 4 | 156,116 | 222,210 | 4:00 PM | 12,793 |
| Lefferts branch | A | 16,087 | 24,484 | 7:00 AM | 1,668 |
| Lenox Av | 2 | 96,552 | 142,106 | 8:00 AM | 8,345 |
| Lenox Av | 3 | 32,734 | 48,206 | 8:00 AM | 2,995 |
| Lexington Av | 6 | 482,975 | 631,566 | 5:00 PM | 46,156 |
| Lexington Av | 6L | 364,242 | 474,115 | 5:00 PM | 31,866 |
| Lexington Av | 4 | 333,102 | 454,898 | 5:00 PM | 30,832 |
| Lexington Av | 5 | 241,663 | 330,497 | 8:00 AM | 25,736 |
| Lexington Av | 6X | 119,312 | 158,192 | 5:00 PM | 14,290 |
| Lexington Av express | 4 | 275,582 | 371,203 | 5:00 PM | 25,474 |
| Lexington Av express | 5 | 207,707 | 280,502 | 5:00 PM | 22,189 |
| Lexington Av local | 6 | 482,975 | 631,566 | 5:00 PM | 46,156 |
| Lexington Av local | 6L | 364,242 | 474,115 | 5:00 PM | 31,866 |
| Lexington Av local | 6X | 119,312 | 158,192 | 5:00 PM | 14,290 |
| Lexington Av local | 4 | 7,050 | 9,426 | 5:00 AM | 1,462 |
| Lower Culver | F | 39,684 | 53,978 | 7:00 AM | 4,120 |
| Lower Culver | FL | 38,096 | 51,827 | 8:00 AM | 3,947 |
| Lower Culver | FX | 1,588 | 2,151 | 7:00 AM | 997 |
| Lower Culver local | F | 36,784 | 50,229 | 7:00 AM | 3,858 |
| Lower Culver local | FL | 35,241 | 48,137 | 8:00 AM | 3,694 |
| Lower Culver local | FX | 1,543 | 2,092 | 7:00 AM | 968 |
| Manhattan Bridge | Q | 103,712 | 135,643 | 8:00 AM | 10,362 |
| Manhattan Bridge | N | 70,672 | 83,578 | 5:00 PM | 7,281 |
| Manhattan Bridge | D | 60,325 | 77,426 | 5:00 PM | 5,442 |
| Manhattan Bridge | B | 56,113 | 74,506 | 5:00 PM | 6,148 |
| Myrtle Av | M | 47,952 | 60,363 | 8:00 AM | 4,215 |
| Nassau St | J | 59,255 | 82,297 | 4:00 PM | 4,521 |
| Nassau St | Z | 4,530 | 6,394 | 8:00 AM | 2,399 |
| Nostrand Av | 5 | 43,627 | 56,329 | 7:00 AM | 4,829 |
| Nostrand Av | 2 | 39,982 | 51,489 | 8:00 AM | 3,419 |
| Pelham | 6 | 126,272 | 183,651 | 7:00 AM | 13,393 |
| Pelham | 6L | 90,155 | 129,086 | 7:00 AM | 7,368 |
| Pelham | 6X | 40,950 | 61,425 | 7:00 AM | 6,024 |
| Pelham express | 6 | 36,423 | 54,723 | 7:00 AM | 5,315 |
| Pelham express | 6X | 36,377 | 54,647 | 7:00 AM | 5,315 |
| Pelham express | 6L | 47 | 76 | 9:00 PM | 35 |
| Pelham local | 6 | 80,699 | 115,703 | 7:00 AM | 6,528 |
| Pelham local | 6L | 80,699 | 115,703 | 7:00 AM | 6,528 |
| Queens Blvd | E | 228,044 | 282,936 | 5:00 PM | 20,782 |
| Queens Blvd | F | 189,429 | 244,494 | 5:00 PM | 17,279 |
| Queens Blvd | FL | 188,389 | 243,158 | 5:00 PM | 17,010 |
| Queens Blvd | M | 84,187 | 112,608 | 8:00 AM | 8,050 |
| Queens Blvd | R | 82,884 | 110,929 | 5:00 PM | 8,619 |
| Queens Blvd | FX | 1,040 | 1,336 | 8:00 AM | 440 |
| Queens Blvd east | E | 105,164 | 133,079 | 7:00 AM | 9,221 |
| Queens Blvd east | F | 82,081 | 113,311 | 8:00 AM | 7,570 |
| Queens Blvd east | FL | 81,517 | 112,553 | 8:00 AM | 7,329 |
| Queens Blvd east | FX | 564 | 758 | 8:00 AM | 241 |
| Queens Blvd express | E | 201,543 | 249,494 | 5:00 PM | 20,134 |
| Queens Blvd express | F | 97,534 | 129,933 | 5:00 PM | 9,507 |
| Queens Blvd express | FL | 96,915 | 129,130 | 5:00 PM | 9,316 |
| Queens Blvd express | FX | 619 | 802 | 8:00 AM | 264 |
| Queens Blvd local | F | 94,522 | 129,205 | 8:00 AM | 7,792 |
| Queens Blvd local | FL | 93,936 | 128,418 | 8:00 AM | 7,539 |
| Queens Blvd local | M | 83,709 | 111,894 | 8:00 AM | 7,986 |
| Queens Blvd local | R | 82,884 | 110,929 | 5:00 PM | 8,619 |
| Queens Blvd local | E | 32,808 | 40,916 | 10:00 PM | 4,804 |
| Queens Blvd local | FX | 586 | 787 | 8:00 AM | 253 |
| Queens Blvd west | E | 207,148 | 255,758 | 5:00 PM | 19,106 |
| Queens Blvd west | F | 112,242 | 148,922 | 5:00 PM | 9,507 |
| Queens Blvd west | FL | 111,623 | 148,120 | 5:00 PM | 9,316 |
| Queens Blvd west | M | 83,709 | 111,894 | 8:00 AM | 7,986 |
| Queens Blvd west | R | 82,884 | 110,929 | 5:00 PM | 8,619 |
| Queens Blvd west | FX | 619 | 802 | 8:00 AM | 264 |
| Queens Blvd west express | E | 192,129 | 237,121 | 5:00 PM | 19,106 |
| Queens Blvd west express | F | 97,534 | 129,933 | 5:00 PM | 9,507 |
| Queens Blvd west express | FL | 96,915 | 129,130 | 5:00 PM | 9,316 |
| Queens Blvd west express | FX | 619 | 802 | 8:00 AM | 264 |
| Queens Blvd west local | M | 83,709 | 111,894 | 8:00 AM | 7,986 |
| Queens Blvd west local | R | 82,884 | 110,929 | 5:00 PM | 8,619 |
| Queens Blvd west local | E | 15,090 | 18,735 | 10:00 PM | 3,857 |
| Queens Blvd west local | F | 14,731 | 19,020 | 10:00 PM | 4,476 |
| Queens Blvd west local | FL | 14,731 | 19,020 | 10:00 PM | 4,476 |
| Rockaway | A | 27,390 | 48,997 | 7:00 AM | 2,436 |
| Rockaway | H | 2,777 | 5,432 | 4:00 PM | 242 |
| Rockaway Park branch | H | 2,777 | 5,432 | 4:00 PM | 242 |
| Rockaway Park branch | A | 424 | 834 | 7:00 AM | 149 |
| SAS Phase 1 | Q | 141,698 | 184,315 | 8:00 AM | 14,276 |
| SAS Phase 1 | N | 5,657 | 7,353 | 4:00 PM | 2,650 |
| SAS Phase 1 | R | 784 | 1,006 | 7:00 AM | 784 |
| Sea Beach | N | 78,486 | 86,211 | 5:00 PM | 7,333 |
| Sea Beach | W | 497 | 536 | 7:00 AM | 280 |
| Upper Culver | F | 103,897 | 133,422 | 8:00 AM | 10,787 |
| Upper Culver | FL | 101,753 | 130,543 | 8:00 AM | 10,787 |
| Upper Culver | G | 37,733 | 44,837 | 8:00 AM | 3,392 |
| Upper Culver | FX | 2,357 | 3,162 | 7:00 AM | 1,384 |
| Upper Culver express | F | 2,357 | 3,162 | 7:00 AM | 1,384 |
| Upper Culver express | FX | 2,357 | 3,162 | 7:00 AM | 1,384 |
| Upper Culver local | F | 101,753 | 130,543 | 8:00 AM | 10,787 |
| Upper Culver local | FL | 101,753 | 130,543 | 8:00 AM | 10,787 |
| Upper Culver local | G | 37,733 | 44,837 | 8:00 AM | 3,392 |
| West End | D | 81,791 | 106,879 | 7:00 AM | 7,848 |
| West End | W | 69 | 88 | 10:00 AM | 43 |
| West End | R | 33 | 42 | 9:00 AM | 33 |
| White Plains Rd | 2 | 99,103 | 151,568 | 7:00 AM | 8,831 |
| White Plains Rd | 5 | 77,404 | 112,564 | 7:00 AM | 8,942 |
| White Plains Rd express | 5 | 20,596 | 30,611 | 7:00 AM | 4,609 |
| White Plains Rd local | 2 | 74,742 | 113,041 | 7:00 AM | 6,405 |
| White Plains Rd local | 5 | 32,976 | 47,077 | 3:00 PM | 4,543 |

</details>

## Charts

### Riders by line and route

<details>
<summary>The chart</summary>

![Riders by line and route](by_line_and_route-riders.svg)

</details>
